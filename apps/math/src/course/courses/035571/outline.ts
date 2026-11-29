// The course's table of contents: the one place where course-map facts are typed into code.
// `outline.test.ts` reads curriculum/035571/00-course-map.md and fails if anything here drifts
// from section ג (lessons, titles, dependencies), section ד (the graph) and the section ב
// headings (hours). Every count the UI shows is computed from this file.

import { CORE_035571 } from './core';

export type TopicId = 'sequences' | 'probability' | 'geometry' | 'trig' | 'functions' | 'integrals' | 'induction';

export interface TopicDef {
  id: TopicId;
  title: string;
  hours: number;
  /** Lesson numbers of the first and last lesson of the topic (inclusive). */
  first: number;
  last: number;
}

export interface OutlineLesson {
  /** File name without `.md`, e.g. '571-02-geometric-definition'. */
  id: string;
  number: number;
  topic: TopicId;
  title: string;
  optional: boolean;
  /** Lesson ids this lesson depends on (the map's "תלוי ב" column). */
  requires: string[];
}

export interface CourseOutline {
  id: '035571';
  topics: TopicDef[];
  lessons: OutlineLesson[];
  /** Lessons a learner may open. Empty until a person adds an id after review. */
  published: string[];
}

export const TOPICS: TopicDef[] = [
  { id: 'sequences', title: 'סדרה הנדסית', hours: 25, first: 1, last: 6 },
  { id: 'probability', title: 'הסתברות', hours: 25, first: 7, last: 13 },
  { id: 'geometry', title: 'גאומטריה במישור', hours: 50, first: 14, last: 27 },
  { id: 'trig', title: 'טריגונומטריה במישור', hours: 45, first: 28, last: 35 },
  { id: 'functions', title: 'חקירת פונקציות', hours: 105, first: 36, last: 55 },
  { id: 'integrals', title: 'אינטגרל', hours: 25, first: 56, last: 63 },
  { id: 'induction', title: 'אינדוקציה מתמטית', hours: 15, first: 64, last: 67 },
];

