import type { Block, CourseLesson, Inline } from './schema';

// Tree walkers shared by the content tests and, later, the UI.

export interface FoundMath {
  tex: string;
  display: boolean;
}

function inlineMath(nodes: Inline[], out: FoundMath[]): void {
  for (const n of nodes) {
    if (n.t === 'math') out.push({ tex: n.v, display: false });
    else if (n.t === 'strong' || n.t === 'em' || n.t === 'link') inlineMath(n.c, out);
  }
}

function blockMath(blocks: Block[], out: FoundMath[]): void {
  for (const b of blocks) {
    switch (b.t) {
      case 'math':
        out.push({ tex: b.v, display: true });
        break;
      case 'p':
      case 'h':
        inlineMath(b.c, out);
        break;
      case 'ul':
      case 'ol':
        b.items.forEach((it) => blockMath(it, out));
        break;
      case 'table':
        b.head.forEach((c) => inlineMath(c, out));
        b.rows.forEach((r) => r.forEach((c) => inlineMath(c, out)));
        break;
      case 'quote':
        blockMath(b.c, out);
        break;
    }
  }
}

/** Every formula in a parsed lesson, in document order. */
export function collectMath(l: CourseLesson): FoundMath[] {
  const out: FoundMath[] = [];
  const m = l.meta;
  [m.topic, m.syllabusItems, m.prerequisitesLine, m.minutes, ...(m.status ? [m.status] : [])].forEach((x) =>
    inlineMath(x, out),
  );
  blockMath(l.disclaimer, out);
  blockMath(l.enrichmentStatus ?? [], out);
  blockMath(l.goals, out);
  blockMath(l.prerequisites, out);
  for (const e of l.explanation) {
    inlineMath(e.title, out);
    blockMath(e.body, out);
  }
  for (const e of l.examples) {
    inlineMath(e.title, out);
    if (e.source) inlineMath(e.source, out);
    blockMath(e.problem, out);
    blockMath(e.solution, out);
  }
  for (const lv of l.practice) {
    inlineMath(lv.title, out);
    for (const it of lv.items) {
      if (it.source) inlineMath(it.source, out);
      blockMath(it.problem, out);
      blockMath(it.solution, out);
    }
  }
  l.mistakes.forEach((b) => blockMath(b, out));
  for (const s of l.selfCheck) {
    blockMath(s.question, out);
    blockMath(s.answer, out);
  }
  blockMath(l.sources, out);
  blockMath(l.notes, out);
  return out;
}

function inlineLinks(nodes: Inline[], out: string[]): void {
  for (const n of nodes) {
    if (n.t === 'link') {
      out.push(n.href);
      inlineLinks(n.c, out);
    } else if (n.t === 'strong' || n.t === 'em') inlineLinks(n.c, out);
  }
}

function blockLinks(blocks: Block[], out: string[]): void {
  for (const b of blocks) {
    if (b.t === 'p' || b.t === 'h') inlineLinks(b.c, out);
    else if (b.t === 'ul' || b.t === 'ol') b.items.forEach((it) => blockLinks(it, out));
    else if (b.t === 'table') {
      b.head.forEach((c) => inlineLinks(c, out));
      b.rows.forEach((r) => r.forEach((c) => inlineLinks(c, out)));
    } else if (b.t === 'quote') blockLinks(b.c, out);
  }
}

/** Every link href in a parsed lesson. */
export function collectLinks(l: CourseLesson): string[] {
  const out: string[] = [];
  const all: Block[] = [
    ...l.disclaimer,
    ...(l.enrichmentStatus ?? []),
    ...l.goals,
    ...l.prerequisites,
    ...l.explanation.flatMap((e) => e.body),
    ...l.examples.flatMap((e) => [...e.problem, ...e.solution]),
    ...l.practice.flatMap((p) => p.items.flatMap((i) => [...i.problem, ...i.solution])),
    ...l.mistakes.flat(),
    ...l.selfCheck.flatMap((s) => [...s.question, ...s.answer]),
    ...l.sources,
    ...l.notes,
  ];
  blockLinks(all, out);
  l.examples.forEach((e) => e.source && inlineLinks(e.source, out));
  l.practice.forEach((p) => p.items.forEach((i) => i.source && inlineLinks(i.source, out)));
  return out;
}
