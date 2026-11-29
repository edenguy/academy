import { describe, expect, it } from 'vitest';
import { extractMath, parseLessonPlan, parseLessonPlanWithStats, PlanError } from '../parse';
import { collectLinks, collectMath } from '../walk';

const fixtures = import.meta.glob('./fixtures/*.md', { query: '?raw', import: 'default', eager: true }) as Record<
  string,
  string
>;
const fx = (name: string): string => {
  const src = fixtures[`./fixtures/${name}`];
  if (src === undefined) throw new Error(`missing fixture ${name}`);
  return src;
};
const parseFx = (name: string) => parseLessonPlan(fx(name), `fixtures/${name}`);

/** The `file:line` of the error a parse throws. */
function failure(name: string): PlanError {
  try {
    parseFx(name);
  } catch (e) {
    expect(e).toBeInstanceOf(PlanError);
    return e as PlanError;
  }
  throw new Error(`${name} parsed but should have failed`);
}

describe('parseLessonPlan: a valid plan', () => {
  const lesson = parseFx('01-valid.md');

  it('reads the id, number and sections', () => {
    expect(lesson.id).toBe('01-valid');
    expect(lesson.number).toBe(1);
    expect(lesson.explanation).toHaveLength(1);
    expect(lesson.examples).toHaveLength(1);
    expect(lesson.practice.map((p) => p.level)).toEqual(['a', 'b', 'c']);
    expect(lesson.selfCheck).toHaveLength(1);
  });

  it('keeps formulas as source text, with < > | untouched', () => {
    const tex = collectMath(lesson).map((m) => m.tex);
    expect(tex).toContain('a<b');
    expect(tex).toContain('|x|\\ge0');
    expect(tex).toContain('\\int_0^1 x\\,dx=\\frac12');
  });

  it('turns a $$ formula into its own block', () => {
    const body = lesson.explanation[0]!.body;
    expect(body.some((b) => b.t === 'math' && b.v.startsWith('\\int'))).toBe(true);
  });

  it('pairs each practice item with its solution', () => {
    const first = lesson.practice[0]!.items[0]!;
    expect(first.key).toBe('א1');
    expect(first.tag).toBe('original');
    expect(first.solution.length).toBeGreaterThan(0);
  });

  it('has no links', () => {
    expect(collectLinks(lesson)).toEqual([]);
  });

  it('extractMath sees the same formulas as the tree', () => {
    expect(extractMath(fx('01-valid.md')).length).toBe(collectMath(lesson).length);
  });

  it('counts nothing dropped', () => {
    const { stats } = parseLessonPlanWithStats(fx('01-valid.md'), 'fixtures/01-valid.md');
    expect(stats.checksSentencesDropped).toBe(0);
  });
});

describe('parseLessonPlan: a malformed plan fails with file and line', () => {
  it('rejects an unknown tag', () => {
    const e = failure('01-unknown-tag.md');
    expect(e.file).toBe('fixtures/01-unknown-tag.md');
    expect(e.line).toBe(47);
    expect(e.message).toBe(`fixtures/01-unknown-tag.md:47: ${e.message.split(':47: ')[1]}`);
    expect(e.message).toMatch(/unknown tag \[חדשה\]/);
  });

  it('rejects a practice item without a solution', () => {
    const e = failure('01-no-solution.md');
    expect(e.file).toBe('fixtures/01-no-solution.md');
    expect(e.line).toBe(47);
    expect(e.message).toMatch(/ב1 has no solution/);
  });

  it('rejects an unknown section', () => {
    const e = failure('01-unknown-section.md');
    expect(e.line).toBe(67);
    expect(e.message).toMatch(/unknown section "## בונוס"/);
  });

  it('rejects an http: link', () => {
    const e = failure('01-http-link.md');
    expect(e.line).toBe(84);
    expect(e.message).toMatch(/only https/);
  });

  it('rejects raw HTML, images and code fences', () => {
    const base = fx('01-valid.md');
    const bad = (extra: string, re: RegExp) => {
      const src = base.replace('אין.\n', `אין.\n\n${extra}\n`);
      expect(() => parseLessonPlan(src, 'x/01-valid.md')).toThrow(re);
    };
    bad('<div>hi</div>', /raw HTML/);
    bad('![x](a.png)', /images/);
    bad('```\ncode\n```', /code blocks/);
  });

  it('rejects a formula that is never closed', () => {
    const src = fx('01-valid.md').replace('חשבו $1+1$.', 'חשבו $1+1.');
    expect(() => parseLessonPlan(src, 'x/01-valid.md')).toThrow(/x\/01-valid\.md:\d+: unclosed/);
  });

  it('rejects a file name that disagrees with the lesson number', () => {
    expect(() => parseLessonPlan(fx('01-valid.md'), 'x/02-valid.md')).toThrow(/does not match the file name/);
  });
});
