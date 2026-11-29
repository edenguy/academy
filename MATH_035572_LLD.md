# Math Academy: the 035572 course on the site — low-level design

Status: **spec approved; build started 29.11.2026.** All 53 lesson plans are written and reviewed. Scope: `apps/math`, plus four lines of the hub
(`docs/hub/hub.js`, `docs/index.html`). Written 28.11.2026 against the worktree branch
`guy/math-035572` (main = `9dcd8e1`).

The course is the set of lesson plans under `apps/math/curriculum/035572/`: questionnaire
035572, 5 units, grade 12, 53 lessons in four topics (49 required, 4 enrichment). All 53 lessons
are written and reviewed; 01 to 03 are approved for release. This document says how that material appears
on the public site. It does not change the lesson plans and nothing here edits `curriculum/`.

This document is opinionated. Where it says "do X", do X. Where Guy has to choose, the choice is
in §15 with a default; build the default unless he says otherwise.

---

## 0. Decisions already made (Guy)

1. **The course is Hebrew only.** This is an approved exception to CLAUDE.md rule 1
   ("bilingual is mandatory"). It covers the *lesson content* of this course and nothing else.
   UI chrome around it stays bilingual (§10), every other Math lesson stays bilingual, and the
   exception is not a precedent for a new subject. When this ships, add one sentence to
   CLAUDE.md rule 1 naming the exception and pointing here.
2. **An English visitor sees a short "Hebrew only" note** and then the Hebrew content. The
   content is not hidden from them (rule 7: nothing is gated).
3. **It lives inside Math Academy.** No new app, no new hub tile, no new storage key.
4. **§15: Guy chose the defaults for all nine questions** (29.11.2026). Lessons 01 to 03 are
   approved for the first release.

## 1. Diagnosis: what the material is and why the current app cannot show it

Measured on lessons 01 to 03 and on the Math app as built today.

| Fact | Number | Consequence |
|---|---|---|
| Lesson length | 53 to 57 KB of Markdown, about 4,000 to 4,300 words, "about 90 minutes" | A current Math lesson is 3 to 5 paragraphs. The current single reading sheet would be 25 to 30 phone screens long with no way to find a place in it. |
| Formulas | 620 to 897 per lesson (about 330 unique), 21 to 44 of them display formulas, longest inline about 225 characters | `Rich.tsx`'s `{{formula}}` markup cannot typeset `\frac`, `\overrightarrow`, `\underline`. A real typesetter is needed. |
| Structure | 9 fixed `##` sections; 5 to 6 worked examples; practice in three levels (5 / 5 or 6 / 3 items); a detailed solution for every practice item, in a separate section; 6 open self-check questions with the answer in `<details>` | The practice solutions are far from their questions. The self-check is open questions with a model answer, so the existing `Quiz` (multiple choice and numeric, auto-checked) does not fit. |
| Figures | none. No image, no SVG. Every figure is described in words ("בסרטוט: ...") | The page is text and formulas only. This is the weakest point against "show the product" (CLAUDE.md, UX approach). §13 proposes what follows. |
| Tables | 3 to 5 pipe tables per lesson | They need a horizontally scrolling wrapper at 390 px. |
| Provenance | every example and practice item carries `[מקורית]`, `[מהתוכנית]` or `[בגרות]`; Bagrut items cite the exam session and link the Ministry PDF | This is rule 6 made visible and must survive onto the page. |
| Language | Hebrew only. `LocalizedString` in `content/schema.ts` requires `en` | The course cannot use the existing lesson schema. |
| Math app today | 6 lessons, all YAML, loaded eagerly: one JS file of 811 KB (255 KB gzip), CSS 49 KB | 53 lessons at 55 KB each are about 2.9 MB of text. In the one eager bundle that is every visitor's first download, including a visitor who came for derivatives. |
| Position bar | `LessonPosition` draws one segment per lesson | 53 segments in 358 px are 5 px each. It needs a per-topic bar. |
| Home | `LessonCard` is 172 px high | 53 cards are 9,000 px of phone scroll. The course needs its own page with compact rows. |
| Hub | `parse()` in `docs/hub/hub.js` computes `done = min(total, number of completed ids)` over every id in `lessonsCompleted` | The moment course ids enter `lessonsCompleted`, the hub's Math ring is wrong unless `SOURCES.math` changes in the same PR (§9.4). |

## 2. Content pipeline: the Markdown stays the source

### 2.1 Decision

**The lesson plans stay Markdown, in `apps/math/curriculum/035572/lessons/`, and are parsed at
build time into a typed, Zod-validated lesson object.** They are not converted to YAML.

Reasons:

- The plans are the reviewed artefact. Their numbers were checked by `checks/NN.py`. Retyping
  53 files of 55 KB into YAML block scalars creates 53 chances to change a sign or drop a
  backslash, and a second copy that drifts from the checked one. That works against rule 6.
- YAML is a poor container for this text: about 700 backslash sequences per lesson would each
  need the right quoting style.
- Reviewers already read and mark up Markdown (it is what `export:md` produces for the other
  lessons). Here the source and the review document are the same file.

### 2.2 How the intent of the rules is still met

- **Rule 2 (content is YAML, never hardcoded in components).** The intent is: content lives
  outside components, in a reviewable text file, and a malformed file fails loudly before it
  reaches a learner. All three hold. No component contains lesson text. The parser output is
  validated by a Zod schema (§2.4); a file that breaks the contract fails `npm run check`. Add
  one sentence to CLAUDE.md rule 2 when this ships: "the 035572 course is Markdown under
  `curriculum/035572/lessons/`, parsed and Zod-validated at build time; see `MATH_035572_LLD.md`".
- **Rule 6 (never invent a fact).** The site shows the plan's text unchanged. The parser moves
  blocks and never rewrites a sentence or a formula. Titles, lesson numbers, time estimates and
  exam citations on the page are read from the lesson file; none is retyped into a component.
  Every count the UI shows (53, 49, 4, lessons per topic) is computed from the outline (§2.5),
  which a test checks against the course map.
- **Rule 8 (numbers and formulas never mirror).** Every `$...$` becomes an LTR island (§6.3).
  Numbers written as plain text in a Hebrew sentence rely on the Unicode bidi algorithm, as in
  every Hebrew text; the plans already put anything with a sign, an operator or a unit inside
  `$...$`. A test (§2.6) flags a line where a digit touches `=`, `+`, `−` or `/` outside math.

### 2.3 Build step

A small Vite plugin, `apps/math/vite-plugins/lessonPlan.ts`, registered in `vite.config.ts`
(vitest reads the same config, so tests import lessons the same way):

- It handles imports that end in `.md?plan`. It reads the file, calls `parseLessonPlan()`
  (§2.4), validates the result with the Zod schema and returns `export default <json>`. A parse
  or validation error is a build error that names the file and the line.
- `marked` (already a devDependency, `^14`) supplies the block and inline lexer. It runs only
  at build time. No Markdown library ships to the browser.
- The output holds **no HTML**. Prose is a small tree (below) and React renders it as elements.
  The only `dangerouslySetInnerHTML` in the feature is KaTeX's own output (§6).

### 2.4 The parsed shape (`src/course035572/schema.ts`)

```
Inline = { t: 'text', v } | { t: 'strong', c: Inline[] } | { t: 'em', c: Inline[] }
       | { t: 'math', v }                      // TeX source, inline
       | { t: 'link', href, c: Inline[] }      // https only; see 2.6
Block  = { t: 'p', c: Inline[] } | { t: 'ul' | 'ol', items: Block[][] }
       | { t: 'math', v }                      // TeX source, display
       | { t: 'table', head: Inline[][], rows: Inline[][][] }
       | { t: 'h', level: 3 | 4, c: Inline[] }

Tag = 'original' | 'curriculum' | 'bagrut'     // [מקורית] | [מהתוכנית] | [בגרות]

CourseLesson = {
  id,                       // file name without .md, e.g. '02-linear-combination'
  number,                   // from '# שיעור NN: ...'; must equal the id's prefix
  title,                    // Hebrew, from the same heading
  meta: { topic, syllabusItems, prerequisitesLine, minutes },   // header table rows
  disclaimer: Inline[],     // the 'אינו מסמך רשמי' line
  goals: Block[], prerequisites: Block[],
  explanation: { title: Inline[], body: Block[] }[],            // the numbered ### parts
  examples: { n, tag, title, problem: Block[], solution: Block[], source?: Inline[] }[],
  practice: { level: 'a' | 'b' | 'c', items:
              { key, tag, problem: Block[], solution: Block[], citation?: string }[] }[],
  mistakes: Block[][],      // one entry per numbered mistake
  selfCheck: { n, question: Block[], answer: Block[] }[],
  sources: Block[], notes: Block[]              // notes = the 'הערות ⚠ על התוכנית' part
}
```

Parsing rules, each with a test:

1. An example's `**פתרון.**` line splits `problem` from `solution`. A `**מקור:**` line becomes
   `source`.
2. A practice item starts at `**א1 [מקורית].**` (level letter, number, tag). Its `solution` is
   the body of `### פתרון א1` from the "פתרונות מפורטים" section. Text in parentheses after the
   key in that heading (an exam citation) becomes `citation`. **Every practice item must have
   exactly one solution and every solution exactly one item**, or the build fails.
3. A self-check item is `**N.**` followed by one `<details>`; the `<summary>` text is dropped
   (the UI has its own label) and the rest is `answer`.
4. A tag outside the three known values fails the build. An item with `bagrut` and no citation
   or source link fails the build.
5. An unknown `##` section, a missing one, raw HTML other than `<details>/<summary>`, an image
   or a code fence fails the build. The contract is closed on purpose: when lesson 31 needs
   something new, the parser is extended deliberately.
6. Relative links (`../00-course-map.md`) and any sentence in "מקורות" that mentions
   `../checks/` are repo-internal. A relative link is rendered as its text, without a link. A
   list item whose only content is a reference to `checks/` is dropped. Nothing else is dropped.

### 2.5 The outline (`src/course035572/outline.ts`)

A small typed file, eagerly loaded, that is the course's table of contents. It is the one place
where course-map facts are typed into code, so a test guards it.

```
COURSE = { id: '035572', topics: TopicDef[], lessons: OutlineLesson[], published: string[] }
TopicDef      = { id: 'vectors' | 'analytic' | 'calculus' | 'complex', title, hours, first, last }
OutlineLesson = { id, number, topic, title, optional: boolean, requires: string[] }
ORDERS = { curriculum: ['vectors','analytic','calculus','complex'],
           layout:     ['analytic','calculus','vectors','complex'] }
```

- `outline.test.ts` reads `curriculum/035572/00-course-map.md` (as `?raw`) and asserts: 53
  rows; every id, number, topic and optional flag equals the row in section ג of the map; every
  `requires` edge exists in the map's dependency graph (section ד); the four `hours` equal the
  map (50, 40, 40, 20).
- For every id in `published`, the test imports the lesson and asserts that its `number` and
  `title` equal the outline row. So a title is typed once and checked against the plan.
- `published` is an explicit list. A lesson appears as a link only when its id is in it **and**
  its file exists (the test asserts the second). A file landing in the folder does not publish
  it; a person adds the id after review. See §15 question 3.

### 2.6 Content tests (`src/course035572/__tests__/content.test.ts`)

For every published lesson: it parses; every formula renders in KaTeX with
`throwOnError: true`; no link has a scheme other than `https:`; every Bagrut link host is
`meyda.education.gov.il`; the practice has three levels in order; the self-check is not empty;
no line outside math has a digit adjacent to `=`, `+`, `−`, `/` or `^` (a formula that escaped
its `$`). The parser functions are pure and get unit tests on small fixtures as well.

## 3. Where the course sits in Math

```
Math home  #/
  hero, progress dashboard                         (unchanged)
  "מסלולים"  one course card  ───────────────►  #/course/035572
  "הסילבוס"  Derivatives, Integrals (6 lessons)    (unchanged)

Course page  #/course/035572
  header plate, order switch, progress
  four topic groups, 53 compact rows  ───────────►  #/lesson/02-linear-combination
```

- A **course** is a level above topics. Today's six lessons stay as they are, directly on the
  home page, under their two topics. The course gets one card on the home page and a page of
  its own. Do not put 53 rows on the home page.
- Lesson URLs keep the one existing shape, `#/lesson/:lessonId`. The ids are the file names
  (`NN-slug`). They do not collide with the six existing ids; a test asserts that. One shape
  means the hub's `lessonUrl` needs no change.
- Ids are stable once published (CLAUDE.md, "How to add a lesson"): a published file is never
  renamed.

