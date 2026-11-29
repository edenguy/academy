// The achievements of a course track (spec 9.3, 19.7). A pure function over the learner's
// completed lessons and the course core. Topic and track badges are judged against the outline,
// not against what is published, so they cannot be earned while part of a topic is unwritten.
// No streaks and nothing time-based.

import type { CourseCore } from './types';

/** `b572-first`, `b571-integrals`, ...: the tag of a course, a dash and a name. */
export type TrackAchievementId = `b57${'1' | '2'}-${string}`;

/**
 * [`${tag}-first`, one per topic, `${tag}-enrichment` (only if a lesson is optional), `${tag}-all`].
 * An id is stored in learners' progress, so topic ids are frozen once a lesson is published.
 */
export function trackAchievementIds(course: CourseCore): TrackAchievementId[] {
  const { tag } = course;
  const ids = [`${tag}-first`, ...course.topics.map((t) => `${tag}-${t}`)];
  if (course.lessons.some((l) => l.optional)) ids.push(`${tag}-enrichment`);
  ids.push(`${tag}-all`);
  return ids as TrackAchievementId[];
}

export function evaluateTrackAchievements(
  input: { lessonsCompleted: Record<string, number> },
  course: CourseCore,
): TrackAchievementId[] {
  const done = (id: string) => !!input.lessonsCompleted[id];
  const tag = course.tag;
  const earned: string[] = [];

  if (course.lessons.some((l) => done(l.id))) earned.push(`${tag}-first`);

  const required = course.lessons.filter((l) => !l.optional);
  for (const topic of course.topics) {
    const ofTopic = required.filter((l) => l.topic === topic);
    if (ofTopic.length > 0 && ofTopic.every((l) => done(l.id))) earned.push(`${tag}-${topic}`);
  }

  if (course.lessons.some((l) => l.optional && done(l.id))) earned.push(`${tag}-enrichment`);
  if (required.length > 0 && required.every((l) => done(l.id))) earned.push(`${tag}-all`);
  return earned as TrackAchievementId[];
}
