import { describe, expect, it } from 'vitest';
import type { Block, Inline } from '../schema';
import { activeSection, inlineText, isFigureBlock, isFigureParagraph, minutesCount, withoutNotesHeading, isLongInlineTex } from '../blocksUtil';

const text = (v: string): Inline => ({ t: 'text', v });
const p = (...c: Inline[]): Block => ({ t: 'p', c });

describe('isFigureParagraph', () => {
  it('detects the plans\' two openings', () => {
    expect(isFigureParagraph(p(text('בסרטוט שלפניכם נראית תיבה.')))).toBe(true);
    expect(isFigureParagraph(p(text('בסרטוט (במילים): שני ישרים.')))).toBe(true);
  });
  it('sees through a bold label', () => {
    expect(isFigureParagraph(p({ t: 'strong', c: [text('בסרטוט')] }, text(': ...')))).toBe(true);
  });
  it('ignores a mid-sentence mention and other blocks', () => {
    expect(isFigureParagraph(p(text('נתונה תיבה '), { t: 'math', v: 'ABCD' }, text(' (בסרטוט: הבסיס).')))).toBe(false);
    expect(isFigureParagraph({ t: 'math', v: 'x' })).toBe(false);
    expect(isFigureParagraph(p(text('')))).toBe(false);
  });
  it('treats a quote opening with a figure paragraph as a figure', () => {
    expect(isFigureBlock({ t: 'quote', c: [p(text('בסרטוט שלפניכם ...'))] })).toBe(true);
    expect(isFigureBlock({ t: 'quote', c: [p(text('הערה'))] })).toBe(false);
    expect(isFigureBlock({ t: 'quote', c: [] })).toBe(false);
  });
});

describe('minutesCount and inlineText', () => {
  it('reads the first number of minutes', () => {
    expect(minutesCount([text('כ-90 דקות: כ-40 דקות קריאה ודוגמאות, כ-50 דקות תרגול')])).toBe(90);
    expect(minutesCount([text('לא צוין')])).toBeNull();
  });
  it('flattens nested inlines', () => {
    expect(inlineText([text('a '), { t: 'strong', c: [text('b')] }, { t: 'math', v: 'x^2' }, { t: 'br' }])).toBe('a bx^2 ');
  });
});

describe('withoutNotesHeading', () => {
  it('drops only the leading label paragraph', () => {
    const list: Block = { t: 'ul', items: [[p(text('⚠ x'))]] };
    const label = p({ t: 'strong', c: [text('הערות ⚠ על התוכנית')] });
    expect(withoutNotesHeading([label, list])).toEqual([list]);
    expect(withoutNotesHeading([list])).toEqual([list]);
    expect(withoutNotesHeading([])).toEqual([]);
  });
});

describe('formula length and the active section', () => {
  it('lets only long inline formulas wrap', () => {
    expect(isLongInlineTex('x'.repeat(60))).toBe(false);
    expect(isLongInlineTex('x'.repeat(61))).toBe(true);
  });
  it('picks the last section whose top has passed the reading line', () => {
    const tops = { goals: -900, prereq: -500, explain: -20, examples: 400, practice: 900, mistakes: 1400, check: 1800, sources: 2200 };
    expect(activeSection(tops, 120)).toBe('explain');
    expect(activeSection({ ...tops, goals: 300, prereq: 500, explain: 700 }, 120)).toBe('goals');
  });
});
