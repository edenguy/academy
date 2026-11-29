// CourseCore for questionnaire 035572: the part of the course that lives in the main bundle (home
// card, progress store, lesson route). Titles, dependencies, hours and page strings are in
// detail.ts, loaded only by the course pages. outline.test.ts compares this file with the map.
// This file must not import detail.ts or outline.ts (registry.test.ts checks the source).

import type { CourseCore } from '../../types';

const L = (id: string, number: number, topic: string, optional = false) => ({ id, number, topic, optional });

export const CORE_035572: CourseCore = {
  code: '035572',
  tag: 'b572',
  topics: ['vectors', 'analytic', 'calculus', 'complex'],
  orders: {
    curriculum: ['vectors', 'analytic', 'calculus', 'complex'],
    layout: ['analytic', 'calculus', 'vectors', 'complex'],
  },
  lessons: [
    L('01-vectors-intro', 1, 'vectors'),
    L('02-linear-combination', 2, 'vectors'),
    L('03-linear-dependence', 3, 'vectors'),
    L('04-vector-ratios-proofs', 4, 'vectors'),
    L('05-dot-product', 5, 'vectors'),
    L('06-dot-product-proofs', 6, 'vectors'),
    L('07-vectors-coordinates', 7, 'vectors'),
    L('08-line-parametric', 8, 'vectors'),
    L('09-plane-representations', 9, 'vectors'),
    L('10-mutual-positions', 10, 'vectors'),
    L('11-space-angles', 11, 'vectors'),
    L('12-space-distances', 12, 'vectors'),
    L('13-solids', 13, 'vectors'),
    L('14-space-calculations', 14, 'vectors'),
    L('15-vectors-enrichment', 15, 'vectors', true),
    L('16-points-lines', 16, 'analytic'),
    L('17-locus-line', 17, 'analytic'),
    L('18-circle-equation', 18, 'analytic'),
    L('19-circle-tangent-positions', 19, 'analytic'),
    L('20-circle-loci', 20, 'analytic'),
    L('21-parabola-definition', 21, 'analytic'),
    L('22-parabola-tangent-loci', 22, 'analytic'),
    L('23-ellipse-definition', 23, 'analytic'),
    L('24-ellipse-positions-loci', 24, 'analytic'),
    L('25-hyperbola-definition', 25, 'analytic'),
    L('26-hyperbola-positions-loci', 26, 'analytic'),
    L('27-conics-unified', 27, 'analytic'),
    L('28-conics-enrichment', 28, 'analytic', true),
    L('29-rational-exponents', 29, 'calculus'),
    L('30-logarithms', 30, 'calculus'),
    L('31-exp-log-equations', 31, 'calculus'),
    L('32-growth-decay', 32, 'calculus'),
    L('33-exponential-functions', 33, 'calculus'),
    L('34-log-functions', 34, 'calculus'),
    L('35-number-e-ln', 35, 'calculus'),
    L('36-exp-derivatives', 36, 'calculus'),
    L('37-log-derivatives', 37, 'calculus'),
    L('38-exp-investigation', 38, 'calculus'),
    L('39-log-investigation', 39, 'calculus'),
    L('40-exp-log-applications', 40, 'calculus'),
    L('41-exp-log-integrals', 41, 'calculus'),
    L('42-antiderivative-accumulation', 42, 'calculus'),
    L('43-exp-log-areas', 43, 'calculus'),
    L('44-calculus-enrichment', 44, 'calculus', true),
    L('45-complex-definition', 45, 'complex'),
    L('46-gauss-plane', 46, 'complex'),
    L('47-complex-quadratic', 47, 'complex'),
    L('48-polar-form', 48, 'complex'),
    L('49-de-moivre', 49, 'complex'),
    L('50-complex-roots', 50, 'complex'),
    L('51-complex-loci', 51, 'complex'),
    L('52-complex-transformations', 52, 'complex'),
    L('53-complex-enrichment', 53, 'complex', true),
  ],
  // Approved by the owner after reading. detail.ts keeps one loader per id (a test checks).
  published: ['01-vectors-intro', '02-linear-combination', '03-linear-dependence'],
  publishedTitles: {
    '01-vectors-intro': "מהו וקטור: גודל, כיוון ופעולות",
    '02-linear-combination': "צירוף לינארי: ישר ומישור",
    '03-linear-dependence': "תלות לינארית ויחידות ההצגה",
  },
  card: {
    title: { he: "חלק ב: הכנה לבגרות במתמטיקה 5 יחידות - שאלון 572 (035572), התוכנית החדשה", en: "Part B: 5-unit math Bagrut prep - questionnaire 572 (035572), new curriculum" },
    eyebrow: { he: "5 יח\"ל · כיתה י\"ב · שאלון 035572", en: "5 units · Grade 12 · Questionnaire 035572" },
    body: {
      he: "וקטורים, גאומטריה אנליטית, חדו\"א של פונקציות מעריכיות ולוגריתמיות ומספרים מרוכבים. שיעורים מלאים עם דוגמאות פתורות ותרגול בשלוש רמות.",
      en: "Vectors, analytic geometry, calculus of exponential and logarithmic functions, and complex numbers. Full lessons with worked examples and practice at three levels.",
    },
  },
};
