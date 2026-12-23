# concurrency: work that runs side by side

For the design engineer. Open one of these, not all of them.

## What it changes for you

- `python_without_the_gil.md` (629 tokens): Python without the GIL: docs version
  - Write down which parts several threads may use, and how, so that nobody finds out by trying.
  - Open it when: A patch or a hand-over adds a thread, a thread pool or a lock, or changes the build of Python.
