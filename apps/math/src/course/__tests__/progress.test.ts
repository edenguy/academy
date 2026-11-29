import { describe, expect, it } from 'vitest';
import { CORE_035572 as COURSE } from '../courses/035572/core';

const LESSONS = COURSE.lessons;
import { computeTopicPosition, computeTrackNext, computeTrackProgress, courseLessonRoute, courseNeighbors, sequenceOf } from '../progress';

describe('computeTopicPosition', () => {
  it('numbers a lesson within its own topic', () => {
    const p = computeTopicPosition('16-points-lines', {}, LESSONS)!;
    expect(p.topic).toBe('analytic');
    expect(p.n).toBe(1);
    expect(p.total).toBe(13);
    expect(p.segments.map((s) => s.number)).toEqual([16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28]);
  });
  it('marks the enrichment lesson hollow and states done, current, todo', () => {
    const p = computeTopicPosition('02-linear-combination', { '01-vectors-intro': 1 }, LESSONS)!;
    expect(p.n).toBe(2);
    expect(p.total).toBe(15);
    expect(p.segments.slice(0, 3).map((s) => s.state)).toEqual(['done', 'current', 'todo']);
    expect(p.segments.filter((s) => s.optional).map((s) => s.number)).toEqual([15]);
  });
  it('returns null for an unknown id', () => {
    expect(computeTopicPosition('nope', {}, LESSONS)).toBeNull();
  });
});

describe('sequenceOf and courseNeighbors', () => {
  it('lists every lesson once in either order', () => {
    expect(sequenceOf(COURSE, 'curriculum')).toHaveLength(LESSONS.length);
    expect(sequenceOf(COURSE, 'layout')).toHaveLength(LESSONS.length);
    expect(sequenceOf(COURSE, 'layout')[0]!.number).toBe(16);
  });
  it('follows the chosen topic order across topics', () => {
    const all = () => true;
    expect(courseNeighbors('28-conics-enrichment', COURSE, 'layout', all).next!.number).toBe(29);
    expect(courseNeighbors('28-conics-enrichment', COURSE, 'curriculum', all).next!.number).toBe(29);
    expect(courseNeighbors('44-calculus-enrichment', COURSE, 'layout', all).next!.number).toBe(1);
  });
  it('skips lessons that are not open', () => {
    const open = (id: string) => ['01-vectors-intro', '03-linear-dependence', '16-points-lines'].includes(id);
    const n = courseNeighbors('01-vectors-intro', COURSE, 'curriculum', open);
    expect(n.prev).toBeNull();
    expect(n.next!.number).toBe(3);
    expect(courseNeighbors('03-linear-dependence', COURSE, 'curriculum', open).prev!.number).toBe(1);
  });
  it('offers a skip past an enrichment lesson', () => {
    const all = () => true;
    const n = courseNeighbors('14-space-calculations', COURSE, 'curriculum', all);
    expect(n.next!.number).toBe(15);
    expect(n.next!.optional).toBe(true);
    expect(n.skipTo!.number).toBe(16);
    expect(courseNeighbors('13-solids', COURSE, 'curriculum', all).skipTo).toBeNull();
  });
  it('has no neighbours when nothing is open', () => {
    const n = courseNeighbors('02-linear-combination', COURSE, 'curriculum', () => false);
    expect(n).toEqual({ prev: null, next: null, skipTo: null });
  });
});

describe('courseLessonRoute (the published guard)', () => {
  it('a production build opens only the published lessons', () => {
    expect(courseLessonRoute('01-vectors-intro', { dev: false })).toBe('course');
    expect(courseLessonRoute('04-vector-ratios-proofs', { dev: false })).toBe('unpublished');
    expect(courseLessonRoute('04-vector-ratios-proofs', { dev: false })).toBe('unpublished');
  });
  it('opens a lesson that is on the published list, and no other', () => {
    expect(courseLessonRoute('03-linear-dependence')).toBe('course');
    expect(courseLessonRoute('04-vector-ratios-proofs')).toBe('unpublished');
  });
  it('opens every real course lesson on the dev server only', () => {
    expect(courseLessonRoute('38-exp-investigation', { dev: true })).toBe('course');
  });
  it('treats anything that is not a course lesson as unknown, even in dev', () => {
    expect(courseLessonRoute('integral-intro', { dev: true })).toBe('unknown');
    expect(courseLessonRoute(undefined, { dev: true })).toBe('unknown');
    expect(courseLessonRoute('')).toBe('unknown');
  });
});

describe('computeTrackProgress', () => {
  it('counts 49 required lessons and 4 enrichment lessons never in the ratio', () => {
    const p = computeTrackProgress(COURSE, {});
    expect(p.required).toBe(49);
    expect(p).toMatchObject({ done: 0, optionalDone: 0 });
    expect(p.byTopic.vectors!.total).toBe(14);
  });
  it('keeps enrichment out of done and ignores unknown ids', () => {
    const p = computeTrackProgress(COURSE, { '01-vectors-intro': 1, '15-vectors-enrichment': 2, 'integral-intro': 3 });
    expect(p.done).toBe(1);
    expect(p.optionalDone).toBe(1);
    expect(p.byTopic.vectors).toEqual({ done: 1, total: 14, optionalDone: 1 });
  });
});

const withPublished = (published: string[]) => ({ ...COURSE, published });

describe('computeTrackNext', () => {
  const pub = ['01-vectors-intro', '02-linear-combination', '03-linear-dependence'];
  it('starts at the first published lesson with no history', () => {
    expect(computeTrackNext(withPublished(pub), {}, null, 'curriculum')).toMatchObject({ lesson: { id: '01-vectors-intro' }, resumed: false });
  });
  it('resumes the last visited published lesson when it is not done', () => {
    expect(computeTrackNext(withPublished(pub), {}, '02-linear-combination', 'curriculum')).toMatchObject({ lesson: { id: '02-linear-combination' }, resumed: true });
  });
  it('moves on after a completed lesson', () => {
    expect(computeTrackNext(withPublished(pub), { '01-vectors-intro': 1 }, '01-vectors-intro', 'curriculum')).toMatchObject({ lesson: { id: '02-linear-combination' }, resumed: false });
  });
  it('ignores an unpublished or unknown last visit', () => {
    expect(computeTrackNext(withPublished(pub), {}, '04-vector-ratios-proofs', 'curriculum')?.lesson.id).toBe('01-vectors-intro');
    expect(computeTrackNext(withPublished(pub), {}, 'riemann-sums', 'curriculum')?.lesson.id).toBe('01-vectors-intro');
  });
  it('is null when every published required lesson is done', () => {
    const all = Object.fromEntries(pub.map((id) => [id, 1]));
    expect(computeTrackNext(withPublished(pub), all, null, 'curriculum')).toBeNull();
  });
  it('follows the chosen topic order', () => {
    expect(computeTrackNext(withPublished(['01-vectors-intro', '16-points-lines']), {}, null, 'layout')?.lesson.id).toBe('16-points-lines');
  });
});
