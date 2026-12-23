# storage: where rules live, and how data is saved and read

For the design engineer. Open one of these, not all of them.

## What it changes for you

- `cqrs.md` (898 tokens): CQRS: docs version
  - Keep every read model's promise in view, and notice when a change is decided from the wrong side.
  - Open it when: A patch adds a read table, a search index, a cache or a replica to such a part. For a cache anywhere else, open `cache/storage/stored_answers.md`.
- `event_sourcing.md` (847 tokens): Event sourcing: docs version
  - Keep the list of events and versions true, and notice when the events stop being the truth.
  - Open it when: A patch adds or changes an event, a view or an outside effect in such a part.
- `functional_core.md` (686 tokens): Functional core, imperative shell: docs version
  - Keep it visible which code decides and which code acts, and notice when the core starts to look at the world.
  - Open it when: A design entry or a design ticket names a functional core (pure decisions, with a shell around them that reads, saves and sends).
- `stored_answers.md` (545 tokens): Stored answers (caching): docs version
  - Keep a true list of what is stored for a while, and notice when an answer can get older than the design allows.
  - Open it when: A patch adds one. A library, a header or a proxy's setting is enough.
