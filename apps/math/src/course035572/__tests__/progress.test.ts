import { describe, expect, it } from 'vitest';
import { COURSE, LESSONS } from '../outline';
import { computeTopicPosition, courseLessonRoute, courseNeighbors, sequenceOf } from '../progress';

describe('computeTopicPosition', () => {
  it('numbers a lesson within its own topic', () => {
    const p = computeTopicPosition('16-points-lines')!;
    expect(p.topic).toBe('analytic');
    expect(p.n).toBe(1);
    expect(p.total).toBe(13);
    expect(p.segments.map((s) => s.number)).toEqual([16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28]);
  });
  it('marks the enrichment lesson hollow and states done, current, todo', () => {
    const p = computeTopicPosition('02-linear-combination', { '01-vectors-intro': 1 })!;
    expect(p.n).toBe(2);
    expect(p.total).toBe(15);
    expect(p.segments.slice(0, 3).map((s) => s.state)).toEqual(['done', 'current', 'todo']);
    expect(p.segments.filter((s) => s.optional).map((s) => s.number)).toEqual([15]);
  });
  it('returns null for an unknown id', () => {
    expect(computeTopicPosition('nope')).toBeNull();
  });
});

describe('sequenceOf and courseNeighbors', () => {
  it('lists every lesson once in either order', () => {
    expect(sequenceOf('curriculum')).toHaveLength(LESSONS.length);
    expect(sequenceOf('layout')).toHaveLength(LESSONS.length);
    expect(sequenceOf('layout')[0]!.number).toBe(16);
  });
  it('follows the chosen topic order across topics', () => {
    const all = () => true;
    expect(courseNeighbors('28-conics-enrichment', 'layout', all).next!.number).toBe(29);
    expect(courseNeighbors('28-conics-enrichment', 'curriculum', all).next!.number).toBe(29);
    expect(courseNeighbors('44-calculus-enrichment', 'layout', all).next!.number).toBe(1);
  });
  it('skips lessons that are not open', () => {
    const open = (id: string) => ['01-vectors-intro', '03-linear-dependence', '16-points-lines'].includes(id);
    const n = courseNeighbors('01-vectors-intro', 'curriculum', open);
    expect(n.prev).toBeNull();
    expect(n.next!.number).toBe(3);
    expect(courseNeighbors('03-linear-dependence', 'curriculum', open).prev!.number).toBe(1);
  });
  it('offers a skip past an enrichment lesson', () => {
    const all = () => true;
    const n = courseNeighbors('14-space-calculations', 'curriculum', all);
    expect(n.next!.number).toBe(15);
    expect(n.next!.optional).toBe(true);
    expect(n.skipTo!.number).toBe(16);
    expect(courseNeighbors('13-solids', 'curriculum', all).skipTo).toBeNull();
  });
  it('has no neighbours when nothing is open', () => {
    const n = courseNeighbors('02-linear-combination', 'curriculum', () => false);
    expect(n).toEqual({ prev: null, next: null, skipTo: null });
  });
});

describe('courseLessonRoute (the published guard)', () => {
  it('a production build opens only the published lessons', () => {
    expect(courseLessonRoute('01-vectors-intro', { dev: false })).toBe('course');
    expect(courseLessonRoute('04-vector-ratios-proofs', { dev: false })).toBe('unpublished');
    expect(courseLessonRoute('04-vector-ratios-proofs', { dev: false, published: COURSE.published })).toBe('unpublished');
  });
  it('opens a lesson that is on the published list', () => {
    expect(courseLessonRoute('01-vectors-intro', { published: ['01-vectors-intro'] })).toBe('course');
    expect(courseLessonRoute('02-linear-combination', { published: ['01-vectors-intro'] })).toBe('unpublished');
  });
  it('opens every real course lesson on the dev server only', () => {
    expect(courseLessonRoute('38-exp-investigation', { dev: true })).toBe('course');
  });
  it('treats anything that is not a course lesson as unknown, even in dev', () => {
    expect(courseLessonRoute('integral-intro', { dev: true })).toBe('unknown');
    expect(courseLessonRoute(undefined, { dev: true })).toBe('unknown');
    expect(courseLessonRoute('', { published: [''] })).toBe('unknown');
  });
});
