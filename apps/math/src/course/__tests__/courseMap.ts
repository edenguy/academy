import { describe, expect, it } from 'vitest';
import type { CourseCore, CourseDetail } from '../types';

// Shared guard of a course outline against its course map (MATH_035572_LLD.md 19.8). The map is
// the source; `core` and `detail` are typed by hand. Each course's outline.test.ts calls
// `checkOutlineAgainstMap` and adds its own literal facts.

export interface MapRow {
  number: number;
  id: string;
  title: string;
  /** Topic index from the heading `### נושא N:`, 1-based. */
  topicIndex: number;
  requiresNumbers: number[];
}

const linesOf = (mapText: string) => mapText.split('\n');

export function mapRows(mapText: string): MapRow[] {
  const rows: MapRow[] = [];
  let topicIndex = 0;
  for (const line of linesOf(mapText)) {
    const h = /^### נושא (\d+):/.exec(line);
    if (h) {
      topicIndex = Number(h[1]);
      continue;
    }
    if (/^#{1,2} /.test(line)) topicIndex = 0;
    const m = /^\| (\d{2}) \| `([^`]+)` \| ([^|]+) \| ([^|]*) \| ([^|]*) \|/.exec(line);
    if (m && topicIndex) {
      const deps = m[5]!.split(';')[0]!.trim();
      const requiresNumbers = (deps.match(/\b\d\d\b/g) ?? []).map(Number).filter(() => !/^ידע/.test(deps));
      rows.push({ number: Number(m[1]), id: m[2]!, title: m[3]!.trim(), topicIndex, requiresNumbers });
    }
  }
  return rows;
}

/** Numbers named on the `class ... optional;` line. No such line: no optional lesson. */
export function mapOptional(mapText: string): Set<number> {
  const line = linesOf(mapText).find((l) => /^\s*class [L0-9,]+ optional;/.test(l));
  if (!line) return new Set();
  return new Set([...line.matchAll(/L(\d\d)/g)].map((x) => Number(x[1])));
}

export function mapEdges(mapText: string): Array<[number, number]> {
  const lines = linesOf(mapText);
  const start = lines.findIndex((l) => l.startsWith('```mermaid'));
  if (start < 0) return [];
  const end = lines.findIndex((l, i) => i > start && l.startsWith('```'));
  const edges: Array<[number, number]> = [];
  for (const l of lines.slice(start, end)) {
    const m = /L(\d\d)(?:\["[^"]*"\])? --> L(\d\d)/.exec(l);
    if (m) edges.push([Number(m[1]), Number(m[2])]);
  }
  return edges;
}

/** Hours per topic index (1-based), from `### N. ... (H שעות`. No hours in the map: empty. */
export function mapHours(mapText: string): Record<number, number> {
  const out: Record<number, number> = {};
  for (const l of linesOf(mapText)) {
    const m = /^### (\d+)\. .*\((\d+) שעות/.exec(l);
    if (m) out[Number(m[1])] = Number(m[2]);
  }
  return out;
}

const SIX_YAML = Object.keys(import.meta.glob('../../content/lessons/*.yaml')).map((p) =>
  p.split('/').pop()!.replace(/\.yaml$/, ''),
);

export interface OutlineCheck {
  core: CourseCore;
  detail: CourseDetail;
  mapText: string;
  /** File names (without `.md`) of the course's lesson plans. */
  planFiles: string[];
  /** Outline edges that the map's graph does not draw, as `"a>b"` lesson numbers. */
  knownUndrawn: string[];
  /** True while the course has no plan files yet: then none may exist outside the outline. */
  plansPending?: boolean;
}

/** Registers the shared assertions for one course. */
export function checkOutlineAgainstMap({ core, detail, mapText, planFiles, knownUndrawn, plansPending }: OutlineCheck): void {
  const rows = mapRows(mapText);
  const optional = mapOptional(mapText);
  const byId = new Map(core.lessons.map((l) => [l.id, l]));

  describe(`course ${core.code} against its map`, () => {
    it('has one outline lesson for every map row, and no more', () => {
      expect(rows.length).toBeGreaterThan(0);
      expect(core.lessons).toHaveLength(rows.length);
      expect(Object.keys(detail.titles)).toHaveLength(rows.length);
    });

    it('matches every row: id, number, topic, title, optional flag, requires', () => {
      for (const row of rows) {
        const l = core.lessons.find((x) => x.number === row.number);
        expect(l, `lesson ${row.number}`).toBeDefined();
        expect(l!.id).toBe(row.id);
        expect(l!.topic).toBe(core.topics[row.topicIndex - 1]);
        expect(detail.titles[l!.id]).toBe(row.title);
        expect(l!.optional).toBe(optional.has(row.number));
        const requires = row.requiresNumbers.map((n) => rows.find((r) => r.number === n)!.id);
        expect([...(detail.requires[l!.id] ?? [])].sort()).toEqual([...requires].sort());
      }
    });

    it('numbers run 1..n in order, and every id carries its number', () => {
      expect(core.lessons.map((l) => l.number)).toEqual(Array.from({ length: rows.length }, (_, i) => i + 1));
      for (const l of core.lessons) {
        expect(l.id.replace(/^[0-9]{3}-/, '').startsWith(String(l.number).padStart(2, '0') + '-')).toBe(true);
      }
    });

    it('has the optional lessons of the map and no others', () => {
      expect(core.lessons.filter((l) => l.optional).map((l) => l.number)).toEqual([...optional].sort((a, b) => a - b));
    });

    // The graph is a reduced drawing of the table: every graph edge is an outline edge, and every
    // outline edge is a graph edge or a path of graph edges.
    it('has every graph edge in the outline, and every outline edge in the graph (directly or by a path)', () => {
      const edges = mapEdges(mapText);
      const own = new Set<string>();
      for (const l of core.lessons) for (const r of detail.requires[l.id] ?? []) own.add(`${byId.get(r)!.number}>${l.number}`);
      for (const [a, b] of edges) expect(own.has(`${a}>${b}`), `graph edge ${a}>${b} is not in the outline`).toBe(true);
      if (edges.length === 0) return;
      const next = new Map<number, number[]>();
      for (const [a, b] of edges) next.set(a, [...(next.get(a) ?? []), b]);
      const reaches = (a: number, b: number): boolean => (next.get(a) ?? []).some((n) => n === b || reaches(n, b));
      const undrawn = [...own].filter((e) => {
        const [a, b] = e.split('>').map(Number) as [number, number];
        return !reaches(a, b);
      });
      expect(undrawn.sort()).toEqual(knownUndrawn);
    });

    it('only requires earlier, existing lessons', () => {
      for (const l of core.lessons) {
        for (const r of detail.requires[l.id] ?? []) {
          const dep = byId.get(r);
          expect(dep, `${l.id} requires unknown ${r}`).toBeDefined();
          expect(dep!.number).toBeLessThan(l.number);
        }
      }
    });

    it('has topic hours equal to the map (none on either side is fine)', () => {
      const hours = mapHours(mapText);
      core.topics.forEach((t, i) => expect(detail.topics[t]!.hours, t).toBe(hours[i + 1]));
    });

    it('covers the lessons with the topic ranges, without gaps, in curriculum order', () => {
      let expectedFirst = 1;
      for (const t of core.topics) {
        const mine = core.lessons.filter((l) => l.topic === t).map((l) => l.number);
        expect(mine.length, t).toBeGreaterThan(0);
        expect(detail.topics[t]!.first).toBe(mine[0]);
        expect(detail.topics[t]!.last).toBe(mine[mine.length - 1]);
        expect(mine[0]).toBe(expectedFirst);
        expect(mine).toHaveLength(mine[mine.length - 1]! - mine[0]! + 1);
        expectedFirst = mine[mine.length - 1]! + 1;
      }
      expect(expectedFirst - 1).toBe(core.lessons.length);
    });

    it('has a curriculum order of the topics, and a layout order only as a permutation of them', () => {
      expect([...core.orders.curriculum]).toEqual([...core.topics]);
      if (core.orders.layout) expect([...core.orders.layout].sort()).toEqual([...core.topics].sort());
    });

    it('keeps ids unique and apart from the six existing Math lessons', () => {
      const ids = core.lessons.map((l) => l.id);
      expect(new Set(ids).size).toBe(ids.length);
      expect(SIX_YAML.length).toBeGreaterThan(0);
      for (const id of ids) expect(SIX_YAML).not.toContain(id);
    });

    it('has a plan file for every lesson id, and no extra file', () => {
      if (plansPending) {
        for (const f of planFiles) expect(byId.has(f), `plan ${f} is not in the outline`).toBe(true);
        return;
      }
      expect([...planFiles].sort()).toEqual(core.lessons.map((l) => l.id).sort());
    });

    it('publishes real lessons: published = loader keys = title keys, and the titles agree', () => {
      for (const id of core.published) expect(byId.has(id), id).toBe(true);
      expect(Object.keys(detail.publishedLoaders).sort()).toEqual([...core.published].sort());
      expect(Object.keys(core.publishedTitles).sort()).toEqual([...core.published].sort());
      for (const id of core.published) expect(core.publishedTitles[id]).toBe(detail.titles[id]);
    });
  });
}
