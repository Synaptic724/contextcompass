# storage: where rules live, and how data is saved and read

For the project manager. Open one of these, not all of them.

## What it changes for you

- `cqrs.md` (198 tokens): CQRS: planning version
  - Plan the lasting work that a copy of the data brings, not only the piece that builds it.
  - Open it when: A design entry or a design ticket names CQRS (one model decides changes, others answer questions).
- `event_sourcing.md` (197 tokens): Event sourcing: planning version
  - Order the work so that every stored event can still be read after each release.
  - Open it when: A design entry or a design ticket names event sourcing (the saved history is the truth).
