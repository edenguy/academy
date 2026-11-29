import { describe, expect, it } from 'vitest';
import stubMap from './fixtures/stub-course/map.md?raw';
import { STUB_CORE, STUB_DETAIL, STUB_PLAN_FILES } from './fixtures/stub-course/stub';
import { checkOutlineAgainstMap } from './courseMap';
import { computeTrackNext, computeTrackProgress, courseNeighbors, sequenceOf } from '../progress';
import { trackAchievementIds } from '../achievements';

// The stub course drives the generic checks and the generic progress functions.
checkOutlineAgainstMap({ core: STUB_CORE, detail: STUB_DETAIL, mapText: stubMap, planFiles: STUB_PLAN_FILES, knownUndrawn: [] });

describe('generic course functions on the stub course', () => {
  it('counts required lessons only, per topic', () => {
    const p = computeTrackProgress(STUB_CORE, { '999-01-first': 1, '999-03-extra': 1 });
    expect(p.required).toBe(4);
    expect(p.done).toBe(1);
    expect(p.optionalDone).toBe(1);
    expect(p.byTopic.alpha).toEqual({ done: 1, total: 2, optionalDone: 1 });
    expect(p.byTopic.beta).toEqual({ done: 0, total: 2, optionalDone: 0 });
  });

  it('has one order, in lesson order', () => {
    expect(sequenceOf(STUB_CORE, 'curriculum').map((l) => l.id)).toEqual(STUB_CORE.lessons.map((l) => l.id));
  });

  it('points at the first published lesson, and neighbours only through open ones', () => {
    expect(computeTrackNext(STUB_CORE, {}, null, 'curriculum')?.lesson.id).toBe('999-01-first');
    const open = (id: string) => STUB_CORE.published.includes(id);
    expect(courseNeighbors('999-01-first', STUB_CORE, 'curriculum', open).next).toBeNull();
  });

  it('derives its achievement ids from its tag and topics', () => {
    expect(trackAchievementIds(STUB_CORE)).toEqual(['b999-first', 'b999-alpha', 'b999-beta', 'b999-enrichment', 'b999-all']);
  });
});
