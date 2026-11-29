import { z } from 'zod';

/** A course lesson id: `NN-slug` (035572) or `CCC-NN-slug` (any later course). */
export const COURSE_LESSON_ID = /^(?:[0-9]{3}-)?[0-9]{2}-[a-z0-9-]+$/;

// The parsed shape of one 035572 lesson plan (MATH_035572_LLD.md §2.4). The parser produces
// this tree from the Markdown source; nothing here holds HTML. Prose is a small tree that
// React renders as elements, and TeX stays as source text for KaTeX to typeset at run time.

export type Inline =
  | { t: 'text'; v: string }
  | { t: 'strong'; c: Inline[] }
  | { t: 'em'; c: Inline[] }
  | { t: 'math'; v: string }
  | { t: 'link'; href: string; c: Inline[] }
  | { t: 'br' };

export type Block =
  | { t: 'p'; c: Inline[] }
  | { t: 'ul'; items: Block[][] }
  | { t: 'ol'; items: Block[][]; start?: number }
  | { t: 'math'; v: string }
  | { t: 'table'; head: Inline[][]; rows: Inline[][][] }
  | { t: 'h'; level: 3 | 4; c: Inline[] }
  | { t: 'quote'; c: Block[] };

/** Only https links exist in the tree. A relative link is rendered as its text by the parser. */
const Https = z.string().refine((h) => h.startsWith('https://'), 'link must be https');

export const InlineSchema: z.ZodType<Inline> = z.lazy(() =>
  z.discriminatedUnion('t', [
    z.object({ t: z.literal('text'), v: z.string() }),
    z.object({ t: z.literal('strong'), c: z.array(InlineSchema) }),
    z.object({ t: z.literal('em'), c: z.array(InlineSchema) }),
    z.object({ t: z.literal('math'), v: z.string().min(1) }),
    z.object({ t: z.literal('link'), href: Https, c: z.array(InlineSchema) }),
    z.object({ t: z.literal('br') }),
  ]),
);

export const BlockSchema: z.ZodType<Block> = z.lazy(() =>
  z.discriminatedUnion('t', [
    z.object({ t: z.literal('p'), c: z.array(InlineSchema) }),
    z.object({ t: z.literal('ul'), items: z.array(z.array(BlockSchema)) }),
    z.object({
      t: z.literal('ol'),
      items: z.array(z.array(BlockSchema)),
      start: z.number().int().optional(),
    }),
    z.object({ t: z.literal('math'), v: z.string().min(1) }),
    z.object({
      t: z.literal('table'),
      head: z.array(z.array(InlineSchema)),
      rows: z.array(z.array(z.array(InlineSchema))),
    }),
    z.object({
      t: z.literal('h'),
      level: z.union([z.literal(3), z.literal(4)]),
      c: z.array(InlineSchema),
    }),
    z.object({ t: z.literal('quote'), c: z.array(BlockSchema) }),
  ]),
);

/** `[מקורית]` | `[מהתוכנית]` | `[בגרות]` */
export const TagSchema = z.enum(['original', 'curriculum', 'bagrut']);
export type Tag = z.infer<typeof TagSchema>;

export const TAG_BY_LABEL: Record<string, Tag> = {
  'מקורית': 'original',
  'מהתוכנית': 'curriculum',
  'בגרות': 'bagrut',
};

const Blocks = z.array(BlockSchema);
const Inlines = z.array(InlineSchema);

const hasLink = (c: Inline[]): boolean =>
  c.some((n) => n.t === 'link' || ((n.t === 'strong' || n.t === 'em') && hasLink(n.c)));

const blocksHaveLink = (bs: Block[]): boolean =>
  bs.some((b) => {
    switch (b.t) {
      case 'p':
      case 'h':
        return hasLink(b.c);
      case 'ul':
      case 'ol':
        return b.items.some(blocksHaveLink);
      case 'quote':
        return blocksHaveLink(b.c);
      case 'table':
        return [...b.head, ...b.rows.flat()].some(hasLink);
      default:
        return false;
    }
  });

export const ExampleSchema = z
  .object({
    n: z.number().int().positive(),
    tag: TagSchema,
    title: Inlines,
    /** The `**מקור:**` paragraph, label removed. */
    source: Inlines.optional(),
    problem: Blocks,
    /** Empty when the plan has no `**פתרון.**`-style marker for this example (see parse.ts). */
    solution: Blocks,
  })
  .refine(
    (e) => e.tag !== 'bagrut' || (e.source !== undefined && hasLink(e.source)) || blocksHaveLink(e.problem),
    { message: 'a [בגרות] example needs a link to the exam file (in **מקור:** or in the problem text)' },
  );

