import { describe, expect, it } from 'vitest';
import courseMap from '../../../../curriculum/035571/00-course-map.md?raw';
import { COURSE, LESSONS, ORDERS, TOPICS, lessonById, lessonsOfTopic } from './outline';
import { CORE_035571 } from './core';
import detail from './detail';
import { checkOutlineAgainstMap, mapHours, mapOptional, mapRows } from '../../__tests__/courseMap';

// The outline is typed by hand; the course map is the source. This test is the guard: the shared
// checks (courseMap.ts) plus every literal fact of this course.

// 13 of the 67 plans are published so far; the shared check wants every plan in the outline and every published id to have one.
const plans = import.meta.glob('../../../../curriculum/035571/lessons/*.md', { query: '?raw', import: 'default', eager: true });

checkOutlineAgainstMap({
  core: CORE_035571,
  detail,
  mapText: courseMap,
  planFiles: Object.keys(plans).map((p) => p.split('/').pop()!.replace(/\.md$/, '')),
  knownUndrawn: [],
});

describe('outline against 00-course-map.md', () => {
  const rows = mapRows(courseMap);

  it('has 67 lessons, all required, none optional', () => {
    expect(rows).toHaveLength(67);
    expect(LESSONS).toHaveLength(67);
    expect(LESSONS.filter((l) => !l.optional)).toHaveLength(67);
    expect(LESSONS.filter((l) => l.optional)).toHaveLength(0);
    expect(mapOptional(courseMap).size).toBe(0);
  });

  it('numbers are 1..67 in order and ids are 571-NN-slug', () => {
    expect(LESSONS.map((l) => l.number)).toEqual(Array.from({ length: 67 }, (_, i) => i + 1));
    for (const l of LESSONS) expect(l.id.startsWith('571-' + String(l.number).padStart(2, '0') + '-')).toBe(true);
  });

  it('has the seven topics with 6 / 7 / 14 / 8 / 20 / 8 / 4 lessons', () => {
    expect(TOPICS.map((t) => t.id)).toEqual(['sequences', 'probability', 'geometry', 'trig', 'functions', 'integrals', 'induction']);
    expect(TOPICS.map((t) => lessonsOfTopic(t.id).length)).toEqual([6, 7, 14, 8, 20, 8, 4]);
  });

  it('has topic hours 25 / 25 / 50 / 45 / 105 / 25 / 15, equal to the map', () => {
    expect(TOPICS.map((t) => t.hours)).toEqual([25, 25, 50, 45, 105, 25, 15]);
    const hours = mapHours(courseMap);
    TOPICS.forEach((t, i) => expect(t.hours).toBe(hours[i + 1]));
  });

  it('covers lessons 1..67 with the topic ranges, without gaps', () => {
    expect(TOPICS.map((t) => [t.first, t.last])).toEqual([
      [1, 6],
      [7, 13],
      [14, 27],
      [28, 35],
      [36, 55],
      [56, 63],
      [64, 67],
    ]);
    for (const t of TOPICS) {
      const mine = lessonsOfTopic(t.id).map((l) => l.number);
      expect(mine[0]).toBe(t.first);
      expect(mine[mine.length - 1]).toBe(t.last);
      expect(mine).toHaveLength(t.last - t.first + 1);
    }
  });

  it('has one topic order and no layout order', () => {
    expect(ORDERS.curriculum).toEqual(['sequences', 'probability', 'geometry', 'trig', 'functions', 'integrals', 'induction']);
    expect(Object.keys(ORDERS)).toEqual(['curriculum']);
    expect(CORE_035571.orders.layout).toBeUndefined();
  });

  it('keeps ids unique and apart from the six existing Math lessons', () => {
    const ids = LESSONS.map((l) => l.id);
    expect(new Set(ids).size).toBe(67);
    const existing = Object.keys(import.meta.glob('../../../content/lessons/*.yaml')).map(
      (p) => p.split('/').pop()!.replace(/\.yaml$/, ''),
    );
    expect(existing.length).toBeGreaterThan(0);
    for (const id of ids) expect(existing).not.toContain(id);
  });

  it('publishes lessons 01 to 13, each with one production loader', () => {
    const six = LESSONS.slice(0, 13).map((l) => l.id);
    expect(COURSE.published).toEqual(six);
    expect(Object.keys(detail.publishedLoaders)).toEqual(six);
    expect(COURSE.id).toBe('035571');
    for (const id of COURSE.published) expect(lessonById(id), id).toBeDefined();
  });
});

describe('core against outline', () => {
  it('lists the same lessons, numbers, topics and optional flags, in the same order', () => {
    expect(CORE_035571.lessons.map((l) => ({ ...l }))).toEqual(
      LESSONS.map((l) => ({ id: l.id, number: l.number, topic: l.topic, optional: l.optional })),
    );
  });
  it('lists the same topics and orders', () => {
    expect(CORE_035571.topics).toEqual(TOPICS.map((t) => t.id));
    expect(CORE_035571.orders.curriculum).toEqual(ORDERS.curriculum);
  });
  it('holds the Hebrew title of every published lesson, equal to the detail chunk', () => {
    expect(Object.keys(CORE_035571.publishedTitles).sort()).toEqual([...CORE_035571.published].sort());
    for (const id of CORE_035571.published) expect(CORE_035571.publishedTitles[id]).toBe(lessonById(id)!.title);
    expect(detail.titles).toEqual(Object.fromEntries(LESSONS.map((l) => [l.id, l.title])));
  });
  it('says "seven topics" in the lede only because there are seven', () => {
    expect(CORE_035571.topics).toHaveLength(7);
    expect(detail.strings.lede.he).toContain('בשבעה נושאים');
    expect(detail.strings.lede.en).toBe(detail.strings.lede.he);
  });
});
