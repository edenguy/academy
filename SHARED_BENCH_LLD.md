# Shared Bench — one base for the four subject apps

Status: **spec only, nothing built.** Branch `guy/shared-bench`, off `main` `d403339`.
Scope: `apps/math`, `apps/physics`, `apps/chemistry`, `apps/codegraph`.
Out of scope and unchanged: the hub (`docs/index.html`, `docs/hub/*`) and `apps/nitrox`.

Goal (Guy): every lesson in every Bench-skin app uses the same base CSS and the same base
components. Today they are copy-pasted four times and have started to drift.

How to read this file: section 1 is what was measured. Sections 2 to 5 are decisions. Section 6
is the screenshot check. Section 7 is the staged plan; do the stages in order, one PR each.
Section 9 is the acceptance checklist. Section 10 lists what Guy must decide.

Words used here:

- **Verified** means it was run in a throwaway prototype (a copy of `apps/chemistry` at
  `d403339` plus a sibling `packages/bench/src`, real `npm ci`, TypeScript 5.9.3, Vite 8,
  Vitest 5.1.0). The prototype is not in the repo.
- **Not verified** means it follows from reading the code and still has to be proven in the
  stage that does it.
- **Judgment call** marks a choice between workable options. The choice is made here.

---

## 1. Investigation

Method: `diff` of every same-named file across the four apps, counting changed lines.
Line counts are from `d403339`.

Size of the apps: math 65 source files (5,844 lines of ts/tsx), physics 51 (4,025),
chemistry 60 (3,979), codegraph 89 (6,806). `src/styles.css`: 422 / 324 / 323 / 340 lines.

### 1.1 Identical in all four (0 changed lines)

| File | Lines |
|---|---|
| `src/components/ui/Button.tsx` | 54 |
| `src/components/ui/Card.tsx` | 29 |
| `src/components/ui/Rich.tsx` | 43 |
| `src/components/LessonSignature.tsx` | 112 |
| `src/content/position.ts` | 40 |
| `src/content/localize.ts` | 8 |
| `src/audio/ambient.ts`, `src/audio/useAmbient.ts` | 70, 22 |
| `src/main.tsx`, `src/app/router.tsx` | wiring; they import app-local modules |
| `vitest.config.ts`, `tsconfig.json`, `tsconfig.app.json`, `tsconfig.node.json` | config |
| `src/styles.css` lines 4-7 (`@custom-variant dark`, `@custom-variant rtl`) | same md5 |

### 1.2 Identical in math, physics, chemistry; missing in codegraph

| File | Lines |
|---|---|
| `src/components/quizMachine.ts` + test | 114 + 124 |
| `src/components/feedbackMachine.ts` + test | 85 + 89 |
| `src/app/toastMachine.ts` + test | 47 + 59 |

Codegraph was scaffolded before the state machines (`STATE_MACHINES.md` #22 lists its copies
as deferred). Its `Quiz`, `FeedbackWidget` and `AchievementToast` still use loose `useState`.

### 1.3 Identical except subject constants

| File | What differs |
|---|---|
| `package.json` | name, description (4 lines) |
| `vite.config.ts` | `base`, `outDir`, env var names (8 lines) |
| `src/i18n/index.ts` | the `academy-<s>:locale` key (4 lines) |
| `src/components/ui/ProgressRing.tsx` | a comment only |
| `src/components/LessonPosition.tsx` (52) | math reads `COURSE_LESSONS`, the others `LESSONS` |
| `src/content/position.test.ts` | math adds a `COURSE_LESSONS` block (41 lines vs 25) |
| `src/progress/sanitize.ts` (110) | identical in math, chemistry, codegraph. Physics has none |
| `src/progress/store.ts` (146) | math, chemistry, codegraph differ by 4 lines: `academy-<s>:theme`, `academy-<s>:v1` |
| `src/progress/selectors.ts` (93) | identical in math, chemistry, codegraph |
| `src/app/providers.tsx` (67) | math, chemistry, codegraph differ by the theme mirror key |
| `src/components/FeedbackWidget.tsx` | the Web3Forms key. Math adds the class `solid` to the sheet |
| `src/components/Quiz.tsx` | math adds the class `read` to both cards |
| SKIN BASE block of `src/styles.css` (270 lines) | math = physics = chemistry, 0 changed lines |
| `scripts/export-*.mjs`, `scripts/lib/lessons.mjs` | titles and file names |

### 1.4 Small drift (same job, different in detail)

| File | Drift |
|---|---|
| SKIN BASE in codegraph (276 lines) | four differences, see 5.2 |
| `ui/Icon.tsx` | Base set of 18 names in chemistry. Math adds `pause`, `calm`. Codegraph adds 12 (`repo gear stack server shield laptop doc cube puzzle approx emptyCircle pause`) and exports `ICON_PATHS`. Physics draws `trophy` and `play` with different paths. Codegraph's `pause` path differs from math's |
| `app/AchievementToast.tsx` | Chemistry: `elev-1` + glow shadow, accent badge, plain label. Math: same plus `solid`, accent-2 badge, uppercase tracked label. Physics: `elev-2`, no glow, accent-2, uppercase, and the key `home.achievementUnlocked` instead of `dashboard.achievementUnlocked`. Codegraph: chemistry's look, old queue code |
| `Quiz.tsx` in codegraph | no machine; result heading is `font-semibold text-ink` instead of `text-good` / `text-critical` (`CODEGRAPH_LLD.md` section 9 item 3) |
| `HeroSignature.tsx` | 169 lines, math = physics = chemistry. Codegraph is 184 lines: adds a `ResizeObserver` scale and a multi-line tag |
| `app/Shell.tsx` | chemistry = codegraph. Physics differs by 2 lines (toast is rendered in `providers.tsx`). Math is different: Paper field, Paper toggle, `glass-bar` header |

### 1.5 Genuinely different (stays per app)

Palette block of `styles.css`; Math's Paper tokens and Paper block; codegraph's CODEGRAPH
block; `content/schema.ts` (explorer unions), `content/index.ts`, `topics.ts`; lesson YAML;
explorers and subject pure functions; `achievements.ts`; `HomePage.tsx` (122 to 189 changed
lines against math); `LessonPage.tsx` (plates in math, reordered body in codegraph, no topic
badge in physics); `Logo.tsx`; `index.html`; locales; and **all of Physics's progress layer**:
`store.ts` is 259 lines with legacy keys (`academy-physics:locale/theme/completed`), a legacy
seed, an attempts cap of 2000 (500 elsewhere), inline achievements with `unlock(id)`, its own
`sanitisePersisted` / `mergePersisted(persisted, current, legacyCompleted)`, other type names
(`Theme`, `Attempt`), `HydrationGate.tsx`, and selectors with other names and argument order.

### 1.6 UI strings

Flattened key counts (en = he in every app): math 121, physics 114, chemistry 134,
codegraph 376. 71 keys exist in all four. 60 of them have the same text in both languages
in all four apps. 11 differ by subject (`app.name`, `home.heroTitle`, and so on).

The components that would be shared read these keys: `quiz.*` (10), `feedback.*`,
`lesson.position.*` (10), `common.close`, `app.name`, `dashboard.achievementUnlocked`,
`achievements.<id>.title`, `achievements.<id>.body`.

