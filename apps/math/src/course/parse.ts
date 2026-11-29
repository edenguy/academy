import { Lexer, type Token, type Tokens } from 'marked';
import {
  CourseLessonSchema,
  TAG_BY_LABEL,
  type Block,
  type CourseLesson,
  type Inline,
  type Tag,
} from './schema';

// Pure parser for a 035572 lesson plan (MATH_035572_LLD.md §2.3-2.4). It runs at build time
// (the Vite plugin) and in tests; no Markdown library reaches the browser.
//
// The parser moves blocks and never rewrites a sentence or a formula. The contract is closed on
// purpose: an unknown section, tag, raw HTML, image, code fence or non-https link fails with the
// file name and the line in the source file.

export class PlanError extends Error {
  readonly file: string;
  readonly line: number;
  constructor(file: string, line: number, message: string) {
    super(`${file}:${line}: ${message}`);
    this.name = 'PlanError';
    this.file = file;
    this.line = line;
  }
}

/** What the parser normalised in one file (reported, never silent). */
export interface ParseStats {
  /** Sentences dropped because they mention a repo-internal `checks/` file. */
  checksSentencesDropped: number;
  /** `$$...$$` that shared a line with text and was split onto its own block. */
  displaySplits: number;
  /** Examples whose plan has no solution marker; everything stays in `problem`. */
  examplesWithoutMarker: number[];
}

export interface ParseResult {
  lesson: CourseLesson;
  stats: ParseStats;
}

interface MathSpan {
  tex: string;
  display: boolean;
  /** Line in the source file where the formula starts. */
  line: number;
}

interface Ctx {
  file: string;
  /** Source lines after math protection (formulas replaced by one-character placeholders). */
  lines: string[];
  /** For each processed line, the line number in the source file. */
  lineMap: number[];
  maths: MathSpan[];
  where: Map<string, number>;
  stats: ParseStats;
}

interface LBlock {
  b: Block;
  /** Index into ctx.lines (not a source line number). */
  idx: number;
}

const INLINE_OPEN = '';
const INLINE_CLOSE = '';
const DISPLAY_OPEN = '';
const DISPLAY_CLOSE = '';
const DETAILS_OPEN = '';
const DETAILS_CLOSE = '';
const CHECKS_MARK = '';

const PLACEHOLDER = /[](\d+)[]/g;
const ONLY_DISPLAY = /^(\d+)$/;

// ---------------------------------------------------------------------------------------------
// Math protection
// ---------------------------------------------------------------------------------------------

const blankFor = (prefix: string): string => {
  const quotes = (prefix.match(/>/g) ?? []).length;
  return Array(quotes).fill('>').join(' ');
};

/**
 * Replaces every `$...$` / `$$...$$` with a placeholder so that Markdown never sees TeX (raw
 * `<`, `>`, `|`, `_`, `*` inside formulas). A display formula always ends up alone in its own
 * paragraph. Returns the processed lines and, for each, the line number in the source file.
 */
function protect(src: string, file: string): Pick<Ctx, 'lines' | 'lineMap' | 'maths'> & { displaySplits: number } {
  const maths: MathSpan[] = [];
  const lines: string[] = [];
  const lineMap: number[] = [];
  let cur = '';
  let curLine = 1;
  let orig = 1;
  let displaySplits = 0;
  const n = src.length;
  let i = 0;

  const pushLine = (s: string, ln: number) => {
    lines.push(s);
    lineMap.push(ln);
  };
  const fail = (line: number, msg: string): never => {
    throw new PlanError(file, line, msg);
  };
  const emit = (s: string) => {
    for (const ch of s) {
      if (ch === '\n') {
        pushLine(cur, curLine);
        orig++;
        cur = '';
        curLine = orig;
      } else {
        cur += ch;
      }
    }
  };
  const stripQuotes = (tex: string, quoted: boolean) =>
    quoted ? tex.replace(/\n[ \t]*>+[ \t]?/g, '\n') : tex;

  while (i < n) {
    const c = src[i]!;
    if (c === '\n') {
      pushLine(cur, curLine);
      orig++;
      cur = '';
      curLine = orig;
      i++;
      continue;
    }
    if (c === '\\') {
      const next = src[i + 1];
      if (next === undefined || next === '\n') {
        cur += c;
        i++;
      } else {
        cur += c + next;
        i += 2;
      }
      continue;
    }
    if (c === '`') {
      let k = 0;
      while (src[i + k] === '`') k++;
      // find a closing run of exactly k backticks, without crossing a blank line
      let j = i + k;
      let close = -1;
      while (j < n) {
        if (src[j] === '\n' && /^\n[ \t>]*\n/.test(src.slice(j, j + 80))) break;
        if (src[j] === '`') {
          let m = 0;
          while (src[j + m] === '`') m++;
          if (m === k) {
            close = j;
            break;
          }
          j += m;
        } else {
          j++;
        }
      }
      if (close < 0) {
        cur += src.slice(i, i + k);
        i += k;
      } else {
        emit(src.slice(i, close + k));
        i = close + k;
      }
      continue;
    }
    if (c === '$') {
      const quoted = /^[ \t]*>/.test(cur);
      if (src[i + 1] === '$') {
        const close = src.indexOf('$$', i + 2);
        const startLine = orig;
        if (close < 0) fail(startLine, 'unclosed $$ formula');
        const tex = stripQuotes(src.slice(i + 2, close), quoted);
        if (/\n[ \t>]*\n/.test(tex)) fail(startLine, 'a $$ formula must not contain a blank line (unclosed $$?)');
        if (tex.trim() === '') fail(startLine, 'empty $$ formula');
        const m = /^([ \t>]*)((?:[-*+]|\d+[.)])[ \t]+)?/.exec(cur)!;
        const head = m[1]!;
        const marker = m[2];
        const rest = cur.slice(m[0].length);
        const indent = head + ' '.repeat((marker ?? '').length);
        const blank = blankFor(head);
        if (rest.trim() !== '') {
          pushLine(cur, curLine);
          pushLine(blank, orig);
          cur = indent;
          curLine = startLine;
          displaySplits++;
        } else if (!marker && lines.length > 0 && lines[lines.length - 1]!.replace(/[>\s]/g, '') !== '') {
          pushLine(blank, orig);
        }
        maths.push({ tex, display: true, line: startLine });
        cur += `${DISPLAY_OPEN}${maths.length - 1}${DISPLAY_CLOSE}`;
        const newlines = (src.slice(i, close + 2).match(/\n/g) ?? []).length;
        orig += newlines;
        const e = close + 2;
        let eol = src.indexOf('\n', e);
        if (eol < 0) eol = n;
        const tail = src.slice(e, eol);
        pushLine(cur, curLine);
        pushLine(blank, orig);
        if (tail.trim() === '') {
          cur = '';
          curLine = orig;
          i = eol;
        } else {
          cur = indent;
          curLine = orig;
          i = e;
          displaySplits++;
        }
        continue;
      }
      // inline formula
      const startLine = orig;
      let j = i + 1;
      let found = false;
      while (j < n) {
        const ch = src[j]!;
        if (ch === '\\') {
          j += 2;
          continue;
        }
        if (ch === '$') {
          found = true;
          break;
        }
        if (ch === '\n' && /^\n[ \t>]*\n/.test(src.slice(j, j + 80))) break;
        j++;
      }
      if (!found) fail(startLine, 'unclosed $ formula (a stray $ must be written \\$)');
      const tex = stripQuotes(src.slice(i + 1, j), quoted);
      if (tex.trim() === '') fail(startLine, 'empty $ formula');
      maths.push({ tex, display: false, line: startLine });
      cur += `${INLINE_OPEN}${maths.length - 1}${INLINE_CLOSE}`;
      orig += (src.slice(i, j + 1).match(/\n/g) ?? []).length;
      i = j + 1;
      continue;
    }
    cur += c;
    i++;
  }
  pushLine(cur, curLine);
  return { lines, lineMap, maths, displaySplits };
}

