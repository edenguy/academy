import { create } from 'zustand';
import { createJSONStorage, persist } from 'zustand/middleware';
import type { Locale } from '../content/localize';
import { idbStorage } from './idbStorage';
import { mergePersisted, sanitisePersisted, type ProgressSettings, type QuizAttempt, type ThemePreference } from './sanitize';

export type { QuizAttempt, ThemePreference } from './sanitize';

export interface ProgressStoreConfig<A extends string> {
  /** IndexedDB key; the hub reads it. `academy-<subject>:v1`. */
  storageKey: string;
  /** localStorage key the pre-paint script reads. `academy-<subject>:theme`. */
  themeKey: string;
  readStoredLocale: () => Locale;
  /** Every achievement id the subject can award; anything else in storage is dropped. */
  achievementIds: readonly A[];
  /** Which achievements the given progress has earned. */
  evaluateAchievements: (input: { lessonsCompleted: Record<string, number>; attempts: QuizAttempt[] }) => A[];
}

export interface ProgressState<A extends string> {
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
}

/** The progress store shared by Math, Chemistry and Code Graph. Physics keeps its own. */
export function createProgressStore<A extends string>(config: ProgressStoreConfig<A>) {
  type State = ProgressState<A>;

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
  function withAchievements(s: Pick<State, 'lessonsCompleted' | 'attempts' | 'achievements'>): Partial<Record<A, number>> {
    const earned = config.evaluateAchievements({ lessonsCompleted: s.lessonsCompleted, attempts: s.attempts });
    const achievements = { ...s.achievements };
    for (const id of earned) if (!achievements[id]) achievements[id] = Date.now();
    return achievements;
  }

  const useProgress = create<State>()(
    persist(
      (set) => ({
        hydrated: false,
        storageError: false,
        settings: { locale: config.readStoredLocale(), theme: readInitialTheme() },
        ...initialProgress,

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

        resetProgress: () => set(() => ({ ...initialProgress })),
      }),
      {
        name: config.storageKey,
        version: 1,
        storage: createJSONStorage(() => idbStorage),
        /** Sanitise whatever came out of storage: a bad shape would throw inside a selector. */
        migrate: (persisted) => sanitisePersisted(persisted, config.achievementIds),
        /** See `mergePersisted`'s own comment — guards against clobbering a correctly
         * pre-paint-initialized settings value on a first-ever visit. */
        merge: (persisted, current) => mergePersisted(persisted, current, config.achievementIds),
        onRehydrateStorage: () => (_state, error) => {
          // On a storage error zustand never fires onFinishHydration, so finish here.
          if (error) useProgress.setState({ hydrated: true, storageError: true });
        },
        partialize: (s) => ({
          settings: s.settings,
          lessonsCompleted: s.lessonsCompleted,
          lastVisited: s.lastVisited,
          attempts: s.attempts,
          achievements: s.achievements,
        }),
      },
    ),
  );

  useProgress.persist.onFinishHydration(() => useProgress.setState({ hydrated: true }));
  if (useProgress.persist.hasHydrated()) useProgress.setState({ hydrated: true });

  return useProgress;
}
