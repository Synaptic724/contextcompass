# failure: what happens when something is slow, silent or down

For the design engineer. Open one of these, not all of them.

## What it changes for you

- `failure_patterns.md` (1,163 tokens): Failure patterns: docs version
  - Write down what the code does when something fails, so that nobody relies on a protection that isn't there.
  - Open it when: The code has a `processed` column, or a loop that works through waiting rows.