/** Every formula in a plan (source text, display flag, source line). For tests. */
export function extractMath(src: string, file = 'plan.md'): MathSpan[] {
  return protect(normalizeSource(src), file).maths;
}

function normalizeSource(src: string): string {
  return src.replace(/^﻿/, '').replace(/\r\n?/g, '\n');
}

// ---------------------------------------------------------------------------------------------
// Helpers
// ---------------------------------------------------------------------------------------------

const fail = (ctx: Ctx, idx: number, msg: string): never => {
  const line = ctx.lineMap[Math.min(Math.max(idx, 0), ctx.lineMap.length - 1)] ?? 1;
  throw new PlanError(ctx.file, line, msg);
};

const countNl = (s: string): number => (s.match(/\n/g) ?? []).length;

const unescapeEntities = (s: string): string =>
  s
    .replace(/&lt;/g, '<')
    .replace(/&gt;/g, '>')
    .replace(/&quot;/g, '"')
    .replace(/&#39;/g, "'")
    .replace(/&amp;/g, '&');

/** Plain text of inline nodes (math as `$..$`), for label matching. */
function plain(nodes: Inline[]): string {
  return nodes
    .map((n) => {
      switch (n.t) {
        case 'text':
          return n.v;
        case 'math':
          return `$${n.v}$`;
        case 'br':
          return ' ';
        default:
          return plain(n.c);
      }
    })
    .join('');
}

function mergeText(nodes: Inline[]): Inline[] {
  const out: Inline[] = [];
  for (const n of nodes) {
    const last = out[out.length - 1];
    if (n.t === 'text' && last?.t === 'text') {
      out[out.length - 1] = { t: 'text', v: last.v + n.v };
    } else if (n.t === 'text' && n.v === '') {
      // skip empty text
    } else {
      out.push(n);
    }
  }
  return out;
}

/** Newlines inside a paragraph are soft breaks: they render as one space. */
function tidy(nodes: Inline[]): Inline[] {
  const spaced: Inline[] = nodes.map((n) =>
    n.t === 'text' ? { t: 'text', v: n.v.replace(/[ \t]*\n[ \t]*/g, ' ') } : n,
  );
  const merged = mergeText(spaced);
  const first = merged[0];
  if (first?.t === 'text') merged[0] = { t: 'text', v: first.v.replace(/^\s+/, '') };
  const lastIdx = merged.length - 1;
  const last = merged[lastIdx];
  if (last?.t === 'text') merged[lastIdx] = { t: 'text', v: last.v.replace(/\s+$/, '') };
  return mergeText(merged);
}

const hasMark = (nodes: Inline[]): boolean =>
  nodes.some((n) => (n.t === 'text' ? n.v.includes(CHECKS_MARK) : n.t === 'math' || n.t === 'br' ? false : hasMark(n.c)));

/**
 * A reference to a repo-internal `checks/` file means nothing to a learner. The sentence that
 * mentions it is dropped (a leading bold label such as "פתרונות:" is kept), and a paragraph
 * left with only its label disappears. Returns null when nothing is left.
 */
function dropChecksSentences(ctx: Ctx, nodes: Inline[]): Inline[] | null {
  if (!hasMark(nodes)) return nodes;
  const sentences: Inline[][] = [[]];
  for (const n of nodes) {
    if (n.t !== 'text') {
      sentences[sentences.length - 1]!.push(n);
      continue;
    }
    let buf = '';
    const chars = [...n.v];
    for (let k = 0; k < chars.length; k++) {
      const ch = chars[k]!;
      buf += ch;
      const next = chars[k + 1];
      if (ch === '.' && (next === undefined || /\s/.test(next))) {
        sentences[sentences.length - 1]!.push({ t: 'text', v: buf });
        buf = '';
        sentences.push([]);
      }
    }
    if (buf) sentences[sentences.length - 1]!.push({ t: 'text', v: buf });
  }
  const label = nodes[0];
  const keepLabel = label?.t === 'strong' && /:\s*$/.test(plain(label.c)) ? label : undefined;
  const kept: Inline[] = [];
  sentences.forEach((s, si) => {
    if (hasMark(s)) {
      ctx.stats.checksSentencesDropped++;
      if (si === 0 && keepLabel) kept.push(keepLabel);
    } else {
      kept.push(...s);
    }
  });
  const result = tidy(kept);
  const onlyLabel = result.length === 1 && result[0]!.t === 'strong';
  const empty = result.length === 0 || plain(result).trim() === '';
  return onlyLabel || empty ? null : result;
}

// ---------------------------------------------------------------------------------------------
// Inline conversion
// ---------------------------------------------------------------------------------------------

function restoreMath(ctx: Ctx, text: string): string {
  return text.replace(PLACEHOLDER, (_m, k: string) => `$${ctx.maths[Number(k)]!.tex}$`);
}

function textWithMath(ctx: Ctx, raw: string): Inline[] {
  const out: Inline[] = [];
  let last = 0;
  const s = unescapeEntities(raw);
  for (const m of s.matchAll(PLACEHOLDER)) {
    if (m.index > last) out.push({ t: 'text', v: s.slice(last, m.index) });
    out.push({ t: 'math', v: ctx.maths[Number(m[1])]!.tex });
    last = m.index + m[0].length;
  }
  if (last < s.length) out.push({ t: 'text', v: s.slice(last) });
  return out;
}

function schemeOf(href: string): string | null {
  const m = /^([a-zA-Z][a-zA-Z0-9+.-]*):/.exec(href);
  return m ? m[1]!.toLowerCase() : null;
}

function convertInline(ctx: Ctx, toks: Token[] | undefined, idx: number): Inline[] {
  const out: Inline[] = [];
  for (const t of toks ?? []) {
    switch (t.type) {
      case 'text':
      case 'escape': {
        const tt = t as Tokens.Text | Tokens.Escape;
        if ('tokens' in tt && tt.tokens && tt.tokens.length > 0) {
          out.push(...convertInline(ctx, tt.tokens, idx));
        } else {
          out.push(...textWithMath(ctx, tt.text));
        }
        break;
      }
      case 'strong':
        out.push({ t: 'strong', c: tidy(convertInline(ctx, (t as Tokens.Strong).tokens, idx)) });
        break;
      case 'em':
        out.push({ t: 'em', c: tidy(convertInline(ctx, (t as Tokens.Em).tokens, idx)) });
        break;
      case 'br':
        out.push({ t: 'br' });
        break;
      case 'codespan': {
        const text = unescapeEntities((t as Tokens.Codespan).text);
        const scheme = schemeOf(text);
        if (/(^|[\s/])checks\//.test(text)) {
          out.push({ t: 'text', v: CHECKS_MARK });
        } else if (scheme === 'https' && /^https:\/\/\S+$/.test(text)) {
          out.push({ t: 'link', href: text, c: [{ t: 'text', v: text }] });
        } else if (scheme === 'http' || (scheme && /^(https?|ftp|javascript|data|file|mailto):/i.test(text) && scheme !== 'https')) {
          fail(ctx, idx, `link with scheme "${scheme}:" (only https is allowed): ${text}`);
        } else {
          // file names, ids and tags written in code spans render as plain text
          out.push({ t: 'text', v: text });
        }
        break;
      }
      case 'link': {
        const l = t as Tokens.Link;
        const scheme = schemeOf(l.href);
        const children = convertInline(ctx, l.tokens, idx);
        if (/(^|\/)checks\//.test(l.href)) {
          out.push({ t: 'text', v: CHECKS_MARK });
        } else if (scheme === null) {
          // relative link (../00-course-map.md): rendered as its text, without a link
          out.push(...children);
        } else if (scheme === 'https') {
          out.push({ t: 'link', href: l.href, c: children });
        } else {
          fail(ctx, idx, `link with scheme "${scheme}:" (only https is allowed): ${l.href}`);
        }
        break;
      }
      case 'image':
        fail(ctx, idx, 'images are not part of the lesson contract');
        break;
      case 'html':
        fail(ctx, idx, `raw HTML is not part of the lesson contract: ${(t as Tokens.HTML).raw.trim().slice(0, 40)}`);
        break;
      case 'del':
        fail(ctx, idx, 'strikethrough is not part of the lesson contract');
        break;
      default:
        fail(ctx, idx, `unsupported inline element "${t.type}"`);
    }
  }
  return out;
}

function inlineFromText(ctx: Ctx, text: string, idx: number): Inline[] {
  const toks = new Lexer({ gfm: true, breaks: false }).inlineTokens(text);
  return tidy(convertInline(ctx, toks, idx));
}

// ---------------------------------------------------------------------------------------------
// Block conversion
// ---------------------------------------------------------------------------------------------

function convertBlocks(ctx: Ctx, toks: Token[], baseIdx: number): LBlock[] {
  const out: LBlock[] = [];
  let off = 0;
  for (const t of toks) {
    const idx = baseIdx + off;
    off += countNl(t.raw);
    switch (t.type) {
      case 'space':
      case 'hr':
        break;
      case 'heading': {
        const h = t as Tokens.Heading;
        if (h.depth !== 3 && h.depth !== 4) {
          fail(ctx, idx, `a level-${h.depth} heading is not allowed here`);
        }
        out.push({
          idx,
          b: { t: 'h', level: h.depth as 3 | 4, c: tidy(convertInline(ctx, h.tokens, idx)) },
        });
        break;
      }
      case 'paragraph':
      case 'text': {
        const p = t as Tokens.Paragraph | Tokens.Text;
        const only = ONLY_DISPLAY.exec(p.text.trim());
        if (only) {
          out.push({ idx, b: { t: 'math', v: ctx.maths[Number(only[1])]!.tex } });
          break;
        }
        const toks2 = 'tokens' in p && p.tokens ? p.tokens : new Lexer({ gfm: true }).inlineTokens(p.text);
        const inl = dropChecksSentences(ctx, tidy(convertInline(ctx, toks2, idx)));
        if (inl && inl.length > 0) out.push({ idx, b: { t: 'p', c: inl } });
        break;
      }
      case 'list': {
        const l = t as Tokens.List;
        const items: Block[][] = [];
        let itemOff = 0;
        for (const item of l.items) {
          const blocks = convertBlocks(ctx, item.tokens, idx + itemOff).map((x) => x.b);
          itemOff += countNl(item.raw);
          if (blocks.length > 0) items.push(blocks);
        }
        if (items.length === 0) break;
        if (l.ordered) {
          const start = typeof l.start === 'number' && l.start !== 1 ? { start: l.start } : {};
          out.push({ idx, b: { t: 'ol', items, ...start } });
        } else {
          out.push({ idx, b: { t: 'ul', items } });
        }
        break;
      }
      case 'table': {
        const tb = t as Tokens.Table;
        out.push({
          idx,
          b: {
            t: 'table',
            head: tb.header.map((c) => tidy(convertInline(ctx, c.tokens, idx))),
            rows: tb.rows.map((r) => r.map((c) => tidy(convertInline(ctx, c.tokens, idx)))),
          },
        });
        break;
      }
      case 'blockquote': {
        const q = t as Tokens.Blockquote;
        const inner = convertBlocks(ctx, q.tokens, idx).map((x) => x.b);
        if (inner.length > 0) out.push({ idx, b: { t: 'quote', c: inner } });
        break;
      }
      case 'code':
        fail(ctx, idx, 'code blocks (fenced or indented) are not part of the lesson contract');
        break;
      case 'html':
        fail(ctx, idx, `raw HTML is not part of the lesson contract: ${(t as Tokens.HTML).raw.trim().slice(0, 40)}`);
        break;
      default:
        fail(ctx, idx, `unsupported block element "${t.type}"`);
    }
  }
  return out;
}

function lexBlocks(ctx: Ctx, a: number, b: number): LBlock[] {
  const text = ctx.lines.slice(a, b).join('\n');
  for (let k = a; k < b; k++) {
    if (ctx.lines[k]!.includes(DETAILS_OPEN) || ctx.lines[k]!.includes(DETAILS_CLOSE)) {
      fail(ctx, k, '<details> is only allowed in "מבדק הבנה"');
    }
  }
  const toks = new Lexer({ gfm: true, breaks: false }).lex(text);
  return convertBlocks(ctx, toks, a);
}

const bare = (xs: LBlock[]): Block[] => xs.map((x) => x.b);

/** The leading `**label**` of a paragraph, when the paragraph starts with one. */
function leadingStrong(b: Block): { text: string; rest: Inline[] } | null {
  if (b.t !== 'p') return null;
  const first = b.c[0];
  if (first?.t !== 'strong') return null;
  return { text: plain(first.c).trim(), rest: tidy(b.c.slice(1)) };
}

// ---------------------------------------------------------------------------------------------
// Section splitting
// ---------------------------------------------------------------------------------------------

interface Section {
  title: string;
  idx: number;
  a: number;
  b: number;
}

const SECTION_ORDER = [
  'מטרות',
  'ידע מקדים',
  'הסבר מלא',
  'דוגמאות פתורות',
  'תרגול מדורג',
  'פתרונות מפורטים',
  'טעויות נפוצות',
  'מבדק הבנה',
  'מקורות',
] as const;
const OPTIONAL_SECTIONS = ['מעמד השיעור'] as const;

interface Sub {
  idx: number;
  heading: string;
  a: number;
  b: number;
}

/** Splits [a, b) at its `### ` headings. `pre` is the range before the first one. */
function splitSubs(ctx: Ctx, a: number, b: number): { pre: [number, number]; subs: Sub[] } {
  const heads: number[] = [];
  for (let k = a; k < b; k++) if (/^### /.test(ctx.lines[k]!)) heads.push(k);
  const subs = heads.map((h, n) => ({
    idx: h,
    heading: ctx.lines[h]!.slice(4).trim(),
    a: h + 1,
    b: heads[n + 1] ?? b,
  }));
  return { pre: [a, heads[0] ?? b], subs };
}

// ---------------------------------------------------------------------------------------------
// Sections
// ---------------------------------------------------------------------------------------------

/** Text between a `##` heading and its first `###`; kept as a lead, never dropped. */
const leadOf = (ctx: Ctx, pre: [number, number]): Block[] => bare(lexBlocks(ctx, pre[0], pre[1]));

function parseExplanation(ctx: Ctx, s: Section): { lead: Block[]; parts: CourseLesson['explanation'] } {
  const { pre, subs } = splitSubs(ctx, s.a, s.b);
  const lead = leadOf(ctx, pre);
  if (subs.length === 0) fail(ctx, s.idx, '"הסבר מלא" has no ### parts');
  const parts = subs.map((sub, n) => {
    ctx.where.set(`explanation.${n}`, sub.idx);
    return {
      title: inlineFromText(ctx, sub.heading, sub.idx),
      body: bare(lexBlocks(ctx, sub.a, sub.b)),
    };
  });
  return { lead, parts };
}

function tagOf(ctx: Ctx, idx: number, label: string): Tag {
  const tag = TAG_BY_LABEL[label.trim()];
  if (!tag) fail(ctx, idx, `unknown tag [${label}] (expected [מקורית], [מהתוכנית] or [בגרות])`);
  return tag!;
}

/** Pulls the `**מקור:**` paragraph out of a problem and returns it as `source`. */
function takeSource(blocks: LBlock[]): { source?: Inline[]; rest: LBlock[] } {
  const at = blocks.findIndex((x) => {
    const l = leadingStrong(x.b);
    return l !== null && /^מקור:?$/.test(l.text);
  });
  if (at < 0) return { rest: blocks };
  const l = leadingStrong(blocks[at]!.b)!;
  const rest = blocks.filter((_, k) => k !== at);
  return { source: l.rest, rest };
}

const SOLUTION_MARKER = /^(פתרון|הוכחה)(\s|\.|:|$)/;

function parseExamples(ctx: Ctx, s: Section): { lead: Block[]; items: CourseLesson['examples'] } {
  const { pre, subs } = splitSubs(ctx, s.a, s.b);
  const lead = leadOf(ctx, pre);
  if (subs.length === 0) fail(ctx, s.idx, '"דוגמאות פתורות" has no examples');
  const items = subs.map((sub, n) => {
    const m = /^דוגמה (\d+) \[([^\]]*)\]: (.+)$/.exec(sub.heading);
    if (!m) fail(ctx, sub.idx, `example heading must look like "דוגמה N [תגית]: כותרת", got "${sub.heading}"`);
    const num = Number(m![1]);
    if (num !== n + 1) fail(ctx, sub.idx, `example numbered ${num}, expected ${n + 1}`);
    const tag = tagOf(ctx, sub.idx, m![2]!);
    ctx.where.set(`examples.${n}`, sub.idx);
    const blocks = lexBlocks(ctx, sub.a, sub.b);
    const at = blocks.findIndex((x) => {
      const l = leadingStrong(x.b);
      return l !== null && SOLUTION_MARKER.test(l.text);
    });
    let problem = blocks;
    let solution: LBlock[] = [];
    if (at >= 0) {
      problem = blocks.slice(0, at);
      solution = blocks.slice(at);
      const first = solution[0]!;
      const l = leadingStrong(first.b)!;
      // a bare "**פתרון.**" is the UI's own label; "**פתרון ד.**", "**הוכחה.**" carry meaning and stay
      if (/^פתרון\.$/.test(l.text)) {
        solution =
          l.rest.length > 0 ? [{ idx: first.idx, b: { t: 'p', c: l.rest } }, ...solution.slice(1)] : solution.slice(1);
      }
    } else {
      ctx.stats.examplesWithoutMarker.push(num);
    }
    const { source, rest } = takeSource(problem);
    return {
      n: num,
      tag,
      title: inlineFromText(ctx, m![3]!, sub.idx),
      ...(source ? { source } : {}),
      problem: bare(rest),
      solution: bare(solution),
    };
  });
  return { lead, items };
}

const LEVEL_LETTER: Record<string, 'a' | 'b' | 'c'> = { 'א': 'a', 'ב': 'b', 'ג': 'c' };

interface RawItem {
  key: string;
  tag: Tag;
  idx: number;
  source?: Inline[];
  problem: Block[];
}

function parsePractice(
  ctx: Ctx,
  s: Section,
): { lead: Block[]; levels: { level: 'a' | 'b' | 'c'; idx: number; title: Inline[]; lead: Block[]; items: RawItem[] }[] } {
  const { pre, subs } = splitSubs(ctx, s.a, s.b);
  const lead = leadOf(ctx, pre);
  const seen = new Set<string>();
  const levels = subs.map((sub, n) => {
    const m = /^רמה ([אבג])(?:: (.*))?$/.exec(sub.heading);
    if (!m) fail(ctx, sub.idx, `practice level heading must look like "רמה א: ...", got "${sub.heading}"`);
    const letter = m![1]!;
    ctx.where.set(`practice.${n}`, sub.idx);
    const blocks = lexBlocks(ctx, sub.a, sub.b);
    const items: RawItem[] = [];
    const levelLead: Block[] = [];
    let curItem: { key: string; tag: Tag; idx: number; blocks: LBlock[] } | null = null;
    const flush = () => {
      if (!curItem) return;
      const { source, rest } = takeSource(curItem.blocks);
      items.push({
        key: curItem.key,
        tag: curItem.tag,
        idx: curItem.idx,
        ...(source ? { source } : {}),
        problem: bare(rest),
      });
    };
    for (const x of blocks) {
      const l = leadingStrong(x.b);
      const label = l ? /^([אבג]\d+)(?: \[([^\]]*)\])?\.?$/.exec(l.text) : null;
      if (l && /^[אבג]\d/.test(l.text)) {
        if (!label) fail(ctx, x.idx, `malformed practice item label "${l.text}"`);
        if (label![2] === undefined) {
          fail(ctx, x.idx, `practice item ${label![1]} has no tag (expected [מקורית], [מהתוכנית] or [בגרות])`);
        }
        flush();
        const key = label![1]!;
        if (key[0] !== letter) fail(ctx, x.idx, `item ${key} sits under level ${letter}`);
        if (seen.has(key)) fail(ctx, x.idx, `duplicate practice item ${key}`);
        seen.add(key);
        const tag = tagOf(ctx, x.idx, label![2]!);
        const first: LBlock[] = l.rest.length > 0 ? [{ idx: x.idx, b: { t: 'p', c: l.rest } }] : [];
        curItem = { key, tag, idx: x.idx, blocks: first };
      } else if (curItem) {
        curItem.blocks.push(x);
      } else {
        levelLead.push(x.b);
      }
    }
    flush();
    if (items.length === 0) fail(ctx, sub.idx, `practice level ${letter} has no items`);
    return {
      level: LEVEL_LETTER[letter]!,
      idx: sub.idx,
      title: m![2] ? inlineFromText(ctx, m![2], sub.idx) : [],
      lead: levelLead,
      items,
    };
  });
  return { lead, levels };
}