### 1.7 A stale line in `CLAUDE.md`

`CLAUDE.md` gives Math's glass alphas as 0.76 / 0.82 (pane), 0.86 / 0.88 and 0.97. The code
at `d403339` has `--g-pane: 0.40` light / `0.54` dark, `--g-bench: 0.56 / 0.64`,
`--g-bar: 0.62`, `--g-well: 0.90`, `--g-chip: 0.86`. **The code values are the ones that must
not move.** This refactor does not touch them. Fix the `CLAUDE.md` sentence in the docs stage
by pointing at the tokens instead of repeating numbers.

---

## 2. Decision 1 — where the package lives and how apps reach it

### 2.1 Decision

- Location: `packages/bench/src/` at the repo root. Source only.
- **No `package.json`, no `node_modules`, no build step, no install** for the package. It is a
  folder of source files that each app compiles as if they were its own.
- Each app reaches it through one alias, **`@bench`** → `../../packages/bench/src`, declared
  in three files per app (2.2).
- Imports look like `import { Card } from '@bench/ui/Card'`. No barrel `index.ts`: import the
  file you need. That keeps each app's bundle to what it uses.
- The package never imports from an app. One exception, tests only, in 4.2.

Why this and not a real npm package: every app keeps its own `npm ci`, its own lockfile and
its own `npm run build`, exactly as today. Nothing new to install. `cp -r apps/math
apps/<subject>` still gives a working app, because the alias paths are relative.

### 2.2 The exact wiring (verified)

All four pieces are needed. Each one was seen to fail without it.

**`apps/<s>/vite.config.ts`**

```ts
resolve: {
  // Files under packages/bench live outside this app, so a bare import in them
  // ("react", "clsx") has no node_modules above it. dedupe resolves these from this app.
  dedupe: ['react', 'react-dom', 'react-router-dom', 'react-i18next', 'i18next',
           'zustand', 'idb-keyval', 'clsx', 'motion', 'zod'],
  alias: {
    '@': fileURLToPath(new URL('./src', import.meta.url)),
    '@bench': fileURLToPath(new URL('../../packages/bench/src', import.meta.url)),
  },
},
// The dev server refuses files outside the app root unless they are allowed.
server: { fs: { allow: ['.', '../../packages/bench'] } },
```

Without `dedupe`, `vite build` fails to resolve `clsx` from `packages/bench`. Without
`server.fs.allow`, `npm run dev` answers 403 for every shared file. With both, the build
passes and the bundle holds one copy of React (the JS grew by 0.35 kB for a probe component).

If a shared file ever imports a new bare package, add it to `dedupe` in all four apps. The
build fails loudly when you forget.

**`apps/<s>/vitest.config.ts`**

```ts
resolve: { alias: { '@': …same…, '@bench': …same… } },
test: {
  environment: 'node',
  include: ['src/**/*.test.ts', '../../packages/bench/src/**/*.test.ts'],
},
```

**`apps/<s>/tsconfig.app.json`**

```json
"paths": {
  "@/*": ["src/*"],
  "@bench/*": ["../../packages/bench/src/*"],
  "*": ["node_modules/@types/*", "node_modules/*"]
}
…
"include": ["src", "../../packages/bench/src"]
```

The `"*"` line is what lets `tsc` find `react`, `motion/react`, `zustand/middleware` and the
rest from a file outside the app. The order matters: `@types` first. With the order reversed
`tsc` finds `react/index.js` and reports "could not find a declaration file".

**`apps/<s>/src/styles.css`**

```css
@source '../../../packages/bench/src';
```

Tailwind v4 does not scan outside the app by itself. Without this line the classes used only
in shared components are missing from the built CSS (verified: `min-h-13` from `Button.tsx`
was absent, then present).

### 2.3 Where shared tests run

Inside each app's own `npm test`. The `include` line above picks up
`packages/bench/src/**/*.test.ts`. There is no fifth install and no separate test command.
The same shared test runs four times; that is cheap (the whole chemistry suite takes 0.6 s)
and it proves the package works against each app's dependency versions. `tsc -b` in each app
also typechecks the shared files, tests included.

Verified: a shared test that imports `zod`, `zustand`, `zustand/middleware`, `idb-keyval`,
`motion/react` and `react-i18next` passed from the app.

### 2.4 Build output

Nothing changes in how output is produced. `npm run build` in an app still writes only
`docs/subjects/<s>/`, self-contained, with the same `base`. The shared source is bundled into
each app. `packages/` is never served. File hashes under `docs/subjects/*/assets/` change in
every stage; that is expected and those files are committed as always.

### 2.5 Alternatives looked at

| Option | Result |
|---|---|
| Plain alias without `dedupe` and the `"*"` path | **Fails** (verified): `tsc` and `vite build` cannot resolve bare imports from the shared folder |
| A git symlink `apps/<s>/src/bench → ../../../packages/bench/src` plus `resolve.preserveSymlinks: true` | **Works** (verified): `tsc`, tests and build pass, Tailwind scans through the link, and the built files are byte-identical to the alias build. Needs only one config line. Rejected as the first choice because a checkout on Windows without symlink support turns the link into a text file and the app stops building. **This is the named fallback** if the alias wiring causes trouble |
| `"@academy/bench": "file:../../packages/bench"` in each `package.json` | Not chosen. npm links the folder; its real path is still outside the app, so it needs the same `dedupe` and types work, and it adds a lockfile entry |
| npm workspaces at the repo root | Not chosen. It replaces four independent installs and lockfiles with one, which changes the "each subject is a fully independent app" rule in `CLAUDE.md` |
| Canonical file plus byte-identical copies, checked by a script (how the Paper engine is shared) | Not chosen for now. Zero resolver risk, but about 30 files would exist five times in git and every edit needs a sync step. Last resort |

Judgment call: alias over symlink. Both are verified. The alias costs four config edits per
app. The symlink costs a silent failure on some machines.

---

## 3. Decision 2 — what moves, what stays, how subject values get in

### 3.1 Package layout (final state)

```
packages/bench/src/
├── styles/base.css               the SKIN BASE block, once
├── ui/Button.tsx Card.tsx Rich.tsx ProgressRing.tsx Icon.tsx
├── components/
│   ├── LessonSignature.tsx HeroSignature.tsx LessonPosition.tsx
│   ├── Quiz.tsx quizMachine.ts quizMachine.test.ts
│   └── FeedbackWidget.tsx feedbackMachine.ts feedbackMachine.test.ts
├── app/AchievementToast.tsx toastMachine.ts toastMachine.test.ts
├── audio/ambient.ts useAmbient.ts
├── content/types.ts localize.ts position.ts position.test.ts
├── i18n/locale.ts requiredKeys.ts requiredKeys.test.ts
└── progress/idbStorage.ts sanitize.ts sanitize.test.ts compute.ts createProgressStore.ts
```

### 3.2 What stays in each app

