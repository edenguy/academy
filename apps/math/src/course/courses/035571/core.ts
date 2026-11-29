// CourseCore for questionnaire 035571: the part of the course that lives in the main bundle (home
// card, progress store, lesson route). Titles, dependencies, hours and page strings are in
// detail.ts, loaded only by the course pages. outline.test.ts compares this file with the map.
// This file must not import detail.ts or outline.ts (registry.test.ts checks the source).
// Lessons 01 to 13 are published; the rest of the course is still in writing.
// Hebrew only (Guy, 29.11.2026): every `en` field carries the Hebrew text, never a translation.

import type { CourseCore } from '../../types';

// Hebrew only (Guy, 29.11.2026): `en` carries the same Hebrew text; nothing is translated.
const H = (he: string) => ({ he, en: he });

// One topic's lessons, numbered from `first`; ids are `571-NN-slug`. outline.test.ts compares the
// result with the outline and the map, so a wrong slug or number fails there.
const T = (topic: string, first: number, slugs: string[]) =>
  slugs.map((slug, i) => {
    const number = first + i;
    return { id: `571-${String(number).padStart(2, '0')}-${slug}`, number, topic, optional: false };
  });

export const CORE_035571: CourseCore = {
  code: '035571',
  tag: 'b571',
  topics: ['sequences', 'probability', 'geometry', 'trig', 'functions', 'integrals', 'induction'],
  // The map states one order (its section ג); the layout recommendation allows another but the
  // map does not fix it, so there is no second order and no switch on the page.
  orders: {
    curriculum: ['sequences', 'probability', 'geometry', 'trig', 'functions', 'integrals', 'induction'],
  },
  lessons: [
    ...T("sequences", 1, ["sequences-intro", "geometric-definition", "geometric-behavior", "geometric-sum", "infinite-geometric-sum", "series-operations"]),
    ...T("probability", 7, ["events-rules", "two-way-table", "conditional-probability", "independent-events", "probability-tree", "binomial", "probability-combined"]),
    ...T("geometry", 14, ["triangle-midsegment", "loci-circumcircle", "medians-altitudes", "circle-angles", "chords", "cyclic-quadrilateral", "tangent", "tangent-chord-angle", "thales", "angle-bisector-theorem", "similarity-theorems", "similar-ratios", "similarity-in-circle", "geometry-combined"]),
    ...T("trig", 28, ["unit-circle", "trig-graphs-equations", "area-sine-law", "cosine-law", "plane-figures-trig", "trig-identities", "trig-in-circle", "trig-proofs"]),
    ...T("functions", 36, ["graphs-transformations", "polynomial-factors", "derivative-meaning", "polynomial-derivative-tangent", "polynomial-investigation", "function-derivative-graphs", "product-chain-rules", "second-derivative", "rational-asymptotes", "rational-investigation", "rational-parameters", "root-functions", "root-investigation", "root-quotient", "trig-functions-period", "trig-derivatives", "trig-investigation", "extremum-polynomial", "extremum-rational-root", "extremum-trig"]),
    ...T("integrals", 56, ["antiderivative", "accumulation-function", "fundamental-theorem", "area-under-graph", "area-between-graphs", "integral-composite", "trig-integrals", "integral-applications"]),
    ...T("induction", 64, ["induction-principle", "induction-sums", "induction-sequences", "induction-flawed-proofs"]),
  ],
  // Approved by the owner after reading. detail.ts keeps one loader per id (a test checks).
  published: [
    '571-01-sequences-intro',
    '571-02-geometric-definition',
    '571-03-geometric-behavior',
    '571-04-geometric-sum',
    '571-05-infinite-geometric-sum',
    '571-06-series-operations',
    '571-07-events-rules',
    '571-08-two-way-table',
    '571-09-conditional-probability',
    '571-10-independent-events',
    '571-11-probability-tree',
    '571-12-binomial',
    '571-13-probability-combined',
  ],
  publishedTitles: {
    '571-01-sequences-intro': "מהי סדרה: נוסחה לפי מקום וכלל נסיגה",
    '571-02-geometric-definition': "סדרה הנדסית: מנה, איבר כללי וזיהוי",
    '571-03-geometric-behavior': "התנהגות של סדרה הנדסית ומציאת מקום של איבר",
    '571-04-geometric-sum': "סכום n האיברים הראשונים וסדרת הסכומים החלקיים",
    '571-05-infinite-geometric-sum': "סכום אינסופי של סדרה הנדסית מתכנסת",
    '571-06-series-operations': "פעולות על איברי הסדרה ותת-סדרות",
    '571-07-events-rules': "מרחב מדגם, מאורעות וחוקי ההסתברות",
    '571-08-two-way-table': "טבלה דו-ממדית",
    '571-09-conditional-probability': "הסתברות מותנית",
    '571-10-independent-events': "מאורעות תלויים ובלתי תלויים",
    '571-11-probability-tree': "עץ הסתברויות וניסוי רב-שלבי",
    '571-12-binomial': "ניסויים חוזרים: נוסחת ברנולי",
    '571-13-probability-combined': "שאלות משולבות בהסתברות",
  },
  card: {
    title: H("מסלול הכנה לשאלון 035571"),
    eyebrow: H("5 יח\"ל · כיתות י' ו-י\"א · שאלון 035571"),
    body: H("סדרה הנדסית, הסתברות, גאומטריה וטריגונומטריה במישור, חקירת פונקציות, אינטגרלים ואינדוקציה מתמטית. שיעורים מלאים עם דוגמאות פתורות ותרגול."),
  },
};