interface RawSolution {
  blocks: Block[];
  citation?: string;
  idx: number;
}

function parseSolutions(ctx: Ctx, s: Section): { lead: Block[]; map: Map<string, RawSolution> } {
  const { pre, subs } = splitSubs(ctx, s.a, s.b);
  const lead = leadOf(ctx, pre);
  const out = new Map<string, RawSolution>();
  const add = (key: string, sol: RawSolution) => {
    if (out.has(key)) fail(ctx, sol.idx, `more than one solution for ${key}`);
    out.set(key, sol);
  };
  for (const sub of subs) {
    const single = /^פתרון ([אבג]\d+)(?: \((.+)\))?$/.exec(sub.heading);
    if (single) {
      const blocks = bare(lexBlocks(ctx, sub.a, sub.b));
      add(single[1]!, {
        blocks,
        idx: sub.idx,
        ...(single[2] ? { citation: restoreMath(ctx, single[2]) } : {}),
      });
      continue;
    }
    if (/^(?:פתרונות )?רמה [אבג](?:: .*)?$/.test(sub.heading)) {
      // one block per level: each solution starts at a "**א1.**" paragraph
      let curKey: string | null = null;
      let curBlocks: Block[] = [];
      let curIdx = sub.idx;
      const flush = () => {
        if (curKey) add(curKey, { blocks: curBlocks, idx: curIdx });
      };
      for (const x of lexBlocks(ctx, sub.a, sub.b)) {
        const l = leadingStrong(x.b);
        const label = l ? /^([אבג]\d+)\.?$/.exec(l.text) : null;
        if (label) {
          flush();
          curKey = label[1]!;
          curIdx = x.idx;
          curBlocks = l!.rest.length > 0 ? [{ t: 'p', c: l!.rest }] : [];
        } else if (curKey) {
          curBlocks.push(x.b);
        } else {
          fail(ctx, x.idx, 'text before the first solution of the level');
        }
      }
      flush();
      continue;
    }
    fail(ctx, sub.idx, `solution heading must look like "פתרון א1" or "פתרונות רמה א", got "${sub.heading}"`);
  }
  return { lead, map: out };
}

