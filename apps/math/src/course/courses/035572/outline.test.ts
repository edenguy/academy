import { describe, expect, it } from 'vitest';
import courseMap from '../../../../curriculum/035572/00-course-map.md?raw';
import { COURSE, LESSONS, ORDERS, TOPICS, lessonById, lessonsOfTopic } from './outline';
import { CORE_035572 } from './core';
import detail from './detail';
import { checkOutlineAgainstMap, mapHours, mapOptional, mapRows } from '../../__tests__/courseMap';

// The outline is typed by hand; the course map is the source. This test is the guard: the shared
// checks (courseMap.ts) plus every literal fact of this course.

const plans = import.meta.glob('../../../../curriculum/035572/lessons/*.md', { query: '?raw', import: 'default', eager: true });

checkOutlineAgainstMap({
  core: CORE_035572,
  detail,
  mapText: courseMap,
  planFiles: Object.keys(plans).map((p) => p.split('/').pop()!.replace(/\.md$/, '')),
  knownUndrawn: [],
});

describe('outline against 00-course-map.md', () => {
  const rows = mapRows(courseMap);
  const optional = mapOptional(courseMap);

  it('has 53 lessons, 49 required and 4 optional', () => {
    expect(rows).toHaveLength(53);
    expect(LESSONS).toHaveLength(53);
    expect(LESSONS.filter((l) => !l.optional)).toHaveLength(49);
    expect(LESSONS.filter((l) => l.optional)).toHaveLength(4);
  });

  it('numbers are 1..53 in order and ids start with the number', () => {
    expect(LESSONS.map((l) => l.number)).toEqual(Array.from({ length: 53 }, (_, i) => i + 1));
    for (const l of LESSONS) expect(l.id.startsWith(String(l.number).padStart(2, '0') + '-')).toBe(true);
  });

  it('has the four optional lessons 15, 28, 44 and 53', () => {
    expect(LESSONS.filter((l) => l.optional).map((l) => l.number)).toEqual([15, 28, 44, 53]);
    expect([...optional].sort((a, b) => a - b)).toEqual([15, 28, 44, 53]);
  });

  it('has topic hours 50 / 40 / 40 / 20, equal to the map', () => {
    expect(TOPICS.map((t) => t.hours)).toEqual([50, 40, 40, 20]);
    const hours = mapHours(courseMap);
    TOPICS.forEach((t, i) => expect(t.hours).toBe(hours[i + 1]));
  });

  it('covers lessons 1..53 with the topic ranges, without gaps', () => {
    expect(TOPICS.map((t) => [t.first, t.last])).toEqual([
      [1, 15],
      [16, 28],
      [29, 44],
      [45, 53],
    ]);
    for (const t of TOPICS) {
      const mine = lessonsOfTopic(t.id).map((l) => l.number);
      expect(mine[0]).toBe(t.first);
      expect(mine[mine.length - 1]).toBe(t.last);
      expect(mine).toHaveLength(t.last - t.first + 1);
    }
  });

  it('has the two topic orders', () => {
    expect(ORDERS.curriculum).toEqual(['vectors', 'analytic', 'calculus', 'complex']);
    expect(ORDERS.layout).toEqual(['analytic', 'calculus', 'vectors', 'complex']);
  });

  it('keeps ids unique and apart from the six existing Math lessons', () => {
    const ids = LESSONS.map((l) => l.id);
    expect(new Set(ids).size).toBe(53);
    const existing = Object.keys(import.meta.glob('../../../content/lessons/*.yaml')).map(
      (p) => p.split('/').pop()!.replace(/\.yaml$/, ''),
    );
    expect(existing.length).toBeGreaterThan(0);
    for (const id of ids) expect(existing).not.toContain(id);
  });

  it('publishes 01 to 03, each a real lesson, with a production loader for each', () => {
    expect(COURSE.published).toEqual(['01-vectors-intro', '02-linear-combination', '03-linear-dependence']);
    for (const id of COURSE.published) expect(lessonById(id), id).toBeDefined();
    expect(Object.keys(detail.publishedLoaders).sort()).toEqual([...COURSE.published].sort());
    expect(COURSE.id).toBe('035572');
  });
});

describe('core against outline', () => {
  it('lists the same lessons, numbers, topics and optional flags, in the same order', () => {
    expect(CORE_035572.lessons.map((l) => ({ ...l }))).toEqual(
      LESSONS.map((l) => ({ id: l.id, number: l.number, topic: l.topic, optional: l.optional })),
    );
  });
  it('lists the same topics and orders', () => {
    expect(CORE_035572.topics).toEqual(TOPICS.map((t) => t.id));
    expect(CORE_035572.orders.curriculum).toEqual(ORDERS.curriculum);
    expect(CORE_035572.orders.layout).toEqual(ORDERS.layout);
  });
  it('holds the Hebrew title of every published lesson, equal to the detail chunk', () => {
    expect(Object.keys(CORE_035572.publishedTitles).sort()).toEqual([...CORE_035572.published].sort());
    for (const id of CORE_035572.published) expect(CORE_035572.publishedTitles[id]).toBe(lessonById(id)!.title);
    expect(detail.titles).toEqual(Object.fromEntries(LESSONS.map((l) => [l.id, l.title])));
  });
});
