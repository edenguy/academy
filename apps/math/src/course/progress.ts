// Pure helpers for the course lesson page: where a lesson sits in its topic, which lesson comes
// before and after it in the chosen topic order, and whether a lesson may be opened at all.
// No React, no store: `completed` is the `lessonsCompleted` map and `published` is a list of ids.

import type { CoreLesson, CourseCore, OrderId } from './types';
import { courseOfLesson } from './registry';

/** `academy-math:b572-order` for 035572. */
export const orderStorageKey = (course: CourseCore): string => `academy-math:${course.tag}-order`;

/** The learner's chosen topic order (a per-viewer convenience). Absent, invalid, or a course with one order: `curriculum`. */
export function readCourseOrder(course: CourseCore): OrderId {
  try {
    const v = window.localStorage.getItem(orderStorageKey(course));
    return v === 'layout' && course.orders.layout ? 'layout' : 'curriculum';
  } catch {
    return 'curriculum';
  }
}

/** Remember the choice. A per-viewer convenience: a blocked or full storage is not an error. */
export function writeCourseOrder(course: CourseCore, order: OrderId): void {
  try {
    window.localStorage.setItem(orderStorageKey(course), order);
  } catch {
    /* storage unavailable: the choice lasts until the page closes */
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
  topic: string;
  /** 1-based place of the lesson among the lessons of its topic. */
  n: number;
  total: number;
  segments: TopicSegment[];
}

export function computeTopicPosition(
  id: string,
  completed: Record<string, unknown>,
  lessons: readonly CoreLesson[],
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
export function sequenceOf(course: CourseCore, order: OrderId): CoreLesson[] {
  const topics = order === 'layout' && course.orders.layout ? course.orders.layout : course.orders.curriculum;
  return topics.flatMap((topic) =>
    course.lessons.filter((l) => l.topic === topic).sort((a, b) => a.number - b.number),
  );
}

export interface CourseNeighbors {
  prev: CoreLesson | null;
  next: CoreLesson | null;
  /** Set when `next` is an enrichment lesson: the first required lesson after it. */
  skipTo: CoreLesson | null;
}

/** Previous and next lesson across the whole course, skipping lessons `isOpen` rejects. */
export function courseNeighbors(
  id: string,
  course: CourseCore,
  order: OrderId,
  isOpen: (lessonId: string) => boolean,
): CourseNeighbors {
  const seq = sequenceOf(course, order);
  const at = seq.findIndex((l) => l.id === id);
  if (at < 0) return { prev: null, next: null, skipTo: null };
  const open = (l: CoreLesson) => isOpen(l.id);
  const prev = seq.slice(0, at).reverse().find(open) ?? null;
  const after = seq.slice(at + 1).filter(open);
  const next = after[0] ?? null;
  const skipTo = next?.optional ? (after.find((l) => !l.optional) ?? null) : null;
  return { prev, next, skipTo };
}

export interface GuardOptions {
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
  const course = courseOfLesson(id);
  if (!id || !course) return 'unknown';
  if (course.published.includes(id) || opts.dev) return 'course';
  return 'unpublished';
}

export interface TrackProgress {
  /** Required (non-enrichment) lessons completed. Published or not, the denominator is the whole course. */
  done: number;
  /** Every required lesson of the course (49 for 035572), published or not. */
  required: number;
  /** Enrichment lessons completed. They never count in `done` or `required`. */
  optionalDone: number;
  byTopic: Record<string, { done: number; total: number; optionalDone: number }>;
}

/** Progress over the whole course. Ids in `completed` that are not in the outline are ignored. */
export function computeTrackProgress(course: CourseCore, completed: Record<string, unknown>): TrackProgress {
  const byTopic = Object.fromEntries(
    course.topics.map((t) => [t, { done: 0, total: 0, optionalDone: 0 }]),
  ) as TrackProgress['byTopic'];
  let done = 0;
  let required = 0;
  let optionalDone = 0;
  for (const l of course.lessons) {
    const topic = byTopic[l.topic];
    if (!topic) continue;
    const isDone = !!completed[l.id];
    if (l.optional) {
      if (isDone) {
        optionalDone += 1;
        topic.optionalDone += 1;
      }
    } else {
      required += 1;
      topic.total += 1;
      if (isDone) {
        done += 1;
        topic.done += 1;
      }
    }
  }
  return { done, required, optionalDone, byTopic };
}

export interface TrackNext {
  lesson: CoreLesson;
  /** True when this is the lesson the learner was last on (a "you stopped here"). */
  resumed: boolean;
}

/**
 * The course lesson to continue with: `lastVisited` if it is a published course lesson and not
 * completed; otherwise the first published, not completed, required lesson in the chosen order;
 * otherwise null. Enrichment lessons are never chosen as a "next" (they are optional), but a
 * learner who was last on one resumes there.
 */
export function computeTrackNext(
  course: CourseCore,
  completed: Record<string, unknown>,
  lastVisited: string | null,
  order: OrderId,
): TrackNext | null {
  const open = (l: CoreLesson) => course.published.includes(l.id);
  if (lastVisited) {
    const last = course.lessons.find((l) => l.id === lastVisited);
    if (last && open(last) && !completed[last.id]) return { lesson: last, resumed: true };
  }
  const first = sequenceOf(course, order).find((l) => open(l) && !l.optional && !completed[l.id]);
  return first ? { lesson: first, resumed: false } : null;
}
