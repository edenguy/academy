import { describe, expect, it } from 'vitest';
import hubJs from '../../../../../docs/hub/hub.js?raw';
import hubHtml from '../../../../../docs/index.html?raw';
import { COURSES } from '../registry';
import { COURSE_LESSONS as SIX } from '@/content';

// The hub (docs/hub/hub.js, docs/index.html) is hand-edited text with no build step. This test
// reads it as TEXT (it imports no hub code) and fails when a lesson is published, or a title
// changes, without the hub following (MATH_035572_LLD.md §9.4).

const SIX_IDS = SIX.map((l) => l.id);

/** The `math: { ... }` entry of SOURCES, up to the `physics:` entry. */
const mathBlock = (() => {
  const start = hubJs.indexOf("math:    { key:");
  const end = hubJs.indexOf('physics:', start);
  expect(start).toBeGreaterThan(-1);
  expect(end).toBeGreaterThan(start);
  return hubJs.slice(start, end);
})();

const idList = (name: string): string[] => {
  const m = new RegExp(`${name}:\\s*\\[([^\\]]*)\\]`).exec(mathBlock);
  expect(m, `${name} list in SOURCES.math`).not.toBeNull();
  return [...m![1]!.matchAll(/'([^']+)'/g)].map((x) => x[1]!);
};

// Published course ids in curriculum (lesson number) order, required ones separately.
const published = COURSES.flatMap((c) =>
  c.lessons.filter((l) => c.published.includes(l.id)).map((l) => ({ ...l, course: c })),
);
const expectedOrder = [...SIX_IDS, ...published.map((l) => l.id)];
const expectedCounted = [...SIX_IDS, ...published.filter((l) => !l.optional).map((l) => l.id)];

describe('hub stays in step with the published course lessons', () => {
  it('SOURCES.math.order is the six ids then published course ids', () => {
    expect(idList('order')).toEqual(expectedOrder);
  });

  it('SOURCES.math.counted is the six ids plus published required course ids', () => {
    expect(idList('counted')).toEqual(expectedCounted);
  });

  it('SOURCES.math.total equals counted.length', () => {
    const m = /total:\s*(\d+)/.exec(mathBlock);
    expect(m).not.toBeNull();
    expect(Number(m![1])).toBe(expectedCounted.length);
  });

  it('TITLES has the Hebrew outline title per published id; English is the generic label, or the same Hebrew for the Hebrew-only course 035571', () => {
    for (const l of published) {
      const m = new RegExp(`'${l.id}':\\s*\\{\\s*en:\\s*'([^']*)',\\s*he:\\s*'([^']*)'`).exec(hubJs);
      expect(m, `TITLES entry for ${l.id}`).not.toBeNull();
      expect(m![2]).toBe(l.course.publishedTitles[l.id]);
      expect(m![1]).toBe(
        l.course.code === '035571' ? l.course.publishedTitles[l.id] : `Questionnaire ${l.course.code} · lesson ${l.number}`,
      );
    }
  });

  it('TITLES has no course id that is not published', () => {
    const ids = [...hubJs.matchAll(/^\s*'((?:\d{3}-)?\d{2}-[a-z0-9-]+)':\s*\{\s*en:/gm)].map((x) => x[1]);
    expect(ids.sort()).toEqual(published.map((l) => l.id).sort());
  });

  it('the Math tile states total lessons and the computed topic count', () => {
    const topics = COURSES.reduce((n, c) => n + new Set(published.filter((l) => l.course === c).map((l) => l.topic)).size, 0);
    // Math's two existing topics (derivatives, integrals) plus the course topics with a published lesson.
    const all = 2 + topics;
    const he = `${expectedCounted.length} שיעורים · ${all} נושאים`;
    const en = `${expectedCounted.length} lessons · ${all} topics`;
    const tile = /data-subject="math"[\s\S]*?<span class="meta-first">([\s\S]*?)<\/span><\/span>\s*<\/span>/.exec(hubHtml);
    expect(tile, 'Math tile meta-first').not.toBeNull();
    expect(tile![1]).toContain(he);
    expect(tile![1]).toContain(en);
  });
});
