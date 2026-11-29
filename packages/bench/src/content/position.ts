/**
 * Where a lesson sits in its course: "lesson 4 of 7, 3 after this", and which lessons are
 * done. Pure, so it is tested; the lesson page only renders it. Never gates anything:
 * every segment is a plain link.
 */
export interface LessonPositionSegment {
  id: string;
  /** 1-based position in the course. */
  n: number;
  state: 'done' | 'current' | 'todo';
}

export interface LessonPosition {
  /** 1-based position of the current lesson. */
  n: number;
  total: number;
  /** Lessons after this one in course order. */
  after: number;
  segments: LessonPositionSegment[];
}

/** `null` when the id is not in the list. A completed current lesson still reads as current. */
export function lessonPosition(
  lessons: ReadonlyArray<{ id: string }>,
  currentId: string,
  completed: Readonly<Record<string, number>>,
): LessonPosition | null {
  const idx = lessons.findIndex((l) => l.id === currentId);
  if (idx < 0) return null;
  return {
    n: idx + 1,
    total: lessons.length,
    after: lessons.length - idx - 1,
    segments: lessons.map((l, i) => ({
      id: l.id,
      n: i + 1,
      state: i === idx ? 'current' : completed[l.id] ? 'done' : 'todo',
    })),
  };
}