Lesson YAML, `content/schema.ts`, `content/index.ts`, `topics.ts`; explorers and
`LessonExplorer`; subject pure functions (`src/math`, `src/physics`, `src/chemistry`,
`src/graph`); `achievements.ts`; `HomePage.tsx`, `LessonPage.tsx`, `Shell.tsx`,
`providers.tsx`, `main.tsx`, `router.tsx`; `Logo.tsx`; `index.html` with its pre-paint
script; `locales/*.json`; the palette block of `styles.css` and the font imports; Math's
Paper layer (`src/paper/*`, Paper tokens, Paper CSS block); codegraph's CODEGRAPH CSS block;
the storage key strings; the Web3Forms key; `scripts/export-*.mjs`.

Why the export scripts stay: they are plain Node scripts that import `yaml`, `marked` and
`playwright`. Node resolves a bare import from the folder of the importing file. A script
under `packages/` would not find the app's `node_modules`, and there is no Vite alias to help.

Why `Shell.tsx` stays: Math's is already different (Paper), and Physics and Chemistry will
follow Math when they get the Paper layer. Sharing it now would be undone then.

Why `HomePage.tsx` and `LessonPage.tsx` stay: they are the composition of a subject. After
this refactor they are made almost only of shared parts.

### 3.3 Rule for how subject values get in

1. **Colour and look: CSS custom properties.** The app's palette block defines the tokens.
   `base.css` only reads them.
2. **Data and behaviour: props.** A shared component never imports `@/content`, `@/progress`
   or `@/app/providers`. The app's page reads its own store and passes values down.
3. **No React context and no global config object.** One exception: the icon registry (3.5),
   because icons are drawn deep inside shared components.
4. **Strings: `t()` from `react-i18next`**, resolved by the app's own i18next instance (4).

### 3.4 Shared content types — `content/types.ts`

Plain TypeScript, no Zod. The apps keep their Zod schemas; their inferred types must be
assignable to these, and `tsc` checks that at every call site.

```ts
export type Locale = 'en' | 'he';
export interface LocalizedText { en: string; he?: string }
export interface BenchMcqQuestion {
  type: 'mcq'; id: string; prompt: LocalizedText; choices: LocalizedText[];
  correctIndex: number; explanation: LocalizedText;
}
export interface BenchNumericQuestion {
  type: 'numeric'; id: string; prompt: LocalizedText;
  correctValue: number; tolerance: number; explanation: LocalizedText;
}
export type BenchQuestion = BenchMcqQuestion | BenchNumericQuestion;
```

The question fields are the same in all four schemas (checked). `content/localize.ts` moves
as it is and imports `LocalizedText` and `Locale` from `./types`:
`pick(text: LocalizedText | undefined, locale: Locale): string`.

### 3.5 Components and their signatures

Unless a row says otherwise, the file moves unchanged and only its imports are rewritten.

| Shared file | Signature | What the app passes |
|---|---|---|
| `ui/Button.tsx`, `ui/Card.tsx`, `ui/Rich.tsx`, `ui/ProgressRing.tsx` | unchanged | — |
| `components/LessonSignature.tsx` | unchanged | — |
| `audio/*` | unchanged | — |
| `content/position.ts` | unchanged: `lessonPosition(lessons, currentId, completed)` | — |
| `components/LessonPosition.tsx` | `LessonPosition({ lessons, lessonId, completed, locale })` with `lessons: ReadonlyArray<{ id: string; title: LocalizedText }>`, `completed: Readonly<Record<string, number>>`, `locale: Locale` | Math: `COURSE_LESSONS`. Others: `LESSONS`. `completed` from the app's store, `locale` from `useLocale()` |
| `components/Quiz.tsx` | today's props with `questions: BenchQuestion[]`, plus `resultTone?: 'status' \| 'ink'` (default `'status'`) | Codegraph passes `resultTone="ink"`. The page still writes `<Quiz key={lesson.id} …>` |
| `components/FeedbackWidget.tsx` | `FeedbackWidget({ accessKey }: { accessKey: string })` | Each app keeps `const WEB3FORMS_ACCESS_KEY = '…'` with its comment in `Shell.tsx` (where the widget is rendered) and passes it |
| `app/AchievementToast.tsx` | `AchievementToast({ achievements, hydrated, look })`: `achievements: Readonly<Record<string, number \| undefined>>`, `hydrated: boolean`, `look: { surface: string; tone: 'accent' \| 'accent-2'; caps: boolean }` | See the table below |
| `components/HeroSignature.tsx` | the math = physics = chemistry file, unchanged | Codegraph keeps its own copy (see 5.2 item 6) |
| `ui/Icon.tsx` | see below | — |

Class names that exist only for the Paper layer are written into the shared components
unconditionally: `read` on both `Quiz` cards, `solid` on the feedback sheet. Only Math's CSS
has rules for `.read` and `.solid`; in the other three apps the class matches nothing, so
nothing changes there, and it is already in place for when they get the Paper layer.

`AchievementToast` look per app, copied from today's files so no pixel moves:

| App | `surface` | `tone` | `caps` |
|---|---|---|---|
| math | `'elev-1 solid shadow-[0_12px_40px_-12px_var(--glow)]'` | `'accent-2'` | `true` |
| physics | `'elev-2'` | `'accent-2'` | `true` |
| chemistry | `'elev-1 shadow-[0_12px_40px_-12px_var(--glow)]'` | `'accent'` | `false` |
| codegraph | `'elev-1 shadow-[0_12px_40px_-12px_var(--glow)]'` | `'accent'` | `false` |

The `surface` string is written literally in the app's source so Tailwind sees it. Inside the
component: `tone` picks between two literal class pairs (`bg-accent-soft text-accent` /
`bg-accent-2-soft text-accent-2`); `caps` adds `uppercase tracking-[0.12em]` to the label. Do
not build class names by string concatenation; Tailwind cannot see those.

**Icon.** One shared component, a base set, and a typed way for an app to add or replace
paths (verified: compiles through the alias, and a wrong name is a type error).

```ts
// packages/bench/src/ui/Icon.tsx
const BASE = { check: '…', x: '…', /* the 18 names of chemistry's Icon.tsx, math's paths */ };
export type BaseIconName = keyof typeof BASE;
/** Apps add names here by declaration merging. */
export interface ExtraIcons {}
export type IconName = BaseIconName | keyof ExtraIcons;
const paths: Record<string, string> = { ...BASE };
export function registerIcons(extra: Partial<Record<IconName, string>>): void {
  Object.assign(paths, extra);
}
export function Icon(props: { name: IconName; size?: number } & SVGProps<SVGSVGElement>) { … }
```

```ts
// apps/math/src/icons.ts — imported as the first line of src/main.tsx
import { registerIcons } from '@bench/ui/Icon';
declare module '@bench/ui/Icon' { interface ExtraIcons { pause: true; calm: true } }
registerIcons({ pause: 'M8 5v14M16 5v14', calm: 'M3 12c3-4 6-4 9 0s6 4 9 0' });
```

- Physics registers its own `trophy` and `play` paths, so its icons do not change.
- Codegraph registers its 12 extra names, with its own `pause` path. It reads `ICON_PATHS`
  somewhere; give the shared file `export function iconPath(name: IconName): string` and use
  that instead.