function parseMistakes(ctx: Ctx, s: Section): Block[][] {
  const blocks = bare(lexBlocks(ctx, s.a, s.b));
  const first = blocks[0];
  if (blocks.length !== 1 || first?.t !== 'ol') {
    fail(ctx, s.idx, '"טעויות נפוצות" must be exactly one numbered list');
  }
  return (first as Extract<Block, { t: 'ol' }>).items;
}

const ANSWERS_LABEL = /^תשובות\.?:?$/;
const QUESTION_LABEL = /^(?:שאלה )?(\d+)\.$/;

interface Q {
  n: number;
  idx: number;
  blocks: Block[];
}

/** Questions (or answers) out of a run of blocks: `**N.**` / `**שאלה N.**` paragraphs, or lists. */
function extractQs(blocks: LBlock[]): { lead: LBlock[]; qs: Q[] } {
  const lead: LBlock[] = [];
  const qs: Q[] = [];
  let cur: Q | null = null;
  for (const x of blocks) {
    const l = leadingStrong(x.b);
    const label = l ? QUESTION_LABEL.exec(l.text) : null;
    if (label && l) {
      cur = { n: Number(label[1]), idx: x.idx, blocks: l.rest.length > 0 ? [{ t: 'p', c: l.rest }] : [] };
      qs.push(cur);
    } else if (cur) {
      cur.blocks.push(x.b);
    } else if (x.b.t === 'ol') {
      const start = x.b.start ?? 1;
      x.b.items.forEach((it, k) => qs.push({ n: start + k, idx: x.idx, blocks: it }));
    } else {
      lead.push(x);
    }
  }
  return { lead, qs };
}

