import { useMemo } from 'react';
import { LESSONS, lessonsByTopic } from '@/content';
import { TOPIC_ORDER } from '@/content/topics';
import type { Lesson, TopicId } from '@/content/schema';
import {
  computeAccuracy,
  computeCourseProgress as courseProgress,
  computeNextLesson as nextLesson,
  computeTopicProgress as topicProgress,
  type Accuracy,
  type Fraction,
  type NextLesson as BenchNextLesson,
} from '@bench/progress/compute';
import { useProgress } from './store';

export type { Accuracy, Fraction };
export { computeAccuracy };
export type NextLesson = BenchNextLesson<Lesson>;

/** X of Y lessons done, across every topic — the dashboard's main progress ring. */
export function computeCourseProgress(lessonsCompleted: Record<string, number>, lessons: Lesson[] = LESSONS): Fraction {
  return courseProgress(lessonsCompleted, lessons);
}

/** X of Y lessons done, within one topic — used for the per-topic badge/ring. */
export function computeTopicProgress(topicId: TopicId, lessonsCompleted: Record<string, number>, lessons: Lesson[] = LESSONS): Fraction {
  return topicProgress(topicId, lessonsCompleted, lessons);
}

/** The next lesson to open: last-visited if still incomplete, else the first incomplete lesson in topic order. */
export function computeNextLesson(
  lessonsCompleted: Record<string, number>,
  lastVisited: string | null,
  lessons: Lesson[] = LESSONS,
): NextLesson | null {
  return nextLesson(lessonsCompleted, lastVisited, lessons, TOPIC_ORDER.flatMap((t) => lessonsByTopic(t)));
}

export function useCourseProgress(): Fraction {
  const completed = useProgress((s) => s.lessonsCompleted);
  return useMemo(() => computeCourseProgress(completed), [completed]);
}

export function useTopicProgress(topicId: TopicId): Fraction {
  const completed = useProgress((s) => s.lessonsCompleted);
  return useMemo(() => computeTopicProgress(topicId, completed), [topicId, completed]);
}

export function useQuizAccuracy(): Accuracy {
  const attempts = useProgress((s) => s.attempts);
  return useMemo(() => computeAccuracy(attempts), [attempts]);
}

export function useNextLesson(): NextLesson | null {
  const completed = useProgress((s) => s.lessonsCompleted);
  const last = useProgress((s) => s.lastVisited);
  return useMemo(() => computeNextLesson(completed, last), [completed, last]);
}
