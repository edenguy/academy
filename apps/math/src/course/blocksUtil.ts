// Pure helpers for rendering a parsed lesson: no React, no KaTeX, so they can be unit tested.
import type { Block, Inline } from './schema';

/** The plain text of an inline run (formulas contribute their TeX source). */
export function inlineText(c: Inline[]): string {
  return c
    .map((n) => {
      switch (n.t) {
        case 'text':
          return n.v;
        case 'math':
          return n.v;
        case 'br':
          return ' ';
        default:
          return inlineText(n.c);
      }
    })
    .join('');
}

/**
 * A figure description is a paragraph that opens with "בסרטוט" (the plans write
 * "בסרטוט שלפניכם ..." and "בסרטוט (במילים): ..."). A mid-sentence "(בסרטוט: ...)" is not one.
 */
export function isFigureParagraph(b: Block): boolean {
  if (b.t !== 'p') return false;
  let first: Inline | undefined = b.c[0];
  while (first && (first.t === 'strong' || first.t === 'em')) first = first.c[0];
  return first?.t === 'text' && first.v.trimStart().startsWith('בסרטוט');
}

/** True when a block is a figure paragraph or a quote whose first block is one. */
export function isFigureBlock(b: Block): boolean {
  return isFigureParagraph(b) || (b.t === 'quote' && b.c.length > 0 && isFigureParagraph(b.c[0]!));
}

/** The first "N דקות" figure in the plan's minutes row, or null when none is written. */
export function minutesCount(c: Inline[]): number | null {
  const m = /([0-9]+)\s*דקות/.exec(inlineText(c));
  return m ? Number(m[1]) : null;
}

/** Drops the leading "הערות ⚠ על התוכנית" label paragraph; the disclosure's own summary names it. */
export function withoutNotesHeading(notes: Block[]): Block[] {
  const first = notes[0];
  if (first && first.t === 'p' && inlineText(first.c).trim().startsWith('הערות')) return notes.slice(1);
  return notes;
}

/** True for a formula long enough that it may wrap at KaTeX's own break points (spec 6.3). */
export const isLongInlineTex = (tex: string): boolean => tex.length > 60;

/** A stable DOM id fragment for a section. */
export const SECTION_IDS = ['goals', 'prereq', 'explain', 'examples', 'practice', 'mistakes', 'check', 'sources'] as const;
export type SectionId = (typeof SECTION_IDS)[number];
export const sectionDomId = (s: SectionId): string => `s-${s}`;

/** The section that is "being read" given each section's top offset from the viewport top. */
export function activeSection(tops: Record<SectionId, number>, line: number): SectionId {
  let active: SectionId = SECTION_IDS[0];
  for (const s of SECTION_IDS) if (tops[s] <= line) active = s;
  return active;
}