const isAnswersLabel = (b: Block): boolean => {
  if (b.t === 'h') return ANSWERS_LABEL.test(plain(b.c).trim());
  const l = leadingStrong(b);
  return l !== null && ANSWERS_LABEL.test(l.text) && l.rest.length === 0;
};

function parseSelfCheck(ctx: Ctx, s: Section): { lead: Block[]; items: CourseLesson['selfCheck'] } {
  // <details> / <summary> are the only HTML the plans use; the UI supplies its own toggle and label
  interface Seg {
    kind: 'md' | 'det';
    a: number;
    b: number;
  }
  const segs: Seg[] = [];
  let from = s.a;
  let open = -1;
  for (let k = s.a; k < s.b; k++) {
    const line = ctx.lines[k]!.replace(/<summary>[^<]*<\/summary>/g, '').trim();
    if (line === '<details>') {
      if (open >= 0) fail(ctx, k, 'nested <details>');
      segs.push({ kind: 'md', a: from, b: k });
      open = k;
      from = k + 1;
      ctx.lines[k] = '';
    } else if (line === '</details>') {
      if (open < 0) fail(ctx, k, '</details> without <details>');
      segs.push({ kind: 'det', a: from, b: k });
      open = -1;
      from = k + 1;
      ctx.lines[k] = '';
    } else if (/<\/?(details|summary)/.test(line)) {
      fail(ctx, k, `unsupported <details> markup: ${line.slice(0, 40)}`);
    } else if (ctx.lines[k]!.includes('<summary>')) {
      ctx.lines[k] = line;
    }
  }
  if (open >= 0) fail(ctx, open, '<details> is never closed');
  segs.push({ kind: 'md', a: from, b: s.b });
  const parts = segs.map((g) => ({ kind: g.kind, blocks: lexBlocks(ctx, g.a, g.b), at: g.a }));
  const dets = parts.filter((g) => g.kind === 'det');

  const labelAt = parts.findIndex((g) => g.kind === 'md' && g.blocks.some((x) => isAnswersLabel(x.b)));
  let lead: LBlock[] = [];
  const out: CourseLesson['selfCheck'] = [];
  const push = (q: Q, answer: Block[]) => {
    ctx.where.set(`selfCheck.${out.length}`, q.idx);
    out.push({ n: q.n, question: q.blocks, answer });
  };

  if (labelAt >= 0) {
    // questions, then an "answers" label, then the answers
    const before: LBlock[] = [];
    const after: LBlock[] = [];
    parts.forEach((g, gi) => {
      if (g.kind !== 'md') {
        fail(ctx, g.at, '<details> mixed with an answers label');
      } else if (gi < labelAt) before.push(...g.blocks);
      else if (gi > labelAt) after.push(...g.blocks);
      else {
        const k = g.blocks.findIndex((x) => isAnswersLabel(x.b));
        before.push(...g.blocks.slice(0, k));
        after.push(...g.blocks.slice(k + 1));
      }
    });
    const q = extractQs(before);
    const a = extractQs(after);
    lead = q.lead;
    if (a.lead.length > 0) fail(ctx, a.lead[0]!.idx, 'unexpected text between the self-check answers');
    if (q.qs.length !== a.qs.length) {
      fail(ctx, s.idx, `${q.qs.length} self-check questions but ${a.qs.length} answers`);
    }
    q.qs.forEach((x, k) => push(x, a.qs[k]!.blocks));
    return { lead: bare(lead), items: out };
  }
  if (dets.length === 0) fail(ctx, s.idx, '"מבדק הבנה" has no answers (<details>, "### תשובות" or "**תשובות.**")');

  const mdParts = parts.filter((g) => g.kind === 'md');
  const allQ = extractQs(mdParts.flatMap((g) => g.blocks));
  lead = allQ.lead;
  if (dets.length === allQ.qs.length) {
    // one <details> per question, right after it
    let k = 0;
    parts.forEach((g, gi) => {
      if (g.kind !== 'det') return;
      const prev = parts[gi - 1];
      const here = prev && prev.kind === 'md' ? extractQs(prev.blocks) : null;
      if (!here || here.qs.length !== 1) fail(ctx, g.at, 'each <details> answer must follow exactly one question');
      push(allQ.qs[k++]!, bare(g.blocks));
    });
    const tail = parts[parts.length - 1]!;
    if (tail.kind === 'md' && tail.blocks.length > 0) fail(ctx, tail.blocks[0]!.idx, 'unexpected text after the last self-check answer');
    return { lead: bare(lead), items: out };
  }
  if (dets.length === 1) {
    // all questions, then one <details> holding all the answers
    const a = extractQs(dets[0]!.blocks);
    if (a.lead.length > 0) fail(ctx, a.lead[0]!.idx, 'unexpected text in the self-check answers');
    if (a.qs.length !== allQ.qs.length) {
      fail(ctx, dets[0]!.at, `${allQ.qs.length} self-check questions but ${a.qs.length} answers`);
    }
    allQ.qs.forEach((x, k) => push(x, a.qs[k]!.blocks));
    return { lead: bare(lead), items: out };
  }
  return fail(ctx, s.idx, `${allQ.qs.length} self-check questions but ${dets.length} <details> answers`);
}