export const LESSONS: OutlineLesson[] = [
  { id: "571-01-sequences-intro", number: 1, topic: "sequences", title: "מהי סדרה: נוסחה לפי מקום וכלל נסיגה", optional: false, requires: [] },
  { id: "571-02-geometric-definition", number: 2, topic: "sequences", title: "סדרה הנדסית: מנה, איבר כללי וזיהוי", optional: false, requires: ["571-01-sequences-intro"] },
  { id: "571-03-geometric-behavior", number: 3, topic: "sequences", title: "התנהגות של סדרה הנדסית ומציאת מקום של איבר", optional: false, requires: ["571-02-geometric-definition"] },
  { id: "571-04-geometric-sum", number: 4, topic: "sequences", title: "סכום n האיברים הראשונים וסדרת הסכומים החלקיים", optional: false, requires: ["571-02-geometric-definition"] },
  { id: "571-05-infinite-geometric-sum", number: 5, topic: "sequences", title: "סכום אינסופי של סדרה הנדסית מתכנסת", optional: false, requires: ["571-04-geometric-sum", "571-03-geometric-behavior"] },
  { id: "571-06-series-operations", number: 6, topic: "sequences", title: "פעולות על איברי הסדרה ותת-סדרות", optional: false, requires: ["571-05-infinite-geometric-sum"] },
  { id: "571-07-events-rules", number: 7, topic: "probability", title: "מרחב מדגם, מאורעות וחוקי ההסתברות", optional: false, requires: [] },
  { id: "571-08-two-way-table", number: 8, topic: "probability", title: "טבלה דו-ממדית", optional: false, requires: ["571-07-events-rules"] },
  { id: "571-09-conditional-probability", number: 9, topic: "probability", title: "הסתברות מותנית", optional: false, requires: ["571-08-two-way-table"] },
  { id: "571-10-independent-events", number: 10, topic: "probability", title: "מאורעות תלויים ובלתי תלויים", optional: false, requires: ["571-09-conditional-probability"] },
  { id: "571-11-probability-tree", number: 11, topic: "probability", title: "עץ הסתברויות וניסוי רב-שלבי", optional: false, requires: ["571-09-conditional-probability"] },
  { id: "571-12-binomial", number: 12, topic: "probability", title: "ניסויים חוזרים: נוסחת ברנולי", optional: false, requires: ["571-11-probability-tree", "571-10-independent-events"] },
  { id: "571-13-probability-combined", number: 13, topic: "probability", title: "שאלות משולבות בהסתברות", optional: false, requires: ["571-12-binomial", "571-08-two-way-table"] },
  { id: "571-14-triangle-midsegment", number: 14, topic: "geometry", title: "משולשים, מרובעים וקטע אמצעים", optional: false, requires: [] },
  { id: "571-15-loci-circumcircle", number: 15, topic: "geometry", title: "אנך אמצעי, חוצה זווית, מעגל חוסם ומעגל חסום", optional: false, requires: ["571-14-triangle-midsegment"] },
  { id: "571-16-medians-altitudes", number: 16, topic: "geometry", title: "תיכונים, גבהים ומשפט חפיפה רביעי", optional: false, requires: ["571-15-loci-circumcircle"] },
  { id: "571-17-circle-angles", number: 17, topic: "geometry", title: "זוויות במעגל: מרכזית והיקפית", optional: false, requires: [] },
  { id: "571-18-chords", number: 18, topic: "geometry", title: "מיתרים, אנך ממרכז המעגל למיתר וזווית על קוטר", optional: false, requires: ["571-17-circle-angles"] },
  { id: "571-19-cyclic-quadrilateral", number: 19, topic: "geometry", title: "מרובע חסום במעגל", optional: false, requires: ["571-17-circle-angles", "571-18-chords"] },
  { id: "571-20-tangent", number: 20, topic: "geometry", title: "משיק למעגל ושני משיקים מנקודה", optional: false, requires: ["571-18-chords", "571-19-cyclic-quadrilateral"] },
  { id: "571-21-tangent-chord-angle", number: 21, topic: "geometry", title: "זווית בין משיק למיתר", optional: false, requires: ["571-20-tangent", "571-17-circle-angles"] },
  { id: "571-22-thales", number: 22, topic: "geometry", title: "פרופורציה ומשפט תאלס", optional: false, requires: ["571-14-triangle-midsegment"] },
  { id: "571-23-angle-bisector-theorem", number: 23, topic: "geometry", title: "משפט חוצה הזווית במשולש", optional: false, requires: ["571-22-thales"] },
  { id: "571-24-similarity-theorems", number: 24, topic: "geometry", title: "משפטי הדמיון", optional: false, requires: ["571-22-thales"] },
  { id: "571-25-similar-ratios", number: 25, topic: "geometry", title: "יחס הדמיון, יחס הגבהים ויחס השטחים", optional: false, requires: ["571-24-similarity-theorems"] },
  { id: "571-26-similarity-in-circle", number: 26, topic: "geometry", title: "דמיון במעגל: מיתרים נחתכים, משיק וחותך", optional: false, requires: ["571-24-similarity-theorems", "571-19-cyclic-quadrilateral", "571-21-tangent-chord-angle"] },
  { id: "571-27-geometry-combined", number: 27, topic: "geometry", title: "שאלות משולבות בגאומטריה של המעגל", optional: false, requires: ["571-26-similarity-in-circle", "571-25-similar-ratios", "571-23-angle-bisector-theorem", "571-16-medians-altitudes"] },
  { id: "571-28-unit-circle", number: 28, topic: "trig", title: "משולש ישר זווית ומעגל היחידה", optional: false, requires: [] },
  { id: "571-29-trig-graphs-equations", number: 29, topic: "trig", title: "גרפים, זהויות בסיסיות ומשוואות בסיסיות", optional: false, requires: ["571-28-unit-circle"] },
  { id: "571-30-area-sine-law", number: 30, topic: "trig", title: "שטח משולש ומשפט הסינוסים", optional: false, requires: ["571-28-unit-circle"] },
  { id: "571-31-cosine-law", number: 31, topic: "trig", title: "משפט הקוסינוסים", optional: false, requires: ["571-30-area-sine-law"] },
  { id: "571-32-plane-figures-trig", number: 32, topic: "trig", title: "טריגונומטריה במרובעים: טרפז, דלתון ומקבילית", optional: false, requires: ["571-31-cosine-law"] },
  { id: "571-33-trig-identities", number: 33, topic: "trig", title: "זהויות של סכום זוויות ושל זווית כפולה", optional: false, requires: ["571-29-trig-graphs-equations"] },
  { id: "571-34-trig-in-circle", number: 34, topic: "trig", title: "טריגונומטריה במעגל: מעגל חוסם ומעגל חסום", optional: false, requires: ["571-30-area-sine-law", "571-17-circle-angles", "571-19-cyclic-quadrilateral"] },
  { id: "571-35-trig-proofs", number: 35, topic: "trig", title: "ביטויים עם פרמטרים והוכחות בטריגונומטריה", optional: false, requires: ["571-34-trig-in-circle", "571-32-plane-figures-trig", "571-33-trig-identities", "571-24-similarity-theorems"] },
  { id: "571-36-graphs-transformations", number: 36, topic: "functions", title: "גרפים ופעולות על פונקציות", optional: false, requires: [] },
  { id: "571-37-polynomial-factors", number: 37, topic: "functions", title: "פונקציות חזקה, זוגיות ופולינום כמכפלת גורמים", optional: false, requires: ["571-36-graphs-transformations"] },
  { id: "571-38-derivative-meaning", number: 38, topic: "functions", title: "הנגזרת: קצב שינוי ושיפוע המשיק", optional: false, requires: ["571-36-graphs-transformations"] },
  { id: "571-39-polynomial-derivative-tangent", number: 39, topic: "functions", title: "נגזרת של פולינום ומשוואת משיק", optional: false, requires: ["571-38-derivative-meaning"] },
  { id: "571-40-polynomial-investigation", number: 40, topic: "functions", title: "חקירת פולינום", optional: false, requires: ["571-39-polynomial-derivative-tangent", "571-37-polynomial-factors"] },
  { id: "571-41-function-derivative-graphs", number: 41, topic: "functions", title: "גרף הפונקציה מול גרף הנגזרת", optional: false, requires: ["571-40-polynomial-investigation"] },
  { id: "571-42-product-chain-rules", number: 42, topic: "functions", title: "נגזרת של מכפלה ושל פונקציה מורכבת", optional: false, requires: ["571-39-polynomial-derivative-tangent", "571-40-polynomial-investigation"] },
  { id: "571-43-second-derivative", number: 43, topic: "functions", title: "נגזרת שנייה, קעירות ונקודות פיתול", optional: false, requires: ["571-41-function-derivative-graphs", "571-42-product-chain-rules"] },
  { id: "571-44-rational-asymptotes", number: 44, topic: "functions", title: "פונקציה רציונלית: תחום, אסימפטוטות ואי-רציפות סליקה", optional: false, requires: ["571-36-graphs-transformations"] },
  { id: "571-45-rational-investigation", number: 45, topic: "functions", title: "נגזרת של מנה וחקירת פונקציה רציונלית", optional: false, requires: ["571-44-rational-asymptotes", "571-42-product-chain-rules", "571-43-second-derivative"] },
  { id: "571-46-rational-parameters", number: 46, topic: "functions", title: "פונקציה רציונלית עם פרמטר והתאמת גרפים", optional: false, requires: ["571-45-rational-investigation"] },
  { id: "571-47-root-functions", number: 47, topic: "functions", title: "פונקציית שורש: תחום, הרכבה ומשוואות אי-רציונליות", optional: false, requires: ["571-36-graphs-transformations", "571-42-product-chain-rules"] },
  { id: "571-48-root-investigation", number: 48, topic: "functions", title: "חקירת פונקציה עם שורש", optional: false, requires: ["571-47-root-functions", "571-43-second-derivative"] },
  { id: "571-49-root-quotient", number: 49, topic: "functions", title: "מנה עם שורש והפונקציה √(f(x))", optional: false, requires: ["571-48-root-investigation", "571-45-rational-investigation"] },
  { id: "571-50-trig-functions-period", number: 50, topic: "functions", title: "פונקציות טריגונומטריות: מחזור, הזזות ומתיחות", optional: false, requires: ["571-29-trig-graphs-equations", "571-36-graphs-transformations", "571-37-polynomial-factors"] },
  { id: "571-51-trig-derivatives", number: 51, topic: "functions", title: "הנגזרות של sin, cos ו-tan", optional: false, requires: ["571-50-trig-functions-period", "571-42-product-chain-rules", "571-33-trig-identities", "571-45-rational-investigation"] },
  { id: "571-52-trig-investigation", number: 52, topic: "functions", title: "חקירת פונקציה טריגונומטרית", optional: false, requires: ["571-51-trig-derivatives", "571-43-second-derivative"] },
  { id: "571-53-extremum-polynomial", number: 53, topic: "functions", title: "בעיות קיצון: שיטה, ופולינום", optional: false, requires: ["571-40-polynomial-investigation", "571-43-second-derivative"] },
  { id: "571-54-extremum-rational-root", number: 54, topic: "functions", title: "בעיות קיצון עם פונקציה רציונלית ועם שורש", optional: false, requires: ["571-45-rational-investigation", "571-48-root-investigation", "571-53-extremum-polynomial"] },
  { id: "571-55-extremum-trig", number: 55, topic: "functions", title: "בעיות קיצון עם פונקציות טריגונומטריות", optional: false, requires: ["571-52-trig-investigation", "571-53-extremum-polynomial", "571-30-area-sine-law", "571-31-cosine-law"] },
  { id: "571-56-antiderivative", number: 56, topic: "integrals", title: "פונקציה קדומה ואינטגרל לא מסוים", optional: false, requires: ["571-39-polynomial-derivative-tangent"] },
  { id: "571-57-accumulation-function", number: 57, topic: "integrals", title: "פונקציית ההצטברות", optional: false, requires: ["571-56-antiderivative"] },
  { id: "571-58-fundamental-theorem", number: 58, topic: "integrals", title: "המשפט היסודי והאינטגרל המסוים", optional: false, requires: ["571-57-accumulation-function"] },
  { id: "571-59-area-under-graph", number: 59, topic: "integrals", title: "שטח בין גרף הפונקציה לציר x", optional: false, requires: ["571-58-fundamental-theorem"] },
  { id: "571-60-area-between-graphs", number: 60, topic: "integrals", title: "שטח בין שני גרפים ושטחים מורכבים", optional: false, requires: ["571-59-area-under-graph"] },
  { id: "571-61-integral-composite", number: 61, topic: "integrals", title: "אינטגרל של פונקציה מורכבת", optional: false, requires: ["571-58-fundamental-theorem", "571-42-product-chain-rules", "571-45-rational-investigation"] },
  { id: "571-62-trig-integrals", number: 62, topic: "integrals", title: "אינטגרלים של פונקציות טריגונומטריות", optional: false, requires: ["571-61-integral-composite", "571-51-trig-derivatives", "571-33-trig-identities"] },
  { id: "571-63-integral-applications", number: 63, topic: "integrals", title: "אינטגרל וגרפים: סימן, השוואה, ערך ממוצע ותנועה", optional: false, requires: ["571-58-fundamental-theorem", "571-43-second-derivative", "571-59-area-under-graph", "571-61-integral-composite"] },
  { id: "571-64-induction-principle", number: 64, topic: "induction", title: "עקרון האינדוקציה ומבנה ההוכחה", optional: false, requires: ["571-01-sequences-intro"] },
  { id: "571-65-induction-sums", number: 65, topic: "induction", title: "הוכחת נוסחאות של סכומים", optional: false, requires: ["571-64-induction-principle", "571-04-geometric-sum"] },
  { id: "571-66-induction-sequences", number: 66, topic: "induction", title: "אינדוקציה וסדרות: כלל נסיגה מול נוסחה לפי מקום", optional: false, requires: ["571-64-induction-principle", "571-02-geometric-definition", "571-04-geometric-sum"] },
  { id: "571-67-induction-flawed-proofs", number: 67, topic: "induction", title: "הוכחה תקינה או שגויה", optional: false, requires: ["571-65-induction-sums", "571-66-induction-sequences"] },];

export const COURSE: CourseOutline = {
  id: '035571',
  topics: TOPICS,
  lessons: LESSONS,
  // The one list lives in core.ts.
  published: [...CORE_035571.published],
};

export const ORDERS = {
  curriculum: ['sequences', 'probability', 'geometry', 'trig', 'functions', 'integrals', 'induction'],
} as const satisfies Record<string, readonly TopicId[]>;

export type OrderId = keyof typeof ORDERS;

export const lessonById = (id: string): OutlineLesson | undefined =>
  LESSONS.find((l) => l.id === id);

export const lessonsOfTopic = (topic: TopicId): OutlineLesson[] =>
  LESSONS.filter((l) => l.topic === topic);

export const isPublished = (id: string): boolean => COURSE.published.includes(id);