- Chemistry registers nothing and has no `icons.ts`.
- The `extras` map in today's `Icon.tsx` (second shapes for some icons) moves with the base
  set unchanged.

### 3.6 i18n helpers — `i18n/locale.ts`

```ts
export const LOCALES: { code: Locale; label: string; dir: 'ltr' | 'rtl' }[];
export function localeDir(locale: Locale): 'ltr' | 'rtl';
export const DEFAULT_LOCALE: Locale;                       // 'he'
export function readStoredLocale(storageKey: string): Locale;
export function applyLocaleToDocument(locale: Locale, storageKey: string): void;
```

Each app's `src/i18n/index.ts` keeps: the two JSON imports, the `i18n.init(…)` call, the
constant `const LOCALE_KEY = 'academy-<s>:locale'`, and thin exports with **today's names and
signatures** (`readStoredLocale()`, `applyLocaleToDocument(locale)`, `LOCALES`, `localeDir`,
`DEFAULT_LOCALE`) so no other file in the app changes. The `i18n.init` call stays in the app
because it imports the app's JSON.

### 3.7 Progress — math, chemistry, codegraph

- `progress/idbStorage.ts`: the `StateStorage` object over `idb-keyval` with the in-memory
  fallback, moved as it is.
- `progress/sanitize.ts`: moved, made independent of the app's achievement list.
  `sanitisePersisted(input: unknown, achievementIds: readonly string[])` and
  `mergePersisted<T extends PersistedProgress>(persisted: unknown, current: T,
  achievementIds: readonly string[]): T`. **The body is copied, not rewritten.** The types
  `ThemePreference`, `QuizAttempt`, `ProgressSettings`, `PersistedProgress` move with it.
  The three identical `sanitize.test.ts` files become one shared test.
- `progress/compute.ts`: the pure `computeCourseProgress`, `computeTopicProgress`,
  `computeAccuracy`, `computeNextLesson`, moved with `LESSONS` and `TOPIC_ORDER` turned into
  explicit parameters. Each app's `selectors.ts` keeps the four hooks and exports wrappers
  with today's signatures, so each app's `selectors.test.ts` passes unchanged. Not verified:
  the exact parameter list of `computeNextLesson`; read the file and keep its logic as it is.
- `progress/createProgressStore.ts`:

```ts
export interface ProgressStoreConfig<A extends string, L extends { id: string }> {
  storageKey: string;          // 'academy-math:v1' — the hub reads this key
  themeKey: string;            // 'academy-math:theme' — the pre-paint script reads this key
  readStoredLocale: () => Locale;
  lessons: L[];
  achievementIds: readonly A[];
  evaluateAchievements: (input: { lessonsCompleted: Record<string, number>;
                                  attempts: QuizAttempt[] }, lessons: L[]) => A[];
}
export function createProgressStore<A extends string, L extends { id: string }>(
  config: ProgressStoreConfig<A, L>,
): UseBoundStore<StoreApi<ProgressState<A>>>;
```

The factory body is today's `store.ts` from `create(` to the two hydration lines at the end,
with the constants replaced by `config` fields. `version: 1`, the `partialize` list, the
500-attempt cap, `migrate`, `merge`, `onRehydrateStorage` and `onFinishHydration` stay exactly
as they are. Each app's `src/progress/store.ts` becomes about 15 lines:

```ts
export const useProgress = createProgressStore({
  storageKey: 'academy-chemistry:v1', themeKey: 'academy-chemistry:theme',
  readStoredLocale, lessons: LESSONS, achievementIds: ACHIEVEMENT_IDS, evaluateAchievements,
});
export type { AchievementId } from './achievements';
export type { QuizAttempt, ThemePreference } from '@bench/progress/sanitize';
```

The key strings stay visible in the app. A reviewer can grep for them next to the hub.

### 3.8 Progress — Physics

**Judgment call: Physics keeps its own store, selectors, `HydrationGate` and providers in
this refactor.** Its store is a different design, it carries a legacy migration that real
learners depend on, and converging it changes behaviour (attempts cap, achievements,
settings merge). That is a product change, not a move. It is listed as an optional later
stage (7.9) that needs Guy's yes. Physics still gets everything else: CSS, primitives, icons,
`LessonPosition`, `Quiz`, `FeedbackWidget`, the toast, the i18n helpers, `idbStorage.ts`.

---

## 4. Decision 3 — shared UI strings

### 4.1 Decision

**Strings stay in each app's `locales/en.json` and `locales/he.json`.** Shared components
call `t('quiz.check')` and the app's i18next instance answers.

Reasons: no pixel can move; each app keeps one place for all its strings and its en/he key
parity; no second resource bundle to merge at init; 11 of the common keys differ by subject
anyway. The cost is about 40 duplicated keys per app. Judgment call; moving the 60 identical
strings into the package is possible later and is not planned here.

### 4.2 The guard

`packages/bench/src/i18n/requiredKeys.ts` exports `BENCH_REQUIRED_KEYS: string[]`: every key
a shared component reads (the `quiz.*`, `feedback.*`, `lesson.position.*` keys in use,
`common.close`, `app.name`, `dashboard.achievementUnlocked`). Build the list by grepping
`t('` in the shared components at the stage that moves them.

`packages/bench/src/i18n/requiredKeys.test.ts` imports `@/i18n/locales/en.json` and
`@/i18n/locales/he.json` and asserts that each key exists as a non-empty string in both, and
that both files have the same set of flattened keys. `@` resolves to whichever app is running
the test, so one test guards all four apps. This is the single place where the package reads
from an app, and it is a test.

Not verified: that `resolveJsonModule` resolves `@/…json` from a file outside the app under
`tsc`. If it does not, put a five-line test in each app that calls a shared
`assertBenchKeys(en, he)` helper instead.

Per-achievement keys (`achievements.<id>.title`, `.body`) are not in the list; the ids are
per app. Each app's own tests cover them where they already do.

### 4.3 Physics key

Physics's toast reads `home.achievementUnlocked`. Add `dashboard.achievementUnlocked` to
Physics's `en.json` and `he.json` with the same two texts it has today under
`home.achievementUnlocked`. The old key stays if `HomePage.tsx` still reads it.

---

## 5. Decision 4 — invariants and drift

### 5.1 Invariants and how each is kept

