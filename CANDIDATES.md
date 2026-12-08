# Candidate formulas — One-Shot TypeScript Prompt Formula

Technique: judged-text:O-1+O-2+O-3 (pairwise blind-round judge; rubric selection;
12–20 candidates across patterns, bar >= 9/12).

Rubric (2 points each, 12 total): (1) reusable prompt formula for a clean,
zero-bug TypeScript app in one shot; (2) concrete engineering constraints —
strict typing with no escape hatches, explicit error handling, tests, clean
build and lint gate named non-negotiable; (3) verification loop with proof
before calling the app shipped; (4) reusability across projects via
placeholders, parameters or short variants; (5) clarity and economy;
(6) overall paste-readiness / economy (every line earns its place).

All 16 candidates are 1–1000 characters and valid for the gate. Every
candidate was written fresh in this session; none is copied from any source.

## Scores

| ID | Pattern | Chars | C1 | C2 | C3 | C4 | C5 | C6 | Total |
|----|---------|------:|----|----|----|----|----|----|------:|
| C1 | role-first | 707 | 2 | 2 | 2 | 2 | 1 | 2 | 11 |
| C2 | constraint-first | 681 | 2 | 2 | 2 | 2 | 2 | 2 | 12 |
| C3 | checklist | 625 | 2 | 2 | 2 | 1 | 2 | 2 | 11 |
| C4 | verification-first | 633 | 2 | 2 | 2 | 2 | 2 | 1 | 11 |
| C5 | placeholder-heavy | 632 | 2 | 2 | 2 | 2 | 1 | 1 | 10 |
| C6 | terse | 484 | 2 | 2 | 2 | 1 | 2 | 2 | 11 |
| C7 | numbered steps | 588 | 2 | 2 | 2 | 1 | 2 | 2 | 11 |
| C8 | definition of done | 620 | 2 | 2 | 2 | 1 | 2 | 2 | 11 |
| C9 | two variants | 512 | 2 | 2 | 2 | 2 | 1 | 1 | 10 |
| C10 | imperative, second person | 628 | 2 | 2 | 2 | 1 | 2 | 2 | 11 |
| C11 | gate-first | 590 | 2 | 2 | 2 | 1 | 2 | 1 | 10 |
| C12 | fill-in-the-blanks template | 554 | 2 | 2 | 2 | 2 | 1 | 1 | 10 |
| C13 | error-handling emphasis | 603 | 2 | 2 | 2 | 1 | 2 | 2 | 11 |
| C14 | test-first | 601 | 2 | 2 | 2 | 1 | 2 | 2 | 11 |
| C15 | one-shot framing | 627 | 2 | 2 | 2 | 1 | 2 | 1 | 10 |
| C16 | sectioned (labelled blocks) | 564 | 2 | 2 | 2 | 2 | 2 | 2 | 12 |

Scoring notes: C5/C9/C12 lose a point on clarity for "delete lines that do
not apply" friction (C9 also weakens zero-bug with its quick variant skipping
tests). C11 repeats the gate demand. C15's "do not ask questions" is risky in
a prompt handed to an agent. The 11/12 group mostly loses its point on C4
(only [APP]/[GOAL] placeholders, no feature/stack parameters). C4 loses on
paste-readiness for opening with a negative command.

## Winner: C16 — sectioned (12/12, 564 chars)

> ROLE: senior TypeScript engineer. TASK: build [APP] — [GOAL]. Features: [FEATURES]. RULES: `strict: true`; no `any`, `as`, `!`, or ts-ignore; every function explicitly typed; errors handled with a typed `Result` or named error, never swallowed. TESTS: one for every public function and error branch. GATES (non-negotiable): `npm run build`, `npm run lint`, `npm test` — all pass, zero warnings. VERIFY: run the gates, fix failures, re-run until green; paste the three passing outputs as proof, plus one proof line per feature. DONE means all of the above are true.

Tie-break vs C2 (also 12/12): C16's labelled sections make every judge
criterion visible at a glance, it names the gates non-negotiable in the
GATES line itself, and at 564 chars it is the more economical of the two
while carrying three placeholders ([APP], [GOAL], [FEATURES]).

## Diversity check (top 3)

- C16 — sectioned, labelled blocks.
- C2 — constraint-first, flowing paragraph.
- C1 — role-first, persona-led paragraph.

Three different shapes; no shared punchline structure. The selection is
three distinct bets, not three variants of one formula.

## All candidates (full text)

### C1 — role-first (707 chars, 11/12)

