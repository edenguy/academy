# Academy — guidance for Claude

Read this before touching anything in this repo. It states what we're building and why, how the
repo is organized, how we design and verify UX, and the rules and gotchas that are easy to get
wrong — the things a new contributor (human or Claude) would otherwise have to rediscover the
hard way. If something here is out of date, fix it in the same PR as the change that made it so.

## What this is

A growing set of independent, playful lessons — one subject at a time — built because someone
wanted to truly understand a topic, not earn a certificate. Every lesson pairs a live
interactive simulation with the idea it teaches, instead of asking the learner to memorize it.
Bilingual (Hebrew first, English second) from day one, for every piece of learner-facing
content, in every subject — never an afterthought bolted on later. See `docs/index.html` for
the mission statement as actually shown to visitors. Public site:
`https://edenguy.github.io/academy/`. Owner: Guy (`edenguy`).

**The one idea every lesson is built on:** you grab a handle and move it, and the idea
responds — a slider under a Riemann-sum curve, sliders over partial pressures in the Nitrox
lab, a scrubber over a motion graph in Physics. That's not a UI flourish, it's the actual
teaching method (simulate, don't memorize), and it's also why the hub's own logo and hero are
literally a handle on a curve (see "The hub" below and `HUB_LLD.md` §0). Every new subject
should have at least one interactive explorer the learner drags/scrubs, not just a quiz.

**Where it's heading:** (1) **grounded in what students actually study** — topics follow the
Israeli Ministry of Education curricula (e.g. the 5-unit Bagrut math track), so a lesson is
something a student can use next to their school material, not an abstract tour; (2) **an
inviting, app-like feel everywhere**, modelled on Nitrox Academy's "snug" UX (see "UX approach"
below) rather than a generic content site; (3) more subjects over time.

