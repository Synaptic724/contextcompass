# code: where a feature's code lives

For the design engineer. Open one of these, not all of them.

## What it changes for you

- `layered.md` (488 tokens): Layered architecture: docs version
  - Compare the layers and the allowed skips with the code, and then follow one real request through.
  - Open it when: The design entry or the ticket names layers, and a change adds a route, a job, an export or a direct read; or somebody asks whether the code still follows its layers.
- `vertical_slices.md` (441 tokens): Vertical slices: docs version
  - Keep two lists true: who writes which data, and what the slices share, why and by whom.
  - Open it when: The design entry or the ticket names vertical slices, and a change adds, splits, merges or removes a slice; or a change touches shared code, the fields of an event, or a fact that several slices write.