function parseSources(ctx: Ctx, s: Section): { sources: Block[]; notes: Block[] } {
  const blocks = lexBlocks(ctx, s.a, s.b);
  const at = blocks.findIndex((x) => {
    const l = leadingStrong(x.b);
    return l !== null && l.text.startsWith('הערות ⚠');
  });
  if (at < 0) return { sources: bare(blocks), notes: [] };
  return { sources: bare(blocks.slice(0, at)), notes: bare(blocks.slice(at)) };
}

// ---------------------------------------------------------------------------------------------
// Header (title, meta table, disclaimer)
// ---------------------------------------------------------------------------------------------

const META_LABELS: Record<string, 'topic' | 'syllabusItems' | 'prerequisitesLine' | 'minutes' | 'status' | 'number'> = {
  'מספר השיעור': 'number',
  'נושא': 'topic',
  'סעיפי התוכנית': 'syllabusItems',
  'ידע מקדים': 'prerequisitesLine',
  'זמן משוער': 'minutes',
  'סטטוס': 'status',
};

function parseHeader(ctx: Ctx, a: number, b: number, id: string) {
  const blocks = lexBlocks(ctx, a, b);
  const table = blocks[0];
  if (!table || table.b.t !== 'table') fail(ctx, a, 'the title must be followed by the header table');
  const t = (table!.b as Extract<Block, { t: 'table' }>);
  const meta: Partial<Record<'topic' | 'syllabusItems' | 'prerequisitesLine' | 'minutes' | 'status', Inline[]>> = {};
  let numberOk = false;
  for (const row of t.rows) {
    const label = plain(row[0] ?? []).trim();
    const key = META_LABELS[label];
    if (!key) fail(ctx, table!.idx, `unknown header row "${label}"`);
    const value = row[1] ?? [];
    if (key === 'number') {
      numberOk = plain(value).includes(id);
    } else {
      meta[key!] = value;
    }
  }
  if (!numberOk) fail(ctx, table!.idx, `the "מספר השיעור" row does not mention ${id}`);
  for (const k of ['topic', 'syllabusItems', 'prerequisitesLine', 'minutes'] as const) {
    if (!meta[k]) fail(ctx, table!.idx, `the header table has no row for ${k}`);
  }
  return { meta, disclaimer: bare(blocks.slice(1)) };
}