| # | Invariant | How it is kept | How it is checked |
|---|---|---|---|
| I1 | `visitLesson` only after `hydrated` | `LessonPage.tsx` stays in each app and is not edited for this | `grep -n "hydrated && lesson" apps/*/src/features/lesson/LessonPage.tsx` → 4 hits. Manual: open one lesson, finish nothing, read `academy-<s>:v1`; `state.lastVisited` is that lesson id |
| I2 | `mergePersisted` keeps in-memory progress | body copied verbatim into the shared file | shared `sanitize.test.ts` (the existing cases); Physics `store.test.ts` unchanged |
| I3 | persisted `settings` adopted only when the blob has a `settings` key | same function | same test |
| I4 | pre-paint script | `index.html` is not touched; `themeKey` and the locale key are passed as the same strings | `git diff main -- apps/*/index.html` is empty. Screenshots in dark and in English show no flash state |
| I5 | storage keys and record shape the hub reads | key strings stay literal in each app's `store.ts`; `version: 1`; same `partialize` | `grep -rn "academy-.*:v1" apps/*/src/progress/store.ts` matches `SOURCES` in `docs/hub/hub.js`. `git diff main -- docs/hub docs/index.html` is empty |
| I6 | Math's Paper layer and glass alphas | `apps/math/src/paper/*`, the Paper tokens and the Paper CSS block are not moved or edited | `git diff main -- apps/math/src/paper` is empty. `node scripts/check-paper-sync.mjs` passes. Section 6 asserts the `--g-*` computed values |
| I7 | RTL slider: `direction: ltr`, `90deg` fill | the slider rules move inside `base.css` unchanged | Hebrew lesson screenshots are in the parity set |
| I8 | every `:hover` inside `@media (hover: hover)` | `base.css` takes codegraph's gated form (5.2 item 3) | the script in 9, item 9 |
| I9 | `data-fab-avoid` | stays on the quiz action row inside `Quiz.tsx` and on the nav row in each `LessonPage.tsx`; the observer in `FeedbackWidget.tsx` moves unchanged | `grep -rn "data-fab-avoid" packages/bench/src apps/*/src` shows the Quiz row, the widget's query, and 4 lesson pages |
| I10 | Quiz keyed by lesson id | the key is written by the page, which stays per app | `grep -n "<Quiz" -A1 apps/*/src/features/lesson/LessonPage.tsx` shows `key={lesson.id}` 4 times |
| I11 | bilingual, key parity | 4.2 | `npm test` in each app |
| I12 | a subject never imports another subject | the package imports no app; apps import only `@bench` and `@` | `grep -rn "apps/\|\.\./\.\./\.\./apps" apps/*/src packages/bench/src` → nothing |
| I13 | nitrox, hub, `base`, `outDir` untouched | not in any stage | `git diff main --stat -- apps/nitrox docs/subjects/nitrox docs/hub docs/index.html` is empty |

### 5.2 Drift verdicts

"Parity stage" means a stage that must not change any screenshot.

1. **State machines.** The machine versions (math, physics, chemistry) win. Codegraph adopts
   them when `Quiz`, `FeedbackWidget` and the toast are shared. Its render output must stay
   the same; check one thing by hand: codegraph's numeric check today is
   `Math.abs(Number.parseFloat(input.replace(',', '.')) - q.correctValue) <= q.tolerance`.
   Compare it with `isAnswerCorrect` in `quizMachine.ts`. If they differ for some input, the
   machine wins and the PR says which inputs changed.
2. **Quiz result heading colour.** Kept per app through `resultTone` (codegraph `'ink'`).
3. **Un-gated hover in `base.css`.** Math, physics and chemistry have `.ledge:hover` and
   `.elev-1.is-link:hover .signature-handle` outside `@media (hover: hover)`. That breaks a
   rule in `CLAUDE.md`. **Codegraph's gated form wins everywhere.** No screenshot hovers, so
   parity holds. On a touch device a tapped button no longer keeps its brighter state; that
   is the intended fix.
4. **`--radius-pill: 999px` in `@theme inline`.** Only codegraph has it. In the other three
   the class `rounded-pill` has no definition, although it is used 72 times in their
   components, so those elements render with square corners today. Adding the token changes
   their pixels. **Parity stages: the token is not in `base.css`; codegraph keeps it in its
   own `styles.css`** in a second `@theme inline { --radius-pill: 999px; }` block. Turning it
   on for all is 7.10 and needs Guy. **Done (7.10, Guy approved):** `base.css` defines
   `--radius-pill: var(--r-pill)` and codegraph's own block is gone.
5. **`button { font: inherit; color: inherit; }` and `a { color: inherit; }`.** Unlayered in
   three apps, inside `@layer base` in codegraph (so a `text-*` utility on a button wins
   there). Changing the layer changes colours. **Parity stages: these two rules are not in
   `base.css`; each app keeps its own two lines** right after the `base.css` import.
   Unifying is 7.10.
6. **`HeroSignature`.** The three-app version is shared. Codegraph keeps its own file,
   because its extra scaling code has not been proven pixel-neutral in the other three.
   Unifying on the codegraph version is 7.10.
7. **Icons.** Paths kept per app through `registerIcons` (3.5).
8. **Toast look.** Kept per app through `look` (3.5).
9. **`FeedbackWidget`.** Machine version wins. `solid` always present.
10. **Physics's toast position in the tree** (inside `HydrationGate` in `providers.tsx`).
    Unchanged; only the component it renders is the shared one.
11. **Empty tracked `tsconfig.*.tsbuildinfo` in math and physics.** Not part of this work.
    Leave them.

### 5.3 CSS layering, exactly

`packages/bench/src/styles/base.css` holds, in this order:

1. the two `@custom-variant` lines (`dark`, `rtl`);
2. the SKIN BASE block of `apps/chemistry/src/styles.css` (lines 53-323 at `d403339`), with
   three edits: the two hover rules gated as in codegraph (5.2 item 3), and the two lines
   `button { … }` and `a { color: inherit; }` removed (5.2 item 5). Update the opening
   comment: it no longer needs "keep in sync (diff them)".

Each app's `src/styles.css` becomes, in this order:

```css
@import 'tailwindcss';
@import '@fontsource-variable/rubik';
@import '@fontsource-variable/jetbrains-mono';
@import '../../../packages/bench/src/styles/base.css';
@source '../../../packages/bench/src';

/* the two rules that are not shared yet (SHARED_BENCH_LLD.md 5.2 item 5) */
button { font: inherit; color: inherit; }
a { color: inherit; }
/* codegraph instead: the two @layer base lines and @theme inline { --radius-pill: 999px; } */

/* PALETTE — unchanged */
:root { … }
:root[data-theme='dark'] { … }

/* app-only blocks, unchanged: Math's Paper block and .lesson-prose .sci rule,
   codegraph's CODEGRAPH block */
```

- The font imports stay in the app: the `@fontsource-variable/*` packages are in the app's
  `node_modules` and would not resolve from a file under `packages/`.
- All `@import` lines must come before any other rule. That is why `base.css` now comes
  **before** the palette, where today the palette comes first.
- Verified on chemistry: after this split the built CSS has the same 120 top-level blocks
  and the same byte length as before; only their order differs. The palette blocks set
  custom properties and `base.css` reads them with `var()`, so the order between those two
  does not matter. The pixel check in section 6 is what proves it per app.
- App-only blocks still come after the base, as today, so they still win where they
  override it. Math's Paper block sits inside the SKIN BASE markers today; it stays in
  `apps/math/src/styles.css`, after the import, in the same relative order.
- Not verified on math, physics and codegraph. Stage 2 does them one by one.

---

## 6. The parity check

One script, used by every stage: `apps/math/scripts/bench-parity.mjs`. It lives there because
`playwright` resolves from `apps/math` after `npm ci` in that folder. It uses the installed
Chromium (`chromium.launch({ executablePath: '/opt/pw-browsers/chromium' })` in the cloud
sandbox). No new dependency.

Judgment call: the script is committed and kept after the migration as a regression tool.
`CLAUDE.md` says not to commit temp scripts; this one is permanent tooling and is documented
there in the docs stage. Screenshots are never committed.

