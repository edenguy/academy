import { describe, expect, it } from 'vitest';
import { CORE_035572 as COURSE } from '../courses/035572/core';
import { CORE_035571 } from '../courses/035571/core';
import { COURSES } from '../registry';
import { evaluateTrackAchievements, trackAchievementIds } from '../achievements';

const LESSONS = COURSE.lessons;
const TRACK_ACHIEVEMENT_IDS = trackAchievementIds(COURSE);
import { ACHIEVEMENT_IDS } from '@/progress/achievements';

const done = (ids: readonly string[]) => Object.fromEntries(ids.map((id) => [id, 1]));
const ev = (ids: readonly string[]) => evaluateTrackAchievements({ lessonsCompleted: done(ids) }, COURSE);
const ofTopic = (topic: string, optional: boolean) => LESSONS.filter((l) => l.topic === topic && l.optional === optional).map((l) => l.id);
const required = LESSONS.filter((l) => !l.optional).map((l) => l.id);

describe('trackAchievementIds', () => {
  it('lists the seven b572 ids in the order stored learners know', () => {
    expect(trackAchievementIds(COURSE)).toEqual([
      'b572-first',
      'b572-vectors',
      'b572-analytic',
      'b572-calculus',
      'b572-complex',
      'b572-enrichment',
      'b572-all',
    ]);
  });
  it('puts the six core ids first in ACHIEVEMENT_IDS, then each course in registry order', () => {
    expect(ACHIEVEMENT_IDS.slice(0, 6)).toEqual([
      'first-lesson',
      'both-topics-started',
      'integrals-complete',
      'derivatives-complete',
      'ten-correct',
      'all-complete',
    ]);
    expect(ACHIEVEMENT_IDS.slice(6)).toEqual(COURSES.flatMap(trackAchievementIds));
    expect(ACHIEVEMENT_IDS.slice(13)).toEqual(trackAchievementIds(CORE_035571));
  });
});

describe('035571 achievement ids', () => {
  it('lists the nine b571 ids (no enrichment: no optional lesson)', () => {
    expect(trackAchievementIds(CORE_035571)).toEqual([
      'b571-first',
      'b571-sequences',
      'b571-probability',
      'b571-geometry',
      'b571-trig',
      'b571-functions',
      'b571-integrals',
      'b571-induction',
      'b571-all',
    ]);
  });
  it('earns the topic badge only with every lesson of the topic, and b571-all with all 67', () => {
    const ids = (t: string) => CORE_035571.lessons.filter((l) => l.topic === t).map((l) => l.id);
    const run = (list: string[]) => evaluateTrackAchievements({ lessonsCompleted: done(list) }, CORE_035571);
    expect(run(ids('induction'))).toEqual(['b571-first', 'b571-induction']);
    expect(run(ids('induction').slice(1))).toEqual(['b571-first']);
    expect(run(CORE_035571.lessons.map((l) => l.id))).toContain('b571-all');
  });
});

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
