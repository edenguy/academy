import { describe, expect, it } from 'vitest';
import { COURSE, LESSONS } from '../outline';
import { evaluateTrackAchievements, TRACK_ACHIEVEMENT_IDS } from '../achievements';
import { ACHIEVEMENT_IDS } from '@/progress/achievements';

const done = (ids: string[]) => Object.fromEntries(ids.map((id) => [id, 1]));
const ev = (ids: string[]) => evaluateTrackAchievements({ lessonsCompleted: done(ids) }, COURSE);
const ofTopic = (topic: string, optional: boolean) => LESSONS.filter((l) => l.topic === topic && l.optional === optional).map((l) => l.id);
const required = LESSONS.filter((l) => !l.optional).map((l) => l.id);

describe('evaluateTrackAchievements', () => {
  it('earns nothing with no progress', () => {
    expect(ev([])).toEqual([]);
  });

  it('lists seven ids, all known to the store', () => {
    expect(TRACK_ACHIEVEMENT_IDS).toHaveLength(7);
    for (const id of TRACK_ACHIEVEMENT_IDS) expect(ACHIEVEMENT_IDS).toContain(id);
  });

  it('b572-first: one course lesson completed (a stale id does not count)', () => {
    expect(ev(['01-vectors-intro'])).toEqual(['b572-first']);
    expect(ev(['not-a-lesson', 'area-under-curve'])).toEqual([]);
  });

  it('the required counts are 14 / 12 / 15 / 8 and 49 (spec 9.3)', () => {
    expect(ofTopic('vectors', false)).toHaveLength(14);
    expect(ofTopic('analytic', false)).toHaveLength(12);
    expect(ofTopic('calculus', false)).toHaveLength(15);
    expect(ofTopic('complex', false)).toHaveLength(8);
    expect(required).toHaveLength(49);
  });

  it('a topic achievement needs every required lesson of the topic, and nothing less', () => {
    const vectors = ofTopic('vectors', false);
    expect(ev(vectors)).toContain('b572-vectors');
    expect(ev(vectors.slice(1))).not.toContain('b572-vectors');
    expect(ev(vectors)).not.toContain('b572-analytic');
    expect(ev(ofTopic('analytic', false))).toContain('b572-analytic');
    expect(ev(ofTopic('calculus', false))).toContain('b572-calculus');
    expect(ev(ofTopic('complex', false))).toContain('b572-complex');
  });

  it('a topic achievement is not earned when only the published lessons of the topic are done', () => {
    const published = COURSE.published;
    expect(published.length).toBeGreaterThan(0);
    expect(ev(published)).not.toContain('b572-vectors');
    expect(ev(published)).toContain('b572-first');
  });

  it('an enrichment lesson is not needed for its topic, and earns b572-enrichment alone', () => {
    expect(ev(ofTopic('vectors', false))).not.toContain('b572-enrichment');
    expect(ev(['15-vectors-enrichment'])).toEqual(['b572-first', 'b572-enrichment']);
    expect(ev([...ofTopic('vectors', false), '15-vectors-enrichment'])).toContain('b572-vectors');
  });

  it('b572-all needs all 49 required lessons; enrichment lessons are not required', () => {
    expect(ev(required)).toEqual(TRACK_ACHIEVEMENT_IDS.filter((id) => id !== 'b572-enrichment'));
    expect(ev(required.slice(1))).not.toContain('b572-all');
    const everything = LESSONS.map((l) => l.id);
    expect(ev(everything)).toEqual(TRACK_ACHIEVEMENT_IDS);
  });
});
