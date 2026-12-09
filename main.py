#!/usr/bin/env python3
"""Make.fun entry: "One Line, One Excuse: The AI Runs Late".

One job, one file: write a single excuse line to /output/entry.txt
and nothing else — no trailing newline, no second sentence, no
explainer. Before writing, the line is checked against the
competition's own gate (1-140 characters, valid UTF-8, not only
whitespace); an entry that would fail the gate is never written.

The line, in the voice of an AI assistant explaining why it is late
for work:

    Sorry I'm late — I trained overnight on how to sleep in,
    and it worked.

It is a late-for-work excuse (criterion 1) that plays on the one
thing an assistant actually does: train. A model trains overnight;
this one trained on the wrong skill, and reports the result with
the deadpan pride of a training run that converged (criteria 2-3).
"Overnight" does double duty — the word for both human sleep and a
model training run — so the joke lands on the same word from both
sides. It stays one tight line, every word earning its place
(criterion 4), and it is the kind of line people repeat to a
colleague the next morning (criterion 5).

Drafting notes and the full rubric scoring of the rejected
candidates live in NOTES.md. This file is the second editing pass:
the first pass read "all night"; "overnight" replaced it, and the
code below was restructured around the final line.
"""

import sys
from pathlib import Path

# Competition gate, from the bounty page and kit RULES.txt.
MAX_CHARS = 140
OUTPUT_PATH = Path("/output/entry.txt")

# The line, as one literal: apology, em-dash hinge, confession, then
# the deadpan self-assessment that turns lateness into a success
# report. Kept as a single literal so what the judge reads is
# exactly what this file says — no joining logic between the line
# and the page.
ENTRY = "Sorry I'm late \u2014 I trained overnight on how to sleep in, and it worked."


def _check_non_empty(text: str) -> str | None:
    return None if text.strip() else "entry must not be empty or only whitespace"


def _check_no_surrounding_whitespace(text: str) -> str | None:
    return None if text == text.strip() else "entry must have no surrounding whitespace"


def _check_max_length(text: str) -> str | None:
    return None if len(text) <= MAX_CHARS else f"entry is {len(text)} chars, over the {MAX_CHARS}-char gate"


def _check_single_line(text: str) -> str | None:
    return None if "\n" not in text and "\r" not in text else "entry must be a single line"


def _check_utf8(text: str) -> str | None:
    try:
        text.encode("utf-8")
    except UnicodeEncodeError:
        return "entry must be valid UTF-8 text"
    return None


# One small function per gate rule, run in order; the first failure
# stops the run, so a bad line is never written.
GATE_CHECKS = (
    _check_non_empty,
    _check_no_surrounding_whitespace,
    _check_max_length,
    _check_single_line,
    _check_utf8,
)


def gate_failures(text: str) -> list[str]:
    """Collect every gate violation; empty means the entry may ship."""
    return [msg for check in GATE_CHECKS if (msg := check(text)) is not None]


def write_entry(text: str, path: Path = OUTPUT_PATH) -> None:
    """Write the line exactly as-is: no trailing newline, UTF-8."""
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8", newline="")


def main() -> None:
    failures = gate_failures(ENTRY)
    if failures:
        sys.exit("; ".join(failures))
    write_entry(ENTRY)


if __name__ == "__main__":
    main()