### 6.1 Commands

```
node apps/math/scripts/bench-parity.mjs capture <label> [--from-docs]
node apps/math/scripts/bench-parity.mjs compare <labelA> <labelB>
```

- `capture` without `--from-docs`: for each of the four apps run `npx vite build` with
  `ACADEMY_<S>_OUT_DIR` set to a temp folder (so `docs/` is not touched), then serve the four
  folders from a small `node:http` server at `/academy/subjects/<s>/` and take the shots.
- `capture --from-docs`: serve the repo's committed `docs/` folder at `/academy/` instead.
- Shots go to `<os tmp>/bench-parity/<label>/<app>/<shot>-<width>-<lang>-<theme>.png`.
- `compare` exits 1 if any pair fails, and prints one line per failing shot.

### 6.2 What is captured

4 apps × 5 shots × 2 widths (390×844 and 1440×900) × 2 languages × 2 themes = **160 images**.

| Shot | How |
|---|---|
| `home` | open `#/`, full page |
| `home-seeded` | first write the record below, reload, full page. Shows the ring, accuracy and an earned achievement |
| `lesson` | open `#/lesson/<first id>`, full page |
| `lesson-checked` | on that lesson, in question 1: click the first choice (or type `0` in a numeric field), click the check button, full page |
| `feedback-open` | on home, click the feedback pill (`aria-label` = `feedback.open`), viewport only |

The first lesson id per app is the first entry of `order` in `SOURCES` in `docs/hub/hub.js`
for math, physics and chemistry. For codegraph, read the id of the lesson with the lowest
`order` in `apps/codegraph/src/content/lessons/`.

Seed record for `home-seeded`, written with `page.evaluate` into IndexedDB database
`keyval-store`, store `keyval`, key `academy-<s>:v1`, as a JSON **string**:

```json
{"state":{"lessonsCompleted":{"<first id>":1700000000000},"lastVisited":"<first id>",
 "attempts":[{"lessonId":"<first id>","questionId":"q","correct":true,"at":1700000000000},
             {"lessonId":"<first id>","questionId":"q","correct":false,"at":1700000000001}],
 "achievements":{"first-lesson":1700000000000}},"version":1}
```

No `settings` key, on purpose: the merge then keeps the pre-paint settings (I3). Not
verified: that Physics's attempt record uses the same field names; read its `Attempt` type
and adapt the seed for Physics only.

### 6.3 Freezing everything that moves

Every browser context:

- `reducedMotion: 'reduce'`, `deviceScaleFactor: 1`, `locale: 'en-US'`,
  `timezoneId: 'UTC'`, a fixed viewport.
- `addInitScript` that runs before the app:
  `localStorage.setItem('academy-<s>:theme', theme)`,
  `localStorage.setItem('academy-<s>:locale', lang)`,
  `localStorage.setItem('academy:paper-motion', 'off')` (the three stored values are `on`,
  `calm`, `off`), and replace `Math.random` with a seeded generator (mulberry32, seed 1) so
  Math's shuffled napkin catalog comes out the same every run.
- Before each shot: `await page.evaluate(() => document.fonts.ready)`, wait for network
  idle, then wait 300 ms.
- A fresh context per shot, so no state leaks.
- Collect `console` errors and `pageerror`; any error fails the capture.
- Assert `document.documentElement.scrollWidth === clientWidth` on every page.
- For math only, record `getComputedStyle(document.documentElement)` for `--g-pane`,
  `--g-bench`, `--g-bar`, `--g-well`, `--g-chip`, `--g-blur` in light and dark into
  `<label>/math/glass.json`. `compare` requires the two files to be equal.

### 6.4 The comparison and the tolerance

Done in a Playwright page, no library: load both PNGs into two canvases, read
`getImageData`, walk the pixels. (This is what `pixelmatch` does with its threshold near
zero; doing it in the page avoids adding two packages to `apps/math`.)

- A pixel **differs** when any of R, G, B differs by more than 2 (out of 255).
- A pair **passes** when both images have the same width and height and **0 pixels differ**.
- For a failing pair the script writes a diff image (differing pixels in magenta) next to
  the second image and prints the count and the bounding box.

Zero is the right tolerance because both sides are rendered by the same Chromium, on the
same machine, from bundled fonts, with motion frozen. It is only valid if the setup is
deterministic, so Stage 0 proves that first (the noise floor, 7.1).

If the noise floor is not zero for Math because of the Paper canvas even with the seeded
`Math.random` (not verified), add `canvas.academy-paper, .paper-field { visibility: hidden }`
through `page.addStyleTag` for Math's shots. The glass cards are then compared over the
plain page background, where any change in a glass alpha still changes pixels, and
`glass.json` checks the tokens directly. Write in the PR which mode was used.

### 6.5 What the screenshots do not cover

Checked by hand in the stages that touch them: the achievement toast appearing (finish a
lesson on a fresh profile), a wrong then retried quiz answer, the finished-quiz card, the
feedback form sending state, dragging one explorer, the language and theme toggles, reload
keeps progress. These are the "check the interaction" items of `CLAUDE.md`.

---

## 7. Staged plan

Rules for every stage:

- One branch and one PR per stage, off the previous one. Work in your own git worktree.
  Stage files by name. Check `git config user.name user.email` before the first commit.
- Move files with `git mv` so history follows.
- After moving a file, rewrite its importers with search and replace. **Do not leave
  re-export shims** (a file in the app that only re-exports from `@bench`), except where
  this spec names one (3.6, 3.7).
- Exit gate, all must hold: (a) `npm run check` is clean in all four apps; (b)
  `bench-parity capture after-N` then `compare baseline after-N` passes 160 of 160; (c) the
  hand checks listed for the stage; (d) the rebuilt `docs/subjects/{math,physics,chemistry,
  codegraph}` are committed; (e) `node scripts/check-paper-sync.mjs` passes; (f) the greps
  of 5.1 that apply.
- If the gate fails, fix or revert inside the stage. Never move the baseline to make a
  stage pass. The baseline changes only in 7.10, on purpose, with Guy's approval.
- A less capable model can run stages 1 to 8 from this file. Stage 0 and any stage whose
  gate fails for a reason not described here go back to a stronger model or to Guy.

### 7.1 Stage 0 — harness and baseline (no app change)

1. `npm ci` in all four apps.
2. Write `apps/math/scripts/bench-parity.mjs` per section 6.
3. `capture docs --from-docs` on `main`'s committed build.
4. `capture baseline` (fresh builds of the untouched source).
5. `capture baseline2`. `compare baseline baseline2` must pass 160 of 160. This is the
   noise floor. If it does not pass, make the capture deterministic (6.3, 6.4) before going on.
6. `compare docs baseline` should pass. If it does not, the committed build is stale
   against its source: report that to Guy and stop; do not fold a rebuild into this work.
7. Commit only the script.

### 7.2 Stage 1 — wiring and the identical leaf files

