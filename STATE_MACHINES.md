# Implicit state machines — audit

Scope: `apps/{math,physics,chemistry,nitrox}/src`, the hub (`docs/hub/hub.js`) and the Paper
engine (`docs/hub/paper-engine.js`, canonical; each app's `src/paper/engine.js` is a byte-identical
copy). `apps/codegraph` is **not read for this pass** (another branch is editing it); its
candidates are listed as deferred at the end.

An *implicit* state machine is a mode encoded indirectly: several booleans or nullable fields that
together mean a phase, refs or module variables used as mode flags, effects that set flags in
sequence, `if` ladders that re-derive "what phase are we in", or a state shape that can represent
impossible combinations. *Explicit* means one discriminated union, a pure `transition(state, event)`
that lists the legal events per state and ignores the illegal ones, UI derived from the tag, and a
header comment with the states and events. A toggle, an open/closed menu or a set of independent
sliders is **not** counted.

Verdicts: **FIX** (clear win, low risk), **LEAVE** (the flags are independent, or it is already
explicit, so it is not a state machine), **DEFER** (risky, big, or needs an owner decision).

Ranked by (chance of a real bug) x (ease of the fix). Line numbers are for `main` at 875b920 and are
Math's where the scaffold is duplicated (Physics and Chemistry are within a line or two).

## Catalog

