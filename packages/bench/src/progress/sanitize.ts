import type { Locale } from '../content/localize';

export type ThemePreference = 'light' | 'dark';

export interface QuizAttempt {
  lessonId: string;
  questionId: string;
  correct: boolean;
  at: number;
}

export interface ProgressSettings {
  locale: Locale;
  theme: ThemePreference;
}

export interface PersistedProgress<A extends string = string> {
  settings: ProgressSettings;
  lessonsCompleted: Record<string, number>;
  lastVisited: string | null;
  attempts: QuizAttempt[];
  achievements: Partial<Record<A, number>>;
}

/**
 * Defensive cleanup of whatever came out of IndexedDB, from any schema version — mirrors
 * `sanitisePersisted` in apps/nitrox/src/progress/store.ts at Math's smaller scale (no
 * assessments, predictions, lab visits or units; `lastVisited` is a bare lesson id since
 * the subjects have no chapter grouping). Unknown or out-of-range values fall back rather than throw,
 * so a corrupted or future-shaped record never breaks the app on load.
 */
export function sanitisePersisted<A extends string = string>(input: unknown, achievementIds: readonly A[]): Partial<PersistedProgress<A>> {
  const ACHIEVEMENT_SET = new Set<string>(achievementIds);
  const p = (input && typeof input === 'object' ? input : {}) as Record<string, unknown>;
  const obj = (v: unknown): Record<string, unknown> => (v && typeof v === 'object' && !Array.isArray(v) ? (v as Record<string, unknown>) : {});

  const s = obj(p.settings);
  const settings: ProgressSettings = {
    locale: s.locale === 'en' || s.locale === 'he' ? s.locale : 'he',
    theme: s.theme === 'light' ? 'light' : 'dark',
  };

  const lessonsCompleted = Object.fromEntries(
    Object.entries(obj(p.lessonsCompleted)).filter(([, v]) => typeof v === 'number' && Number.isFinite(v)),
  ) as Record<string, number>;

  const lastVisited = typeof p.lastVisited === 'string' ? p.lastVisited : null;

  const attempts = (Array.isArray(p.attempts) ? p.attempts : [])
    .filter(
      (a): a is QuizAttempt =>
        !!a &&
        typeof a === 'object' &&
        typeof (a as QuizAttempt).lessonId === 'string' &&
        typeof (a as QuizAttempt).questionId === 'string' &&
        typeof (a as QuizAttempt).correct === 'boolean' &&
        Number.isFinite((a as QuizAttempt).at),
    )
    .slice(-500);

  const achievements = Object.fromEntries(
    Object.entries(obj(p.achievements)).filter(([id, v]) => ACHIEVEMENT_SET.has(id) && typeof v === 'number' && Number.isFinite(v)),
  ) as Partial<Record<A, number>>;

  return { settings, lessonsCompleted, lastVisited, attempts, achievements };
}

/**
 * zustand's persist middleware calls `merge(persisted, current)` on EVERY load, even a
 * first-ever visit where `persisted` is `undefined` (nothing in IndexedDB yet). `settings`
 * is the one field whose initial value in `current` is NOT a generic empty placeholder —
 * it's read from localStorage/matchMedia at store creation specifically so first paint is
 * correct (see store.ts's readInitialLocale/readInitialTheme). Naively spreading
 * `sanitisePersisted(undefined)` over `current` would clobber that correct value with
 * sanitize's static fallback ('he'/'dark') moments after mount — a real flash-to-default
 * bug for, say, a light-mode OS user on their first visit. This only adopts the sanitised
 * `settings` when the raw persisted blob actually had a `settings` key. Progress fields
 * are a union: a visit, completion, or attempt already in `current` (the lesson page
 * records those before hydration finishes) is kept, and the saved snapshot fills in the rest.
 */
export function mergePersisted<A extends string, T extends PersistedProgress<A>>(persisted: unknown, current: T, achievementIds: readonly A[]): T {
  const sanitized = sanitisePersisted(persisted, achievementIds);
  const hasPersistedSettings = !!persisted && typeof persisted === 'object' && 'settings' in persisted;
  // Hydration can finish after the learner has already opened a lesson. The snapshot
  // from IndexedDB is then older than `current`. Keep the newer progress, or the visit
  // is written back as "never started" and the hub's Your courses row stays hidden.
  const lessonsCompleted = { ...sanitized.lessonsCompleted, ...current.lessonsCompleted };
  const achievements = { ...sanitized.achievements, ...current.achievements };
  const seen = new Set<string>();
  const attempts = [...(sanitized.attempts ?? []), ...current.attempts]
    .filter((attempt) => {
      const key = `${attempt.lessonId}:${attempt.questionId}:${attempt.at}`;
      if (seen.has(key)) return false;
      seen.add(key);
      return true;
    })
    .slice(-500);
  return {
    ...current,
    ...sanitized,
    settings: hasPersistedSettings ? sanitized.settings! : current.settings,
    lessonsCompleted,
    lastVisited: current.lastVisited ?? sanitized.lastVisited ?? null,
    attempts,
    achievements,
  };
}