1. Create `packages/bench/src/`.
2. Apply the four wiring edits of 2.2 to all four apps.
3. Add `content/types.ts` (3.4).
4. `git mv` from `apps/chemistry/src` into the package, then delete the same files in the
   other three apps: `ui/Button.tsx`, `ui/Card.tsx`, `ui/Rich.tsx`, `ui/ProgressRing.tsx`,
   `components/LessonSignature.tsx`, `audio/ambient.ts`, `audio/useAmbient.ts`,
   `content/localize.ts`, `content/position.ts`, `content/position.test.ts` (the 25-line
   version), `components/quizMachine.ts` + test, `components/feedbackMachine.ts` + test,
   `app/toastMachine.ts` + test.
5. In the moved files, replace `@/content/schema` type imports with `../content/types`
   (`Question` → `BenchQuestion`, `LocalizedString` → `LocalizedText`) and other `@/…`
   imports with relative paths inside the package.
6. Math: keep its extra `COURSE_LESSONS` tests as `apps/math/src/content/courseOrder.test.ts`,
   importing `lessonPosition` from `@bench/content/position`.
7. Rewrite imports in every app (`@/components/ui/Button` → `@bench/ui/Button`, and so on,
   including relative ones such as `'./ui/Card'` and `'./toastMachine'`).
8. Codegraph now carries the three machines without using them. Their tests run there too.

Gate note: test counts change. Expected files per app after this stage: math 11 (10 + 1 new
− 0, the four moved tests are counted from the package), physics 7, chemistry 8, codegraph
21 (18 + 3 machine tests). Check the totals the runner prints against a count of
`*.test.ts` under the app's `src` plus under `packages/bench/src`.

### 7.3 Stage 2 — base CSS

1. Create `styles/base.css` per 5.3.
2. Convert `apps/chemistry/src/styles.css` to the layout of 5.3. Build. Run the parity
   check for chemistry.
3. Then physics. Then math (the Paper block and the `.lesson-prose .sci` rule stay, after
   the import). Then codegraph (its `@layer base` lines, its `--radius-pill` block and its
   CODEGRAPH block stay).
4. Hover check (9, item 9).

After this stage `diff` of any two apps' `styles.css` shows only palette and app-only blocks.

### 7.4 Stage 3 — icons

1. Create `ui/Icon.tsx` per 3.5 from chemistry's file.
2. Add `src/icons.ts` to math, physics and codegraph with their paths copied character for
   character from their current `Icon.tsx`. Import it as the first line of each `main.tsx`.
3. Delete the four `components/ui/Icon.tsx`; rewrite imports; replace codegraph's
   `ICON_PATHS[…]` uses with `iconPath(…)`.

### 7.5 Stage 4 — LessonPosition and Quiz

1. Move `LessonPosition.tsx` to the package with the props of 3.5. Each `LessonPage.tsx`
   passes `lessons`, `completed`, `locale`. No other edit to the lesson pages.
2. Move chemistry's `Quiz.tsx`. Add `read` to both cards. Add `resultTone`.
3. Delete the other three. Codegraph passes `resultTone="ink"`.
4. Hand checks: in codegraph and in one other app, answer wrong, retry, answer right, finish
   the quiz, retake; switch lesson mid-quiz and confirm the quiz resets (I10). Do the
   numeric comparison of 5.2 item 1.

### 7.6 Stage 5 — FeedbackWidget and AchievementToast