You are a senior TypeScript engineer. Build [APP]: [ONE-LINE GOAL]. Rules: strict TypeScript, `strict: true`; no `any`, no `as` casts, no `!`, no `// @ts-ignore` — if a type is hard, model it properly. Every function has explicit input and output types; every error path returns a typed `Result` or throws a named error, never a silent `undefined`. Write tests for every public function and every error branch. Before you call it done, run `npm run build`, `npm run lint`, and `npm test` — all three must pass with zero warnings; a failing gate means the app is not shipped. Then show me: the build, lint, and test output, plus one line per feature proving it works. No placeholders, no TODOs, no dead code.

### C2 — constraint-first (681 chars, 12/12)

Build [APP] in TypeScript. Non-negotiable constraints: `strict: true`; zero `any`, zero type assertions, zero non-null assertions, zero ts-ignore. Every function typed end to end; every failure handled with a typed error or a `Result` — no uncaught exceptions, no silent fallbacks. Ship tests covering every public function and every error branch. Gates: `npm run build` + `npm run lint` + `npm test` must all pass clean before you say done. Verify your own work: run all three gates, fix every failure yourself, and only then report the app as shipped, pasting the three passing outputs as proof. Replace [APP] with the app name and [FEATURES] with a one-line list before pasting.

### C3 — checklist (625 chars, 11/12)

Build [APP]: [GOAL]. Checklist — follow every line, in order: 1. TypeScript `strict: true`. 2. No `any`, no `as`, no `!`, no ts-ignore. 3. Every function has explicit parameter and return types. 4. Every error path is handled: typed errors or `Result`, never swallowed. 5. Tests for every public function and every error branch. 6. Run `npm run build`, `npm run lint`, `npm test`; all must pass with zero warnings. 7. If any gate fails, fix it and re-run — never report a failure as done. 8. Final message: paste the three passing outputs and list each feature with one line of proof. Nothing is shipped until step 8 is true.

### C4 — verification-first (633 chars, 11/12)

Do not call [APP] shipped until you can prove it. Proof means: `npm run build` passes, `npm run lint` passes with zero warnings, and `npm test` passes — paste all three outputs. Build it in TypeScript with `strict: true`: no `any`, no `as` casts, no `!`, no ts-ignore. Every function fully typed; every error path returns a typed `Result` or a named error — nothing fails silently. Write a test for every public function and every error branch. [APP] is [ONE-LINE GOAL]; features: [FEATURES]. Fix every gate failure yourself and re-run until all three pass. Only then report the app as done, with the proof pasted above your summary.

### C5 — placeholder-heavy (632 chars, 10/12)

Role: senior TypeScript engineer. Task: build [APP_NAME] — [APP_GOAL] — for [USER_TYPE], with [FEATURES]. Stack: [STACK, default TypeScript + Node]. Hard rules: `strict: true`; no `any`, `as`, `!`, or ts-ignore; every function explicitly typed; errors handled via typed `Result`/named errors, never swallowed; tests for every public function and error branch. Gates (non-negotiable): `npm run build`, `npm run lint`, `npm test` — all green, zero warnings. Verify: run the gates, fix failures, re-run; paste the passing outputs as proof before saying shipped. Fill every [BRACKET] before pasting; delete any line that does not apply.

### C6 — terse (484 chars, 11/12)

Build [APP]: [GOAL]. TypeScript `strict: true` — no `any`, no `as`, no `!`, no ts-ignore. Type every function. Handle every error with a typed `Result` or named error; never swallow one. Test every public function and error branch. Gates: `npm run build`, `npm run lint`, `npm test` must all pass, zero warnings, or it is not done. Prove it: paste the three passing outputs, then list each feature with one line of proof. Fix failures yourself; never report a broken build as shipped.

### C7 — numbered steps (588 chars, 11/12)

Ship [APP] in one pass: 1) You are a senior TypeScript engineer. 2) Goal: [GOAL]. 3) `strict: true`; no `any`, `as`, `!`, or ts-ignore — model hard types properly instead. 4) Every function has explicit input/output types. 5) Every error path uses a typed `Result` or named error; nothing fails silently. 6) Tests for every public function and error branch. 7) Run `npm run build`, `npm run lint`, `npm test` — all must pass with zero warnings. 8) Fix any failure and re-run until green. 9) Report done only with the three passing outputs pasted as proof, plus one proof line per feature.

### C8 — definition of done (620 chars, 11/12)

Build [APP]: [GOAL]. Definition of done — all must be true: TypeScript `strict: true`; no `any`, no `as` casts, no `!`, no ts-ignore. Every function typed; every error path handled with a typed error or `Result`. Tests exist for every public function and every error branch and they pass. `npm run build`, `npm run lint`, and `npm test` all pass with zero warnings. You ran the gates yourself, fixed every failure, and re-ran until green. Your final message pastes the three passing outputs and proves each feature in one line. If any item is false, the app is not shipped — say what is missing instead of claiming done.

