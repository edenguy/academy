export interface Fraction {
  done: number;
  total: number;
  fraction: number;
}

function toFraction(done: number, total: number): Fraction {
  return { done, total, fraction: total === 0 ? 0 : done / total };
}

/** X of Y lessons done, across every topic — the dashboard's main progress ring. */
export function computeCourseProgress(lessonsCompleted: Record<string, number>, lessons: ReadonlyArray<{ id: string }>): Fraction {
  const done = lessons.filter((l) => lessonsCompleted[l.id]).length;
  return toFraction(done, lessons.length);
}

/** X of Y lessons done, within one topic — used for the per-topic badge/ring. */
export function computeTopicProgress<L extends { id: string; topic: string }>(
  topicId: string,
  lessonsCompleted: Record<string, number>,
  lessons: ReadonlyArray<L>,
): Fraction {
  const topicLessons = lessons.filter((l) => l.topic === topicId);
  const done = topicLessons.filter((l) => lessonsCompleted[l.id]).length;
  return toFraction(done, topicLessons.length);
}

export interface Accuracy {
  correct: number;
  total: number;
  fraction: number | null;
}

/**
 * Overall quiz accuracy (correct / total attempts). `fraction` is null until at least one
 * question has been attempted, so the UI can show a real empty state instead of a misleading 0%.
 */
export function computeAccuracy(attempts: ReadonlyArray<{ correct: boolean }>): Accuracy {
  const total = attempts.length;
  const correct = attempts.filter((a) => a.correct).length;
  return { correct, total, fraction: total === 0 ? null : correct / total };
}

export interface NextLesson<L> {
  lesson: L;
  resumed: boolean;
}

/**
 * The next lesson the learner should open: last-visited if it's still incomplete, else the
 * first incomplete lesson of `courseOrder` (topic order, never grade order). `lessons` is where
 * a last-visited id is looked up; `courseOrder` is every lesson in course order.
 */
export function computeNextLesson<L extends { id: string }>(
  lessonsCompleted: Record<string, number>,
  lastVisited: string | null,
  lessons: ReadonlyArray<L>,
  courseOrder: ReadonlyArray<L>,
): NextLesson<L> | null {
  if (lastVisited) {
    const lesson = lessons.find((l) => l.id === lastVisited);
    if (lesson && !lessonsCompleted[lesson.id]) return { lesson, resumed: true };
  }
  for (const lesson of courseOrder) {
    if (!lessonsCompleted[lesson.id]) return { lesson, resumed: false };
  }
  return null;
}
