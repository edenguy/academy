import katex from 'katex';
import { describe, expect, it } from 'vitest';
import { LESSONS } from '../courses/035572/outline';
import { extractMath, parseLessonPlan, PlanError } from '../parse';
import { collectLinks, collectMath } from '../walk';

const plans = import.meta.glob('../../../curriculum/035572/lessons/*.md', {
  query: '?raw',
  import: 'default',
  eager: true,
}) as Record<string, string>;

const files = Object.entries(plans)
  .map(([path, src]) => ({ id: path.split('/').pop()!.replace(/\.md$/, ''), file: path.split('/').pop()!, src }))
  .sort((a, b) => a.id.localeCompare(b.id));

/** Plans the parser is expected to reject (none today). Each entry pins the exact error. */
const KNOWN_MALFORMED: Record<string, { line: number; message: RegExp }> = {};

/**
 * KaTeX strict mode, except for Hebrew inside \text{} (a deliberate style in these plans):
 * KaTeX has no Hebrew glyph metrics, so it reports unicodeTextInMathMode / unknownSymbol and
 * the browser draws the letters with the page font. Every other strict code is an error.
 */
const strict = (code: string): 'ignore' | 'error' =>
  code === 'unicodeTextInMathMode' || code === 'unknownSymbol' ? 'ignore' : 'error';

function typeset(tex: string, display: boolean): void {
  katex.renderToString(tex, { throwOnError: true, displayMode: display, strict });
}

const TEXT_ISLAND = /\d\s?[=+−/^]|[=+−/^]\s?\d/;
/**
 * Text that has digits beside / or = without being a formula: URLs and repo paths, exam session
 * labels such as 2025/8 (year/month), and text in straight double quotes, which the plans use to
 * show a garbled PDF extraction verbatim ("xp/q=qxp") as a warning to the reader.
 */
const stripNonMath = (t: string): string =>
  t
    .replace(/https?:\/\/\S+/g, '')
    .replace(/(?:\.\.\/|\.\/)\S+/g, '')
    .replace(/\b20\d\d\/\d\b/g, '')
    .replace(/"[^"]*"/g, '');

/** Plain text of an inline run, each formula replaced by one placeholder character. */
function flatten(run: unknown[]): string {
  return run
    .map((n) => {
      const o = n as { t?: string; v?: string; c?: unknown[] };
      if (o.t === 'text') return o.v ?? '';
      if (o.t === 'math') return '§';
      if (o.t === 'br') return ' ';
      return Array.isArray(o.c) ? flatten(o.c) : '';
    })
    .join('');
}

/** The plain text of every inline run in the tree (one string per paragraph, cell, title...). */
function textRuns(node: unknown, out: string[] = []): string[] {
  if (Array.isArray(node)) {
    if (node.some((n) => n && typeof n === 'object' && (n as { t?: string }).t === 'text')) out.push(flatten(node));
    node.forEach((n) => textRuns(n, out));
  } else if (node && typeof node === 'object') {
    for (const v of Object.values(node)) textRuns(v, out);
  }
  return out;
}

const counts: Record<string, number> = {};

describe('the 53 lesson plans', () => {
  it('has one plan file per outline lesson', () => {
    expect(files.map((f) => f.id)).toEqual(LESSONS.map((l) => l.id).sort());
  });

  for (const { id, file, src } of files) {
    const known = KNOWN_MALFORMED[id];
    describe(id, () => {
      if (known) {
        it('is rejected with the pinned error (file and line)', () => {
          let err: unknown;
          try {
            parseLessonPlan(src, file);
          } catch (e) {
            err = e;
          }
          expect(err).toBeInstanceOf(PlanError);
          expect((err as PlanError).file).toBe(file);
          expect((err as PlanError).line).toBe(known.line);
          expect((err as PlanError).message).toMatch(known.message);
        });
        it('has every formula typeset by KaTeX', () => {
          const maths = extractMath(src, file);
          expect(maths.length).toBeGreaterThan(0);
          counts[id] = maths.length;
          for (const m of maths) {
            expect(() => typeset(m.tex, m.display), `${file}:${m.line}: ${m.tex}`).not.toThrow();
          }
        });
        return;
      }

      const lesson = parseLessonPlan(src, file);
      const meta = LESSONS.find((l) => l.id === id)!;

      it('parses, with the id and number of the outline', () => {
        expect(lesson.id).toBe(meta.id);
        expect(lesson.number).toBe(meta.number);
      });

      it('has every formula typeset by KaTeX (throwOnError)', () => {
        const maths = collectMath(lesson);
        counts[id] = maths.length;
        for (const m of maths) {
          expect(() => typeset(m.tex, m.display), `${file}: ${m.tex}`).not.toThrow();
        }
      });

      it('has only https links, and Bagrut files only from meyda.education.gov.il', () => {
        for (const href of collectLinks(lesson)) {
          expect(href.startsWith('https://'), `${file}: ${href}`).toBe(true);
          if (/mat_|bagrut|שאלון|\.pdf$/i.test(href) && !/github|wikipedia/i.test(href)) {
            expect(new URL(href).hostname, `${file}: ${href}`).toBe('meyda.education.gov.il');
          }
        }
      });

      it('has practice in three levels, in order, and a self-check', () => {
        expect(lesson.practice.map((p) => p.level)).toEqual(['a', 'b', 'c']);
        expect(lesson.selfCheck.length).toBeGreaterThan(0);
      });

      it('has no formula that escaped its $ (digit next to = + − / ^ in plain text)', () => {
        const bad = textRuns(lesson).flatMap((t) => {
          const m = TEXT_ISLAND.exec(stripNonMath(t));
          return m ? [stripNonMath(t).slice(Math.max(0, m.index - 25), m.index + 25)] : [];
        });
        expect(bad, file).toEqual([]);
      });
    });
  }

  it('reports the formula counts', () => {
    const vals = Object.values(counts);
    const total = vals.reduce((a, b) => a + b, 0);
    expect(vals).toHaveLength(53);
    // eslint-disable-next-line no-console
    console.log(`formulas: total ${total}, min ${Math.min(...vals)}, max ${Math.max(...vals)}`);
  });
});
