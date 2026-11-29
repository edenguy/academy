import { describe, expect, it } from 'vitest';
import mainEn from '@/i18n/locales/en.json';
import mainHe from '@/i18n/locales/he.json';
import courseEn from '../locales/en.json';
import courseHe from '../locales/he.json';

const flat = (o: unknown, prefix = ''): string[] =>
  o && typeof o === 'object'
    ? Object.entries(o).flatMap(([k, v]) => flat(v, prefix ? `${prefix}.${k}` : k))
    : [prefix];

describe('course locale files (spec 19.9 item 2)', () => {
  it('have equal key sets in both languages', () => {
    expect(flat(courseHe).sort()).toEqual(flat(courseEn).sort());
    expect(flat(mainHe).sort()).toEqual(flat(mainEn).sort());
  });
  it('do not repeat a key of the main locale files', () => {
    const main = new Set(flat(mainEn));
    expect(flat(courseEn).filter((k) => main.has(k))).toEqual([]);
  });
  it('keep the keys the home card reads in the main file', () => {
    const main = new Set(flat(mainEn));
    for (const k of ['course.progress', 'course.start', 'course.continue', 'course.review', 'course.hebrewOnlyChip', 'course.publishedSoFar_other', 'course.optionalDone_other']) {
      expect(main.has(k)).toBe(true);
    }
  });
});