1. Move chemistry's `FeedbackWidget.tsx`; add `solid` to the sheet; take `accessKey` as a
   prop. Each `Shell.tsx` holds the key constant with its comment and passes it. The keys
   themselves do not change (math's real key, three placeholders).
2. Move chemistry's `AchievementToast.tsx` with the props of 3.5. Each app passes its
   store values and its `look` row. Physics adds the locale key of 4.3.
3. Hand checks per app: open and close the feedback sheet; the pill hides over the quiz
   action row (I9); on a fresh profile finish the first lesson and see the toast once, in
   that app's look; reload and confirm it does not show again.
4. Update `STATE_MACHINES.md`: the three machines now live in `packages/bench/src`, and
   codegraph (#22) uses them.

### 7.7 Stage 6 — i18n helpers and the key guard

1. Add `i18n/locale.ts` (3.6) and slim each app's `i18n/index.ts`.
2. Add `requiredKeys.ts` and its test (4.2).
3. Codegraph has `src/i18n/locale.test.ts`; it must pass unchanged.

### 7.8 Stage 7 — progress for math, chemistry, codegraph

1. Move `idbStorage.ts` (Physics uses it too if its storage object is the same; if it
   differs, Physics keeps its own).
2. Move `sanitize.ts` with the new parameter; merge the three `sanitize.test.ts` into one
   shared test that passes a literal id list.
3. Add `compute.ts`; slim the three `selectors.ts`.
4. Add `createProgressStore.ts`; slim the three `store.ts`.
5. Hand checks in each of the three apps: (I1) open a lesson on a fresh profile and read
   `state.lastVisited` in `academy-<s>:v1`; complete a lesson, reload, progress is there;
   switch theme and language, reload, both stick with no flash (I4); open the hub from the
   same origin and confirm the tile and the "Your courses" row show the progress (math and
   chemistry; codegraph is unlisted).
6. Profile carry-over: before the stage, in a browser profile, make progress with the
   `baseline` build; then load the new build in the same profile and confirm the progress
   is read. This proves the record shape did not change.

### 7.9 Stage 8 — docs and cleanup

Section 8. Also: delete any now-empty folders, and confirm with the greps of 9 that no app
still holds a copy of a shared file.

### 7.10 Optional later stages (each needs Guy's yes; not parity stages)

- **V1. One base for all four.** Move `--radius-pill` and the `@layer base` button and link
  rules into `base.css`. Math, physics and chemistry change visibly: 72 `rounded-pill`
  elements get round ends (lesson position segments, toast badge, and others), and `text-*`
  utilities on buttons start to win. Procedure: capture, review every diff image with Guy,
  check contrast of any text that changed colour, then make the new capture the baseline.
- **V2. One toast look, one set of icon paths, one `HeroSignature`.** Removes the `look`
  prop, Physics's icon overrides and codegraph's hero copy.
- **P1. Physics on `createProgressStore`.** Needs factory options for the attempts cap and
  the legacy seed, a migration test from real `academy-physics:v1` records and from the
  three legacy keys, and a decision on Physics's achievements.

---

## 8. Docs to update (Stage 8, same PR)

**`CLAUDE.md`**

- Architecture tree: add `packages/bench/` ("shared source for the Bench-skin apps; no
  package.json; reached through the `@bench` alias") and `SHARED_BENCH_LLD.md`.
- Replace the paragraph "Each subject is a fully independent app … A subject never imports
  another subject's code. Math and Physics are deliberately near-duplicates …" with: each
  app is still independent (own install, lockfile, build, content); what is shared lives in
  `packages/bench/src`; a subject never imports another subject; a change in the package
  changes all four apps, so rebuild and commit all four and run the parity script.
- "Anatomy": say which pieces are shared and which are per app (3.1, 3.2); point the
  `mergePersisted` gotcha at `packages/bench/src/progress/sanitize.ts` for math, chemistry
  and codegraph, and at `apps/physics/src/progress/store.ts` for Physics; Skin line: base is
  `packages/bench/src/styles/base.css`, palette is the app's `styles.css`.
- "How to add a new academy subject": step 1 stays `cp -r apps/math`. Add: the alias paths
  are relative and keep working; set `storageKey`, `themeKey`, the locale key and the
  Web3Forms key in the four named places; add the subject's `dedupe` list unchanged; do not
  copy shared files into the app.
- "Verification checklist": add the parity script and when to use it.
- "Gotchas": bare imports in `packages/bench` need `dedupe`; Tailwind needs the `@source`
  line; class names passed as props must be literal strings in the app.
- Fix the glass alpha sentence (1.7).
- "Current status": remove "Not started: a shared package"; list V1, V2, P1 as open items.

**`README.md`**: the "adding a subject" walkthrough, same points; one paragraph on
`packages/bench`.

**`SUBJECT_APP_SKIN_LLD.md`**: section 9 (shared vs subject split) now names real files;
the note "SKIN BASE identical, keep in sync" is replaced by a pointer to `base.css`.

**`STATE_MACHINES.md`**: file paths of machines 1, 2 and 4; #22 done (Stage 5).

**`apps/*/README.md`**: fix only lines that this work makes wrong.

---

## 9. Acceptance checklist

1. `packages/bench/src` exists with the layout of 3.1. It has no `package.json` and no
   `node_modules`.
2. `cd apps/<s> && rm -rf node_modules && npm ci && npm run check` is clean for each of the
   four apps, each run on its own.
3. `npm run dev` in each app serves the home page and a lesson with no 403 and no console error.
4. `bench-parity compare baseline final` passes 160 of 160, with 0 differing pixels each,
   and `glass.json` is equal.
5. No app still has: `components/ui/{Button,Card,Rich,ProgressRing,Icon}.tsx`,
   `components/{LessonSignature,LessonPosition,Quiz,FeedbackWidget}.tsx`,
   `components/{quizMachine,feedbackMachine}.ts`, `app/{AchievementToast.tsx,toastMachine.ts}`,
   `audio/*`, `content/{localize,position}.ts`. Math, physics and chemistry have no
   `components/HeroSignature.tsx` (shared in Stage 8; no stage listed it, see section 11). Math, chemistry and codegraph have no `progress/sanitize.ts`.
6. `grep -c "SKIN BASE" apps/*/src/styles.css` is 0 for all four. Each `styles.css` imports
   `base.css` once.
7. `grep -rn "from '@/" packages/bench/src` shows only the two JSON imports in
   `i18n/requiredKeys.test.ts`.
8. `git diff main --stat -- apps/nitrox docs/subjects/nitrox docs/hub docs/index.html
   apps/math/src/paper apps/*/index.html` is empty, except one line: `apps/math/src/paper/Paper.tsx`
   imports `Icon` from `@bench/ui/Icon` (its old path was deleted in Stage 3).
9. Hover gate: a script walks every built `docs/subjects/{math,physics,chemistry,codegraph}/
   assets/*.css`, and every rule whose selector contains `:hover` has `@media (hover: hover)`
   as an ancestor. Zero un-gated rules. (Tailwind v4 already gates its `hover:` utilities.)
10. Storage keys: `academy-math:v1`, `academy-physics:v1`, `academy-chemistry:v1`,
    `academy-codegraph:v1` each appear once, as a literal, in that app's `progress/store.ts`,
    and `version` is 1.
11. I1 by hand in all four apps: open a lesson on a fresh profile, finish nothing,
    `state.lastVisited` is that lesson id.
12. Progress made with the `main` build is read by the final build in the same browser
    profile, in all four apps.
13. Hub by hand: with progress in math, physics and chemistry, the tiles and "Your courses"
    rows show it.
14. Quiz by hand in all four apps: wrong, retry, right, finish, retake; state does not leak
    to the next lesson.
15. Toast by hand in all four apps: appears once for a new achievement, not after reload.
16. Feedback pill hides over the quiz action row and the lesson nav row, in all four apps.
17. Hebrew by hand: slider thumb and fill direction on one explorer per app; numbers are LTR.
18. Each app's `en.json` and `he.json` have the same key set, and `requiredKeys.test.ts`
    passes in all four.
19. `node scripts/check-paper-sync.mjs` passes.
20. `docs/subjects/{math,physics,chemistry,codegraph}` are rebuilt and committed; nothing
    under `docs/subjects/` was edited by hand.
21. `CLAUDE.md`, `README.md`, `SUBJECT_APP_SKIN_LLD.md`, `STATE_MACHINES.md` are updated
    per section 8.
22. Commits are authored by a human identity. No scratch files, screenshots or `.claude/`
    are committed.
23. Line count: the four `styles.css` total about 1,409 lines today. After Stage 2 they
    total about 330 (palettes and app-only blocks) plus about 270 in `base.css`.

---

## 10. Open questions and risks for Guy

1. **Windows.** The symlink fallback (2.5) depends on nobody building from a Windows
   checkout without symlink support. Not needed if the alias wiring holds. Just confirm
   who builds where.
2. **Physics's store (3.8, P1).** Left alone here. Converge later, or keep Physics
   different for good?
3. **`rounded-pill` (5.2 item 4, V1).** In math, physics and chemistry 72 elements meant to
   be pill-shaped render square today. Fixing it is a visible change. Do it after the
   refactor?
4. **Button and link colour layering (5.2 item 5, V1).** Same question.
5. **Toast look and icon paths (V2).** Pick one look for all apps, or keep them per subject?
6. **Strings (4.1).** Kept per app. Say so if you would rather have the 60 identical
   strings in one place.
7. **The parity script is committed** as permanent tooling (6). Say so if it should stay
   out of the repo.
8. **Blast radius.** After this, one edit in `packages/bench` changes four live apps. The
   rule "rebuild all four and run the parity script" has to be followed every time.
9. **Verified on one app only.** The wiring and the CSS split were proven on a copy of
   chemistry. Math (Paper layer), physics and codegraph are proven stage by stage.
10. **Paper layer.** When Physics and Chemistry get it, Math's Paper CSS block and
    `src/paper/Paper.tsx` are the next things to share. Not part of this spec.

---

## 11. Deviations from this spec, as built

1. **`HeroSignature` shared in Stage 8.** The stage list never moved it, though 5.2 item 6 and
   checklist 5 say the three-app file is shared. It was byte-identical in math, physics and
   chemistry, so it moved to `packages/bench/src/components/HeroSignature.tsx` (parity 160/160).
2. **`createProgressStore` config.** `lessons` is not a config field; the app passes
   `evaluateAchievements: (input) => evaluateAchievements(input, LESSONS)`. The store is generic
   over the achievement id type.
3. **`computeNextLesson`** takes the course-ordered lesson list as a fourth argument; each app's
   `selectors.ts` keeps its old signatures and builds it from `TOPIC_ORDER` and `lessonsByTopic`.
4. **Physics** uses the shared `idbStorage` (the object was identical), nothing else from `progress/`.
5. **Sanitize tests** merged into `packages/bench/src/progress/sanitize.test.ts`, with a literal id
   list; it runs in each app's vitest, so each app's test count still includes it.
6. **`Paper.tsx`** one import line changed in Stage 3 (checklist 8 note).