export const PracticeItemSchema = z
  .object({
    /** e.g. 'א1' */
    key: z.string().regex(/^[אבג][0-9]+$/),
    tag: TagSchema,
    source: Inlines.optional(),
    problem: Blocks,
    solution: Blocks.min(1),
    /** Text in parentheses after the key in the `### פתרון א1 (...)` heading. */
    citation: z.string().min(1).optional(),
  })
  .refine(
    (i) =>
      i.tag !== 'bagrut' ||
      i.citation !== undefined ||
      (i.source !== undefined && hasLink(i.source)) ||
      blocksHaveLink(i.problem),
    { message: 'a [בגרות] practice item needs a citation or a source link' },
  );

export const PracticeLevelSchema = z.object({
  level: z.enum(['a', 'b', 'c']),
  /** The text after `רמה א:` in the heading. */
  title: Inlines,
  /** Text between the level heading and its first item. */
  lead: Blocks.optional(),
  items: z.array(PracticeItemSchema).min(1),
});

export const SelfCheckItemSchema = z.object({
  n: z.number().int().positive(),
  question: Blocks.min(1),
  answer: Blocks.min(1),
});

export const MetaSchema = z.object({
  topic: Inlines,
  syllabusItems: Inlines,
  prerequisitesLine: Inlines,
  minutes: Inlines,
  /** The `סטטוס` row; only the four enrichment lessons have it. */
  status: Inlines.optional(),
});

export const CourseLessonSchema = z
  .object({
    /** File name without `.md`, e.g. '02-linear-combination'. */
    id: z.string().regex(COURSE_LESSON_ID),
    number: z.number().int().min(1).max(99),
    title: Inlines.min(1),
    meta: MetaSchema,
    /** The paragraphs between the header table and the first rule, including the
     *  "אינו מסמך רשמי" line. */
    disclaimer: Blocks.min(1),
    /** The `## מעמד השיעור` section; only the four enrichment lessons have it. */
    enrichmentStatus: Blocks.optional(),
    goals: Blocks.min(1),
    prerequisites: Blocks.min(1),
    /** Text that sits under a `##` heading before its first `###` part (omitted when absent). */
    explanationLead: Blocks.optional(),
    explanation: z.array(z.object({ title: Inlines, body: Blocks })).min(1),
    examplesLead: Blocks.optional(),
    examples: z.array(ExampleSchema).min(1),
    practiceLead: Blocks.optional(),
    practice: z.array(PracticeLevelSchema),
    solutionsLead: Blocks.optional(),
    mistakes: z.array(Blocks.min(1)).min(1),
    /** Text before the first self-check question (e.g. "answer before you look"). */
    selfCheckLead: Blocks.optional(),
    selfCheck: z.array(SelfCheckItemSchema).min(1),
    sources: Blocks.min(1),
    notes: Blocks,
  })
  .superRefine((l, ctx) => {
    const idNumber = Number(l.id.replace(/^[0-9]{3}-/, '').slice(0, 2));
    if (idNumber !== l.number) {
      ctx.addIssue({ code: 'custom', message: `lesson number ${l.number} does not match id ${l.id}` });
    }
    const levels = l.practice.map((p) => p.level).join('');
    if (levels !== 'abc') {
      ctx.addIssue({ code: 'custom', message: `practice levels must be a, b, c in order, got "${levels}"` });
    }
    const letter = { a: 'א', b: 'ב', c: 'ג' } as const;
    for (const p of l.practice) {
      for (const item of p.items) {
        if (!item.key.startsWith(letter[p.level])) {
          ctx.addIssue({ code: 'custom', message: `item ${item.key} sits in level ${p.level}` });
        }
      }
    }
  });

export type CourseLesson = z.infer<typeof CourseLessonSchema>;
export type Example = z.infer<typeof ExampleSchema>;
export type PracticeItem = z.infer<typeof PracticeItemSchema>;
export type PracticeLevel = z.infer<typeof PracticeLevelSchema>;
export type SelfCheckItem = z.infer<typeof SelfCheckItemSchema>;
