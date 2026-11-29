import { LESSONS } from '@/content';
import { readStoredLocale } from '@/i18n';
import { COURSES } from '@/course/registry';
import { evaluateTrackAchievements } from '@/course/achievements';
import { createProgressStore, type ProgressState as BenchProgressState } from '@bench/progress/createProgressStore';
import { ACHIEVEMENT_IDS, evaluateAchievements, type AchievementId } from './achievements';
import { mergeSelfCheck, sanitiseSelfCheck, withMark, type SelfCheckMark, type SelfCheckState } from './selfCheck';

export type { AchievementId } from './achievements';
export type { QuizAttempt, ThemePreference } from '@bench/progress/createProgressStore';
export type { SelfCheckMark, SelfCheckState } from './selfCheck';

interface MathExtension {
  /** Course self-check marks: lesson id -> question number -> 'knew' | 'review' (spec 9.1). */
  selfCheck: SelfCheckState;
}
export type ProgressState = BenchProgressState<AchievementId, MathExtension> & MathExtension;

const base = createProgressStore<AchievementId, MathExtension>({
  storageKey: 'academy-math:v1',
  themeKey: 'academy-math:theme',
  readStoredLocale,
  achievementIds: ACHIEVEMENT_IDS,
  // The six core lessons keep their own conditions; the 035572 track adds its seven (spec 9.3).
  evaluateAchievements: (input) => [...evaluateAchievements(input, LESSONS), ...COURSES.flatMap((c) => evaluateTrackAchievements(input, c))],
  extension: {
    initial: { selfCheck: {} },
    sanitise: (raw) => ({
      selfCheck: sanitiseSelfCheck(raw && typeof raw === 'object' ? (raw as { selfCheck?: unknown }).selfCheck : undefined),
    }),
    merge: (saved, current) => ({ selfCheck: mergeSelfCheck(saved.selfCheck, current.selfCheck) }),
  },
});

/** Marks one self-check question. Kept outside the factory: it is Math's own action. */
export function markSelfCheck(lessonId: string, n: number, value: SelfCheckMark): void {
  const { selfCheck, setExtension } = base.getState();
  setExtension({ selfCheck: withMark(selfCheck, lessonId, n, value) });
}

export const useProgress = base;