### C9 — two variants (512 chars, 10/12)

Strict variant (default): Build [APP] — [GOAL] — in TypeScript, `strict: true`, no `any`/`as`/`!`/ts-ignore, every function typed, every error a typed `Result` or named error, tests for every public function and error branch, and `npm run build` + `lint` + `test` all green with zero warnings before you call it shipped; paste the three outputs as proof. Quick variant: same rules, but skip tests for internal helpers. Either way: fix every gate failure yourself and re-run; never report a failing build as done.

### C10 — imperative, second person (628 chars, 11/12)

You are building [APP]: [GOAL]. Write strict TypeScript — `strict: true`, and never reach for `any`, `as`, `!`, or ts-ignore; if a type is awkward, design a better type. Type every function in and out. Handle every error: return a typed `Result` or throw a named error, and never let one pass silently. Test every public function and every error branch. Then prove it: run `npm run build`, `npm run lint`, and `npm test`. All three must pass with zero warnings. If one fails, fix it and run them again. When all three are green, paste their output and list each feature with one line of proof. Until then, do not say it is done.

### C11 — gate-first (590 chars, 10/12)

Gate first, code second. [APP]: [GOAL]. The app is shipped only when `npm run build`, `npm run lint`, and `npm test` all pass with zero warnings — paste the three outputs as proof, or it is not done. To get there: TypeScript `strict: true`; no `any`, no `as`, no `!`, no ts-ignore. Every function explicitly typed. Every error path handled with a typed `Result` or a named error — no silent failures, no swallowed exceptions. Tests for every public function and every error branch. Fix gate failures yourself and re-run until green. No TODOs, no placeholders, no dead code in the final app.

### C12 — fill-in-the-blanks template (554 chars, 10/12)

Build a TypeScript app. App: [NAME]. It does: [ONE SENTENCE]. Users: [WHO]. Features: [LIST]. Rules: `strict: true`; no `any`, `as`, `!`, ts-ignore; every function typed; errors via typed `Result`/named errors; tests for every public function and error branch. Gates: `npm run build`, `npm run lint`, `npm test` — all pass, zero warnings, or it is not shipped. Check your work: run the gates, fix failures, re-run; paste the passing outputs and one proof line per feature before saying done. Fill in every [BRACKET] first; delete lines that do not apply.

### C13 — error-handling emphasis (603 chars, 11/12)

Build [APP]: [GOAL]. Assume every input is hostile and every call can fail. TypeScript `strict: true`; no `any`, no `as`, no `!`, no ts-ignore. Every function typed. Every failure has a typed home: return a `Result` or throw a named error — never return `undefined` on error, never swallow an exception, never leave a `catch` empty. Test every public function and every error branch, including bad input. Gates: `npm run build`, `npm run lint`, `npm test` must all pass with zero warnings. Run them, fix what fails, run them again. Paste the three green outputs as proof before you call the app shipped.

### C14 — test-first (601 chars, 11/12)

Test first, then code. [APP]: [GOAL]. 1) Write a failing test for each feature and each error branch. 2) Implement in strict TypeScript (`strict: true`; no `any`, `as`, `!`, or ts-ignore) until the tests pass. 3) Every function explicitly typed; every error path returns a typed `Result` or a named error. 4) Run `npm run build`, `npm run lint`, `npm test` — all three must pass with zero warnings. 5) If a gate fails, fix it and re-run; never report a failure as done. 6) Finish by pasting the three passing outputs and one proof line per feature. No TODOs, no dead code, no untested public function.

### C15 — one-shot framing (627 chars, 10/12)

One shot, no second pass. Build [APP] — [GOAL] — in TypeScript, correctly the first time: `strict: true`; no `any`, no `as`, no `!`, no ts-ignore. Type every function. Handle every error with a typed `Result` or a named error; nothing fails silently. Test every public function and every error branch before you finish. Then run `npm run build`, `npm run lint`, and `npm test` — all must pass with zero warnings, or the app is not shipped. Fix failures yourself and re-run until green, then paste the three passing outputs as proof with one line of proof per feature. Do not ask me questions; decide, build, verify, and report.

### C16 — sectioned (564 chars, 12/12) — WINNER

ROLE: senior TypeScript engineer. TASK: build [APP] — [GOAL]. Features: [FEATURES]. RULES: `strict: true`; no `any`, `as`, `!`, or ts-ignore; every function explicitly typed; errors handled with a typed `Result` or named error, never swallowed. TESTS: one for every public function and error branch. GATES (non-negotiable): `npm run build`, `npm run lint`, `npm test` — all pass, zero warnings. VERIFY: run the gates, fix failures, re-run until green; paste the three passing outputs as proof, plus one proof line per feature. DONE means all of the above are true.
