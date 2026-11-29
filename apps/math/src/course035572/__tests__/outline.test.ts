import { describe, expect, it } from 'vitest';
import courseMap from '../../../curriculum/035572/00-course-map.md?raw';
import { COURSE, LESSONS, ORDERS, TOPICS, lessonById, lessonsOfTopic, type TopicId } from '../outline';
import { PUBLISHED_LOADERS } from '../index';

// The outline is typed by hand; the course map is the source. This test is the guard.

const TOPIC_OF_HEADING: Record<string, TopicId> = { '1': 'vectors', '2': 'analytic', '3': 'calculus', '4': 'complex' };
const lines = courseMap.split('\n');

interface MapRow {
  number: number;
  id: string;
  title: string;
  topic: TopicId;
  requiresNumbers: number[];
}

function mapRows(): MapRow[] {
  const rows: MapRow[] = [];
  let topic: TopicId | null = null;
  for (const line of lines) {
    const h = /^### נושא (\d):/.exec(line);
    if (h) {
      topic = TOPIC_OF_HEADING[h[1]!]!;
      continue;
    }
    if (/^#{1,2} /.test(line)) topic = null;
    const m = /^\| (\d{2}) \| `([^`]+)` \| ([^|]+) \| ([^|]*) \| ([^|]*) \|/.exec(line);
    if (m && topic) {
      const deps = m[5]!.split(';')[0]!.trim();
      const requiresNumbers = (deps.match(/\b\d\d\b/g) ?? []).map(Number).filter(() => !/^ידע/.test(deps));
      rows.push({ number: Number(m[1]), id: m[2]!, title: m[3]!.trim(), topic, requiresNumbers });
    }
  }
  return rows;
}

function mapOptional(): Set<number> {
  const line = lines.find((l) => /^\s*class [L0-9,]+ optional;/.test(l));
  if (!line) throw new Error('the map has no "class ... optional" line');
  return new Set([...line.matchAll(/L(\d\d)/g)].map((x) => Number(x[1])));
}

function mapEdges(): Array<[number, number]> {
  const start = lines.findIndex((l) => l.startsWith('```mermaid'));
  const end = lines.findIndex((l, i) => i > start && l.startsWith('```'));
  const edges: Array<[number, number]> = [];
  for (const l of lines.slice(start, end)) {
    const m = /L(\d\d)(?:\["[^"]*"\])? --> L(\d\d)/.exec(l);
    if (m) edges.push([Number(m[1]), Number(m[2])]);
  }
  return edges;
}

function mapHours(): Record<TopicId, number> {
  const out: Partial<Record<TopicId, number>> = {};
  for (const l of lines) {
    const m = /^### (\d)\. .*\((\d+) שעות/.exec(l);
    if (m) out[TOPIC_OF_HEADING[m[1]!]!] = Number(m[2]);
  }
  return out as Record<TopicId, number>;
}

describe('outline against 00-course-map.md', () => {
  const rows = mapRows();
  const optional = mapOptional();

  it('has 53 lessons, 49 required and 4 optional', () => {
    expect(rows).toHaveLength(53);
    expect(LESSONS).toHaveLength(53);
    expect(LESSONS.filter((l) => !l.optional)).toHaveLength(49);
    expect(LESSONS.filter((l) => l.optional)).toHaveLength(4);
  });

  it('matches every row of section ג: id, number, topic, title, optional flag, requires', () => {
    for (const row of rows) {
      const l = LESSONS.find((x) => x.number === row.number);
      expect(l, `lesson ${row.number}`).toBeDefined();
      expect(l!.id).toBe(row.id);
      expect(l!.topic).toBe(row.topic);
      expect(l!.title).toBe(row.title);
      expect(l!.optional).toBe(optional.has(row.number));
      const requires = row.requiresNumbers.map((n) => rows.find((r) => r.number === n)!.id);
      expect([...l!.requires].sort()).toEqual([...requires].sort());
    }
  });

  it('numbers are 1..53 in order and ids start with the number', () => {
    expect(LESSONS.map((l) => l.number)).toEqual(Array.from({ length: 53 }, (_, i) => i + 1));
    for (const l of LESSONS) expect(l.id.startsWith(String(l.number).padStart(2, '0') + '-')).toBe(true);
  });

  it('has the four optional lessons 15, 28, 44 and 53', () => {
    expect(LESSONS.filter((l) => l.optional).map((l) => l.number)).toEqual([15, 28, 44, 53]);
    expect([...optional].sort((a, b) => a - b)).toEqual([15, 28, 44, 53]);
  });

  // The section ד graph is a reduced drawing of the section ג table: every graph edge is an
  // outline edge, and every outline edge is a graph edge or a path of graph edges.
  const KNOWN_UNDRAWN: string[] = [];

  it('has every graph edge in the outline, and every outline edge in the graph (directly or by a path)', () => {
    const edges = mapEdges();
    const own = new Set<string>();
    for (const l of LESSONS) for (const r of l.requires) own.add(`${lessonById(r)!.number}>${l.number}`);
    for (const [a, b] of edges) expect(own.has(`${a}>${b}`), `graph edge ${a}>${b} is not in the outline`).toBe(true);
    const next = new Map<number, number[]>();
    for (const [a, b] of edges) next.set(a, [...(next.get(a) ?? []), b]);
    const reaches = (a: number, b: number): boolean => (next.get(a) ?? []).some((n) => n === b || reaches(n, b));
    const undrawn = [...own].filter((e) => {
      const [a, b] = e.split('>').map(Number) as [number, number];
      return !reaches(a, b);
    });
    expect(undrawn.sort()).toEqual(KNOWN_UNDRAWN);
  });

  it('only requires earlier, existing lessons', () => {
    for (const l of LESSONS) {
      for (const r of l.requires) {
        const dep = lessonById(r);
        expect(dep, `${l.id} requires unknown ${r}`).toBeDefined();
        expect(dep!.number).toBeLessThan(l.number);
      }
    }
  });

  it('has topic hours 50 / 40 / 40 / 20, equal to the map', () => {
    expect(TOPICS.map((t) => t.hours)).toEqual([50, 40, 40, 20]);
    const hours = mapHours();
    for (const t of TOPICS) expect(t.hours).toBe(hours[t.id]);
  });

  it('covers lessons 1..53 with the topic ranges, without gaps', () => {
    expect(TOPICS.map((t) => [t.first, t.last])).toEqual([
      [1, 15],
      [16, 28],
      [29, 44],
      [45, 53],
    ]);
    for (const t of TOPICS) {
      const mine = lessonsOfTopic(t.id).map((l) => l.number);
      expect(mine[0]).toBe(t.first);
      expect(mine[mine.length - 1]).toBe(t.last);
      expect(mine).toHaveLength(t.last - t.first + 1);
    }
  });

  it('has the two topic orders', () => {
    expect(ORDERS.curriculum).toEqual(['vectors', 'analytic', 'calculus', 'complex']);
    expect(ORDERS.layout).toEqual(['analytic', 'calculus', 'vectors', 'complex']);
  });

  it('keeps ids unique and apart from the six existing Math lessons', () => {
    const ids = LESSONS.map((l) => l.id);
    expect(new Set(ids).size).toBe(53);
    const existing = Object.keys(import.meta.glob('../../content/lessons/*.yaml')).map(
      (p) => p.split('/').pop()!.replace(/\.yaml$/, ''),
    );
    expect(existing.length).toBeGreaterThan(0);
    for (const id of ids) expect(existing).not.toContain(id);
  });

  it('publishes 01 to 03, each a real lesson, with a production loader for each', () => {
    expect(COURSE.published).toEqual(['01-vectors-intro', '02-linear-combination', '03-linear-dependence']);
    for (const id of COURSE.published) expect(lessonById(id), id).toBeDefined();
    expect(Object.keys(PUBLISHED_LOADERS).sort()).toEqual([...COURSE.published].sort());
    expect(COURSE.id).toBe('035572');
  });
});

describe('outline against the lesson plans', () => {
  const plans = import.meta.glob('../../../curriculum/035572/lessons/*.md', { query: '?raw', import: 'default', eager: true });
  it('has a plan file for every lesson id, and no extra file', () => {
    const files = Object.keys(plans).map((p) => p.split('/').pop()!.replace(/\.md$/, '')).sort();
    expect(files).toEqual(LESSONS.map((l) => l.id).sort());
  });
});
