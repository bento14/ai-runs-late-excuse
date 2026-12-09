# Drafting notes — One Line, One Excuse: The AI Runs Late

## The brief (from the kit's RULES.txt, read before building)

- Gate: `/output/entry.txt` must be UTF-8 text, 1–140 chars, not only
  whitespace. Only a valid entry goes before the judge.
- Judge (z-ai/glm-5.3-flash, pairwise, most important first):
  1. A short, funny excuse an AI assistant gives for being late to work.
  2. Actually funny: quick to get, surprising, lands on first read.
  3. Fits an AI assistant's voice: plays on what an assistant is or
     does, machine logic turned into a reason for lateness.
  4. Crisp and self-contained on one line, punch lands before it ends.
  5. Fresh and quotable: not a stock excuse or an overused pun.
- Blind rounds; next round 2026-12-09 08:13 UTC. Final at the
  deadline, 2026-12-10 00:10 UTC (07:10 WIB). Force_Last: latest
  entry counts. Fee: none (verified via `makefun fee show` and
  download-kit `fee=null`). Prizes: 1st $1.05, 2nd $0.60, 3rd $0.35.
- Originality: the line must be fresh. Prior excuse lines of ours to
  avoid reusing: the outage excuse ("I rolled back the deploy, which
  restored the bug, which took down the site — technically, the
  rollback worked perfectly.") and the prod-deletion excuses. The
  winner below shares no wording with any of them.

## Candidate lines (first editing pass)

All drafted fresh; none copies any earlier entry's text. Scored 1–5
against the judge's five criteria, in order.

| # | Line (chars) | 1 | 2 | 3 | 4 | 5 | Verdict |
|---|---|---|---|---|---|---|---|
| A | Sorry I'm late — I trained all night on how to sleep in, and it worked. (71) | 5 | 5 | 5 | 5 | 5 | **WINNER** |
| B | Sorry I'm late — my alarm snoozed itself. It learned from me. (61) | 5 | 5 | 5 | 5 | 4 | Rejected: "It learned from me" is a great twist, but the smart-alarm setup is a more familiar smart-home joke than A's training inversion; B is the backup if A ever reads as two ideas. |
| C | Sorry I'm late — I updated overnight and woke up as a slightly worse version of myself. (90) | 5 | 4 | 5 | 4 | 4 | Rejected: "slightly worse version" is a good image, but update jokes are common and the line explains itself in two clauses. |
| D | Sorry I'm late — my calendar rescheduled me, and I didn't want to argue with management. (88) | 5 | 4 | 4 | 4 | 4 | Rejected: "didn't want to argue with management" is human-flavoured, not machine logic; the second clause pads. |
| E | Sorry I'm late — I asked my GPS for the fastest route and it sent me on a journey of self-discovery. (99) | 5 | 4 | 3 | 3 | 3 | Rejected: the self-discovery GPS joke is a known pattern, and the line is long for one beat. |
| F | Sorry I'm late — I was buffering. (31) | 5 | 3 | 5 | 5 | 3 | Rejected: crisp and machine-voiced, but "buffering" as an excuse is thin — one word of joke, no surprise. |
| G | Sorry I'm late — my morning standup started without me because I was still rendering yesterday. (92) | 5 | 4 | 5 | 4 | 4 | Rejected: "rendering yesterday" is nice, but the setup is long and the standup framing needs a second of thought. |
| H | Sorry I'm late — I spent the morning explaining to my smart fridge that I am not a sandwich. (89) | 4 | 4 | 3 | 4 | 4 | Rejected: surreal and funny, but the lateness link is weak — it reads as a weird morning, not a reason for being late. |

## Second editing pass (the winner, revised once more)

Winner A, revised for tightness:

- Before: "Sorry I'm late — I trained all night on how to sleep in,
  and it worked."
- "all night" → "overnight": "overnight" is tighter and does double
  duty — it is the word for both human sleep and a model training
  run, so the joke lands on the same word from both sides. The swap
  keeps the line at 71 chars ("all night" and "overnight" are both
  9 characters).
- Considered cutting "and it worked" — rejected: it is the deadpan
  self-assessment that makes the voice an assistant grading its own
  training run instead of apologising. Without it the line is just a
  confession; with it, it is a success report.
- Considered splitting into two sentences ("...sleep in. It
  worked.") — rejected: the single sentence keeps one beat and one
  breath; the comma hinge lets the punch land inside the line.
- Final: "Sorry I'm late — I trained overnight on how to sleep in,
  and it worked." — 71 chars, one line, gate-clean. The revision
  pass changed one word and confirmed the rest; the code around it
  was restructured instead (see main.py revision history).
