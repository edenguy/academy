// The two objects that describe a course (spec 19.3). `CourseCore` is small and lives in the main
// bundle: the home card, the progress store and the lesson route read it. `CourseDetail` is one
// lazy chunk per course: titles, dependencies, hours, page strings and lesson loaders.

import type { CourseLesson } from './schema';

export type CourseCode = '035572' | '035571';
export type OrderId = 'curriculum' | 'layout';
export type Localized = { he: string; en: string };

export interface CoreLesson {
  id: string;
  number: number;
  topic: string;
  optional: boolean;
}

export interface CourseCore {
  code: CourseCode;
  /** 'b572' | 'b571'. Prefix of the achievement ids and of the order key `academy-math:<tag>-order`. */
  tag: string;
  /** Topic ids in curriculum order. Scoped to the course: 035571's `integrals` is not Math's YAML topic. */
  topics: readonly string[];
  /** `curriculum` always; `layout` only if the map states a second order. One order: no switch on the page. */
  orders: { curriculum: readonly string[]; layout?: readonly string[] };
  lessons: readonly CoreLesson[];
  /** Lessons a learner may open. A person adds an id after review. */
  published: readonly string[];
  /** Hebrew titles of the published lessons only: the home continue card shows one. */
  publishedTitles: Readonly<Record<string, string>>;
  card: { title: Localized; eyebrow: Localized; body: Localized };
}

export interface CourseDetail {
  topics: Record<string, { title: Localized; hours?: number; first: number; last: number }>;
  /** Every lesson, Hebrew, as in the map. */
  titles: Record<string, string>;
  requires: Record<string, readonly string[]>;
  strings: { lede: Localized; whereToStartBody?: Localized; orderNote?: Localized };
  /** Production: one literal `import('...md?plan')` per published id. Dev server: a glob of all plans. */
  loaders: Record<string, () => Promise<CourseLesson>>;
  publishedLoaders: Record<string, () => Promise<CourseLesson>>;
}
