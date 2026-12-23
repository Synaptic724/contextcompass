# running: who looks after it once people use it, and what keeps it that way

For the design engineer. Open one of these, not all of them.

## What it changes for you

- `hand_it_over.md` (707 tokens): Handing it over: docs version
  - Write "Running It" in `src_architecture.md` (the runbook) so that somebody who has never seen the code can act on it.
  - Open it when: Somebody else is going to run the software; or whoever runs it still has to ask the builders; or "Running It" gets a new alarm, or a known fault.
- `sre.md` (566 tokens): Site reliability engineering (SRE): docs version
  - Keep it readable what each number counts, so that nobody compares two numbers that mean different things.
  - Open it when: A patch or a handover touches the count behind a target.
