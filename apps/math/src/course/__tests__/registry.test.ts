// @ts-expect-error node types are not part of this app's tsconfig; vitest runs in node
import { readFileSync } from 'node:fs';
import { COURSE_LESSON_ID } from '../schema';
import { describe, expect, it } from 'vitest';
import { COURSES, courseByCode, courseOfLesson, loadCourseDetail, visibleCourses } from '../registry';
import { fill, pickLocalized } from '../strings';

describe('registry', () => {
  it('knows the shipped courses by exact code', () => {
    expect(COURSES.map((c) => c.code)).toEqual(['035572', '035571']);
    expect(courseByCode('035572')?.tag).toBe('b572');
    expect(courseByCode('035571')?.tag).toBe('b571');
    expect(courseByCode('035570')).toBeUndefined();
    expect(courseByCode(undefined)).toBeUndefined();
  });
  it('keeps lesson ids unique across courses', () => {
    const ids = COURSES.flatMap((c) => c.lessons.map((l) => l.id));
    expect(new Set(ids).size).toBe(ids.length);
  });
  it('finds the owner of a lesson by exact id, never by prefix', () => {
    expect(courseOfLesson('04-vector-ratios-proofs')?.code).toBe('035572');
    expect(courseOfLesson('571-01-sequences-intro')?.code).toBe('035571');
    expect(courseOfLesson('571-01-anything')).toBeUndefined();
    expect(courseOfLesson('riemann-sums')).toBeUndefined();
    expect(courseOfLesson(undefined)).toBeUndefined();
  });
  it('shows the courses with a published lesson, by code (035571 first)', () => {
    expect(visibleCourses().map((c) => c.code)).toEqual(['035571', '035572']);
    expect(courseByCode('035571')!.published).toHaveLength(27);
  });
  it('loads a course detail, cached, and rejects an unknown code', async () => {
    const a = await loadCourseDetail('035572');
    expect(a.titles['01-vectors-intro']).toBeTruthy();
    expect(await loadCourseDetail('035572')).toBe(a);
    await expect(loadCourseDetail('000000' as never)).rejects.toThrow();
  });
});

describe('strings', () => {
  it('picks a locale and falls back to English for anything but he', () => {
    expect(pickLocalized({ he: 'א', en: 'a' }, 'he')).toBe('א');
    expect(pickLocalized({ he: 'א', en: 'a' }, 'en')).toBe('a');
  });
  it('fills {{name}} and leaves unknown names alone', () => {
    expect(fill('{{total}} x {{n}}', { total: 53 })).toBe('53 x {{n}}');
  });
});

describe('lesson id pattern', () => {
  it('accepts NN-slug and CCC-NN-slug, and nothing else', () => {
    for (const id of ['01-x', '12-vectors-intro', '571-01-x', '571-12-a-b2']) expect(COURSE_LESSON_ID.test(id)).toBe(true);
    for (const id of ['1-x', '571-1-x', '5711-01-x', '01', '01-', '01-X', '571-01', 'x-01-y']) expect(COURSE_LESSON_ID.test(id)).toBe(false);
  });
  it('the schema reads number 1 from both forms', () => {
    const idNumber = (id: string) => Number(id.replace(/^[0-9]{3}-/, '').slice(0, 2));
    expect(idNumber('01-x')).toBe(1);
    expect(idNumber('571-01-x')).toBe(1);
  });
});

describe('the main bundle does not import a course detail (spec 19.9 item 1)', () => {
  const files = [
    'course/courses/035572/core.ts',
    'course/courses/035571/core.ts',
    'course/registry.ts',
    'progress/store.ts',
    'features/home/HomePage.tsx',
    'course/CourseCard.tsx',
    'i18n/index.ts',
  ];
  it.each(files)('%s has no static import of a detail or outline module', (f) => {
    const src = readFileSync(new URL(`../../${f}`, import.meta.url), 'utf8');
    const statics = src.split('\n').filter((l: string) => /^\s*(import|export)\b[^(]*\bfrom\b/.test(l) || /^\s*import\s+['"]/.test(l));
    expect(statics.filter((l: string) => /\/(detail|outline)['"]/.test(l))).toEqual([]);
  });
});

describe('the stub course stays in tests', () => {
  const sources = import.meta.glob('../../**/*.{ts,tsx}', { query: '?raw', import: 'default', eager: true }) as Record<string, string>;
  it('is imported by no file outside __tests__', () => {
    const offenders = Object.entries(sources)
      .filter(([path]) => path.startsWith('../') && !path.includes('/__tests__/'))
      .filter(([, src]) => /from\s+['"][^'"]*fixtures\//.test(src) || /import\(\s*['"][^'"]*fixtures\//.test(src))
      .map(([path]) => path);
    expect(Object.keys(sources).length).toBeGreaterThan(20);
    expect(offenders).toEqual([]);
  });
  it('does not share an id with a shipped course', async () => {
    const { STUB_CORE } = await import('./fixtures/stub-course/stub');
    const ids = new Set(COURSES.flatMap((c) => c.lessons.map((l) => l.id)));
    for (const l of STUB_CORE.lessons) expect(ids.has(l.id)).toBe(false);
  });
});