### 3.1 The course card on the home page

Placed after the progress section and before "הסילבוס", under a plate heading "מסלולים".
One `elev-2` card (not glass in glass: the heading is a plate, the card is a sibling).

- Eyebrow chip: `5 יח"ל · כיתה י"ב · שאלון 035572`. Second chip: `בעברית בלבד`.
- Title: `חלק ב: הכנה לבגרות במתמטיקה 5 יחידות - שאלון 572 (035572), התוכנית החדשה` (Guy's name; it was `מסלול הכנה לשאלון 035572`). One line of body (§10 `course.cardBody`).
- Foot: a `ProgressRing` with `done / required` (required lessons only), the text
  "N מתוך 49 שיעורי חובה", and a pill: `התחלה` / `המשך` / `חזרה`.
- While fewer than 49 required lessons are published, the foot adds
  "פורסמו עד כה N שיעורים" (§11.1). The ring's denominator stays 49: it shows the course, and a
  ring that reached 100% at three lessons would be a false statement.
- The whole card is one link to `#/course/035572`. It never deep-links into a lesson; the
  course page shows where the learner stopped (same rule as the hub, `HUB_LLD.md` §13).

The home "continue" card (`ProgressSection`) follows `lastVisited` as today. If `lastVisited`
is a course lesson that is not completed, it continues there. Otherwise it behaves exactly as
today over the six core lessons. The home progress ring and the accuracy ring stay scoped to
the six core lessons (§9.2).

### 3.2 The course page

Top to bottom, in one `max-w-5xl` column like the rest of the app.

1. **Back chip** (`.plate-chip`): "אקדמיית המתמטיקה" → `#/`.
2. **Header plate**: eyebrow chips as on the card, `h1` "חלק ב: הכנה לבגרות במתמטיקה 5 יחידות - שאלון 572 (035572), התוכנית החדשה", the lede
   (§10 `course.lede`), the disclaimer line (`course.disclaimer`), and the exam-structure line
   only if Guy approves it (§15 question 6).
3. **English note** (EN mode only; §8).
4. **Continue card** (`elev-2`, `data-fab-avoid` not needed, it is not at the bottom): shown
   when the learner has any course progress. "כאן עצרתם" + the lesson number and title + pill.
   On a first visit it reads "מאיפה מתחילים?" with three plain links: lesson 01, and the three
   other lessons that depend only on earlier grades (16, 29, 45), each named by its topic.
5. **Order switch**: a two-option segmented control (`role="radiogroup"`).
   - "לפי סדר התוכנית" (default): vectors, analytic geometry, calculus, complex numbers.
   - "לפי פריסת ההוראה": analytic geometry, calculus, vectors, complex numbers.
   - One sentence under it (`course.orderNote`). The switch reorders the four topic groups and
     nothing else. Lesson numbers do not change (they are ids, and the plans refer to each
     other by number). The choice is stored in `localStorage` under `academy-math:b572-order`
     (a per-viewer convenience, read in a try/catch; absent or invalid means `curriculum`).
   - "Next lesson" inside the course follows the chosen order.
6. **Four topic groups.** Each is a plate heading (topic title, "N מתוך M", hours chip
   "כ-50 שעות") followed by a list of rows.
   - **390 px**: each group is a disclosure (`<details>`-like, a button with
     `aria-expanded`). Open by default: the group that holds the continue lesson, or the first
     group in the chosen order on a first visit. The others are closed. Nothing is locked; a
     closed group is one tap.
   - **1440 px**: all four open, rows in two columns (`grid-cols-2`, filled column-first so
     numbers read down).
7. **Row** (`elev-1 is-link`, min-height 56 px, a single `<a>`): number in a `.num` chip
   (`02`), title, and at the end a state mark: check icon + "הושלם" (sr-only text), or the
   "כאן עצרתם" chip on the continue lesson. No description line, no signature graphic: 53 rows
   must scan fast.
   - **Enrichment lessons** (15, 28, 44, 53) carry a `רשות` chip and sit in their topic, in
     place, after a hairline with the caption "העשרה, לא חלק מחומר החובה". They are plain
     links. They do not count in "N מתוך M" or in the ring, and they have their own line under
     the ring once one is done: "ועוד N שיעורי רשות".
   - **A lesson that is not published yet** is a row without a link: `aria-disabled="true"`,
     muted text colour (`--muted-g`, which holds 4.5:1 on glass), a `בכתיבה` chip. This is not
     a lock: there is no content behind it. Rule 7 is about content that exists.
8. **Prerequisites are information, never a gate.** They are shown on the lesson page (§4.2),
   as links. The course page does not draw the dependency graph in the first release.
9. Footer plate as on the home page.

## 4. The lesson page

Route `#/lesson/:lessonId`. `LessonPage` looks the id up first in `LESSONS` (the six), then in
the course outline. A course lesson renders `CourseLessonPage`, loaded lazily (§7). Unknown id:
redirect to `/` as today.

### 4.1 Principles

- **One sheet per section, not one sheet for the lesson.** Nine glass sheets with the napkin
  field visible in the gaps: the page keeps its rhythm, a section is a unit the learner can
  aim for, and only one or two frosted sheets are on screen at a time (R4.4 allows ten).
- **Practice solutions are hidden until asked. Worked examples are open.** A worked example is
  the teaching; hiding it would put six taps between the learner and the explanation. A
  practice solution is the answer to an exercise; showing it removes the exercise.
- **A solution sits under its own question.** The separate "פתרונות מפורטים" section is not
  rendered; each solution is attached to its item (§2.4 rule 2).
- **Nothing is collapsed that the learner needs to read in order**, except practice solutions
  and self-check answers.

### 4.2 Blocks, top to bottom

1. **Back chip**: "כל שיעורי המסלול" → `#/course/035572`.
2. **Position** (`CoursePosition`): "שיעור 2 מתוך 15 בווקטורים" and a segmented bar of the
   lessons of **this topic** (9 to 16 segments; at 358 px the narrowest segment is about 19 px
   with 3 px gaps). Enrichment segments are hollow. Same states and aria pattern as
   `LessonPosition`.
3. **Header sheet** (`.plate.read`): `h1` = the lesson title; chips: `שיעור 02`, the topic,
   `כ-90 דקות` (from `meta.minutes`), `רשות` when optional; "סעיפי התוכנית: ..." in
   `--ink-2`; "לפני השיעור הזה:" followed by the prerequisite lessons as links (from
   `outline.requires`; when empty, the plan's own `prerequisitesLine` as text); the plan's
   disclaimer line.
4. **English note** (EN mode only; §8).
5. **Section navigation** (§4.3).
6. **Section sheets**, each `<section id="s-...">` with an `h2`, each a `.plate.read`:
   1. **מטרות** — the list.
   2. **ידע מקדים** — the list.
   3. **הסבר מלא** — the numbered parts as `h3`, prose in `.lesson-prose` with
      `max-width: 68ch`.
   4. **דוגמאות פתורות** — each example is a block inside the sheet, separated by a hairline:
      tag chip (§5), `h3` title, the problem, then the solution under a small caption "פתרון".
      A Bagrut example shows its citation line and source link under the title.
   5. **תרגול מדורג** — a three-option segmented control: "רמה א · בסיסי", "רמה ב · בינוני",
      "רמה ג · ברמת בגרות" (`role="tablist"`, arrow keys, roving tabindex; the selected level
      is component state, default א). Under it the items of that level. Each item is a
      **well** (`--g-well`, no blur: glass inside glass is banned, R4.4): key in a `.num` chip
      (`א1`), tag chip, the problem, and a disclosure button "הצגת הפתרון" / "הסתרת הפתרון"
      (`aria-expanded`, `aria-controls`). The solution renders (and its formulas are typeset)
      only when opened. A tag legend sits once above the items (§5).
   6. **טעויות נפוצות** — the numbered list, each entry a well.
   7. **מבדק הבנה** — the self-check (§4.4).
   8. **מקורות** — the sources list; under it a closed disclosure "הערות על התוכנית" holding
      `notes` (§15 question 5).
7. **Completion strip** (after the self-check is finished, §4.4) and **prev/next nav**
   (`data-fab-avoid`): previous and next lesson in the chosen order across the whole course,
   skipping unpublished lessons, plus "כל שיעורי המסלול". An enrichment lesson is in the
   sequence; the "next" label on the lesson before it names both: the enrichment lesson with
   its `רשות` chip, and a second link "דילוג לשיעור NN" to the next required one.

### 4.3 Section navigation

Eight targets: מטרות, ידע מקדים, הסבר, דוגמאות, תרגול, טעויות, מבדק, מקורות.

- **390 px**: a sticky strip directly under the top bar, one row, horizontally scrollable,
  chips 36 px high (hit area 44 px). The strip is **opaque glass without blur** (the
  `--g-bar-clear` alpha, `backdrop-filter: none`): R4.4 forbids backdrop-filter on a
  horizontally scrolling element. The active chip follows the reading position (an
  `IntersectionObserver` on the sections) and the strip scrolls it into view. The strip is
  LTR/RTL aware through logical properties; in Hebrew the first chip is at the right.
- **1440 px**: a sticky side list in the start-side margin (220 px, `top` = bar height +
  16 px), the same eight links as a vertical list in a `.plate`, active item marked with the
  accent edge. The reading column stays 68ch. Layout: `grid-template-columns: 220px
  minmax(0, 1fr)` from `lg`; below `lg` the strip is used.
- **Targets are buttons, not `href="#..."`.** The app uses `HashRouter`; a fragment link would
  replace the route. A chip calls `scrollIntoView({ block: 'start' })` (instant under
  `prefers-reduced-motion`, smooth otherwise) and moves focus to the section's `h2`
  (`tabIndex={-1}`). Sections set `scroll-margin-top` = bar + strip height + 12 px.
- `Shell` scrolls to top on a path change. That stays; in-page jumps do not change the path.

### 4.4 The self-check

The plans' "מבדק הבנה" is six open questions with a model answer. The site shows it as a
**self-marked check**, not as a quiz:

- Each question is a well: number, question, a button "הצגת התשובה". After the answer is shown,
  two buttons appear: "ידעתי" and "עוד לא". The choice is stored (§9.1) and can be changed.
- Above the list: "סימנתם N מתוך 6".
- **The lesson is completed when every self-check question is marked**, either way. This
  mirrors the existing rule (finishing the quiz completes the lesson) and stays honest: the
  app cannot grade an open answer and does not pretend to. `completeLesson(id)` is called once.
- After completion a strip appears (`role="status"`): "השיעור סומן כהושלם." If any question is
  marked "עוד לא": "סימנתם N שאלות לחזרה." and those wells keep a small "לחזרה" chip. No
  score, no percentage, no colour judgement on the learner (calm, never pushy).
- Self-check marks do **not** feed `attempts` or the accuracy ring. That ring reports
  auto-checked answers; a self-report is a different thing and is not mixed in.
- The existing `Quiz` component is not used on course lessons.

### 4.5 Typography and measure

- Prose: `.lesson-prose` as today (1.08rem / 1.8, 1.15rem from 768 px), `--ink-2`,
  `max-width: 68ch`, `text-wrap: pretty`. `h2` 1.35rem / 700, `h3` 1.12rem / 600, both `--ink`.
- Inline formulas inherit the prose colour and are sized `1.02em` (KaTeX's default 1.21em is
  too large beside Rubik Hebrew; check the x-height by eye at both widths and record the final
  value here).
- Display formulas: centred, in a block with `overflow-x: auto`, `direction: ltr`,
  `padding-block: 6px` (so a tall fraction's edge is not clipped) and no background of its
  own. A formula wider than the sheet scrolls inside its block; the page never scrolls
  sideways. The scroller has `tabindex="0"`, `role="group"` and an `aria-label` ("נוסחה,
  אפשר לגלול לצדדים") only when it actually overflows.
- Tables: wrapped in the same kind of scroller; `th` and `td` align to the start; cell
  padding 8/10 px; hairline rows.
- Tap targets 44 px. Disclosure buttons are full-width at 390 px.

## 5. Provenance tags and citations

| In the plan | Chip text | Style |
|---|---|---|
| `[מקורית]` | `שאלה מקורית` | neutral chip: `--ink-2` text on a well |
| `[מהתוכנית]` | `מתוך תוכנית הלימודים` | accent chip: `--accent-g` text, accent 1 px edge |
| `[בגרות]` | `מבחינת בגרות` | filled chip: `--on-accent` on `--accent`, check 4.5:1 |

- The chip is text, never colour alone.
- A legend, once above the practice items and once above the examples, in `--ink-2`:
  "שאלה מקורית נכתבה למסלול הזה. 'מתוך תוכנית הלימודים' היא דוגמה שמופיעה במסמך התוכנית.
  'מבחינת בגרות' היא שאלה משאלון שפורסם, עם ציון המועד."
  (Confirm the middle sentence against how the course map defines the tag before shipping;
  rule 6.)
- A Bagrut item shows its citation as the plan wrote it (session, sitting, question, clause),
  with the numbers as LTR islands where the bidi test (§2.6) requires, and a link
  "לשאלון באתר משרד החינוך" that opens in a new tab (`target="_blank" rel="noopener
  noreferrer"`), with an external-link icon and sr-only text "נפתח בלשונית חדשה". The link is
  the URL in the plan. The site does not host or copy the exam PDF.
- "בסרטוט: ..." paragraphs are shown as the plan wrote them, with a small caption chip
  "תיאור הסרטוט" so the learner understands that the figure is described and not drawn.

## 6. Math rendering

### 6.1 Library: KaTeX

KaTeX `0.16.x`, pinned exactly in `dependencies`. It typesets every command the plans use
(checked on all 2,338 formulas of lessons 01 to 03: `\underline`, `\overrightarrow`, `\frac`,
`\dfrac`, `\sqrt`, `\left`/`\right`, `\parallel`, `\sphericalangle`, `\Longleftrightarrow`,
`\text`, `\mathrm` and the rest). MathJax is three times the size and slower; native MathML
alone is not reliable on Android, where there is no maths font.

### 6.2 Runtime, not build time

**The lesson chunk carries TeX source; KaTeX typesets it in the browser.** This is the reverse
of the first instinct, and the measurement decides it:

| | Pre-rendered at build time | Typeset at run time |
|---|---|---|
| Size of one lesson's formulas | 1.1 to 1.4 MB of HTML (20 to 26 KB gzip); 0.9 to 1.1 MB after de-duplicating | the TeX is already in the 55 KB of text |
| 53 lessons committed under `docs/` | 60 to 75 MB, and every content fix re-commits about 1 MB | about 4 MB in total |
| Phone work per lesson | parse over 1 MB of HTML | typeset on demand; all 897 formulas of lesson 02 take 28 to 68 ms in Node on the build machine |
| Extra download | none | KaTeX JS once: 272 KB, 76 KB gzip, cached for all 53 lessons |

Build output is committed (rule 4), so pre-rendering would grow the repository by tens of MB
and by 1 MB per edit. Run time costs one cached 76 KB download. Build-time checking is kept:
the content test (§2.6) typesets every formula with `throwOnError: true`, so a formula that
fails can never reach the site.

Rules for the renderer (`src/course035572/Tex.tsx`):

- `katex.renderToString(tex, { displayMode, output: 'htmlAndMathml', throwOnError: false,
  trust: false, strict: (code) => code === 'unicodeTextInMathMode' ? 'ignore' : 'warn' })`.
  `htmlAndMathml` keeps the MathML for screen readers; the size cost is in memory only.
  `throwOnError: false` is the safety net in the browser (the test is the gate); a failed
  formula shows its TeX source in the error colour and logs once.
- The Hebrew exception is needed: 6 of the 2,338 formulas put a Hebrew unit inside `\text{}`
  (`\text{ ק"מ}`, `\text{ ניוטון}`). KaTeX has no Hebrew glyph metrics; it renders them in
  the fallback font. Set `.katex .text { font-family: inherit }` inside the course so they
  use Rubik, and check those six by eye (acceptance 22).
- **Memoise by `(tex, displayMode)`** in a module-level `Map`: a lesson has about 330 unique
  formulas among 620 to 900.
- **Typeset by section, on demand.** A section typesets when it comes within one viewport of
  the screen (`IntersectionObserver`, `rootMargin: '100% 0px'`); a practice solution and a
  self-check answer typeset when opened. Until then a formula shows its TeX in a `<code>`
  with the same isolation, so there is never a blank. With `content-visibility: auto` and
  `contain-intrinsic-size` on each section, the first paint handles the header and the first
  two sections only (about 20 formulas).
- KaTeX JS and CSS are imported only from `CourseLessonPage`, so they are in the lazy chunk
  group and the six existing lessons and the home page do not load them.
- **Fonts.** Import `katex/dist/katex.min.css`. Vite emits KaTeX's 60 font files (1.2 MB,
  three formats) into `docs/subjects/math/assets/` once; their hashed names do not change
  between builds. A browser downloads only the woff2 files of the faces a page uses: Main
  Regular 26 KB, Math Italic 16 KB, Size3 4 KB, AMS 28 KB, about 75 KB. Add
  `font-display: swap` behaviour by importing `katex-swap.min.css` instead if the first
  formula flashes blank on a slow connection (check in acceptance 27 and record which file).

### 6.3 RTL isolation

- Every formula's wrapper is `<span class="tex" dir="ltr">` (inline) or
  `<div class="tex-block" dir="ltr">` (display), with
  `.tex, .tex-block { direction: ltr; unicode-bidi: isolate; }`. Inline also gets
  `white-space: nowrap` up to a length limit: a formula whose TeX is longer than 60 characters
  is allowed to wrap at KaTeX's own break points (`white-space: normal`), because a 225
  character inline formula cannot fit 358 px.
- A sentence such as "הווקטור $\underline{u}$ שווה ל-$2\underline{v}$" must read right to
  left with each formula internally left to right, and the Hebrew punctuation after a formula
  must stay on the formula's left. The isolate does that; acceptance 20 checks three named
  sentences.
- The reading container is always `dir="rtl" lang="he"`, in English mode too (§8).
- Nothing in KaTeX's output is mirrored by a global RTL rule: there must be no
  `[dir="rtl"] *` transform or `text-align` rule that reaches inside `.katex`. Acceptance 19
  checks the computed `direction` of `.katex` and of a fraction's numerator.

## 7. Performance: one chunk per lesson

- `src/course035572/index.ts` exposes
  `loadCourseLesson(id): Promise<CourseLesson>` over
  `import.meta.glob('../../curriculum/035572/lessons/*.md', { query: '?plan', import: 'default' })`
  (not eager). Vite makes one chunk per lesson: about 60 to 90 KB raw, about 20 KB gzip
  (estimate from the 55 KB sources; record the real numbers in the PR).
- The **outline** (§2.5) is the only course data in the main bundle: 53 rows of id, number,
  topic, title, flags and edges, about 6 KB.
- `CourseHomePage` and `CourseLessonPage` are `React.lazy` routes. The main bundle grows by
  the outline, the home card and the route stubs only. **Budget: the main JS file grows by
  less than 15 KB raw** (811 KB today). Check with `ls -l` before and after.
- Loading state: the header sheet renders at once from the outline (number, title, topic,
  position); the sections show three skeleton sheets (static blocks, no shimmer loop: the
  Paper layer is the only infinite motion allowed). Under `prefers-reduced-motion` they are
  the same static blocks.
- Failure state (chunk fails to load, offline): a plate with "לא הצלחנו לטעון את השיעור."
  and a "ניסיון נוסף" button that retries the import. No error boundary crash.
- Prefetch: when a course lesson is open, prefetch the next lesson's chunk on idle
  (`requestIdleCallback`, skipped under Save-Data). Do not prefetch from the course page.
- `docs/` grows by about 53 lesson chunks (4 MB when all are published) plus KaTeX (272 KB JS,
  24 KB CSS, 1.2 MB fonts once). Chunk file names carry content hashes, so editing one lesson
  re-commits one file.

## 8. English mode

The site chrome follows the language toggle. The course content is Hebrew whatever the toggle
says.

- **Home, EN**: the course card's chrome is English (`course.*` keys in `en.json`): eyebrow
  "5 units · Grade 12 · Questionnaire 035572", chip "Hebrew only", title "Part B: 5-unit math
  Bagrut prep - questionnaire 572 (035572), new curriculum", body as in §10. No Hebrew text on the card.
- **Course page, EN**: header, order switch, progress and row states in English. Directly
  under the header plate, a note plate (`.plate`, an info icon, `role="note"`):
  "This course is written in Hebrew only. The lesson titles and the lessons are shown in
  Hebrew." with a button "Switch the site to Hebrew" that sets the locale (the same action as
  the top-bar toggle). Topic titles come from `en.json`. Lesson titles are Hebrew: each title
  is `<bdi lang="he" dir="rtl">` inside an LTR row, so the number chip stays at the start
  (left) and the Hebrew title reads correctly after it.
- **Lesson page, EN**: back chip, position, section navigation labels, disclosure buttons,
  tag chips, the self-check buttons and prev/next are English. The same note plate sits under
  the header sheet. Everything from the lesson file sits in one container
  `<div lang="he" dir="rtl">`: sheets align right, lists and tables run right to left,
  formulas stay LTR islands. Section `h2` headings come from the UI strings (English in EN
  mode) and sit outside that container's direction: give the `h2` `dir="auto"`.
- At 390 px the note plate is at most three lines and the button is full width. It is shown on
  every course page and lesson in EN mode; it is not dismissible (it is short, and a
  dismissed note would leave an unexplained Hebrew page on the next visit).
- `<html lang>` stays `en` in EN mode; the Hebrew container's `lang="he"` is what screen
  readers and hyphenation follow.

## 9. Progress

### 9.1 Store (`academy-math:v1`, version stays 1)

- **`lessonsCompleted` and `lastVisited` are reused.** Course lessons are lessons; one map and
  one pointer keep "continue", the hub row and the merge logic working without a second code
  path. Keys are the `NN-slug` ids.
- **One new field**: `selfCheck: Record<lessonId, Record<questionNumber, 'knew' | 'review'>>`.
  New action `markSelfCheck(lessonId, n, value)`. At most 53 × 6 small entries.
- `sanitisePersisted` gains the field: not an object → `{}`; keep only entries whose lesson id
  matches the id pattern, whose key is an integer 1 to 20 and whose value is one of the two
  strings. A record written before this release has no `selfCheck`; that is `{}`, not an error.
- `mergePersisted` unions `selfCheck` the way it unions completions (in-memory entries win per
  question). The existing `hydrated`-before-`visitLesson` rule applies to `CourseLessonPage`
  exactly as to `LessonPage` (CLAUDE.md, "Your courses" gotcha). Add the same test.
- No migration and no version bump: the change is additive and old code ignores the field.
- The hub reads only `lessonsCompleted` and `lastVisited`; their shape is unchanged.

### 9.2 Selectors

- `computeCourseProgress`, `computeTopicProgress`, `computeAccuracy`, `computeNextLesson` keep
  defaulting to `LESSONS` (the six). The home ring stays "N of 6".
- New pure functions in `src/course035572/progress.ts`, with tests:
  - `computeTrackProgress(outline, completed)` → `{ done, required, optionalDone, byTopic }`.
    `required` is all non-optional outline lessons (49), published or not.
  - `computeTrackNext(outline, published, completed, lastVisited, order)` → the lesson to
    continue: `lastVisited` if it is a published course lesson and not completed; otherwise
    the first published, not completed, required lesson in the chosen order; otherwise `null`.
  - `computeTopicPosition(outline, id)` → `{ n, total, topic }` for the position bar.
- `computeContinue` on the home page: a small wrapper that returns the course lesson when
  `lastVisited` is a course id, and today's `computeNextLesson` otherwise.

### 9.3 Achievements

Existing ids keep their exact conditions and keep being evaluated over the six core lessons
(`evaluateAchievements(input, LESSONS)`), so "אקדמיית המתמטיקה, הושלמה" still means the six.
Its body text gains nothing and loses nothing.

New ids, evaluated by a second pure function `evaluateTrackAchievements(input, outline)`,
added to `ACHIEVEMENT_IDS` (so `sanitize` keeps them):

| id | Condition |
|---|---|
| `b572-first` | one course lesson completed |
| `b572-vectors` | all required lessons of the topic completed (01 to 14) |
| `b572-analytic` | all required lessons 16 to 27 |
| `b572-calculus` | all required lessons 29 to 43 |
| `b572-complex` | all required lessons 45 to 52 |
| `b572-enrichment` | one enrichment lesson completed |
| `b572-all` | all 49 required lessons completed |

A topic achievement is evaluated against the outline, not against what is published, so it
cannot be earned while part of the topic is unwritten. No streaks, no time-based badge.

### 9.4 The hub

`docs/hub/hub.js` and `docs/index.html` change in the **same PR** that first publishes a course
lesson (CLAUDE.md, "The hub reads this storage").

- `parse()` today counts every completed id. Add an optional `counted` list to a source: when
  present, `done` = the number of completed ids that are in `counted`. Without this the Math
  ring over-counts as soon as a course lesson is completed.
- `SOURCES.math`:
  - `order`: the six ids, then every **published** course id in curriculum order.
  - `counted`: the six ids plus every published **required** course id.
  - `total`: `counted.length`. With lessons 01 to 03 published: 9.
  - `lessonUrl`, `lastVisited`, `key`, `home`: unchanged.
- `TITLES`: one entry per published course id: `he` = the lesson's title; `en` = a generic
  label, "Questionnaire 035572 · lesson 2" (not a translation of content, so the Hebrew-only
  decision holds on the hub too).
- Tile copy in `docs/index.html` (`meta-first`): the lesson count becomes the same `total`,
  and the topic count is computed the same way (two topics, plus the course topics that have a
  published lesson). With 01 to 03 published: "9 שיעורים · 3 נושאים" / "9 lessons · 3 topics".
  The tile's promise line and preview do not change.
- **A sync test in `apps/math`** (`src/course035572/__tests__/hubSync.test.ts`) reads
  `../../docs/hub/hub.js` and `../../docs/index.html` as text and asserts: `total`, `order`,
  `counted` and the Hebrew `TITLES` equal what the outline and the published lessons give, and
  the tile's number equals `total`. Publishing a lesson without updating the hub then fails
  `npm run check`. (This is the first test that reads across the app boundary. It reads text;
  it imports no hub code.)
- A learner who finished the six lessons sees the hub ring move from 6 of 6 to 6 of 9. That is
  true, and it is the cost of one tile for one subject. §15 question 2 offers the alternative.

## 10. Copy

All chrome strings go in **both** `locales/he.json` and `locales/en.json`. The English keys
must exist even though the content is Hebrew only: the key-parity test (and, after the shared
Bench merge, `packages/bench/src/i18n/requiredKeys.test.ts`) asserts identical key sets, and an
English visitor sees this chrome. No string says "free", "official", "certified" or "all the
material"; "פיילוט" is the only status word.

| Key | Hebrew | English |
|---|---|---|
| `home.tracksTitle` | מסלולים | Tracks |
| `course.eyebrow` | 5 יח"ל · כיתה י"ב · שאלון 035572 | 5 units · Grade 12 · Questionnaire 035572 |
| `course.hebrewOnlyChip` | בעברית בלבד | Hebrew only |
| `course.pilotChip` | פיילוט | Pilot |
| `course.title` | חלק ב: הכנה לבגרות במתמטיקה 5 יחידות - שאלון 572 (035572), התוכנית החדשה | Part B: 5-unit math Bagrut prep - questionnaire 572 (035572), new curriculum |
| `course.cardBody` | וקטורים, גאומטריה אנליטית, חדו"א של פונקציות מעריכיות ולוגריתמיות ומספרים מרוכבים. שיעורים מלאים עם דוגמאות פתורות ותרגול בשלוש רמות. | Vectors, analytic geometry, calculus of exponential and logarithmic functions, and complex numbers. Full lessons with worked examples and practice at three levels. |
| `course.lede` | 53 שיעורים בארבעה נושאים, לפי תוכנית הלימודים של 5 יח"ל לכיתה י"ב. בכל שיעור הסבר מלא, דוגמאות פתורות, תרגול מדורג עם פתרונות, ומבדק הבנה. | 53 lessons in four topics, following the 5-unit curriculum for grade 12. Each lesson has a full explanation, worked examples, graded practice with solutions, and a self-check. |
| `course.disclaimer` | כלי לימוד עצמאי. אינו מסמך רשמי של משרד החינוך ואינו תחליף להוראה בכיתה. | An independent study tool. Not an official Ministry of Education document, and not a substitute for classroom teaching. |
| `course.progress` | {{done}} מתוך {{total}} שיעורי חובה | {{done}} of {{total}} required lessons |
| `course.optionalDone_one` | ועוד שיעור רשות אחד | and 1 enrichment lesson |
| `course.optionalDone_other` | ועוד {{count}} שיעורי רשות | and {{count}} enrichment lessons |
| `course.publishedSoFar` | פורסמו עד כה {{count}} שיעורים. השאר בכתיבה. | {{count}} lessons published so far. The rest are being written. |
| `course.start` / `continue` / `review` | התחלה / המשך / חזרה | Start / Continue / Review |
| `course.whereToStart` | מאיפה מתחילים? | Where to start? |
| `course.whereToStartBody` | אפשר להתחיל מכל אחד מארבעת הנושאים. כל אחד מהם נשען רק על חומר של כיתות קודמות. | You can start from any of the four topics. Each one rests only on material from earlier grades. |
| `course.hereStopped` | כאן עצרתם | You stopped here |
| `course.orderLabel` | סדר הנושאים | Topic order |
| `course.orderCurriculum` | לפי סדר התוכנית | Curriculum order |
| `course.orderLayout` | לפי פריסת ההוראה | Teaching-layout order |
| `course.orderNote` | פריסת ההוראה של משרד החינוך לשנת תשפ"ז ממליצה על סדר אחר מזה של התוכנית. זו המלצה בלבד, ושני הסדרים אפשריים. מספרי השיעורים לא משתנים. | The Ministry's teaching layout for 2026-27 recommends a different order from the curriculum's. It is only a recommendation, and both orders work. Lesson numbers do not change. |
| `course.topic.vectors` | וקטורים | Vectors |
| `course.topic.analytic` | גאומטריה אנליטית | Analytic geometry |
| `course.topic.calculus` | חדו"א של פונקציות מעריכיות ולוגריתמיות | Calculus of exponential and logarithmic functions |
| `course.topic.complex` | מספרים מרוכבים | Complex numbers |
| `course.topicHours` | כ-{{hours}} שעות | about {{hours}} hours |
| `course.topicProgress` | {{done}} מתוך {{total}} | {{done}} of {{total}} |
| `course.optionalChip` | רשות | Enrichment |
| `course.optionalCaption` | העשרה, לא חלק מחומר החובה | Enrichment, not part of the required material |
| `course.inWritingChip` | בכתיבה | Being written |
| `course.rowDone` | הושלם | Done |
| `course.enNote` | (not shown in Hebrew; keep the key with the Hebrew text "המסלול הזה כתוב בעברית בלבד.") | This course is written in Hebrew only. The lesson titles and the lessons are shown in Hebrew. |
| `course.enNoteCta` | מעבר לעברית | Switch the site to Hebrew |
| `course.back` | אקדמיית המתמטיקה | Math Academy |
| `clesson.back` | כל שיעורי המסלול | All lessons in the track |
| `clesson.position` | שיעור {{n}} מתוך {{total}} ב{{topic}} | Lesson {{n}} of {{total}} in {{topic}} |
| `clesson.lessonChip` | שיעור {{n}} | Lesson {{n}} |
| `clesson.minutes` | כ-{{count}} דקות | about {{count}} min |
| `clesson.syllabusItems` | סעיפי התוכנית: | Curriculum items: |
| `clesson.before` | לפני השיעור הזה: | Before this lesson: |
| `clesson.sectionsNav` | חלקי השיעור | Lesson sections |
| `clesson.sec.goals` | מטרות | Goals |
| `clesson.sec.prereq` | ידע מקדים | Prior knowledge |
| `clesson.sec.explain` | הסבר | Explanation |
| `clesson.sec.examples` | דוגמאות | Examples |
| `clesson.sec.practice` | תרגול | Practice |
| `clesson.sec.mistakes` | טעויות נפוצות | Common mistakes |
| `clesson.sec.check` | מבדק הבנה | Self-check |
| `clesson.sec.sources` | מקורות | Sources |
| `clesson.h.explain` | הסבר מלא | Full explanation |
| `clesson.h.examples` | דוגמאות פתורות | Worked examples |
| `clesson.h.practice` | תרגול מדורג | Graded practice |
| `clesson.solution` | פתרון | Solution |
| `clesson.level.a` | רמה א · בסיסי | Level A · basic |
| `clesson.level.b` | רמה ב · בינוני | Level B · intermediate |
| `clesson.level.c` | רמה ג · ברמת בגרות | Level C · Bagrut level |
| `clesson.showSolution` | הצגת הפתרון | Show the solution |
| `clesson.hideSolution` | הסתרת הפתרון | Hide the solution |
| `clesson.tag.original` | שאלה מקורית | Original question |
| `clesson.tag.curriculum` | מתוך תוכנית הלימודים | From the curriculum document |
| `clesson.tag.bagrut` | מבחינת בגרות | From a Bagrut exam |
| `clesson.tagLegend` | (the sentence in §5) | "Original" was written for this track. "From the curriculum document" appears in the curriculum itself. "From a Bagrut exam" is taken from a published questionnaire, with its sitting. |
| `clesson.examLink` | לשאלון באתר משרד החינוך | The questionnaire on the Ministry's site |
| `clesson.newTab` | נפתח בלשונית חדשה | opens in a new tab |
| `clesson.figureChip` | תיאור הסרטוט | Figure description |
| `clesson.formulaScroll` | נוסחה, אפשר לגלול לצדדים | Formula, scrolls sideways |
| `clesson.tableScroll` | טבלה, אפשר לגלול לצדדים | Table, scrolls sideways |
| `clesson.check.count` | סימנתם {{done}} מתוך {{total}} | {{done}} of {{total}} marked |
| `clesson.check.show` | הצגת התשובה | Show the answer |
| `clesson.check.hide` | הסתרת התשובה | Hide the answer |
| `clesson.check.knew` | ידעתי | I knew it |
| `clesson.check.review` | עוד לא | Not yet |
| `clesson.check.reviewChip` | לחזרה | To review |
| `clesson.check.intro` | ענו לעצמכם, ואז בדקו מול התשובה. הסימון נשמר רק במכשיר הזה. | Answer for yourself, then compare with the answer. Your marks are saved on this device only. |
| `clesson.done` | השיעור סומן כהושלם. | The lesson is marked as done. |
| `clesson.doneReview_one` | סימנתם שאלה אחת לחזרה. | You marked 1 question to review. |
| `clesson.doneReview_other` | סימנתם {{count}} שאלות לחזרה. | You marked {{count}} questions to review. |
| `clesson.notes` | הערות על התוכנית | Notes on the curriculum |
| `clesson.next` / `prev` | השיעור הבא / השיעור הקודם | Next lesson / Previous lesson |
| `clesson.skipTo` | דילוג לשיעור {{n}} | Skip to lesson {{n}} |
| `clesson.loadError` | לא הצלחנו לטעון את השיעור. | We could not load the lesson. |
| `clesson.retry` | ניסיון נוסף | Try again |
| `achievements.b572-first` | צעד ראשון במסלול / סיימתם שיעור ראשון במסלול 035572. | First step on the track / You finished your first lesson on the 035572 track. |
| `achievements.b572-vectors` | וקטורים, הושלם / סיימתם את כל שיעורי החובה בווקטורים. | Vectors, done / You finished every required vectors lesson. |
| `achievements.b572-analytic` | גאומטריה אנליטית, הושלם / סיימתם את כל שיעורי החובה בגאומטריה אנליטית. | Analytic geometry, done / You finished every required analytic geometry lesson. |
| `achievements.b572-calculus` | חדו"א, הושלם / סיימתם את כל שיעורי החובה בחדו"א. | Calculus, done / You finished every required calculus lesson. |
| `achievements.b572-complex` | מספרים מרוכבים, הושלם / סיימתם את כל שיעורי החובה במספרים מרוכבים. | Complex numbers, done / You finished every required complex numbers lesson. |
| `achievements.b572-enrichment` | מעבר לחובה / סיימתם שיעור רשות. | Beyond the required / You finished an enrichment lesson. |
| `achievements.b572-all` | המסלול הושלם / סיימתם את כל 49 שיעורי החובה במסלול. | Track complete / You finished all 49 required lessons on the track. |

Notes on the copy:

- "53", "49" in `course.lede` and `b572-all` are written as `{{total}}` / `{{required}}`
  interpolations fed from the outline in the implementation; the table shows the rendered text.
- `course.orderNote` states a fact about a Ministry document. It is taken from the course map
  (section on the פריסה, pages 6 to 7). Re-read that section when implementing and keep the
  sentence no stronger than the map's.
- Existing `home.curriculumNote` already says "כלי לימוד, לא קורס הכנה מוסמך". The course title
  uses "מסלול הכנה"; the disclaimer line sits directly under it. See §15 question 1.
- Hebrew punctuation: ASCII `"` inside `יח"ל`, `י"ב`, `חדו"א`, `תשפ"ז` as in the existing
  locale file.

## 11. Edge cases and empty states

1. **Only some lessons are published** (the state at first release: 3 of 53). The course card
   and page show the "פורסמו עד כה" line; unpublished rows are non-links with the `בכתיבה`
   chip; a topic with no published lesson stays visible with all rows in that state (the
   outline is real; hiding it would hide the course's shape). Rings use 49.
2. **No published lesson at all** (the feature merged before any lesson is approved): the home
   card is not rendered and `#/course/035572` redirects to `/`. No "coming soon" card: the
   site does not advertise what it cannot show.
3. **First visit** (no stored data): card says "התחלה", ring 0 of 49, course page shows
   "מאיפה מתחילים?", every group heading "0 מתוך N".
4. **Deep link to an unpublished or unknown course id**: redirect to `#/course/035572`
   (unpublished but in the outline) or `/` (unknown).
5. **`lastVisited` points to a lesson that was later unpublished or renamed**: `computeTrackNext`
   ignores it; the hub already ignores unknown ids.
6. **A completed id that is no longer in the outline**: ignored by every selector; never
   deleted from storage.
7. **Corrupted `selfCheck`**: sanitised to `{}`; the lesson still renders.
8. **Chunk load failure / offline**: §7 failure state. Math is not a PWA; there is no offline
   promise.
9. **KaTeX fails to load** (script chunk blocked): formulas stay as isolated TeX source in
   `<code>`; the page is readable; one console warning.
10. **A formula wider than the sheet**: scrolls inside its block; `scrollWidth === clientWidth`
    on `<html>` still holds.
11. **A very long inline formula** (over 60 characters): wraps at KaTeX break points.
12. **JavaScript `IntersectionObserver` missing**: typeset everything at once, highlight no
    chip.
13. **Print** (`@media print`): all sections visible, practice solutions and self-check
    answers stay closed (print the exercise, not the answer), the strip, top bar, feedback
    pill and Paper canvas hidden, sheets solid white, formulas not clipped
    (`overflow: visible`).
14. **`data-paper` absent** (weak device, engine stood down): sheets are the solid cards the
    skin already defines; nothing in this feature depends on blur.
15. **Feedback pill**: the lesson's bottom nav and the completion strip carry `data-fab-avoid`.
    The sticky section strip is at the top and does not need it.
16. **Switching language inside a lesson**: the chrome changes, the content container keeps
    `dir="rtl"`, the scroll position is kept, the note plate appears or disappears.
17. **Level tabs and a deep position**: switching level does not scroll the page.
18. **Theme switch**: KaTeX uses `currentColor`; no formula keeps the old theme's colour.

## 12. The Paper layer and glass, for long text

- **No text on the field.** Every block in §3 and §4 is a `.plate`, a `.plate.read`, an
  `elev-*` card, a `.plate-chip` or the opaque strip. The R9 item 7 mechanical check runs on
  the course page and the lesson page.
- **Reading sheets use the existing `.read` tier** (bench alpha 0.56 light / 0.64 dark with
  the blur; `--g-bench-clear` 0.88 without). `BACKGROUND_LLD.md` R12 measured its worst-case
  contrast at 5.61:1 light and 5.07:1 dark for the weakest glass text, and at 6.06:1 or more
  for `--ink-2`, the prose colour. **No new alpha and no new ink is introduced.** Formulas
  draw in `currentColor`, so they hold the same ratio as the prose around them.
- KaTeX's fraction bars and radical lines are 0.04em thick, about 0.7 px at 17 px. They pass
  on contrast and can still look faint on a busy napkin. Acceptance 25 samples three display
  formulas over the densest napkin, light and dark. If they read as faint, the fix is
  `.katex .frac-line { border-bottom-width: max(0.04em, 1px) }` (and the matching rule for
  `.sqrt-line`), not a darker napkin token and not a higher alpha.
- **Wells inside sheets**: practice items, mistakes and self-check questions use `--g-well`
  (0.90, no blur). A sheet never contains a second frosted element (R4.4).
- **Frosted elements on screen**: top bar, strip (no blur), one or two sheets, the feedback
  pill. Well under the limit of ten.
- **No backdrop-filter on anything that scrolls sideways**: the section strip, formula
  scrollers and table scrollers have none of their own.
- 90 minutes of reading over a moving field is a fair worry. The three-state button (moving,
  calm, still) is already in the top bar and its state is shared; this feature adds nothing
  and auto-changes nothing. §15 question 7.
- No payload is added to the Paper catalog here. Vector and conic napkins for this course are
  a separate change under `BACKGROUND_LLD.md` R7, with sources.

## 13. Explorers

**First release: none.** The first release is readable, progress-aware and mobile-first; that
is already the larger half of the work, and an explorer bolted onto a plan that never mentions
it would be decoration. This is a known gap against "every subject has something to drag" and
is stated here so that it is not forgotten.

Second phase, in this order (each one: pure function with vitest tests and hand-checked
numbers first, then the component, then one explicit attachment point in the outline, e.g.
`explorer: { kind, afterSection: 3 }`; the lesson Markdown is not edited to host it):

| Lesson(s) | Explorer | What the learner drags |
|---|---|---|
| 01 vectors intro | `VectorSumExplorer` | the tips of two vectors; the sum (triangle and parallelogram) follows |
| 02 linear combination | `LinearCombinationExplorer` | two sliders for the coefficients; the point walks the plane, a target to hit |
| 05 dot product | `DotProductExplorer` | the angle between two vectors; the product, its sign and the projection follow |
| the conic lessons in topic 2 | `LocusExplorer` | a point on a parabola or an ellipse; the two distances in the definition stay equal or keep a constant sum |
| the exponential and logarithm lessons in topic 3 | `ExpBaseExplorer` | the base; the curve and the slope at 0 follow |
| the polar-form lessons in topic 4 | `ComplexPlaneExplorer` | a point in the plane; modulus, argument and the product as a rotation follow |

Exact lesson numbers for the last three rows are assigned when those lessons are written. The
first two also make a static figure for the "בסרטוט:" descriptions possible later; drawing the
described figures is a separate decision (§15 question 8).

## 14. Files

Paths are for the tree as it is on this branch. No `packages/` directory exists here.

### 14.1 New

```
apps/math/vite-plugins/lessonPlan.ts              .md?plan → validated JSON module
apps/math/src/course035572/
  schema.ts                                       Zod: Inline, Block, CourseLesson, outline types
  parse.ts                                        parseLessonPlan(markdown, fileName): pure
  outline.ts                                      COURSE, ORDERS, published
  index.ts                                        loadCourseLesson(id), isCourseLessonId(id)
  progress.ts                                     computeTrackProgress / TrackNext / TopicPosition
  achievements.ts                                 evaluateTrackAchievements
  Tex.tsx                                         memoised KaTeX wrapper, LTR island
  Blocks.tsx                                      renders Block[] / Inline[] to React
  CourseHomePage.tsx                              the course page (lazy route)
  CourseLessonPage.tsx                            the lesson page (lazy route)
  CourseCard.tsx                                  the home card (in the main bundle; small)
  CoursePosition.tsx                              per-topic position bar
  SectionNav.tsx                                  strip (390) / side list (1440)
  Practice.tsx                                    level tabs, items, solution disclosure
  SelfCheck.tsx                                   reveal + self-mark
  TagChip.tsx, HebrewOnlyNote.tsx
  course.css                                      .tex, .tex-block, strip, wells, print rules
  __tests__/parse.test.ts, outline.test.ts, content.test.ts,
            progress.test.ts, achievements.test.ts, hubSync.test.ts
  __tests__/fixtures/*.md                         small synthetic plans for the parser tests
```

### 14.2 Changed

```
apps/math/package.json, package-lock.json         + katex (exact version) in dependencies
apps/math/vite.config.ts                          register the plugin
apps/math/src/vite-env.d.ts (or equivalent)       declare module '*.md?plan'
apps/math/src/app/router.tsx                      + route course/035572; lesson route dispatches
apps/math/src/features/lesson/LessonPage.tsx      course id → lazy CourseLessonPage
apps/math/src/features/home/HomePage.tsx          + "מסלולים" section with CourseCard; continue
                                                    card uses computeContinue
apps/math/src/progress/store.ts                   + selfCheck, markSelfCheck; track achievements
apps/math/src/progress/sanitize.ts                + selfCheck in sanitise and merge
apps/math/src/progress/achievements.ts            + the seven ids in ACHIEVEMENT_IDS
apps/math/src/progress/selectors.ts               + computeContinue, hooks for the track
apps/math/src/progress/__tests__/*                 cover the above
apps/math/src/i18n/locales/he.json, en.json       §10
apps/math/src/styles.css                          import course.css only if it cannot live in
                                                    the lazy chunk; prefer the lazy chunk
docs/hub/hub.js                                   SOURCES.math, counted, TITLES (§9.4)
docs/index.html                                   Math tile lesson and topic count
docs/subjects/math/**                             rebuilt output (never hand-edited)
CLAUDE.md                                         rule 1 and rule 2 sentences; Math row in
                                                    "Subjects today"; anatomy note; status
HUB_LLD.md                                        one paragraph on `counted` in §11.5 / §12.2
apps/math/README.md                               the course, the .md?plan pipeline
```

### 14.3 Not touched

`apps/math/curriculum/**` (read only), `apps/math/scripts/export-*.mjs` (the course's source is
already its review document; the export keeps covering the six YAML lessons),
`apps/math/src/components/Quiz.tsx`, `apps/math/src/paper/**`, `docs/hub/paper-*.js`, every
other app. `curriculum/035572/checks/` and `sources/` are never imported and never shipped.

### 14.4 After the shared Bench merge (`guy/shared-bench`)

That branch moves the scaffold into `packages/bench` (`@bench`). If it merges first:
`progress/store.ts`, `sanitize.ts` and the `compute*` functions come from
`@bench/progress`; `selfCheck` then enters through the store factory's per-app extension
point (or, if the factory has none, add a generic `extra` slice to it in that package and say
so in the PR). `LessonPosition` comes from `@bench/components`; `CoursePosition` stays in
`apps/math` because only Math has a course. `course.css` stays in `apps/math`. Everything under
`src/course035572/` stays per app: nothing in it is shared until a second subject has a course.
`@bench/i18n/requiredKeys.test.ts` enforces the key parity that §10 already assumes.

### 14.5 Order of work (each step leaves a working app)

1. Parser, schema, plugin, outline, content tests. No UI. `npm run check` green.
2. `Tex`, `Blocks`, `CourseLessonPage` with sections and navigation; route behind the
   `published` list (empty, so nothing is reachable in the build).
3. Practice, self-check, store field, completion, achievements.
4. Course page, home card, continue logic, English note.
5. Publish the approved lessons: `published`, hub `SOURCES`/`TITLES`/tile copy, rebuild,
   CLAUDE.md. This is the PR that changes the public site.

## 15. Open questions for Guy (answered: defaults, 29.11.2026)

Each has a default. The spec is written to the default, and Guy chose every default.

1. **The course's name on the site.** Default: "מסלול הכנה לשאלון 035572", with the disclaimer
   directly under it. The existing home note says the academy is "לא קורס הכנה מוסמך"; "מסלול
   הכנה" without "מוסמך" does not contradict it, but if you prefer no "הכנה" at all, the
   alternative is "מסלול שאלון 035572".
   *Later, Guy renamed both courses:* "חלק א: הכנה לבגרות במתמטיקה 5 יחידות - שאלון 571 (035571),
   התוכנית החדשה" and "חלק ב: ... שאלון 572 (035572), התוכנית החדשה". The home note
   "לא קורס הכנה מוסמך" still stands; neither name says "מוסמך" or "רשמי".
2. **Does the hub's Math ring count course lessons?** Default: yes, the published required
   ones (6 of 9 today, growing to 6 of 55). Alternative: the hub keeps counting the six and
   ignores course ids until the course is complete; the ring then never moves for a learner
   who studies only the course.
3. **Who publishes a lesson?** Default: a lesson goes live only when you add its id to
   `published` after reading it; the first release publishes 01 to 03 if you approve them.
4. **Completion.** Default: a lesson is completed when all self-check questions are marked,
   whichever way. Alternative: a plain "סיימתי את השיעור" button.
5. **The "הערות ⚠ על התוכנית" notes** (the plans' own caveats about the curriculum document).
   Default: shown to learners, in a closed disclosure under "מקורות". Alternative: not shown.
6. **The exam-structure line** on the course page (two chapters, five questions, answer three,
   2.5 hours). Default: not shown in the first release, because the course map marks part of
   the exam facts as unverified (the 40% weight). Shown once you confirm the facts.
7. **Paper motion on lesson pages.** Default: unchanged; the learner's own three-state button
   decides. Alternative: course lessons open in "calm" unless the learner chose otherwise.
8. **Figures.** The plans describe every figure in words. Default for the first release: show
   the description with a "תיאור הסרטוט" chip. Drawing the figures (53 lessons, several each)
   is a separate project; say if you want it scheduled before the explorers.
9. **Lesson 01 to 03 worked examples open by default.** Default: open (they are the teaching).
   Alternative: closed with "נסו קודם לבד".

## 16. Acceptance checklist

Check every item at **390 × 844 and 1440 × 900, Hebrew and English, light and dark**, on the
home page, the course page and lessons 01, 02 and 03, unless the item names a narrower case.
Use Playwright with the preinstalled Chromium; full-page screenshots with
`reducedMotion: 'reduce'`.

Build and content

1. `cd apps/math && npm run check` is clean: typecheck, all tests, build.
2. The content test typesets every formula of every published lesson with
   `throwOnError: true` and passes. The count of formulas per lesson is printed in the PR.
3. Breaking a fixture (an unknown tag, a practice item without a solution, an unknown
   section, an `http:` link) fails the build with the file name and line.
4. `outline.test.ts` passes against `00-course-map.md`: 53 lessons, 49 required, 4 optional,
   topic hours 50 / 40 / 40 / 20, every dependency edge present in the map.
5. `hubSync.test.ts` passes; changing `total` in `hub.js` by one makes it fail.
6. The main JS file grew by less than 15 KB raw; the home page and the six existing lessons
   request no KaTeX file and no lesson chunk (check the network log).
7. Opening lesson 02 requests exactly: its lesson chunk, the course-page chunk group, KaTeX
   JS and CSS, and at most four KaTeX woff2 fonts. Sizes are recorded in the PR.
8. Nothing under `curriculum/` changed (`git diff --stat` shows no path there). No file from
   `checks/` or `sources/` is in `docs/`.

Navigation and nothing locked

9. Home: the "מסלולים" card is present between the progress section and "הסילבוס"; it is one
   link to `#/course/035572`. The six lesson cards and their two topic headings are unchanged
   (pixel-compare the syllabus block with `main`).
10. Course page: four groups, 53 rows. Every published row is an `<a>`; every unpublished row
    has no `href`, has `aria-disabled="true"` and the `בכתיבה` chip. No row has a lock icon.
    The four enrichment rows carry `רשות` and sit under the caption.
11. The order switch reorders the four groups to analytic, calculus, vectors, complex; lesson
    numbers do not change; after a reload the choice is kept; "next lesson" at the end of a
    topic follows the chosen order.
12. At 390 px exactly one group is open on arrival; the others open with one tap. At 1440 px
    all four are open in two columns.
13. A direct URL to a published lesson opens it with no prior visit. A URL to an unpublished
    lesson lands on the course page; an unknown id lands on the home page.

Lesson page

14. The eight sections appear in order; the "פתרונות מפורטים" section does not appear as a
    section; every practice item has a "הצגת הפתרון" button and no solution text is in the
    DOM-visible tree before it is pressed.
15. Level tabs: three tabs, arrow keys move between them, the item counts equal the plan's
    (lesson 01: 5 / 5 / 3, or whatever the file holds; the test reads it).
16. Tag chips: every example and practice item shows one of the three chips as text. Every
    Bagrut item shows its citation and a link whose host is `meyda.education.gov.il`, opening
    in a new tab with `rel="noopener noreferrer"`.
17. Section navigation: at 390 px the strip is sticky under the top bar, scrolls sideways and
    has no `backdrop-filter`; tapping a chip brings its section's heading directly under the
    strip and the URL hash does not change. At 1440 px the side list is sticky and the reading
    column is at most 68ch. The active item follows scrolling.
18. Self-check: marking all questions (any mix) completes the lesson once; the course row, the
    course ring, the home card and, after a reload, the stored record show it. The accuracy
    ring on the home page does not change.

Formulas and direction

19. KaTeX is not mirrored: for an inline and a display formula, `getComputedStyle` gives
    `direction: ltr` on `.katex` and on a fraction numerator, and the wrapper has
    `unicode-bidi: isolate`. In lesson 02, a formula with `\overrightarrow{AB}` shows the arrow
    pointing right and `A` left of `B`.
20. Three named Hebrew sentences that mix text and formulas (pick one from each of lessons 01
    to 03 and list them in the PR) read in the same order as in the Markdown preview, with the
    full stop after the last formula on its left.
21. Plain numbers in Hebrew sentences ("5 יחידות", "90 דקות") and chips (`02`, `א1`) are not
    reversed; number chips use `.num`.
22. The six formulas with Hebrew inside `\text{}` (list in the PR) show the unit in Rubik, in
    the right letter order.
23. No horizontal overflow: `document.documentElement.scrollWidth === clientWidth` on every
    page at both widths, with every practice solution of one level open. The widest display
    formula of lessons 01 to 03 scrolls inside its own block at 390 px.

Glass, contrast, motion

24. No text on the field: the R9 item 7 check passes on the course page and a lesson page.
25. Contrast sampling (R9 item 6 method) over the densest napkin, light and dark, frost and
    clear: prose, a tag chip of each kind, the muted unpublished row, the strip's inactive
    chip, and three display formulas including a fraction bar. All at 4.5:1 or more. No glass
    alpha, ink or napkin token was changed.
26. Every new `:hover` rule is inside `@media (hover: hover)`; verified by a script over the
    built CSS, with the count of un-gated rules equal to the count on `main`.
27. `prefers-reduced-motion`: jumps are instant, there is no smooth scroll, no skeleton
    shimmer, disclosures open without a transition, the Paper layer shows one still frame.
    Without it, transitions use `cubic-bezier(.2,.8,.2,1)` at 180 to 320 ms. No new looping
    animation exists.
28. No backdrop-filter inside a sheet (wells have none); at most ten frosted elements on any
    screen.

English, progress, states

29. English mode, 390 px, home: the course card shows English chrome and the "Hebrew only"
    chip, and no Hebrew text.
30. English mode, 390 px, course page and lesson: the note plate is present, at most three
    lines, with a working "Switch the site to Hebrew" button; lesson titles and lesson content
    are inside elements with `lang="he"` and `dir="rtl"`; the chrome is LTR; no raw i18n key
    is visible; `he.json` and `en.json` have identical key sets.
31. First visit (cleared storage): card "התחלה", ring 0 of 49, "מאיפה מתחילים?" on the course
    page, no achievements, no console error.
32. "Your courses" check (CLAUDE.md): open one course lesson, finish nothing, read
    `academy-math:v1`: `state.lastVisited` is that lesson's id. The hub's Math row then shows
    that lesson's Hebrew title, and in English the generic label.
33. Hub: with one core lesson and one published course lesson completed, the Math tile ring
    shows 2 of `total`; completing an enrichment lesson does not change it; the tile's lesson
    count text equals `total`.
34. Corrupted storage (`selfCheck: 5`, `lessonsCompleted: []`): the app loads, the lesson
    renders, nothing throws.
35. Offline after the app shell loaded: opening a lesson shows the load-error plate and
    "ניסיון נוסף" works once the network is back.
36. Print preview of lesson 01: all sections, no top bar or strip, practice solutions closed,
    no clipped formula.
37. Keyboard only: every disclosure, tab, chip and self-check button is reachable and
    operable; focus is visible on glass; a jump moves focus to the section heading.
38. The feedback pill hides over the lesson's bottom navigation.
39. Real phone (R9 item 14 applies here too): lesson 02 on one mid-range Android phone and one
    iPhone: time from tap to readable first section, and a scroll through the whole lesson
    with the Paper layer moving, with no frame stall when a section typesets. Record the
    device and the result in the PR. If typesetting a section stalls a frame visibly, split it
    with `requestIdleCallback` batches of 40 formulas.

## 17. Size of the work

About 2,200 to 2,800 lines of new TypeScript, TSX and CSS, of which roughly a third is tests,
plus about 150 locale lines and under 40 changed lines in the hub. Five PRs (§14.5). The parser
and its tests are the part most likely to grow, because lessons 04 to 53 will bring forms that
lessons 01 to 03 do not have; plan a parser pass each time a batch of lessons arrives.

## 18. As built (steps 1 to 5): where the build differs from this spec

Parser and content (steps 1 and 2)

- Plan sentences that cite `checks/` (the verification scripts) are dropped from the page;
  `checks/` is never shipped, so a learner could not follow them.
- KaTeX `strict` ignores `unicodeTextInMathMode` and `unknownSymbol` (Hebrew inside `\text{}`,
  a deliberate style in the plans, has no KaTeX glyph metrics). Every other code is `warn` at
  runtime and `error` in the content test.
- Some examples have no solution marker (lesson 38 example 5, lesson 39 examples 1 to 6,
  lesson 40 example 4). Their whole text stays in `problem` with `solution: []`;
  `ParseStats.examplesWithoutMarker` lists them. None is published yet.
- A figure is detected by the word "בסרטוט" in the plan text.
- `src/course035572/blocksUtil.ts` is an extra file of pure helpers, with its own test.
- A bare Bagrut URL is shown with the label "לשאלון באתר משרד החינוך".
- Budget missed: the main JS grew about 18.8 KB at step 2 (locale keys in both languages and the
  lesson loader map) and about 7.3 KB more at step 4, against the 15 KB of §16 item 6. Loading the
  course keys with the lazy page (`addResourceBundle`) would fix it; not done.

Practice, self-check, progress (step 3)

- New locale key `clesson.levelsLabel` ("רמות התרגול" / "Practice levels"), the tablist's label.
- `src/i18n/index.ts` sets `interpolation.defaultVariables.required` from the outline, because the
  shared toast and home call `t()` without parameters and `b572-all` uses `{{required}}`.
- The self-check lives in the shared Bench store through its generic `extension` point.
- A source-text test guards that the lesson page calls `visitLesson` only after `hydrated`.
- The level tabs' arrow keys follow the visual order; the course content is RTL in both UI
  languages, so the tablist is RTL in English too.
- Hebrew plural forms need `_two` (the count 2 fell back to English without it); `en.json`
  carries `_two` as well for key parity.

Course page and home card (step 4)

- The "מסלולים" section sits before "הסילבוס" on the home page.
- The "where to start" block is hidden while fewer than two topics have a published lesson.
- Enrichment rows sit under a caption at the end of each topic, not in a disclosure.
- The course page redirects to `/` while nothing is published, also on the dev server.
- `course.css` is imported by `CourseHomePage` as well as the lesson chunk.
- The CTA is a `Link` with `buttonClass`, because the shared `LinkButton` drops `data-fab-avoid`.

Publishing (step 5)

- Below 900 px (the breakpoint `course.css` already used) each topic group is a disclosure, and
  one is open on arrival: the group of the learner's next lesson, else the first in the chosen
  order. From 900 px all groups are open and the rows inside each group sit in two columns; the
  four groups stay stacked.
- The hub's Math tile and its "Your courses" row open the Math home, not the lesson, as for every
  subject (HUB_LLD §13).
- Not yet run: the real-phone check (§16 item 39), a keyboard-only pass (item 37) and the
  network-log checks (items 6 and 7) beyond the bundle sizes above.

## 19. Several courses (035571 next)

Status: **design only, not built.** Written 29.11.2026 on `guy/math-courses` (main = `a128ddb`).
Guy wants a second Hebrew-only prep course, probably questionnaire 035571: geometric sequences,
probability, plane geometry and plane trigonometry (both including the circle), function
investigation (polynomial, rational, root, rational with root, trigonometric), indefinite and
definite integrals, mathematical induction. It gets its own page, `#/course/035571`. Its map is
being written at `apps/math/curriculum/035571/00-course-map.md` in the format of the 035572 map
(sections א to ה, the same section ג columns). 035572 stays live and paused at lessons 01 to 03.

### 19.1 Decisions

1. **Rename `src/course035572` to `src/course`** in one commit of `git mv` and import-path
   fixes only. The folder holds the shared parser, schema and pages; what one course owns goes
   in `src/course/courses/<code>/`.
2. **A course is two objects.** `CourseCore` is small and in the main bundle (home card, store,
   lesson route). `CourseDetail` is one lazy chunk per course (titles, dependencies, hours, page
   strings, lesson loaders), loaded only by the course page and the lesson page.
3. **Lesson id = plan file name = the map's id column.** 035571: `571-NN-slug` (file
   `curriculum/035571/lessons/571-NN-slug.md`, first line still `# שיעור NN: ...`). 035572
   stays `NN-slug`. A map or file without the prefix is fixed; the code is not bent.
4. **The course of a lesson is an exact lookup** in a map built from the registry, never a
   guess from the prefix.
5. **Course-specific strings live in the course definition** as `{ he, en }`: the type forces
   both languages, the strings load with the course's chunk, and a course with one topic order
   has no `orderNote`. Shared chrome stays in the locale files. Achievement texts stay in
   `locales/*.json` (`achievements.<id>`): the shared toast in `packages/bench` reads that key.
6. **A course with nothing published is registered but invisible**: no home card, its page
   redirects to `/`, its lessons open only on the dev server, the hub does not mention it.
   035571 ships in that state until Guy approves its first lesson.

### 19.2 Files

```
apps/math/src/course/                 (was src/course035572; files not listed move unchanged)
  types.ts, registry.ts, strings.ts   NEW  types; COURSES and lookups; pickLocalized(), fill()
  i18n.ts, locales/{he,en}.json       NEW (step 4) `clesson.*` and the page-only `course.*` keys
  achievements.ts, progress.ts        CHG  computed from, and called with, a CourseCore
  schema.ts, parse.ts                 CHG  id pattern only (19.5)
  CourseHomePage.tsx, CourseCard.tsx, CourseLessonPage.tsx, CoursePosition.tsx   CHG  take the course
  courses/035572/core.ts              NEW  CORE_035572 (main bundle)
  courses/035572/outline.ts           MOVED from ../outline.ts, content as today
  courses/035572/detail.ts            NEW  default export CourseDetail (lazy); takes over index.ts's loaders
  courses/035572/outline.test.ts      MOVED from __tests__/, every literal assertion kept
  courses/035571/{core,detail,outline.test}.ts   NEW at step 6 (needs the map)
  index.ts                            REMOVED
  __tests__/courseMap.ts, registry.test.ts, fixtures/stub-course/   NEW
  __tests__/hubSync.test.ts           CHG  loops over COURSES
```

Also changed: `vite-plugins/lessonPlan.ts` and `src/vite-env.d.ts` (import path),
`src/app/router.tsx`, `src/features/lesson/LessonPage.tsx`, `src/features/home/HomePage.tsx`,
`src/progress/{store,achievements,selectors,selfCheck}.ts`, `src/i18n/index.ts` and both locale
files. Not touched until a 035571 lesson is published: `docs/hub/hub.js`, `docs/index.html`,
`curriculum/035572/**`, `packages/bench/**`.

### 19.3 Types and registry

```ts
// src/course/types.ts
export type CourseCode = '035572' | '035571';
export type Localized = { he: string; en: string };
export interface CoreLesson { id: string; number: number; topic: string; optional: boolean }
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
  titles: Record<string, string>;                    // every lesson, Hebrew, as in the map
  requires: Record<string, readonly string[]>;
  strings: { lede: Localized; whereToStartBody?: Localized; orderNote?: Localized };
  /** Production: one literal `import('...md?plan')` per published id. Dev server: a glob of all plans. */
  loaders: Record<string, () => Promise<CourseLesson>>;
  publishedLoaders: Record<string, () => Promise<CourseLesson>>;
}

// src/course/registry.ts
export const COURSES: readonly CourseCore[] = [CORE_035572, CORE_035571];   // append only
export function courseByCode(code: string | undefined): CourseCore | undefined;
export function courseOfLesson(id: string | undefined): CourseCore | undefined;
export function visibleCourses(): CourseCore[];           // published.length > 0, home order (19.13 item 3)
export function loadCourseDetail(code: CourseCode): Promise<CourseDetail>;   // cached; literal import() per code
```

`progress.ts` keeps its functions and results but takes the course instead of reading module
constants: `readCourseOrder(course)`, `writeCourseOrder(course, order)`, `sequenceOf(course,
order)`, `courseNeighbors(id, course, order, isOpen)`, `computeTrackProgress(course, completed)`,
`computeTrackNext(course, completed, lastVisited, order)`, `courseLessonRoute(id, { dev })`.
035572's order key is still `academy-math:b572-order`. `computeContinue`
(`src/progress/selectors.ts`) asks the course that owns `lastVisited`; its `course` result gains
`course: CourseCore`, and the home card prints `course.card.title` and `publishedTitles[id]`.

### 19.4 Routes and pages

| URL | Behaviour |
|---|---|
| `#/course/:code` | Unknown code, or a course with nothing published: `Navigate` to `/`. Otherwise the lazy `CourseHomePage`, which gets `course` and waits for `loadCourseDetail(code)`. The page chunk and the detail chunk are requested together; nothing renders until both arrive, as with today's `Suspense fallback={null}`. |
| `#/lesson/:id` | YAML lesson first, as today. Else `courseOfLesson(id)`: published (or dev server) opens the lazy `CourseLessonPage` with `course`; unpublished goes to `/course/<its code>` (which goes on to `/` if that course has nothing published); unknown goes to `/`. |

`CourseLessonPage` loads the detail, then `detail.loaders[id]()`. The back links use
`/course/${course.code}`. `visitLesson` still waits for `hydrated`; `key={lessonId}` stays.
`CourseHomePage` hides the order switch when the course has one order, hides the "where to
start" block when `whereToStartBody` is absent, and prints the hours only when a topic has them.
Home: `visibleCourses().map((c) => <CourseCard key={c.code} course={c} />)` under "מסלולים"; the
section is absent when the list is empty.

### 19.5 Ids, parser, self-check

One pattern, exported from `schema.ts` and used by all three places:
`COURSE_LESSON_ID = /^(?:[0-9]{3}-)?[0-9]{2}-[a-z0-9-]+$/`.

- `schema.ts`: `id` uses it; the number check reads the two digits after the optional prefix.
- `parse.ts` line 1059: the file name must match `^(?:\d{3}-)?NN-`.
- `src/progress/selfCheck.ts`: `LESSON_ID_PATTERN` becomes this pattern. **Without this change a
  035571 self-check mark is saved and then dropped by `sanitiseSelfCheck` on the next load.**
- The hub's `ID_RE` in `hub.js` already accepts `571-01-slug`.

Tests cover both forms in each place, and that `01-x` and `571-01-x` give numbers 1 and 1.

### 19.6 i18n

- Moved out of `locales/*.json` into `courses/035572/`: `course.title`, `eyebrow`, `cardBody`
  (to `core.card`), `lede`, `whereToStartBody`, `orderNote` (to `detail.strings`), `course.topic.*`
  (to `detail.topics[id].title`). The text is copied character for character; `registry.test.ts`
  holds today's strings as literals and compares.
- `lede` keeps `{{total}}`, filled by `fill()` from `course.lessons.length`. A count written as a
  word ("בארבעה נושאים") is checked by a test against `topics.length`.
- Shared chrome stays keyed: `course.progress`, `optionalDone_*`, `publishedSoFar_*`, `start`,
  `continue`, `review`, `hebrewOnlyChip`, `disclaimer` and the rest, and all of `clesson.*`.
- Key parity stays a test for every pair of locale files, including `src/course/locales/`. Every
  Hebrew plural has `_one`, `_two` and `_other`, and English carries `_two` for parity. A test
  renders each plural key with counts 1, 2 and 3 in Hebrew and fails on a raw key or English text.
- `interpolation.defaultVariables` in `src/i18n/index.ts`: `required` stays 035572's number (49,
  from the outline); add `required571`, computed the same way, for `achievements.b571-all.body`.

### 19.7 Achievements

```ts
// src/course/achievements.ts
export function trackAchievementIds(course: CourseCore): string[];
//  [`${tag}-first`, ...topics.map((t) => `${tag}-${t}`), `${tag}-enrichment` (only if a lesson is optional), `${tag}-all`]
export function evaluateTrackAchievements(input: { lessonsCompleted: Record<string, number> }, course: CourseCore): string[];
```

Conditions as §9.3, per course, judged against the outline and not against what is published.
For 035572 the function must return exactly `b572-first`, `b572-vectors`, `b572-analytic`,
`b572-calculus`, `b572-complex`, `b572-enrichment`, `b572-all`, in that order; a test holds the
literal list. `ACHIEVEMENT_IDS` = the six core ids, then each course's ids in registry order.
`store.ts` evaluates the six plus every course in `COURSES`.

035571, provisional until its map fixes the topics: `b571-first`, `b571-sequences`,
`b571-probability`, `b571-geometry`, `b571-trig`, `b571-functions`, `b571-integrals`,
`b571-induction`, `b571-enrichment` (only if the map has an optional lesson), `b571-all`. Each
needs `title` and `body` in both locale files; a test checks every id of every course has all
four strings. An id is stored in learners' progress, so topic ids are frozen once a lesson of
the course is published.

### 19.8 Tests against the map and the hub

- `__tests__/courseMap.ts` holds today's map readers (`mapRows`, `mapOptional`, `mapEdges`,
  `mapHours`) and `checkOutlineAgainstMap({ core, detail, mapText, planFiles, knownUndrawn })`
  with the shared assertions of today's `outline.test.ts`, plus: `published` equals the keys of
  `publishedLoaders` and of `publishedTitles`, and those titles equal `detail.titles`. Three
  readers loosen: the topic heading is `### נושא (\d+):`, the id column may carry the prefix,
  and a map with no `class ... optional` line or no hours means none.
- Each course's `outline.test.ts` imports its own map with `?raw` and its plans with a literal
  glob (Vite needs literal paths), calls the shared check and adds its literal facts. 035572
  keeps all of its own: 53 / 49 / 4, hours 50 / 40 / 40 / 20, ranges, optional 15, 28, 44, 53,
  both orders, published 01 to 03.
- A stub course (`fixtures/stub-course`: two topics, five lessons `999-NN-slug`, one optional,
  one published, with its own small map) drives the generic tests before the 035571 map exists.
  `registry.test.ts` asserts `COURSES` has exactly the shipped codes, that ids are unique, and
  that no file outside `__tests__` imports from `fixtures/`.
- `hubSync.test.ts`: `order` = the six YAML ids, then each course's published ids in registry
  order; `counted` = the same without optional lessons; `total` = `counted.length`; `TITLES`
  has one entry per published id (`he` = the outline title, `en` = `Questionnaire <code> ·
  lesson <number>`) and no other course id; the Math tile says `<total> שיעורים · <2 + T>
  נושאים`, T = the course topics, over all courses, with a published lesson. With 035571
  unpublished every expected value equals today's, so the hub files do not change.

### 19.9 Bundle

Today's main file is `docs/subjects/math/assets/index-DvdFXQbQ.js`, 842,160 bytes; §18 records
the 15 KB budget as already missed. Rules for this work, with real numbers recorded in each PR:

1. `courses/<code>/detail.ts` is reached only through `loadCourseDetail`. A test reads the source
   of `core.ts`, `registry.ts`, `store.ts`, `HomePage.tsx`, `CourseCard.tsx` and `i18n/index.ts`
   and fails on a static import of a `detail` or `outline` module.
2. Step 4 moves `clesson.*` and the page-only `course.*` keys (about 8 KB over both languages)
   into `src/course/locales/`, added by `src/course/i18n.ts` with
   `i18n.addResourceBundle(lng, 'translation', json, true, false)` at module load. Both lazy pages
   import that module first, so the keys exist before the first render. Keys the home card reads
   stay in the main locale files. This is the fix §18 names.
3. Budget: after step 4 the main file is no larger than 842,160 bytes. 035571 unpublished then
   adds at most 5 KB (its core and its achievement texts). Each published lesson adds its title
   to main (about 0.1 KB); its loader is in the detail chunk.
4. Production never contains an unpublished plan: after `npm run build`,
   `grep -rl "571-" docs/subjects/math/assets` lists only the main file and the 035571 detail
   chunk (ids and titles), and no lesson chunk.

### 19.10 What must not change for 035572, and how to check

| # | Must stay | Check |
|---|---|---|
| 1 | `#/course/035572`; `#/lesson/01-vectors-intro`, `02-linear-combination`, `03-linear-dependence`; an unpublished id goes to the course page; an unknown id goes home | route tests; Playwright |
| 2 | The 53 ids, numbers, titles, flags and dependencies; `published` = 01 to 03 | `courses/035572/outline.test.ts`, assertions unchanged |
| 3 | The parsed lessons | the three lesson chunks in `docs/subjects/math/assets/` have the same `sha256sum` before and after; a scratch script compares `parseLessonPlan` output for all 53 plans across the two commits |
| 4 | IndexedDB key `academy-math:v1` and its shape, `selfCheck` included; localStorage `academy-math:b572-order`, `academy-math:locale`, `academy-math:theme` | store and sanitize tests; Playwright with a seeded record |
| 5 | The seven `b572-*` ids, their order after the six core ids, their conditions and texts | literal-list test; `achievements.test.ts` unchanged apart from the call signature |
| 6 | `docs/hub/hub.js` and `docs/index.html` | `git diff main -- docs/hub docs/index.html` is empty until a 035571 lesson is published; `hubSync.test.ts` |
| 7 | Every visible string of the home card, the course page and the lesson pages, Hebrew and English | literal-string test (19.6); Playwright text comparison |

Playwright check (scratch script, not committed; `reducedMotion: 'reduce'`, paper motion
still). Build `main` and the branch into two directories and serve them in turn on one port
(one origin, so a stored record carries over). For the home page, the course page and lessons 01 to 03, at 390 and 1440 px, Hebrew and English, light and dark:

- `main.innerText` is equal between the two builds and the screenshots match; no console
  error, no overflow, no raw i18n key;
- seed `academy-math:v1` in the `main` build (finish lesson 01, mark two self-check questions,
  choose the layout order), then open the branch build on the same origin: 1 of 49,
  `b572-first` earned, both marks shown, layout order selected, `lastVisited` unchanged;
- `#/lesson/04-vector-ratios-proofs` lands on `#/course/035572`; `#/course/035571` and
  `#/lesson/571-01-anything` land on `#/`; the home page shows exactly one course card.

After the merge, repeat the first and third points on the live site in a private window.

### 19.11 Order of work

Each step leaves `npm run check` green and the site's behaviour unchanged. Steps 0 to 5 do not
need the 035571 map.

0. Baseline, nothing committed: main file size, `sha256sum` of the three lesson chunks, the
   Playwright text and screenshots of the `main` build.
1. Rename `src/course035572` to `src/course`; fix the import paths. No other change.
2. `types.ts`, `registry.ts` with 035572 only, `courses/035572/*`; `progress.ts` and
   `achievements.ts` take the course; store, selectors and `ACHIEVEMENT_IDS` read the registry.
3. Route `course/:code`, lesson dispatch, pages and card take the course, home lists
   `visibleCourses()`, course strings move into the definition (19.6), the id pattern (19.5).
4. Lazy course chrome strings (19.9 item 2). Record the main file size.
5. `courseMap.ts`, the generalised outline and hub tests, the stub course and its map.
6. **Needs the map.** `courses/035571/*` with `published: []`, the `b571-*` texts,
   `required571`, the registry entry. The site shows nothing new.
7. **Needs approved lessons.** Publish: `published`, `publishedTitles`, one loader each; hub
   `SOURCES.math` (`order`, `counted`, `total`), `TITLES`, the Math tile text; rebuild; update
   `CLAUDE.md` and `apps/math/README.md`. The only step that changes the site.
8. Optional: move 035572's titles and dependencies out of the main bundle (about 5 KB).

### 19.12 Acceptance checklist

1. `cd apps/math && npm run check` is clean after every step.
2. Step 1's commit shows only renames and import-path lines.
3. Every row of the 19.10 table passes, and the Playwright check passes in full.
4. `git diff main -- docs/hub docs/index.html` is empty through step 6.
5. The main JS file is at most 842,160 bytes after step 4 and at most 5 KB more after step 6.
6. No static import of a `detail` or `outline` module from the main bundle (19.9 item 1).
7. After step 6: no 035571 lesson chunk in the build; `#/course/035571` redirects to `#/`; the
   home page shows one card; the dev server opens `#/course/035571` and every 035571 lesson.
8. `courses/035571/outline.test.ts` passes against the real map with its counts as literals;
   changing one title in the outline makes it fail.
9. A self-check mark on a `571-` lesson survives a reload (dev server).
10. `trackAchievementIds` returns the seven `b572-*` ids in today's order; every id of every
    course has `title` and `body` in both locale files; all locale pairs have equal key sets;
    the plural test passes for counts 1, 2 and 3.
11. After step 7: two cards on the home page; `#/course/035571` lists every lesson, the
    unpublished ones marked "בכתיבה"; the hub tile counts both courses and `hubSync.test.ts`
    fails when `total` is changed by one; the CLAUDE.md verification checklist passes.
12. The stub course is in no production chunk (`grep -r "999-" docs/subjects/math/assets` is empty).

### 19.13 Decisions for Guy

1. **The code.** Is it 035571? The route, the `571-` ids and the `b571-*` ids are permanent once
   a lesson is published. Until then a change costs one rename.
2. **Topics.** Topic ids become achievement ids, so how the map groups the seven subjects (for
   example, whether induction sits with sequences) is confirmed before the first publish.
3. **Card order on the home page.** Default: by code, so 035571 (the earlier questionnaire)
   stands above 035572. The alternative is the order the courses were added.
4. **Overlap with the six existing lessons.** Derivatives and integrals already exist as six
   interactive lessons. This design keeps them separate from the courses and links nothing.

### 19.14 As built (steps 0-5)

Steps 1 to 5 are commits on `guy/math-courses`; each passes `npm run check`. Where the build
differs from the text above:

1. **`core.ts` repeats the lesson literals.** To keep `core.ts` free of any `outline` import
   (19.9 item 1), `CORE_035572.lessons` is written out (id, number, topic, optional) and
   `outline.test.ts` asserts it equals `outline.ts` ("core against outline"). `outline.ts` takes
   `published` from the core, so there is one list of published ids.
2. **`useCourseDetail.ts` is new.** `CourseHomePage` and `CourseLessonPage` take `course` as a
   prop (the router and `LessonPage` pass it) and load the detail chunk with this hook; the router
   also calls `loadCourseDetail` at once so the page chunk and the detail chunk load in parallel.
   Until the detail arrives the page renders nothing (the router's `Suspense` fallback is `null`
   too).
3. **Locale split (19.9 item 2).** Main keeps the keys the home card reads: `course.progress`,
   `optionalDone`, `publishedSoFar`, `start`, `continue`, `review`, `hebrewOnlyChip`. Every
   other `course.*` key and all of `clesson.*` moved to `src/course/locales/`. The achievement
   texts stay in the main files (the shared toast reads them). Tests: equal key sets, no key in
   both places, and the card keys stay in main.
4. **Main file size.** Baseline `index-DvdFXQbQ.js` 842,160 bytes; after step 3 836,806; after
   step 4 `index-CJv7C1oz.js` 831,215 (budget met, 10,945 bytes under). The three lesson chunks
   are byte-identical to the baseline (same sha256, same file names).
5. **Stub course** is `__tests__/fixtures/stub-course/{map.md,stub.ts}` (two topics, five
   lessons `999-NN-slug`, one optional, one published, one order, no layout order).
   It is driven by `__tests__/stubCourse.test.ts`. The stub's core code is `'999999'` cast to
   `CourseCode`. `registry.test.ts` checks no file outside `__tests__` imports from `fixtures/`,
   and that the stub shares no id with a shipped course. Nothing of it is in the build.
6. **`checkOutlineAgainstMap`** has the three loosened readers of 19.8 (topic heading
   `\d+`, optional line absent means none, hours absent means none). Hours and ranges are compared
   by topic index. The old per-row comparison of `outline.ts` itself with the map is now a
   comparison of the core and detail, which `outline.ts` feeds; all literal facts of 035572
   (53 / 49 / 4, hours, ranges, optional 15 / 28 / 44 / 53, both orders, published 01 to 03) stay in
   its own test.
7. **`hubSync.test.ts`** loops over `COURSES`; title text uses each core's `publishedTitles`.
8. **Id number test.** The schema reads the number after an optional `CCC-` prefix; the test for
   both forms (`01-x`, `571-01-x`) checks the pattern and repeats the one-line slice rather than
   running a whole lesson through the schema, because no 035571 plan exists yet.
9. **Playwright (19.10), run on the branch build against the baseline build, one origin.**
   `innerText` of the home page, `#/course/035572` and lessons 01 to 03 is equal in all 40
   combinations (390 and 1440 px, he and en, light and dark); no console error, no overflow, no
   raw key. Seeded in the baseline (lesson 01 finished, two marks in lesson 02, layout order), the
   branch shows "1 of 49", `b572-first`, all marks, the layout order and the same `lastVisited`;
   the three redirects and the single home card behave as 19.10 says.

#### Step 6 (register 035571 with `published: []`), as built

- **035571 has no English: its en fields carry the Hebrew text, Guy's decision 29.11.2026.** Card,
  lede, topic titles, where-to-start text and the nine `b571-*` achievements are Hebrew in both
  locale files and in `core.ts` / `detail.ts` (helper `H(he)` returns `{ he, en: he }`). No shared
  chrome string and nothing of 035572 changed. The shared achievement toast in `packages/bench` is
  untouched, so a `b571-*` toast shows Hebrew inside the English UI.
- RTL in EN mode: `dir="auto"` on the 035571-capable strings in `CourseCard`, `CourseHomePage`
  and the home continue card; `CoursePosition` wraps the topic in U+2068 / U+2069. Checked on the
  dev server at 390 and 1440 px: Hebrew titles are RTL in EN mode, no overflow, no console error.
- `courseMap.ts`: `checkOutlineAgainstMap` takes an optional `plansPending`; when true, the
  "plan file for every lesson id" test only asserts that no plan file lies outside the outline
  (035571 has no plan files yet). Remove the flag when the plans land.
- `core.ts` builds its 67 lessons with a `T(topic, first, slugs)` helper to save bytes; outline.test
  checks the result against the outline and the map.
- Main bundle `index-*.js`: 831,215 -> 836,252 bytes (+5,037, within 5 KB = 5,120). The three
  035572 lesson chunks are byte-identical to the baseline.
- Production: `#/course/035571` and `#/lesson/571-01-anything` land on `#/`; the home page shows
  one card; 035572 unchanged. Dev: the course page also redirects (nothing published); a 035571
  lesson route shows the "could not load" state with retry because no plan exists, no crash.

#### Step 7 (publish 571-01 to 571-06), as built

- `courses/035571`: `published` = the six ids, `publishedTitles` = their outline titles, one
  literal lazy `import('...md?plan')` per id in `publishedLoaders`.
- **`plansPending` is removed** from `checkOutlineAgainstMap`. The plan-file test is now "every
  plan file is in the outline, and every published id has a plan file" (6 of 67 plans exist).
- Hub: `SOURCES.math` order and counted gain the six ids, `total` 9 -> 15; the Math tile says
  `15 שיעורים · 4 נושאים`. **`TITLES` for `571-*` carry the Hebrew title in both `he` and `en`**
  (Guy: 035571 is Hebrew only); `hubSync.test.ts` expects that for 035571 only. 035572 keeps the
  `Questionnaire 035572 · lesson N` English label. In `hub.js` the "Your courses" title element
  gets `dir="auto"` so a Hebrew title in the English hub stays right-to-left.

#### Step 7b (publish 571-07 to 571-13), as built

- Same pattern for the seven probability lessons: `published`, `publishedTitles` (the plans'
  titles) and `publishedLoaders` gain them; hub `total` 15 -> 22, tile `22 שיעורים · 5 נושאים`.

#### Step 7c (publish 571-14 to 571-27), as built

- Same pattern for the fourteen plane-geometry lessons; hub `total` 22 -> 36, tile
  `36 שיעורים · 6 נושאים`. The reviews added `requires` 18 -> 19, 19 -> 20 and 23 -> 27 (map rows,
  graph and outline together).

#### Step 7d (publish 571-28 to 571-35), as built

- Same pattern for the eight trigonometry lessons; hub `total` 36 -> 44, tile `44 שיעורים · 7 נושאים`.

#### Step 7e (publish 571-36 to 571-45), as built

- Same pattern for the first ten function-investigation lessons; the review added `requires` 40 -> 42 (map row, graph and outline together); hub `total` 44 -> 54, tile `54 שיעורים · 8 נושאים`.

#### Step 7f (publish 571-46 to 571-55), as built

- Same pattern for the last ten function-investigation lessons (topic count unchanged); the review added `requires` 37 -> 50, 45 -> 51, 43 -> 53 and 31 -> 55; hub `total` 54 -> 64, tile `64 שיעורים · 8 נושאים`.

#### Step 7g (publish 571-56 to 571-67), as built

- Same pattern for the last twelve lessons, integrals (56-63) and induction (64-67), which complete the course and add two topics; the reviews added `requires` 04 -> 66, 66 -> 67, 59 -> 63 and 61 -> 63; hub `total` 64 -> 76, tile `76 שיעורים · 10 נושאים`.
