// Pure helpers for the course lesson page: where a lesson sits in its topic, which lesson comes
// before and after it in the chosen topic order, and whether a lesson may be opened at all.
// No React, no store: `completed` is the `lessonsCompleted` map and `published` is a list of ids.

import { COURSE, LESSONS, ORDERS, lessonById, type OrderId, type OutlineLesson, type TopicId } from './outline';

export const ORDER_STORAGE_KEY = 'academy-math:b572-order';

/** The learner's chosen topic order (a per-viewer convenience). Absent or invalid is `curriculum`. */
export function readCourseOrder(): OrderId {
  try {
    const v = window.localStorage.getItem(ORDER_STORAGE_KEY);
    return v === 'layout' ? 'layout' : 'curriculum';
  } catch {
    return 'curriculum';
  }
}

export type SegmentState = 'done' | 'current' | 'todo';
export interface TopicSegment {
  id: string;
  number: number;
  optional: boolean;
  state: SegmentState;
}
export interface TopicPosition {
  topic: TopicId;
  /** 1-based place of the lesson among the lessons of its topic. */
  n: number;
  total: number;
  segments: TopicSegment[];
}

export function computeTopicPosition(
  id: string,
  completed: Record<string, unknown> = {},
  lessons: OutlineLesson[] = LESSONS,
): TopicPosition | null {
  const lesson = lessons.find((l) => l.id === id);
  if (!lesson) return null;
  const inTopic = lessons.filter((l) => l.topic === lesson.topic).sort((a, b) => a.number - b.number);
  return {
    topic: lesson.topic,
    n: inTopic.findIndex((l) => l.id === id) + 1,
    total: inTopic.length,
    segments: inTopic.map((l) => ({
      id: l.id,
      number: l.number,
      optional: l.optional,
      state: l.id === id ? 'current' : completed[l.id] ? 'done' : 'todo',
    })),
  };
}

/** Every lesson of the course in the chosen topic order (numbers ascend inside a topic). */
export function sequenceOf(order: OrderId, lessons: OutlineLesson[] = LESSONS): OutlineLesson[] {
  return ORDERS[order].flatMap((topic) =>
    lessons.filter((l) => l.topic === topic).sort((a, b) => a.number - b.number),
  );
}

export interface CourseNeighbors {
  prev: OutlineLesson | null;
  next: OutlineLesson | null;
  /** Set when `next` is an enrichment lesson: the first required lesson after it. */
  skipTo: OutlineLesson | null;
}

/** Previous and next lesson across the whole course, skipping lessons `isOpen` rejects. */
export function courseNeighbors(
  id: string,
  order: OrderId,
  isOpen: (lessonId: string) => boolean,
  lessons: OutlineLesson[] = LESSONS,
): CourseNeighbors {
  const seq = sequenceOf(order, lessons);
  const at = seq.findIndex((l) => l.id === id);
  if (at < 0) return { prev: null, next: null, skipTo: null };
  const open = (l: OutlineLesson) => isOpen(l.id);
  const prev = seq.slice(0, at).reverse().find(open) ?? null;
  const after = seq.slice(at + 1).filter(open);
  const next = after[0] ?? null;
  const skipTo = next?.optional ? (after.find((l) => !l.optional) ?? null) : null;
  return { prev, next, skipTo };
}

export interface GuardOptions {
  published?: readonly string[];
  /** True only on the Vite dev server (`import.meta.env.DEV`). */
  dev?: boolean;
}

export type LessonRoute = 'course' | 'unpublished' | 'unknown';

/**
 * What the lesson route does with an id that is not one of the six YAML lessons.
 * - `course`: render the course lesson page.
 * - `unpublished`: a real course lesson that nobody approved yet; the route redirects.
 * - `unknown`: not a course id at all; the route redirects.
 * The dev server opens every course lesson so a plan can be read before it is published.
 */
export function courseLessonRoute(id: string | undefined, opts: GuardOptions = {}): LessonRoute {
  if (!id || !lessonById(id)) return 'unknown';
  const published = opts.published ?? COURSE.published;
  if (published.includes(id) || opts.dev) return 'course';
  return 'unpublished';
}