// ---------------------------------------------------------------------------------------------
// Entry point
// ---------------------------------------------------------------------------------------------

/** `file` is the path used in error messages; its base name (without `.md`) is the lesson id. */
export function parseLessonPlanWithStats(rawSource: string, file: string): ParseResult {
  const src = normalizeSource(rawSource);
  const base = file.split('/').pop()!.replace(/\.md(\?.*)?$/, '');
  const prot = protect(src, file);
  const ctx: Ctx = {
    file,
    lines: prot.lines,
    lineMap: prot.lineMap,
    maths: prot.maths,
    where: new Map(),
    stats: { checksSentencesDropped: 0, displaySplits: prot.displaySplits, examplesWithoutMarker: [] },
  };

  // title
  const titleIdx = ctx.lines.findIndex((l) => l.trim() !== '');
  const tm = /^# שיעור (\d{2}): (.+)$/.exec(ctx.lines[titleIdx] ?? '');
  if (!tm) fail(ctx, Math.max(titleIdx, 0), 'the first line must be "# שיעור NN: כותרת"');
  if (!new RegExp(`^(?:[0-9]{3}-)?${tm![1]}-`).test(base)) {
    fail(ctx, titleIdx, `lesson number ${tm![1]} does not match the file name ${base}`);
  }
  const number = Number(tm![1]);
  const title = inlineFromText(ctx, tm![2]!.trim(), titleIdx);

  // sections
  const heads: number[] = [];
  ctx.lines.forEach((l, k) => {
    if (/^# /.test(l) && k !== titleIdx) fail(ctx, k, 'a second "# " title');
    if (/^## /.test(l)) heads.push(k);
  });
  const sections = new Map<string, Section>();
  heads.forEach((h, n) => {
    const name = ctx.lines[h]!.slice(3).trim();
    const known = (SECTION_ORDER as readonly string[]).includes(name) || (OPTIONAL_SECTIONS as readonly string[]).includes(name);
    if (!known) fail(ctx, h, `unknown section "## ${name}"`);
    if (sections.has(name)) fail(ctx, h, `duplicate section "## ${name}"`);
    sections.set(name, { title: name, idx: h, a: h + 1, b: heads[n + 1] ?? ctx.lines.length });
  });
  for (const name of SECTION_ORDER) {
    if (!sections.has(name)) fail(ctx, ctx.lines.length - 1, `missing section "## ${name}"`);
  }
  const sec = (name: string) => sections.get(name)!;
  for (const name of ['מטרות', 'ידע מקדים', 'דוגמאות פתורות', 'תרגול מדורג', 'פתרונות מפורטים', 'טעויות נפוצות', 'מבדק הבנה', 'מקורות']) {
    ctx.where.set(
      { 'מטרות': 'goals', 'ידע מקדים': 'prerequisites', 'דוגמאות פתורות': 'examples', 'תרגול מדורג': 'practice', 'פתרונות מפורטים': 'practice', 'טעויות נפוצות': 'mistakes', 'מבדק הבנה': 'selfCheck', 'מקורות': 'sources' }[name]!,
      sec(name).idx,
    );
  }
  ctx.where.set('explanation', sec('הסבר מלא').idx);
  ctx.where.set('notes', sec('מקורות').idx);

  const { meta, disclaimer } = parseHeader(ctx, titleIdx + 1, heads[0] ?? ctx.lines.length, base);
  const status = sections.get('מעמד השיעור');
  const enrichmentStatus = status ? bare(lexBlocks(ctx, status.a, status.b)) : undefined;

  const explanation = parseExplanation(ctx, sec('הסבר מלא'));
  const examplesP = parseExamples(ctx, sec('דוגמאות פתורות'));
  const examples = examplesP.items;
  const practiceP = parsePractice(ctx, sec('תרגול מדורג'));
  const levels = practiceP.levels;
  const solutionsP = parseSolutions(ctx, sec('פתרונות מפורטים'));
  const solutions = solutionsP.map;
  const selfCheck = parseSelfCheck(ctx, sec('מבדק הבנה'));
  const opt = <K extends string>(k: K, v: Block[]) => (v.length > 0 ? { [k]: v } : {}) as Partial<Record<K, Block[]>>;
  const used = new Set<string>();
  const practice = levels.map((lv, li) => ({
    level: lv.level,
    title: lv.title,
    ...opt('lead', lv.lead),
    items: lv.items.map((it, ii) => {
      const sol = solutions.get(it.key);
      if (!sol) fail(ctx, it.idx, `practice item ${it.key} has no solution in "פתרונות מפורטים"`);
      used.add(it.key);
      ctx.where.set(`practice.${li}.items.${ii}`, it.idx);
      return {
        key: it.key,
        tag: it.tag,
        ...(it.source ? { source: it.source } : {}),
        problem: it.problem,
        solution: sol!.blocks,
        ...(sol!.citation ? { citation: sol!.citation } : {}),
      };
    }),
  }));
  for (const [key, sol] of solutions) {
    if (!used.has(key)) fail(ctx, sol.idx, `solution ${key} has no practice item`);
  }

  const { sources, notes } = parseSources(ctx, sec('מקורות'));
  const lesson = {
    id: base,
    number,
    title,
    meta,
    disclaimer,
    ...(enrichmentStatus ? { enrichmentStatus } : {}),
    goals: bare(lexBlocks(ctx, sec('מטרות').a, sec('מטרות').b)),
    prerequisites: bare(lexBlocks(ctx, sec('ידע מקדים').a, sec('ידע מקדים').b)),
    ...opt('explanationLead', explanation.lead),
    explanation: explanation.parts,
    ...opt('examplesLead', examplesP.lead),
    examples,
    ...opt('practiceLead', practiceP.lead),
    practice,
    ...opt('solutionsLead', solutionsP.lead),
    mistakes: parseMistakes(ctx, sec('טעויות נפוצות')),
    ...opt('selfCheckLead', selfCheck.lead),
    selfCheck: selfCheck.items,
    sources,
    notes,
  };

  const json = JSON.stringify(lesson);
  if (json.includes(CHECKS_MARK) || /checks\//.test(json)) {
    fail(ctx, sec('מקורות').idx, 'a reference to a repo-internal checks/ file survived parsing');
  }
  if (/[-]/.test(json)) {
    fail(ctx, 0, 'internal placeholder leaked into the output (a formula outside a supported place)');
  }

  const parsed = CourseLessonSchema.safeParse(lesson);
  if (!parsed.success) {
    const issue = parsed.error.issues[0]!;
    const path = issue.path.map(String);
    let idx = 0;
    for (let k = path.length; k > 0; k--) {
      const hit = ctx.where.get(path.slice(0, k).join('.'));
      if (hit !== undefined) {
        idx = hit;
        break;
      }
    }
    fail(ctx, idx, `${path.join('.') || 'lesson'}: ${issue.message}`);
  }
  return { lesson: parsed.data!, stats: ctx.stats };
}

export function parseLessonPlan(source: string, file: string): CourseLesson {
  return parseLessonPlanWithStats(source, file).lesson;
}
