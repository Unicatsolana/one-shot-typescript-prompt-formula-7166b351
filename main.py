"""Write the winning one-shot TypeScript prompt formula to entry.txt.

Deterministic, stdlib only, no network, no randomness, no time dependence.
The entry text is the ENTRY constant below (winner of the 16-candidate
rubric selection in CANDIDATES.md, technique judged-text:O-1+O-2+O-3).
"""

import os

ENTRY = (
    "ROLE: senior TypeScript engineer. "
    "TASK: build [APP] \u2014 [GOAL]. "
    "Features: [FEATURES]. "
    "RULES: `strict: true`; no `any`, `as`, `!`, or ts-ignore; "
    "every function explicitly typed; errors handled with a typed `Result` "
    "or named error, never swallowed. "
    "TESTS: one for every public function and error branch. "
    "GATES (non-negotiable): `npm run build`, `npm run lint`, `npm test` "
    "\u2014 all pass, zero warnings. "
    "VERIFY: run the gates, fix failures, re-run until green; paste the three "
    "passing outputs as proof, plus one proof line per feature. "
    "DONE means all of the above are true."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 1000, "ENTRY must be 1-1000 characters (bounty gate)"
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