| # | Where | Verdict | Status |
|---|---|---|---|
| 1 | `Quiz.tsx` (Math, Physics, Chemistry, Codegraph) | FIX | done: `packages/bench/src/components/quizMachine.ts`, shared by all four apps |
| 2 | `FeedbackWidget.tsx` (Math, Physics, Chemistry, Codegraph) | FIX | done: `packages/bench/src/components/feedbackMachine.ts`, shared by all four apps |
| 3 | `AssessmentPage.tsx` and `QuizPage.tsx` (Nitrox) | FIX | done: `assessment/runMachine.ts` |
| 4 | `AchievementToast.tsx` (Math, Physics, Chemistry, Codegraph, Nitrox) | FIX | done: `packages/bench/src/app/toastMachine.ts` (the four Bench-skin apps), Nitrox keeps its own |
| 5 | `QuestionCard.tsx` (Nitrox) | FIX | done: `questionCardMachine.ts` |
| 6 | Hydration: `hydrated` + `storageError` + gate `slow` (all four apps) | DEFER | not changed |
| 7 | `HeroSignature.tsx` sweep vs drag (Math, Physics, Chemistry) | DEFER | not changed |
| 8 | `useAmbient.ts` + `AmbientPad` (Math, Physics, Chemistry) | DEFER | not changed |
| 9 | `useSpeech.ts` (Nitrox) | DEFER | not changed |
| 10 | Hub `heroHandle()` drag / advert pass | DEFER | not changed |
| 11 | Hub `feedbackWidget()` (DOM twin of #2) | DEFER | not changed |
| 12 | Paper engine: hold flags `holdDown` / `holdUntil` / `holdSince` | DEFER | not changed |
| 13 | Drag flags in explorers (ref + state pairs) | LEAVE | not changed |
| 14 | Paper engine scheduler: `userMotion`, `slow`, `lowBattery`, `idle`, `armed`, `level` | LEAVE | not changed |
| 15 | `PaperToggle` on/calm/off | LEAVE (already explicit) | not changed |
| 16 | Nitrox `SettingsPage` (`install`, `resetDone`, `importMsg`) | LEAVE | not changed |
| 17 | Nitrox `ModCalculator` `shown` + unlock effect; `PredictBlock` | LEAVE | not changed |
| 18 | Nitrox `ErrorBoundary`, `FirstRunNotice`, `useScrollResume` `ticking` | LEAVE | not changed |
| 19 | Hub `openExisting()` `done` latch, `tabs()`, `prefs()`, `reveal()` | LEAVE | not changed |
| 20 | `FeedbackWidget` FAB `hidden` (IntersectionObserver) | LEAVE | not changed |
| 21 | Progress stores' `persist` merge (`mergePersisted`) | LEAVE | not changed |
| 22 | Codegraph copies of #1, #2, #4, #7, #8 and its explorers | #1, #2, #4 done (shared machines, `SHARED_BENCH_LLD.md` stage 4 and 5); #7, #8 and the explorers not read | partly done |

## Detail

### 1. Quiz — FIX (rank 1)

- **Where:** `apps/math/src/components/Quiz.tsx:34-39` (identical in Physics and Chemistry apart
  from class names).
- **Encoding:** `index` + `checked` + `isCorrect` + `mcqChoice` + `numericInput` (+ `wiggleKey`).
  `finished` is `index >= total`.
- **Phases inferred:** `answering` (no verdict shown), `wrong` (checked, incorrect), `right`
  (checked, correct), `finished`.
- **Impossible / surprising combinations the encoding allows:**
  - `checked=false, isCorrect=true`: reached from a correct numeric answer by typing in the
    still-enabled input (`onChange` calls `setChecked(false)` and never clears `isCorrect`). The
    Check button comes back; pressing it records a **second attempt** for the same question, so
    a learner can inflate `attempts` (and the `ten-correct` / accuracy numbers) by editing and
    re-checking. Real, current behavior.
  - `isCorrect` is left stale by `setChecked(false)` in three places; every read of it is guarded
    by `checked`, so it is latent, but each new read has to remember the guard.
  - Five `setState` calls in a fixed order emulate each transition (`reset()`, `check()`).
  - Related, found while verifying in the browser and **not** touched: `LessonPage.tsx:92`
    renders `<Quiz>` without `key={lesson.id}` (the CLAUDE.md gotcha says to keep it). Switching
    lesson in the same session (the "next lesson" link) keeps the old quiz state: answer question 1
    of Math lesson 1, press Next, follow the link to lesson 2, and it opens on "question 2 of 3".
    A carried `index` beyond a shorter lesson's question list would read `questions[index]!` of
    nothing. Same on `main` before and after this change, in Math, Physics and Chemistry; the fix
    is one prop in each of the three `LessonPage`s.

### 2. FeedbackWidget — FIX (rank 2)

- **Where:** `apps/math/src/components/FeedbackWidget.tsx:23-29, 61-91`.
- **Encoding:** `open` + `status: idle|sending|ok|err` + the draft fields + a `setTimeout` that
  emulates a transition (`setOpen(false); reset()` 1.8 s after success).
- **Phases:** closed, editing (idle/err), sending, sent (+ the open/closed panel as a second axis).
- **Surprising combinations:**
  - Close the panel while `sending`: the request still resolves and `status` becomes `ok`. If the
    learner reopens the panel and types before the success timer fires, the timer wipes that new
    text. (Kept: it is the same as "success clears the form" and needs a product decision.)
  - Press Send again while `ok` is showing (the button is enabled): a second request goes out and
    the first success's timer then closes the dialog and resets the form mid-send. This one is a
    plain stale-timer bug.
  - `onSubmit` has no guard of its own; double-submit protection is only the disabled button.
- **Fix:** `feedbackMachine.ts`: `panel` closed/open x `send` idle/sending/sent/failed, with events
  `open, close, edit, submit, succeeded, failed, autoClose`. `succeeded`/`failed` are legal only
  while sending, `autoClose` only while sent and only for the current submission, which removes
  the second case. That is the only deliberate behavior difference of this whole pass (see the
  commit message). Verified in the browser: on `main` the dialog is gone 1.2 s into the second
  request, on the new build it stays open with the second message.
  Close-while-sending and reopen-shows-last-status are preserved.

### 3. Nitrox assessment and practice runners — FIX (rank 3)

- **Where:** `apps/nitrox/src/features/learn/AssessmentPage.tsx:31-35` (`i`, `results`, `answered`,
  `done`, `runKey`) and `features/practice/QuizPage.tsx:40-42, 185` (`i`, `results`, `answered`,
  `done` derived from `i >= length`).
- **Phases:** `asking` (waiting for the card's verdict), `answered` (Next enabled), `done`.
- **Surprising combinations:** `done=true, answered=true` is the normal end state but `answered`
  stays true through the finished screen and the restart has to remember to clear five fields
  (`restart()`); `results` can grow past `questions.length` if `onAnswered` is called twice (the
  card prevents it, nothing else does); the two pages implement the same machine twice with
  different "done" encodings (stored flag vs derived).
- **Fix:** one `assessment/runMachine.ts` used by both: `asking | answered | done` carrying
  `{i, results, run}`.

### 4. AchievementToast — FIX (rank 4)

- **Where:** `apps/math/src/app/AchievementToast.tsx:18-33` (same in Physics, Chemistry,
  `apps/nitrox/src/app/AchievementToast.tsx:17-32`).
- **Encoding:** `seen` ref that is `null` until the first hydrated render (a mode flag: "baseline
  not taken yet"), `hydrated`, and `queue` state.
- **Phases:** `waiting` (store not loaded; ignore achievements), `watching{seen, queue}`.
- **Surprising:** the ref is mutated inside an effect (`seen.current.add`); the phase is a nullable
  ref that no render reads. Latent behavior: `seen` never shrinks, so after Nitrox's "reset
  progress" an achievement that is earned again is **not** announced. Preserved, flagged.
- **Fix:** `achievementToastMachine.ts` (`waiting | watching`), `useReducer`; the 4.2 s timer stays
  an effect that dispatches `dismiss`.

### 5. Nitrox QuestionCard — FIX (rank 5)

- **Where:** `apps/nitrox/src/features/learn/QuestionCard.tsx:38-42`.
- **Encoding:** `choice` / `numeric` / `bool` (only the one matching the question type matters),
  `result` (null = not graded) and `showSteps` (meaningful only once graded).
- **Phases:** `drafting`, `graded`.
- **Surprising:** `showSteps` can be true while `result` is null in the type (cleared by
  `reset()` only); three draft fields where one is live.
- **Fix:** `features/learn/questionCardMachine.ts`: `drafting{draft}` / `graded{draft, result,
  showSteps}`.

### 6. Hydration pair — DEFER

- **Where:** `apps/<app>/src/progress/store.ts` (`hydrated`/`storageError`, Math `:33-35, 89-90,
  132, 145-146`), `HydrationGate.tsx` (`slow` timer), Physics also `legacyCompletedAtStart`
  identity used as a mode flag in `mergePersisted`.
- **Phases:** `loading`, `slow` (4 s), `ready`, `failed` (ready without storage).
- **Surprising:** `storageError=true, hydrated=false` is representable but no writer produces it.
- **Why defer:** the two fields are read by `LessonPage`, `AchievementToast`, `HydrationGate` and
  tests in four apps, and `mergePersisted` is called out in CLAUDE.md as a gotcha that has bitten
  twice. A `hydration: 'loading'|'ready'|'failed'` field would have to keep `hydrated` and
  `storageError` as derived getters, which adds redundancy rather than removing it. Revisit if a
  fifth reader appears.

### 7. HeroSignature sweep vs drag — DEFER (owner decision)

- **Where:** `apps/math/src/components/HeroSignature.tsx:36-38, 66-84, 109-119`
  (`t` state, `dragging` ref, `sweptRef` ref, an rAF loop).
- **Phases:** `sweeping` -> `idle` <-> `dragging`.
- **Surprising:** the load sweep keeps calling `setT(eased * 0.62)` every frame for 1.4 s, so a
  pointer that grabs the handle in that window is overridden by the sweep. The obvious machine
  ("a pointer takes over the sweep") **changes behavior**, so it needs a yes from the owner.

### 8. Ambient audio — DEFER

- **Where:** `apps/math/src/audio/useAmbient.ts:5-18` (`enabled` state mirrors `padRef`) and
  `ambient.ts:101-105` (`ctx`, `master`, `nodes` set and cleared together).
- **Phases:** `off`, `on` (+ a 1.1 s fade-out in which the old context is still closing).
- **Surprising:** side effects (`start()`/`stop()`) run inside a `setState` updater, which React may
  call twice (guarded only by `if (this.ctx) return`).
- **Why defer:** Web Audio cannot be exercised in the headless sandbox, so the rewrite could not be
  verified.

### 9. useSpeech — DEFER

- **Where:** `apps/nitrox/src/app/useSpeech.ts:34-36, 61-82`.
- **Surprising:** `speak()` calls `cancel()` and then `setSpeaking(true)`; the cancelled
  utterance's `onerror`/`onend` (fired asynchronously by the browser) can call `setSpeaking(false)`
  after the new one started. Browser-dependent, cannot be reproduced headless, so no fix without a
  device.

### 10. Hub hero handle — DEFER

- **Where:** `docs/hub/hub.js:183, 248-276` (`dragging`, `touched`, a nested `setTimeout` chain
  for the idle advert pass, `current` / `activeIndex`).
- **Phases:** `advertising`, `idle`, `dragging`.
- **Why defer:** no test runner or build for the hub, and the flags are interleaved with direct DOM
  writes (classes, transitions). The advert pass is a one-shot that always ends in `idle`; no
  reproducible bug. Revisit if a test harness for the hub appears.

### 11. Hub feedback form — DEFER

- **Where:** `docs/hub/hub.js:623-662`. DOM twin of #2 (button `disabled`, `status` className, a
  1.8 s `setTimeout(close)`). Same stale-timer cases, but no test runner. Keep in step with #2 if
  the hub gets a harness.

### 12. Paper engine hold flags — DEFER

- **Where:** `docs/hub/paper-engine.js:551, 588-591, 651-653` (`holdDown`, `holdUntil`,
  `holdSince`): phases `free`, `held`, `cooling` (300 ms).
- **Why defer:** the canonical engine is copied byte-for-byte into each app and CLAUDE.md requires a
  real-device check before the Paper layer changes; the encoding is correct today (a 15 s safety
  valve covers a missed `pointerup`).

### 13. Drag flags in explorers — LEAVE

- `SecantExplorer.tsx:34-36`, `SlopeExplorer.tsx:31-33`, `ExtremumExplorer.tsx:35-37`,
  `MotionScrubber.tsx:29`, Nitrox `WaterColumn.tsx:52`. A two-state "is the pointer down" (plus
  "which handle"), stored twice as ref + state so that the render and the move handler agree. Two
  sources of truth, but they are written together and read in different places; nothing is
  derived from the pair. Latent: Secant/Extremum have no `onPointerCancel`, so a cancelled touch
  leaves the drag on until the next `pointerup`. Adding the handler changes behavior, so it is left
  to the owner.

### 14. Paper engine scheduler — LEAVE

- `docs/hub/paper-engine.js:549-573`. `wantMove()` is one pure derivation over *independent*
  inputs from different sources (user preference, OS reduced-motion, battery, Save-Data, hidden
  tab, idle timer, start-up arm). Collapsing them into a single enum would be a product state
  explosion and would not remove any impossible combination. `level` is a genuine ladder and
  already a single variable moved only by `setLevel()`.

### 15-21. Verified not state machines

- **15** `Paper.tsx:50-52`: `NEXT = { on: 'calm', calm: 'off', off: 'on' }` is already an explicit
  transition table.
- **16** `SettingsPage.tsx:23-25`: three independent status values (an install prompt, a reset
  toast, an import message).
- **17** `ModCalculator.tsx:26-30`: a counter and a one-shot unlock effect; `PredictBlock`:
  `saved ?? localChoice` is a derived value.
- **18** `ErrorBoundary` is an explicit two-state `{error | null}`; `FirstRunNotice` reads a single
  timestamp; `useScrollResume.ticking` is a rAF throttle latch.
- **19** `openExisting`'s `done` is a once-only latch against three racing callbacks; `tabs()`,
  `prefs()` and `reveal()` hold one value each.
- **20** `hidden` follows a single observer output.
- **21** `mergePersisted` is a pure function, tested in `sanitize.test.ts`.

### 22. Codegraph (deferred, not read)

`apps/codegraph/src` has copies of the same scaffold files and has not been audited. Update: since the
shared Bench work (`SHARED_BENCH_LLD.md`, stages 4 and 5) Codegraph's `Quiz`, `FeedbackWidget` and
`AchievementToast` are the shared state-machine versions in `packages/bench/src`; the rest below is
still unread. By name it
contains the same candidates as #1 `components/Quiz.tsx`, #2 `components/FeedbackWidget.tsx`, #4
`app/AchievementToast.tsx`, #7 `components/HeroSignature.tsx` and #8 `audio/useAmbient.ts`, plus
explorer state to look at: `TopologyExplorer.tsx` (`track`, `step`, `selected`),
`SearchCostExplorer.tsx` (`step`), `StalenessExplorer.tsx` (`hasSource`). Once
`guy/codegraph-review-fixes` lands, copy the machines from #1, #2 and #4 over unchanged.

## Counts

22 catalog rows. Entries by verdict: **FIX 5** (#1-#5), **DEFER 7** (#6-#12), **LEAVE 9**
(#13-#21), plus **#22 deferred unread** (codegraph).

## Verification record (this pass)

Unit tests: 156 new vitest cases (Quiz 16 x 3, Feedback 13 x 3, Toast 10 x 4, Nitrox run 20,
Nitrox question card 9); every legal transition and several illegal events per machine.
`npm run check` is clean in Math (261 tests), Physics (81), Chemistry (72) and Nitrox (145).

Browser (Playwright, Chromium, reduced motion): the same scripted session was run against the
`main` build and the new build, at 390 and 1440 px, Hebrew and English, light and dark, and the
DOM of the quiz section / dialog / run page was compared after every step (53 to 62 steps per
run, 24 subject runs and 8 Nitrox runs). Identical in every step, no console errors, no
horizontal overflow, except the one deliberate stale-timer difference in the feedback dialog.
Covered: right and wrong answers, try again, the edit-after-right quirk, finishing, retake,
IndexedDB progress (lessons, attempts, achievements) after finishing and after a reload, the
toast on first lesson completion and no re-announcement after a reload, feedback open / edit /
attach / fail / reopen / close mid-request / success / auto-close / backdrop close, the Nitrox
assessment (9 questions, retake), a 10-question practice quiz, the empty practice list, the
embedded knowledge-check "try again", and the lab-visit toast.
Not covered: a real phone, a real network call to Web3Forms (the request was intercepted),
the Physics/Chemistry feedback keys (placeholders), real Hebrew screen-reader use.

