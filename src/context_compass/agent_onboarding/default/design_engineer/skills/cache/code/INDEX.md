# code: where a feature's code lives

For the design engineer. Open one of these, not all of them.

## What it changes for you

- `layered.md` (889 tokens): Layered architecture: docs version
  - Compare the layers and the allowed skips with the code, and then follow one real request through.
  - Open it when: Somebody asks whether the code still follows its layers.
- `vertical_slices.md` (803 tokens): Vertical slices: docs version
  - Keep two lists true: who writes which data, and what the slices share, why and by whom.
  - Open it when: A change touches shared code, the fields of an event, or a fact that several slices write.
