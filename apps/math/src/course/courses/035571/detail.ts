// CourseDetail for questionnaire 035571: one lazy chunk, loaded by the course page and the lesson
// page through loadCourseDetail('035571'). Titles and dependencies come from outline.ts.

import type { CourseDetail, Localized } from '../../types';
import type { CourseLesson } from '../../schema';
import { LESSONS, TOPICS } from './outline';

// Hebrew only (Guy, 29.11.2026): `en` carries the same Hebrew text; nothing is translated.
const H = (he: string) => ({ he, en: he });

type Loader = () => Promise<CourseLesson>;
const dir = '../../../../curriculum/035571/lessons/';

const topicTitle: Record<string, Localized> = {
  sequences: H("סדרה הנדסית"),
  probability: H("הסתברות"),
  geometry: H("גאומטריה במישור"),
  trig: H("טריגונומטריה במישור"),
  functions: H("חקירת פונקציות"),
  integrals: H("אינטגרל"),
  induction: H("אינדוקציה מתמטית"),
};

/**
 * The production build ships only the published lessons: one explicit lazy import each, so a
 * plan nobody approved is never in docs/. This list must equal CORE_035571.published (a test checks).
 * Each import is a literal so Vite can split it into its own chunk.
 */
const publishedLoaders: Record<string, Loader> = {
  '571-01-sequences-intro': () => import('../../../../curriculum/035571/lessons/571-01-sequences-intro.md?plan').then((m) => m.default),
  '571-02-geometric-definition': () => import('../../../../curriculum/035571/lessons/571-02-geometric-definition.md?plan').then((m) => m.default),
  '571-03-geometric-behavior': () => import('../../../../curriculum/035571/lessons/571-03-geometric-behavior.md?plan').then((m) => m.default),
  '571-04-geometric-sum': () => import('../../../../curriculum/035571/lessons/571-04-geometric-sum.md?plan').then((m) => m.default),
  '571-05-infinite-geometric-sum': () => import('../../../../curriculum/035571/lessons/571-05-infinite-geometric-sum.md?plan').then((m) => m.default),
  '571-06-series-operations': () => import('../../../../curriculum/035571/lessons/571-06-series-operations.md?plan').then((m) => m.default),
  '571-07-events-rules': () => import('../../../../curriculum/035571/lessons/571-07-events-rules.md?plan').then((m) => m.default),
  '571-08-two-way-table': () => import('../../../../curriculum/035571/lessons/571-08-two-way-table.md?plan').then((m) => m.default),
  '571-09-conditional-probability': () => import('../../../../curriculum/035571/lessons/571-09-conditional-probability.md?plan').then((m) => m.default),
  '571-10-independent-events': () => import('../../../../curriculum/035571/lessons/571-10-independent-events.md?plan').then((m) => m.default),
  '571-11-probability-tree': () => import('../../../../curriculum/035571/lessons/571-11-probability-tree.md?plan').then((m) => m.default),
  '571-12-binomial': () => import('../../../../curriculum/035571/lessons/571-12-binomial.md?plan').then((m) => m.default),
  '571-13-probability-combined': () => import('../../../../curriculum/035571/lessons/571-13-probability-combined.md?plan').then((m) => m.default),
  '571-14-triangle-midsegment': () => import('../../../../curriculum/035571/lessons/571-14-triangle-midsegment.md?plan').then((m) => m.default),
  '571-15-loci-circumcircle': () => import('../../../../curriculum/035571/lessons/571-15-loci-circumcircle.md?plan').then((m) => m.default),
  '571-16-medians-altitudes': () => import('../../../../curriculum/035571/lessons/571-16-medians-altitudes.md?plan').then((m) => m.default),
  '571-17-circle-angles': () => import('../../../../curriculum/035571/lessons/571-17-circle-angles.md?plan').then((m) => m.default),
  '571-18-chords': () => import('../../../../curriculum/035571/lessons/571-18-chords.md?plan').then((m) => m.default),
  '571-19-cyclic-quadrilateral': () => import('../../../../curriculum/035571/lessons/571-19-cyclic-quadrilateral.md?plan').then((m) => m.default),
  '571-20-tangent': () => import('../../../../curriculum/035571/lessons/571-20-tangent.md?plan').then((m) => m.default),
  '571-21-tangent-chord-angle': () => import('../../../../curriculum/035571/lessons/571-21-tangent-chord-angle.md?plan').then((m) => m.default),
  '571-22-thales': () => import('../../../../curriculum/035571/lessons/571-22-thales.md?plan').then((m) => m.default),
  '571-23-angle-bisector-theorem': () => import('../../../../curriculum/035571/lessons/571-23-angle-bisector-theorem.md?plan').then((m) => m.default),
  '571-24-similarity-theorems': () => import('../../../../curriculum/035571/lessons/571-24-similarity-theorems.md?plan').then((m) => m.default),
  '571-25-similar-ratios': () => import('../../../../curriculum/035571/lessons/571-25-similar-ratios.md?plan').then((m) => m.default),
  '571-26-similarity-in-circle': () => import('../../../../curriculum/035571/lessons/571-26-similarity-in-circle.md?plan').then((m) => m.default),
  '571-27-geometry-combined': () => import('../../../../curriculum/035571/lessons/571-27-geometry-combined.md?plan').then((m) => m.default),
  '571-28-unit-circle': () => import('../../../../curriculum/035571/lessons/571-28-unit-circle.md?plan').then((m) => m.default),
  '571-29-trig-graphs-equations': () => import('../../../../curriculum/035571/lessons/571-29-trig-graphs-equations.md?plan').then((m) => m.default),
  '571-30-area-sine-law': () => import('../../../../curriculum/035571/lessons/571-30-area-sine-law.md?plan').then((m) => m.default),
  '571-31-cosine-law': () => import('../../../../curriculum/035571/lessons/571-31-cosine-law.md?plan').then((m) => m.default),
  '571-32-plane-figures-trig': () => import('../../../../curriculum/035571/lessons/571-32-plane-figures-trig.md?plan').then((m) => m.default),
  '571-33-trig-identities': () => import('../../../../curriculum/035571/lessons/571-33-trig-identities.md?plan').then((m) => m.default),
  '571-34-trig-in-circle': () => import('../../../../curriculum/035571/lessons/571-34-trig-in-circle.md?plan').then((m) => m.default),
  '571-35-trig-proofs': () => import('../../../../curriculum/035571/lessons/571-35-trig-proofs.md?plan').then((m) => m.default),
  '571-36-graphs-transformations': () => import('../../../../curriculum/035571/lessons/571-36-graphs-transformations.md?plan').then((m) => m.default),
  '571-37-polynomial-factors': () => import('../../../../curriculum/035571/lessons/571-37-polynomial-factors.md?plan').then((m) => m.default),
  '571-38-derivative-meaning': () => import('../../../../curriculum/035571/lessons/571-38-derivative-meaning.md?plan').then((m) => m.default),
  '571-39-polynomial-derivative-tangent': () => import('../../../../curriculum/035571/lessons/571-39-polynomial-derivative-tangent.md?plan').then((m) => m.default),
  '571-40-polynomial-investigation': () => import('../../../../curriculum/035571/lessons/571-40-polynomial-investigation.md?plan').then((m) => m.default),
  '571-41-function-derivative-graphs': () => import('../../../../curriculum/035571/lessons/571-41-function-derivative-graphs.md?plan').then((m) => m.default),
  '571-42-product-chain-rules': () => import('../../../../curriculum/035571/lessons/571-42-product-chain-rules.md?plan').then((m) => m.default),
  '571-43-second-derivative': () => import('../../../../curriculum/035571/lessons/571-43-second-derivative.md?plan').then((m) => m.default),
  '571-44-rational-asymptotes': () => import('../../../../curriculum/035571/lessons/571-44-rational-asymptotes.md?plan').then((m) => m.default),
  '571-45-rational-investigation': () => import('../../../../curriculum/035571/lessons/571-45-rational-investigation.md?plan').then((m) => m.default),
  '571-46-rational-parameters': () => import('../../../../curriculum/035571/lessons/571-46-rational-parameters.md?plan').then((m) => m.default),
  '571-47-root-functions': () => import('../../../../curriculum/035571/lessons/571-47-root-functions.md?plan').then((m) => m.default),
  '571-48-root-investigation': () => import('../../../../curriculum/035571/lessons/571-48-root-investigation.md?plan').then((m) => m.default),
  '571-49-root-quotient': () => import('../../../../curriculum/035571/lessons/571-49-root-quotient.md?plan').then((m) => m.default),
  '571-50-trig-functions-period': () => import('../../../../curriculum/035571/lessons/571-50-trig-functions-period.md?plan').then((m) => m.default),
  '571-51-trig-derivatives': () => import('../../../../curriculum/035571/lessons/571-51-trig-derivatives.md?plan').then((m) => m.default),
  '571-52-trig-investigation': () => import('../../../../curriculum/035571/lessons/571-52-trig-investigation.md?plan').then((m) => m.default),
  '571-53-extremum-polynomial': () => import('../../../../curriculum/035571/lessons/571-53-extremum-polynomial.md?plan').then((m) => m.default),
  '571-54-extremum-rational-root': () => import('../../../../curriculum/035571/lessons/571-54-extremum-rational-root.md?plan').then((m) => m.default),
  '571-55-extremum-trig': () => import('../../../../curriculum/035571/lessons/571-55-extremum-trig.md?plan').then((m) => m.default),
  '571-56-antiderivative': () => import('../../../../curriculum/035571/lessons/571-56-antiderivative.md?plan').then((m) => m.default),
  '571-57-accumulation-function': () => import('../../../../curriculum/035571/lessons/571-57-accumulation-function.md?plan').then((m) => m.default),
  '571-58-fundamental-theorem': () => import('../../../../curriculum/035571/lessons/571-58-fundamental-theorem.md?plan').then((m) => m.default),
  '571-59-area-under-graph': () => import('../../../../curriculum/035571/lessons/571-59-area-under-graph.md?plan').then((m) => m.default),
  '571-60-area-between-graphs': () => import('../../../../curriculum/035571/lessons/571-60-area-between-graphs.md?plan').then((m) => m.default),
  '571-61-integral-composite': () => import('../../../../curriculum/035571/lessons/571-61-integral-composite.md?plan').then((m) => m.default),
  '571-62-trig-integrals': () => import('../../../../curriculum/035571/lessons/571-62-trig-integrals.md?plan').then((m) => m.default),
  '571-63-integral-applications': () => import('../../../../curriculum/035571/lessons/571-63-integral-applications.md?plan').then((m) => m.default),
  '571-64-induction-principle': () => import('../../../../curriculum/035571/lessons/571-64-induction-principle.md?plan').then((m) => m.default),
  '571-65-induction-sums': () => import('../../../../curriculum/035571/lessons/571-65-induction-sums.md?plan').then((m) => m.default),
  '571-66-induction-sequences': () => import('../../../../curriculum/035571/lessons/571-66-induction-sequences.md?plan').then((m) => m.default),
  '571-67-induction-flawed-proofs': () => import('../../../../curriculum/035571/lessons/571-67-induction-flawed-proofs.md?plan').then((m) => m.default),
};

