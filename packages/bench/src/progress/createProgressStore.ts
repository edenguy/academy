import { create } from 'zustand';
import { createJSONStorage, persist } from 'zustand/middleware';
import type { Locale } from '../content/localize';
import { idbStorage } from './idbStorage';
import { mergePersisted, sanitisePersisted, type ProgressSettings, type QuizAttempt, type ThemePreference } from './sanitize';

export type { QuizAttempt, ThemePreference } from './sanitize';

/**
 * Per-app extra state that is saved beside the shared fields: its keys sit at the top level of
 * the state and of the stored record (so a reader of the record sees `selfCheck`, not
 * `extension.selfCheck`). The app owns the shape and its cleanup; the factory only routes it
 * through migrate, merge, partialize and reset.
 */
export interface StoreExtension<E extends object> {
  /** Value of every key on a fresh install and after `resetProgress`. Its keys define the extension. */
  initial: E;
  /** Cleans the raw stored record (any shape, or undefined) into a valid `E`; must not throw. */
  sanitise: (rawPersisted: unknown) => E;
  /** Combines the cleaned saved value with what is already in memory; in-memory entries win. */
  merge: (saved: E, current: E) => E;
}

export interface ProgressStoreConfig<A extends string, E extends object = {}> {
  /** IndexedDB key; the hub reads it. `academy-<subject>:v1`. */
  storageKey: string;
  /** localStorage key the pre-paint script reads. `academy-<subject>:theme`. */
  themeKey: string;
  readStoredLocale: () => Locale;
  /** Every achievement id the subject can award; anything else in storage is dropped. */
  achievementIds: readonly A[];
  /** Which achievements the given progress has earned. */
  evaluateAchievements: (input: { lessonsCompleted: Record<string, number>; attempts: QuizAttempt[] }) => A[];
  /** Optional per-app state saved beside the shared fields. Omit it and nothing changes. */
  extension?: StoreExtension<E>;
}

export interface ProgressState<A extends string, E extends object = {}> {
  hydrated: boolean;
  /** True when IndexedDB could not be read; the app runs but nothing will be saved. */
  storageError: boolean;
  settings: ProgressSettings;
  lessonsCompleted: Record<string, number>;
  lastVisited: string | null;
  attempts: QuizAttempt[];
  achievements: Partial<Record<A, number>>;

  setLocale: (locale: Locale) => void;
  setTheme: (theme: ThemePreference) => void;
  visitLesson: (lessonId: string) => void;
  completeLesson: (lessonId: string) => void;
  recordAttempt: (attempt: QuizAttempt) => void;
  resetProgress: () => void;
  /** Merges keys into the extension state (and so into the saved record). Present with or without one. */
  setExtension: (partial: Partial<E>) => void;
}

/** The progress store shared by Math, Chemistry and Code Graph. Physics keeps its own. */
export function createProgressStore<A extends string, E extends object = {}>(config: ProgressStoreConfig<A, E>) {
  // `Core` is what the factory's own code reads and writes; `State` adds the app's extension keys.
  type Core = ProgressState<A, E>;
  type State = Core & E;

  const ext = config.extension;
  const extKeys = ext ? (Object.keys(ext.initial) as (keyof E)[]) : [];
  const pickExt = (s: E): E => Object.fromEntries(extKeys.map((k) => [k, s[k]])) as E;

  const initialProgress = {
    lessonsCompleted: {} as Record<string, number>,
    lastVisited: null as string | null,
    attempts: [] as QuizAttempt[],
    achievements: {} as Partial<Record<A, number>>,
  };

  /** Mirrors the fallback the pre-paint script uses before this store exists. */
  function readInitialTheme(): ThemePreference {
    try {
      const t = localStorage.getItem(config.themeKey);
      if (t === 'light' || t === 'dark') return t;
    } catch {
      /* ignore */
    }
    try {
      return window.matchMedia?.('(prefers-color-scheme: light)').matches ? 'light' : 'dark';
    } catch {
      return 'dark';
    }
  }

  /** Re-derives the achievement map after a mutation: merges in any newly-earned id, keeping
   * every id's original unlock timestamp untouched once set. */
  function withAchievements(s: Pick<Core, 'lessonsCompleted' | 'attempts' | 'achievements'>): Partial<Record<A, number>> {
    const earned = config.evaluateAchievements({ lessonsCompleted: s.lessonsCompleted, attempts: s.attempts });
    const achievements = { ...s.achievements };
    for (const id of earned) if (!achievements[id]) achievements[id] = Date.now();
    return achievements;
  }

  const patch = (p: Partial<Core>) => useProgress.setState(p as Partial<State>);

  const useProgress = create<State>()(
    persist(
      (rawSet) => {
        const set = rawSet as unknown as (update: Partial<Core> | ((s: Core) => Partial<Core>)) => void;
        return {
          hydrated: false,
          storageError: false,
          settings: { locale: config.readStoredLocale(), theme: readInitialTheme() },
          ...initialProgress,
          ...(ext ? ext.initial : ({} as E)),

          setLocale: (locale) => set((s) => ({ settings: { ...s.settings, locale } })),
          setTheme: (theme) => set((s) => ({ settings: { ...s.settings, theme } })),

          visitLesson: (lessonId) => set({ lastVisited: lessonId }),

          completeLesson: (lessonId) =>
            set((s) => {
              if (s.lessonsCompleted[lessonId]) return {};
              const lessonsCompleted = { ...s.lessonsCompleted, [lessonId]: Date.now() };
              return {
                lessonsCompleted,
                lastVisited: lessonId,
                achievements: withAchievements({ lessonsCompleted, attempts: s.attempts, achievements: s.achievements }),
              };
            }),

          recordAttempt: (attempt) =>
            set((s) => {
              const attempts = [...s.attempts, attempt].slice(-500);
              return {
                attempts,
                achievements: withAchievements({ lessonsCompleted: s.lessonsCompleted, attempts, achievements: s.achievements }),
              };
            }),

          resetProgress: () => set(() => ({ ...initialProgress, ...(ext ? ext.initial : {}) })),

          setExtension: (partial) => set(partial as Partial<Core>),
        };
      },
      {
        name: config.storageKey,
        version: 1,
        storage: createJSONStorage(() => idbStorage),
        /** Sanitise whatever came out of storage: a bad shape would throw inside a selector. */
        migrate: (persisted) => ({
          ...sanitisePersisted(persisted, config.achievementIds),
          ...(ext ? ext.sanitise(persisted) : {}),
        }),
        /** See `mergePersisted`'s own comment — guards against clobbering a correctly
         * pre-paint-initialized settings value on a first-ever visit. */
        merge: (persisted, current) => {
          const merged = mergePersisted(persisted, current, config.achievementIds);
          return ext ? { ...merged, ...ext.merge(ext.sanitise(persisted), pickExt(current)) } : merged;
        },
        onRehydrateStorage: () => (_state, error) => {
          // On a storage error zustand never fires onFinishHydration, so finish here.
          if (error) patch({ hydrated: true, storageError: true });
        },
        partialize: (s) => ({
          settings: s.settings,
          lessonsCompleted: s.lessonsCompleted,
          lastVisited: s.lastVisited,
          attempts: s.attempts,
          achievements: s.achievements,
          ...(ext ? pickExt(s) : {}),
        }),
      },
    ),
  );

  useProgress.persist.onFinishHydration(() => patch({ hydrated: true }));
  if (useProgress.persist.hasHydrated()) patch({ hydrated: true });

  return useProgress;
}
