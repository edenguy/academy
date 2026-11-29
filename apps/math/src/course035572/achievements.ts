// The seven achievements of the 035572 track (spec 9.3). A pure function over the learner's
// completed lessons and the outline. Topic and track badges are judged against the outline,
// not against what is published, so they cannot be earned while part of a topic is unwritten.
// No streaks and nothing time-based.

import type { CourseOutline, TopicId } from './outline';

export type TrackAchievementId =
  | 'b572-first'
  | 'b572-vectors'
  | 'b572-analytic'
  | 'b572-calculus'
  | 'b572-complex'
  | 'b572-enrichment'
  | 'b572-all';

export const TRACK_ACHIEVEMENT_IDS: TrackAchievementId[] = [
  'b572-first',
  'b572-vectors',
  'b572-analytic',
  'b572-calculus',
  'b572-complex',
  'b572-enrichment',
  'b572-all',
];

const TOPIC_ACHIEVEMENT: Record<TopicId, TrackAchievementId> = {
  vectors: 'b572-vectors',
  analytic: 'b572-analytic',
  calculus: 'b572-calculus',
  complex: 'b572-complex',
};

export function evaluateTrackAchievements(
  input: { lessonsCompleted: Record<string, number> },
  outline: CourseOutline,
): TrackAchievementId[] {
  const done = (id: string) => !!input.lessonsCompleted[id];
  const earned: TrackAchievementId[] = [];

  if (outline.lessons.some((l) => done(l.id))) earned.push('b572-first');

  const required = outline.lessons.filter((l) => !l.optional);
  for (const topic of outline.topics) {
    const ofTopic = required.filter((l) => l.topic === topic.id);
    if (ofTopic.length > 0 && ofTopic.every((l) => done(l.id))) earned.push(TOPIC_ACHIEVEMENT[topic.id]);
  }

  if (outline.lessons.some((l) => l.optional && done(l.id))) earned.push('b572-enrichment');
  if (required.length > 0 && required.every((l) => done(l.id))) earned.push('b572-all');
  return earned;
}