Currently free, as a pilot — that is not a permanent commitment. Don't state or imply
anywhere that it's free *forever*; tie "free" to the pilot phase wherever it's mentioned (see
`docs/index.html`'s own phrasing), and don't add a pricing/payment claim of any kind without
being asked. Nitrox in particular is a pilot with not every chapter written — say so, don't
overclaim.

## Subjects today

| Subject | Path | What it is |
|---|---|---|
| **Nitrox Academy** | `apps/nitrox` | Enriched-air diving theory. The original, most mature app (migrated in from its own repo): chapters, assessment engine, mastery/spaced review, achievements, installable PWA with offline support. Has its own conventions — **read `apps/nitrox/CLAUDE.md`**. The UX reference for everything else. 11 lessons (5 + 6 across two chapters; the roadmap is excluded from the count). **Unlisted:** live at `/academy/subjects/nitrox/` for anyone with the link, but deliberately *not* shown anywhere on the hub or linked from other subjects (see below). |
| **Math Academy** | `apps/math` | Two topics, 6 lessons, plus the **035572 track**: a Hebrew-only prep course for the 5-unit grade 12 questionnaire, 53 lessons planned (49 required, 4 enrichment), 3 published (lessons 01-03, vectors) at `#/course/035572`; and the **035571 track**: a second Hebrew-only prep course (geometric sequences, probability, plane geometry and trigonometry, function investigation, integrals, induction), 67 lessons planned, 67 published (lessons 01-67: geometric sequences, probability, plane geometry, trigonometry, function investigation, integrals, induction) at `#/course/035571`, its course-specific UI strings Hebrew only too (the `en` fields carry the Hebrew text; its hub titles carry it in both languages). The 6 lessons are **Derivatives** (rate of change, derivative rules, extremum points; grade י, 5-unit) and **Integrals** (area under a curve, Riemann sums, antiderivative; grade י"א, 5-unit). Topic content follows the official Ministry 5-unit curriculum PDF. Treat Math as the template for a *new* subject. |
| **Physics Academy** | `apps/physics` | Kinematics, 3 lessons (position vs time, velocity as slope, acceleration as area). Scaffolded from Math. Its feedback form still needs a real Web3Forms key (see "Open items"). |
| **Chemistry Academy** | `apps/chemistry` | One topic, 6 lessons: **structure and bonding** (ionic, covalent, polarity, metallic, forces between molecules, comparing material types). Scaffolded from Math. The badge is the chapter name only — no grade, and no "5-unit" claim, because no Ministry chemistry source is cited. Feedback form still needs a real Web3Forms key (see "Open items"). |
| **Code Graph Academy** | `apps/codegraph` | One topic, 7 lessons: how a coding agent uses precomputed code graphs, the three kinds, the landscape of formats and tools, and the topology at organization scale. Scaffolded from Chemistry. Not a school subject and **unlisted**, like Nitrox: live at `/academy/subjects/codegraph/`, not on the hub. Generic by rule: no company, tool, team or event names beyond the public sources in `CODEGRAPH_LLD.md` §2. Feedback form needs a real Web3Forms key. |

**Nitrox and Code Graph are unlisted, on purpose (Guy's decision).** Neither is a school subject
like the academies (Math, Physics, ...), so the hub — tiles, hero handle, demo, `/academy/subjects/`
page, share cards — does not mention them, and Math/Physics/Chemistry never link to them. But
their URLs are public, shared links and **must keep working exactly as they do today**: never
delete or move `apps/nitrox` or `apps/codegraph`, nor `docs/subjects/nitrox/` or
`docs/subjects/codegraph/`, never change their `base`, and don't add either back to the hub (or to
any cross-subject navigation) unless Guy asks. (Unlisted ≠ hidden from the internet: the pages are
still public and crawlable; if that's ever wanted, that's a separate `noindex` change inside the
app.)

Nitrox is the reference for what a subject looks like once it's grown large — not something to
imitate on day one. Math/Physics adopt Nitrox's *personal, progress-aware feel* (below), not its
full feature set (no spaced-repetition mastery, no bottom-nav, no PWA in Math/Physics).

## Non-negotiable rules

1. **Bilingual is mandatory, for every subject.** Every learner-facing string is `{ en: "...",
   he: "..." }` (see `LocalizedString` in each subject's `content/schema.ts`). This is a
   day-one requirement, not something added after a subject ships. A lesson, a quiz question,
   a UI label — if a learner can see it, it needs both languages before it ships. The hub does
   the same with `<span class="t-he">/<span class="t-en">` pairs. *One exception, Guy's decision:*
   the lesson content of Math's 035572 and 035571 courses is Hebrew only (035571 also its course-specific strings) (its UI chrome stays bilingual);
   see `MATH_035572_LLD.md` §0. It is not a precedent for a new subject.
2. **Lesson content is YAML, never hardcoded in components.** Titles, narrative paragraphs,
   quiz questions, answers and explanations live in `apps/<subject>/src/content/lessons/*.yaml`
   (or wherever that subject's content schema says), validated by Zod at load time. UI chrome
   strings (button labels, nav, generic quiz UI copy, dashboard/achievement text) are the only
   thing that belongs in `src/i18n/locales/{en,he}.json` instead. *Exception:* the 035572
   course's lessons are Markdown plans in `apps/math/curriculum/035572/lessons/*.md`, compiled
   and Zod-validated by the `.md?plan` Vite plugin (`apps/math/vite-plugins/lessonPlan.ts`);
   still never hardcoded in components.
3. **`main` is production.** GitHub Pages serves this repo directly from `main` (`docs/`
   folder), so a push to `main` goes live immediately. Default workflow: branch, open a PR,
   merge (see "Working with a collaborator"). Guy has, for rounds of UX fixes, explicitly
   allowed merging straight to `main` — that is *his* permission to give per session; a
   collaborator or agent shouldn't assume it.
4. **Build output is committed, under `docs/`.** Each subject's production build is committed
   alongside its source — run that subject's `npm run build` (or `npm run check`) and commit the
   result whenever its app changes. Never hand-edit anything under `docs/subjects/`; edit the
   source under `apps/<subject>/` and rebuild. (The hub's own files — `docs/index.html`,
   `docs/hub/*` — *are* hand-edited source; there is no build step for them.) `apps/` itself is
   never published.
5. **Git identity stays human.** Commits are authored by whichever of us (Guy or a
   collaborator) owns the work, never re-signed as a Claude/Anthropic identity. A
   `Co-Authored-By` trailer in the commit body is fine and expected; the author/committer
   identity itself is not negotiable. **Check `git config user.name` and `git config user.email` before your
   first commit** — cloud/agent sandboxes often default to a Claude identity. *Known
   deviation:* much of the recent history (hub redesign rounds, Physics, Math derivatives, the
   progress dashboards) landed authored as `Claude <noreply@anthropic.com>`; it was not
   rewritten. Don't repeat it.
6. **Never invent a fact.** Any claim a lesson states as true (a formula, a historical note, a
   "this is how X is taught", a curriculum reference) needs to actually be correct — these are
   study tools people trust. When in doubt, say less rather than assert something unverified.
   Curriculum claims must come from the official source (for Math: the Ministry's 5-unit PDF,
   `https://meyda.education.gov.il/files/Mazkirut_Pedagogit/matematika/mat_5u.pdf`) and are
   phrased as "matches the curriculum", never "official" or "certified". Numbers shown in any
   demo are read from the subject's own source of truth, never retyped (see the hub rules).
   Code Graph Academy's claims are sourced in `CODEGRAPH_LLD.md` §2; a claim not on that table is
   not taught, and nothing in that app may name or describe a specific employer's internal systems.
7. **Never gate or lock a lesson.** Explore-anything is the product's spirit. Progress,
   "continue" and achievements decorate; every lesson is always a plain link.
8. **Numbers and formulas never mirror.** Inside RTL Hebrew text, every number, formula, unit
   and code is an LTR island (`.num` / `.sci` classes or `dir="ltr"` + `unicode-bidi: isolate`).

## Architecture

```
academy/                         (this repo)
├── CLAUDE.md                     this file
├── README.md                     setup, Pages config, "adding a subject" walkthrough
├── HUB_LLD.md                    hub design spec (incl. §11 "inviting landing", implemented)
├── SUBJECT_APP_SKIN_LLD.md       Math/Physics "Bench" skin spec (implemented)
├── SHARED_BENCH_LLD.md           the shared Bench package: what is shared, how it is wired, the parity gate (implemented)
├── BACKGROUND_LLD.md             the Paper layer: floating napkins / bubbles (Revision 2 = current design; Revision 1 = what is built)
├── CODEGRAPH_LLD.md              Code Graph Academy spec (unlisted subject)
├── STATE_MACHINES.md             the explicit state machines (quiz, feedback, toast, Nitrox run) and the deferred ones
├── scripts/                      hub-level tooling (render-og-cards.mjs, check-paper-sync.mjs, ...)
├── packages/bench/src/           shared source for the four Bench-skin apps (no package.json; reached
│                                 through the `@bench` alias): ui/, components/, app/, audio/, content/,
│                                 i18n/, progress/, styles/base.css
├── apps/                         SOURCE — never served, never deployed directly
│   ├── nitrox/                    see apps/nitrox/CLAUDE.md
│   ├── math/                      Math Academy
│   ├── physics/                   Physics Academy
│   ├── chemistry/                 Chemistry Academy
│   └── codegraph/                 Code Graph Academy (unlisted)
└── docs/                         SERVED by GitHub Pages — the entire public site
    ├── index.html                  hub landing page (hand-written, no build)
    ├── hub/                        the hub's OWN assets (hub.css, hub.js, logos, social/,
    │                               paper-engine.js = the CANONICAL Paper engine, paper-payloads.js)
    └── subjects/
        ├── index.html              tiny redirect page → /academy/#subjects
        ├── nitrox/ math/ physics/ chemistry/ codegraph/  built output of the matching app
```

Each subject is still an independent app — own `package.json` and lockfile, own Vite+React+
Tailwind v4+Zod+i18next build, own content, own `vite.config.ts` (`base: '/academy/subjects/<subject>/'`,
`outDir: '../../docs/subjects/<subject>'`). **A subject never imports another subject's code.**
What the four Bench-skin apps (Math, Physics, Chemistry, Code Graph) share lives in
`packages/bench/src`, reached through the `@bench` alias (see `SHARED_BENCH_LLD.md`): the UI
primitives, `Quiz`, `LessonPosition`, `LessonSignature`, `HeroSignature`, `FeedbackWidget`,
`AchievementToast`, the state machines, the ambient audio, the locale helpers and the
required-key guard, the progress store factory with `sanitize.ts`/`compute.ts`, and
`styles/base.css`. What stays per app: content, explorers, palette in `styles.css`, the UI
strings in `locales/*.json`, achievements, `Shell.tsx` (Web3Forms key, toast look) and,
for Code Graph, its own scaled `HeroSignature`. **A change in `packages/bench` changes all four live apps:**
rebuild and commit all four `docs/subjects/<s>/` and run the parity script (see "Verification").
Physics keeps its own progress store (it has an `unlock` flow); Nitrox shares nothing.

**Retiring a subject's URL is not just deleting its folder.** If the subject registered a
service worker (Nitrox does, via `vite-plugin-pwa`), a returning visitor's browser may still be
serving it from an offline cache. See `README.md`'s "Retiring a URL" section for the
self-unregistering service worker pattern.

## Anatomy of a Math/Physics subject app

- **Content:** `src/content/lessons/NN-slug.yaml` (bilingual, Zod-validated at load) and, for
  Math, `src/content/topics.ts` — topic metadata (`TOPICS`, `TOPIC_ORDER`) including a
  `curriculumBadge` ("5 יח"ל · כיתה י"). Home is **topic-first**: Subject → Topic → Lesson;
  grade/track are badges and metadata, never a gate. (Integrals sit differently across the
  Israeli 3/4/5-unit tracks, and gating by grade would contradict explore-anything.)
- **Explorers:** the interactive widgets (`IntegralExplorer`, `SecantExplorer`,
  `PowerRuleExplorer`, `ExtremumExplorer`; Physics `MotionScrubber`, `SlopeExplorer`,
  `AccelerationExplorer`). A lesson's YAML names its explorer via a `kind`-discriminated config
  union in `content/schema.ts`; `LessonExplorer` dispatches. The math/physics itself lives in
  pure, tested functions (`src/math/*.ts`, `src/physics/*.ts`) — components never contain
  formulas. Add vitest tests for every new pure function and hand-check the numbers.
  Code Graph: `SearchCostExplorer`, `GraphViewExplorer`, `AskGraphsExplorer`, `LandscapeExplorer`,
  `ScaleExplorer`, `StalenessExplorer`, `TopologyExplorer`, `CadenceExplorer`, `AccessExplorer`, over
  pure functions in `src/graph/*.ts`. Its diagrams have two layouts (wide and narrow) chosen by
  container width.
- **Progress system** (`src/progress/`): a Zustand store persisted with `idb-keyval`
  (IndexedDB), recording `lessonsCompleted` (id → timestamp), `attempts` (capped),
  `lastVisited` (a lesson id), `achievements`, and `settings.{locale,theme}`. Plus
  `selectors.ts` (`useCourseProgress`, `useQuizAccuracy`, `useNextLesson`, thin wrappers over
  pure `compute*` functions — test those), `achievements.ts` (pure `evaluateAchievements()`
  recomputed from state), `sanitize.ts` (defensive cleanup of whatever comes out of IndexedDB),
  `AchievementToast`, `ProgressRing`. The **home page is a dashboard**: scrubbable hero graph,
  continue/start CTA, course-progress ring, quiz accuracy (shows "–", not "0%", before the
  first answer), earned achievements, then lesson cards with completion state.
  Gotcha already hit twice. Zustand `persist` calls `merge()` on every load, including a
  first visit with nothing stored, and `onFinishHydration` then writes that merged state
  back to IndexedDB.
  - **Settings.** A naive `{...current, ...sanitise(persisted)}` overwrites the live
    first-paint settings with the static fallback. `mergePersisted()` adopts persisted
    `settings` only when the stored blob actually had a `settings` key. Keep that.
  - **Your courses.** The lesson page used to call `visitLesson` before that merge. The
    saved snapshot (empty on a first open, or an older lesson after that) replaced
    `lastVisited` with `null` or the old id, and the hydration write stored the wipe.
    The hub treats a missing `lastVisited` and an empty `lessonsCompleted` as never
    started, so the row stays hidden while the learner is inside a lesson. Math,
    Physics, and Chemistry wait for `hydrated` before `visitLesson`
    (`apps/<subject>/src/features/lesson/LessonPage.tsx`). Math and Chemistry
    `mergePersisted` (`packages/bench/src/progress/sanitize.ts`, used by the store factory) keeps a `lastVisited`, completion,
    attempt, or achievement already in memory. Physics does the same in
    `mergePersisted` (`apps/physics/src/progress/store.ts`) and still lets a saved
    record replace the legacy `academy-physics:completed` seed. Keep that pair when
    you rewrite a lesson page or a merge. Check: open one lesson, finish nothing, and
    read `academy-<subject>:v1` — `state.lastVisited` must be that lesson id. The hub
    row then shows 0% and that lesson's YAML title.
- **The 035572 course (Math).** Lesson plans are Markdown in `apps/math/curriculum/035572/lessons/`,
  compiled to validated JSON by the `.md?plan` Vite plugin and rendered by `src/course/` (one folder per course in `courses/<code>/`; 035571 is built the same way, lessons `571-NN-slug`)
  (KaTeX is lazy, loaded only on course lessons). The outline (`outline.ts`) is checked against
  `00-course-map.md`. Only ids in a course's `publishedLoaders` (`courses/<code>/detail.ts`) ship, and that
  list must equal its `published` in `core.ts`. Publishing a lesson also means updating the hub (below);
  `hubSync.test.ts` fails otherwise. Course ids live in the same `lessonsCompleted` map.
- **The hub reads this storage.** Each app's record is `{state, version}` as a JSON string at
  an idb-keyval key in the default `keyval-store`/`keyval` store: `nitrox-academy:v1`,
  `academy-math:v1`, `academy-physics:v1`, `academy-chemistry:v1`. (`academy-codegraph:v1` exists
  too and is deliberately **not** in `SOURCES`: the subject is unlisted.) The hub reads only `lessonsCompleted` and
  `lastVisited`, read-only. **If you rename a key or reshape those two fields, update
  `tileProgress()`'s `SOURCES` in `docs/hub/hub.js` in the same PR.** A source may carry an optional
  `counted` list: when present, only completed ids in it count toward `done` (Math lists the six
  lessons plus the published *required* course lessons, so enrichment lessons never move the ring);
  `total` = `counted.length`.
- **Pre-paint script:** each app's `index.html` sets `lang`/`dir`/theme synchronously before
  React mounts (no flash of wrong direction or theme); the store mirrors settings back to
  `localStorage` so this keeps working. Don't break it when touching providers.
- **Skin:** the shared "Bench" skin (base in `packages/bench/src/styles/base.css`, palette and app-only blocks in the app's `src/styles.css`, primitives in `packages/bench/src/ui/*`) — layered surfaces
  (`elev-0/1/2`), per-subject palette on one shared system, Rubik type. Spec and rationale:
  `SUBJECT_APP_SKIN_LLD.md`. Math = violet `#6250d6` → pink `#e87ba4`; Physics = indigo
  `#3457d1` → cyan `#17a3e8`; Chemistry = amber `#e0922a` → teal `#14998a` on the favicon,
  with `#8a4e08` as text (the bright amber fails as text on the paper). Code Graph = plum `#96218a` with lime `#8fbf26` (lime is never text in light mode). Use the `--axis` token for chart axes (they were invisible once).
- **Feedback widget:** `packages/bench/src/components/FeedbackWidget.tsx` posts to Web3Forms with a
  per-subject public access key constant in the app's `Shell.tsx` (not a secret). It auto-hides over anything marked
  `data-fab-avoid` — mark any new bottom-of-screen CTA with it.

## UX approach

**Goal: every page of every subject should feel like Nitrox Academy** — snug, personal, inviting
— not like a generic content site. Guy's words: Nitrox "has a snug look and it's more inviting";
the generic version "looks like really old cards that are not inviting". Concretely, "Nitrox-like"
means:

- **It knows you.** A continue/start CTA near the top, a progress ring, quiz accuracy,
  achievements, completion state on every lesson card — the home page is *your* dashboard, not a
  catalogue. (Nitrox: Zustand store, `ProgressRing`, mastery, toast; the others mirror the
  essentials.)
- **Show the product.** The first screen should show something you can drag. A static text hero
  with no graphics reads as "a PDF of notes".
- **Hierarchy, density and tint.** Not every surface is the same white card. Layered elevation,
  hue-tinted two-layer shadows or tinted surface + 1px edge, saturated icon badges, compact
  cards with content filling them. Look at `apps/nitrox/src/styles.css` and its dashboard.
- **One gesture.** Grab a handle, move it, watch the idea respond — on the hub's hero, in every
  lesson's explorer.
- **Hebrew-first, RTL-correct.** Not "mirrored"; check numbers (LTR islands), arrows, slider
  direction and fills in Hebrew specifically.
- **Calm, never pushy.** No streak-guilt, no locks, no countdowns, no "AI"/"smart" claims.

**How we design and ship a UX change** (this is the workflow that has worked here):

1. **Diagnose first, with evidence.** Screenshot the real thing at 390 px and 1440 px, HE and
   EN, light and dark, next to the reference (usually Nitrox). Say what is wrong in specific,
   measurable terms (e.g. "first subject card starts 1,800 px down on a phone"), not "make it
   nicer".
2. **Write a spec before code** for anything bigger than a tweak: exact HTML/CSS/copy/tokens, edge
   cases, a numbered acceptance checklist — in `HUB_LLD.md` (hub) or `SUBJECT_APP_SKIN_LLD.md`
   (subject apps), committed on its own branch. Update the spec in the same PR if the build
   deviates from it. When Claude is doing the work: use the strongest available model for
   design analysis/spec writing, a cheaper/faster one for implementing a finished spec.
3. **Implement on a branch**, small logical commits, only the files the spec names.
4. **Verify independently before merging** — don't trust "it built". See "Verification".
5. **Merge, then check the live site** (GitHub Pages takes a minute or two; returning visitors
   may see stale cached builds — Nitrox's service worker especially. Hard-refresh / private
   window).

**Verification checklist** (each is something that has bitten us):

- `cd apps/<subject> && npm run check` — typecheck + tests + build, must be clean.
- **After any change in `packages/bench` or a Bench-skin app's look:** run all four `npm run check`s,
  then the parity script: `BENCH_PARITY_DIR=<dir> node apps/math/scripts/bench-parity.mjs capture
  <name> --from-docs` and `compare baseline <name>` (160 screenshots, plus Math's `glass.json`). A
  refactor must show 160 of 160 identical; a deliberate visual change shows exactly the shots it
  should (see `SHARED_BENCH_LLD.md` section 6).
- Browser pass (Playwright) at **390 and 1440 px × HE/EN × light/dark**: no console errors, no
  horizontal overflow (`scrollWidth === clientWidth`), no raw i18n keys, toggles work. Check the
  *interaction*, not just the render (drag the slider, answer a quiz, reload and confirm progress
  persisted).
- **Check in Hebrew specifically**: slider fill and thumb direction, chart orientation, numbers.
- Every `:hover` rule is inside `@media (hover: hover)` — sticky hover on touch caused a stuck
  glow on the hub. Verify programmatically that none are un-gated.
- Respect `prefers-reduced-motion`; motion easing `cubic-bezier(.2,.8,.2,1)`, 180–320 ms.
  The Paper layer must show one still frame and run no animation frames under it.
- Contrast: body text ≥ 4.5:1 on tinted surfaces.
- First-visit/empty states look sane (0 progress, no achievements, no stored data), and
  corrupted stored data degrades gracefully.

## The hub (`docs/index.html`, `docs/hub/hub.css`, `docs/hub/hub.js`)

Plain static HTML/CSS/vanilla JS (no framework, no build step) with a real language toggle —
never show both languages inline in the same block of text. Every bilingual string is two
elements, `<span class="t-he">...</span><span class="t-en">...</span>`, and CSS
(`[data-lang="he"] .t-en, [data-lang="en"] .t-he { display: none; }`) shows only one; a small
inline script flips `data-lang`/`dir`/`lang` on `<html>`, persists the choice to
`localStorage`, and runs once, synchronously, in `<head>` before first paint.

Layout, top to bottom: top bar → **hero** (the brand line "לא משננים. תופסים." / "Don't memorize it.
Grab it.", a draggable handle on a spectrum curve that scrubs between subjects, one-sentence lede)
→ **subject tiles** directly under it (one tinted, progress-aware tile per subject: badge,
promise, honest inline-SVG preview, real lesson count, Start/Continue/Review pill + ring;
Chemistry is a live Pilot tile) → **live demo** (Riemann rectangles — Math's own integral)
→ **"why not memorize" method strip** → footer. A floating feedback pill sits start-side.

The tiles read the apps' IndexedDB records **read-only** (see the progress system above) and
degrade to a first-visit state on anything unexpected — never write to, create, or upgrade
another app's storage (the read aborts inside `onupgradeneeded` so the hub can never create a
database). Full design spec, exact CSS, copy and acceptance checklist: `HUB_LLD.md` (kept outside
`docs/` so it's never served); the tiles restructure is its §11.

### Hub visual system

The hub is deliberately **typographically and tonally distinct from the subject apps**: hub =
the "OS" (system chrome), subjects = "apps" (their own personality). Don't blur that line — don't
bring Rubik onto the hub, don't paint hub chrome (top bar, controls, headings, method strip,
footer) in a subject's colours, and don't bring the hub's Plex/mono "instrument" look into a
subject app uninvited. Like a home screen, though, the OS *does* show each app in its own colours
where that app is represented: the subject tiles are tinted (≤ 8 % light / ≤ 14 % dark), carry a
saturated badge, and use a per-subject text-safe colour for status, ring and pill.

- **Register:** "futuristic hi-tech" means *a well-lit instrument*, not an "AI product" — no
  sparkles, neural-net dots, mesh-gradient blobs, gradient-filled headlines, emoji icons, or text
  claiming "AI"/"smart"/"adaptive". Dark-first (near-black indigo, one soft light at the top-start
  corner), light mode is "paper lab". Glow is reserved for things that are live or draggable —
  nothing static glows. Full ban list: `HUB_LLD.md` §7. The one exception to "no infinite
  motion, no floating elements" is the Paper layer (see "Background" below).
- **Typography:** IBM Plex Sans Hebrew (headings/body, both languages) + IBM Plex Mono
  (readouts, chips, numbers — tabular, uppercase-Latin-only, never on Hebrew). Subject apps keep
  Rubik; intentional, not inconsistency. Hebrew is never tracked or uppercased.
- **Color tokens** (`hub.css`): `--bg/--bg-2`, `--panel` (opaque-ish surface, hairline border,
  inset top-edge highlight, two-layer shadow), `--ink/--ink-2/--muted`, `--accent` (hub's own
  electric violet, not Math's violet→pink), `--teal/--violet/--pink/--amber/--blue` (the
  "spectrum" — the only multi-hue gradient on the page, for the logo and hero curve; never a
  background wash). A subject's `--c1/--c2` (favicon gradient) and `--ct` (text-safe, per theme)
  are declared on its `.tile[data-subject]` selector, never promoted to `:root`; on a tile, text
  is `--ink`/`--ink-2`/`--ct` only — never `--c2`, never `--muted` (both fail 4.5:1 on tints).
- **Never invent a number for a live demo.** A demo-displayed constant is read from and cited to
  the subject's own source of truth (a constant in its own code or content), never retyped or
  guessed. (This is how the hub's former Nitrox demo cited `DEFAULT_PLANNING_PPO2`; the same
  applies to any demo you add.)

## Background: the Paper layer (`BACKGROUND_LLD.md`)

Guy asked for the moving background of his glucose project here: napkins of graph paper that
float and draw themselves, carrying math graphs and formulas in Math, motion graphs, vectors
and equations in Physics, molecules and formulas in Chemistry, a mix on the hub, and rising
bubbles in Nitrox. `BACKGROUND_LLD.md` has two revisions. **Revision 2 is the current design
and is built in the engine and in Math** (Physics, Chemistry and the hub are not): after
seeing Revision 1 on his phone Guy asked for napkins over the whole page, larger and more of
them, translucent cards, much wilder paper and a large shuffled catalog. Revision 1's stage
band and gutters remain only as engine flows (`'x'`, `'y'`). Build from Revision 2 (sections
R0–R11 of that file). The rules that are easy to break:

- **No text stands on the field.** The napkins fill the whole page on one fixed canvas behind
  everything, on every page. Every piece of text sits on a glass surface (a card, a bench, or
  a `.plate` for text that used to stand on the page) or on a solid one. Text straight on a
  napkin is unreadable; that was measured in Revision 1 and still holds.
- **The glass alphas are measured, not chosen by eye.** The values are the `--g-*` tokens at the
  top of `apps/math/src/styles.css` (pane, bench, well and chip, each with a `-clear` fallback
  for no blur); read them there, not from a number in prose. They hold the weakest text colour
  at 4.5:1 over the densest napkin by a thin margin. Do not lower one, add
  an ink or darken a napkin token without re-running the contrast sampling
  (`BACKGROUND_LLD.md` R9 item 6).
- **The engine decides what the device can afford** and tells CSS through `data-paper` on
  `<html>` (`frost`, `clear`, or absent = solid cards as before). It steps down resolution,
  then blur, then count, then frame rate, then stands still. Its numbers come from a harness
  with no GPU: a real-phone check is required before the Math rebuild merges.
- **One engine, copied.** `docs/hub/paper-engine.js` is the canonical file; each
  `apps/<subject>/src/paper/engine.js` is a byte-identical copy. Edit the canonical file, run
  `node scripts/check-paper-sync.mjs --write`, rebuild every app that has a copy.
- **Every napkin states a fact** (rule 6). A payload is listed in `BACKGROUND_LLD.md` §10 and R7 with
  its source before it is drawn; an app's payload recomputes its numbers from the subject's own
  pure functions in `check()`, and a test runs every `check()`. No words on a napkin, only
  symbols, so nothing is translated or mirrored.
- **It can always stand still.** One still frame under `prefers-reduced-motion`, Save-Data,
  weak devices, low battery or slow frames; stopped in a hidden tab and after five idle
  minutes; a button in the top bar with three states (moving, calm, still) whose state is one
  `localStorage` key, `academy:paper-motion`, shared by the hub and every app.
- **It is the one exception** to "no infinite animation, no floating elements" in `HUB_LLD.md`
  §7 and `SUBJECT_APP_SKIN_LLD.md` §7/§10. It has no glow, no parallax and no pointer
  reaction, and it does not license any other looping decoration.
- **Nitrox bubbles are Phase 2** and are built only after Guy re-confirms (he invests in Nitrox
  only if the Israeli Diving Federation partnership happens).

## How to add a lesson or topic to an existing subject

1. Add `NN-slug.yaml` under `src/content/lessons/` (bilingual, Zod-valid; ids are stable — the
   id is stored in learners' progress, so don't rename an existing one). If it needs a new
   explorer, add its `kind` to the schema union, write the pure function + tests first, then the
   component, then register it in `LessonExplorer`.
2. New Math topic: add it to `topics.ts` (`TOPICS`, `TOPIC_ORDER`) with a sourced
   `curriculumBadge`. Update achievements and the "N lessons" totals that depend on the lesson
   count — including the hub's `SOURCES` total and tile copy (`docs/index.html`,
   `docs/hub/hub.js`).
3. UI strings go in both `locales/en.json` and `locales/he.json` (keep key parity).
4. `npm run check`, commit the rebuilt `docs/subjects/<subject>/`.
5. Content is reviewable by non-developers: `npm run export:md` / `export:pdf` produce a
   bilingual document with answers and explanations. Corrections come back as marked-up text and
   are mapped back to the specific YAML fields — the export is never edited back into the app.

## How to add a new academy subject

1. `cp -r apps/math apps/<subject>` (or `apps/physics`) as the scaffold. Fix the stale name in
   `package.json` *and* `package-lock.json`. The `@bench` alias paths are relative and keep
   working from the new folder; keep the `dedupe` list in `vite.config.ts` unchanged. Do not
   copy shared files into the app.
2. Rewrite content: new `src/content/lessons/*.yaml`, update `content/schema.ts` if you need
   different explorer shapes, update `src/i18n/locales/{en,he}.json` for the app's own copy.
   Set `storageKey` and `themeKey` in `src/progress/store.ts` (`academy-<subject>:v1`,
   `academy-<subject>:theme`), the locale key in `src/i18n/index.ts`, and the pre-paint script's
   localStorage keys; rewrite achievements for the subject. Never copy another subject's lesson
   text or facts. The Math scaffold already records `visitLesson` only after `hydrated`,
   and the shared store keeps that progress in `mergePersisted`. If you rewrite the lesson page or the
   merge, keep that pair (see "Progress system" above) or the new subject stays hidden
   in Your courses.
3. `vite.config.ts`: `base: '/academy/subjects/<subject>/'`, `outDir: '../../docs/subjects/<subject>'`.
4. Give it its own logo mark and a subject palette (extend the Bench tokens; keep the system
   shared, the palette per subject).
5. Feedback widget: create a Web3Forms key for it at web3forms.com (enter
   `edenguy+academy-<subject>@gmail.com`; they email the key) and set the constant in `src/app/Shell.tsx`.
6. Add it in **three places** on the hub: a tile in the subjects grid (`docs/index.html`: Hebrew
   *and* English name — the app's `<title>` is the source — one-line promise, honest inline-SVG
   preview, real lesson count), a node `<g class="node">` + an `.axis-chip` in the hero handle,
   and an entry in `SUBJECTS` in `docs/hub/hub.js` (curve position, status, URL) — replacing the
   "coming soon" placeholder if one exists. Also add its record to `tileProgress()`'s `SOURCES`
   (idb key, lesson total, URL shapes). Update the count chip. See `HUB_LLD.md` §11.7.
7. `cd apps/<subject> && npm install && npm run build`, commit the result under `docs/`.
8. Share cards (`docs/hub/social/`, `scripts/render-og-cards.mjs`) are hub-level; per-subject
   share cards aren't done for Physics yet.

## How to support a new language

Today every subject supports exactly `en` and `he`. To add a third language (say `fr`):

1. In that subject's `content/schema.ts`, extend `LocalizedString` with the new field (e.g.
   `fr: z.string().optional()`) — keep `en` as the required fallback.
2. Add every missing translation to each `content/lessons/*.yaml` file. A field without the
   new language falls back to `en` at render time (`content/localize.ts`'s `pick()`), so this
   can be done incrementally without breaking the build.
3. Add `src/i18n/locales/fr.json` (UI chrome strings) and register it in `src/i18n/index.ts`
   (`resources`), plus a new entry in `LOCALES`.
4. If the new language is RTL, extend `localeDir()` in `i18n/index.ts` — the `dir`/`lang`
   attribute sync and the `.sci`/`.num` LTR-island classes already generalize.
5. Do this once per subject, and teach the hub separately — it has its own toggle.

## Working with a collaborator

`main` is production (rule 3), so the workflow is short-lived feature branches + PRs:

1. Branch off `main` per piece of work (e.g. `nadav/physics-subject`, `guy/share-cards`).
2. Push it, open a PR against `main`; fill in what changed, how you verified it (the checklist
   above), and anything you could not verify.
3. Merge once it looks right, delete the branch. Even an informal self-review beats none — a
   push to `main` is a push to the public site.

**If you are a Claude agent (or several in parallel):**

- Work on a branch in your **own git worktree** (`git worktree add`) — a shared checkout got its
  HEAD switched mid-task by a sibling session and uncommitted work from different tasks got mixed.
  Stage files **explicitly by name** (never `git add -A`); don't stash, reset or force-move
  branches you didn't create.
- **Local `origin/*` refs go stale.** Fetch with an explicit refspec
  (`git fetch origin '+refs/heads/main:refs/remotes/origin/main'`) or ask
  `git ls-remote origin refs/heads/main` before deciding what `main` is.
- Don't commit tool scaffolding (`.claude/`, scratch scripts, screenshots).
- Don't push to `main`, open PRs, or merge unless the person you work for said to; one approval
  doesn't cover later work.
- Verify independently — a sub-agent's "it passes" is a claim, not a result.

## Commands

Every subject follows the same scripts (run from `apps/<subject>/`):

```bash
npm install          # or `npm ci`
npm run dev          # local dev server, e.g. http://localhost:5173/academy/subjects/math/
npm run typecheck
npm test
npm run build        # writes ../../docs/subjects/<subject> (commit it)
npm run check        # typecheck + test + build, in one shot
npm run export:md    # YAML -> bilingual Markdown, for specialist review
npm run export:pdf   # same content as a printable PDF
```

The hub has no build: edit `docs/index.html` / `docs/hub/*` and serve `docs/` statically.
To preview it with the real `/academy/...` paths, serve a directory in which `academy` is a
symlink to `docs/` (`python3 -m http.server`).

**Browser testing with Playwright:** the package resolves from `apps/math/scripts/` after
`cd apps/math && npm ci`; in the Claude cloud sandbox use the preinstalled Chromium
(`chromium.launch({ executablePath: '/opt/pw-browsers/chromium' })`). For **full-page
screenshots use `reducedMotion: 'reduce'`** — scroll-reveal content is blank otherwise. Fixed
elements (the feedback pill) are drawn at viewport height in a full-page shot; that's not a
layout bug. Don't commit temp scripts.

## Gotchas collected the hard way

- **Math's `LESSONS` interleaves topics.** It sorts by each lesson's per-topic `order` alone,
  so it reads integrals 1, derivatives 1, integrals 2, ... Anything that numbers or walks lessons
  across the whole course must use `COURSE_LESSONS` (`src/content/index.ts`: topic by topic in
  `TOPIC_ORDER`). The position strip once showed the first Derivatives lesson as "2 of 6".
- **Sliders under RTL:** a native `<input type="range">` inherits `direction`; numeric scales
  need `direction: ltr`, and the fill gradient must be `90deg` — an RTL override once painted the
  fill backwards in Hebrew.
- **Sticky `:hover` on touch** → gate every hover rule with `@media (hover: hover)`.
- **Bare imports in `packages/bench` need `dedupe`** in each app's `vite.config.ts` (and the
  vitest config) or two copies of React/zustand/motion load. Tailwind needs the `@source` line for
  the package. A Tailwind class passed as a prop (the toast `look`) must be a literal string in the
  app's source.
- **Quiz state leaks across lessons** if `<Quiz>` isn't keyed by lesson id (the route reuses the
  component) — keep `key={lesson.id}`.
- **Nitrox PWA** uses `registerType: 'prompt'` — returning visitors can be served old caches;
  that's a cache, not a failed deploy.
- **IBM Plex / Rubik** fonts only load online; tests offline show fallbacks.
- The hub **lang toggle indicator** is positioned per `data-lang`; if you restyle it, test both.
- Don't hand-pick colors on the hub tiles — use the per-subject tokens (contrast was computed).

## Current status

- **Live on `main`:** the hub with the inviting-landing restructure (tiles under the hero,
  progress-aware, tinted; live demo and method strip below; `/academy/subjects/` redirect page);
  Nitrox Academy (mature; **unlisted** — reachable by its direct link only, removed from the hub);
  Math Academy (Derivatives + Integrals, 6 lessons, topic-grouped
  dashboard home with progress, accuracy, achievements; plus the 035572 course page, card and
  lessons 01-03, and the 035571 course, 67 of 67 lessons published, Hebrew only; hub tile counting 76 lessons in 10 topics); Physics Academy (kinematics, 3 lessons,
  same dashboard); Chemistry Academy (structure and bonding, 6 lessons, same dashboard); Code Graph Academy (7 lessons, **unlisted**); the "Bench" skin on all four. Every lesson page in
  Math, Physics, Chemistry and Code Graph has the position strip ("Lesson N of M · K more after
  this · D of M done" and a segmented bar linking every lesson; `components/LessonPosition.tsx`
  over pure `content/position.ts`).
- **Open items:**
  - Physics feedback form is inert until a real Web3Forms key replaces
    `REPLACE_WITH_WEB3FORMS_KEY_FOR_academy-physics` in
    `apps/physics/src/components/FeedbackWidget.tsx` (Guy does the web3forms.com signup).
  - Chemistry feedback form is inert until a real Web3Forms key replaces
    `REPLACE_WITH_WEB3FORMS_KEY_FOR_academy-chemistry` in
    `apps/chemistry/src/components/FeedbackWidget.tsx` (same signup).
  - Code Graph feedback form is inert until a real key replaces
    `REPLACE_WITH_WEB3FORMS_KEY_FOR_academy-codegraph` in
    `apps/codegraph/src/components/FeedbackWidget.tsx`; Code Graph has no share cards; its source
    links (`CODEGRAPH_LLD.md` §2) need a manual check once a year; `SUBJECT_APP_SKIN_LLD.md` has no
    palette section for it yet (the palette lives in `CODEGRAPH_LLD.md` §1.3).
  - Physics has no share cards yet; the English hub share card exists as an asset but only the
    Hebrew one is wired (a static page carries one locale's meta tags).
  - Math's "next lesson" follows global topic order (Derivatives before Integrals), so finishing
    an Integrals lesson can point back to Derivatives — intentional (matches curriculum order),
    revisit if it feels wrong.
  - Known visual nits on the hub: the hub's top bar and hero are still plainer than the tinted
    tiles below. From 900px the three subject tiles share one row.
  - `apps/math/README.md` / `apps/physics/README.md` "Status" sections and `README.md` are older
    than this file and may lag (e.g. Math's README still describes the integral-only pilot and an
    old `docs/math` build path) — this file wins; fix them when you touch those apps.
  - The recent history's Claude-authored commits (rule 5).
- **Paper layer (`BACKGROUND_LLD.md`):** built: the engine (Phase 0, extended to Revision 2) and
  Phase 1a-v2 in Math (full-page field, glass cards and plates, wild surfaces, three-state
  button, 50 of the 51 payloads: M35 waits for the `tan` / `tg` notation to be confirmed).
  Next: Physics, Chemistry and the hub on the same model; Nitrox bubbles still gated on Guy's
  go-ahead. 1a-v2 is live in Math and still has had no real-phone check (R9 item 14).
- **Shared Bench package: built** (`packages/bench`, `SHARED_BENCH_LLD.md`). Open follow-ups from
  that spec, each a visible change that needs Guy: **V1** one base for all four (`--radius-pill` and
  the button/link colour layering; 72 elements meant to be pills render square in three apps),
  **V2** one toast look, one set of icon paths and one `HeroSignature` (Code Graph's scaled
  version), **P1** Physics on `createProgressStore`.
- **Not started:** Nitrox is unchanged by the Bench/dashboard work (it is the reference, by
  design).
