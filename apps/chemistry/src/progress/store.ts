import { LESSONS } from '@/content';
import { readStoredLocale } from '@/i18n';
import { createProgressStore, type ProgressState as BenchProgressState } from '@bench/progress/createProgressStore';
import { ACHIEVEMENT_IDS, evaluateAchievements, type AchievementId } from './achievements';

export type { AchievementId } from './achievements';
export type { QuizAttempt, ThemePreference } from '@bench/progress/createProgressStore';
export type ProgressState = BenchProgressState<AchievementId>;

export const useProgress = createProgressStore<AchievementId>({
  storageKey: 'academy-chemistry:v1',
  themeKey: 'academy-chemistry:theme',
  readStoredLocale,
  achievementIds: ACHIEVEMENT_IDS,
  evaluateAchievements: (input) => evaluateAchievements(input, LESSONS),
});