// The dev server opens every plan, for reading before publishing. `import.meta.env.DEV` is a
// build-time constant, so the glob below is dropped from the production bundle.
const loaders: Record<string, Loader> = import.meta.env.DEV
  ? Object.fromEntries(
      Object.entries(
        import.meta.glob<CourseLesson>('../../../../curriculum/035571/lessons/*.md', { query: '?plan', import: 'default' }),
      ).map(([path, load]) => [path.slice(dir.length, -'.md'.length), load]),
    )
  : publishedLoaders;

const detail: CourseDetail = {
  topics: Object.fromEntries(
    TOPICS.map((t) => [t.id, { title: topicTitle[t.id]!, hours: t.hours, first: t.first, last: t.last }]),
  ),
  titles: Object.fromEntries(LESSONS.map((l) => [l.id, l.title])),
  requires: Object.fromEntries(LESSONS.map((l) => [l.id, l.requires])),
  strings: {
    lede: H("{{total}} שיעורים בשבעה נושאים, לפי תוכניות הלימודים של 5 יח\"ל לכיתות י' ו-י\"א. בכל שיעור הסבר מלא, דוגמאות פתורות, תרגול מדורג עם פתרונות, ומבדק הבנה."),
    whereToStartBody: H("שיעורים 01, 07, 14, 28 ו-36 נשענים רק על חומר מכיתות קודמות, ולכן אפשר להתחיל מכל אחד מחמשת הנושאים הראשונים. האינטגרל נשען על שיעורים בחקירת פונקציות, והאינדוקציה על שיעורים בסדרות."),
  },
  loaders,
  publishedLoaders,
};

export default detail;
