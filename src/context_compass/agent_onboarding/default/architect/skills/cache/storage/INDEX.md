# storage: where rules live, and how data is saved and read

For the architect. Open one of these, not all of them. While you work out a design, open each one that was chosen.

## First: which one fits?

When something is open that the plain way doesn't settle.

- `agent_onboarding/default/general/skills/cache/storage/which_one_fits_choosing_a_database.md` (5,565 tokens)
  - Decide where each kind of data lives by the questions that people will ask it, and see whether a second database earns its place.
  - Open it when: "Let's put that in MongoDB", "just use Redis", or "for this we need a vector database"; or a plan adds a search engine, a graph or a store for measurements beside the database that's there; or a project starts, and nobody has said where the data goes; or "SQLite isn't for real use", or "one server won't be enough", and nobody has a number.
- `agent_onboarding/default/general/skills/cache/storage/which_one_fits_history_or_current_state.md` (6,328 tokens)
  - Helps you choose, part by part, which record decides the next change: the current rows, or the history of accepted changes.
  - Open it when: A balance, a schedule or an entitlement can disagree with the record of its changes, and nobody has said which one wins; or the owner asks for a full history, an audit trail or event sourcing; or history tables, "as of" reports or a job that reconciles a balance keep growing around one part; or a design or a plan stores events, and it isn't clear whether they decide anything.
- `agent_onboarding/default/general/skills/cache/storage/which_one_fits_keeping_logic_pure.md` (5,580 tokens)
  - Helps you decide where a rule gets its facts, where it decides and where its answer takes effect, and how far all of that stays away from the database, the web framework and outside providers.
  - Open it when: A rule has many cases or changes often, and nobody can check it without a database, a stand-in provider or a changed clock; or somebody will ask later why a decision came out the way it did; or somebody proposes a functional core or ports and adapters, and it isn't clear which problem that solves; or the same rule is about to be written again, for another way in.
- `agent_onboarding/default/general/skills/cache/storage/which_one_fits_separate_reads_and_writes.md` (5,799 tokens)
  - Choose between one model for everything and separate read models, and settle where a read model is kept and how current it has to be.
  - Open it when: Screens and business rules want different shapes, and a change to one keeps changing the other; or a list or a search is slow, and somebody proposes a second model, a read table or a search store; or somebody proposes CQRS (Command Query Responsibility Segregation): one model for changes, and others for answers; or the code has conditions about who is looking, many variants of one object, or list screens that load whole objects; or some readers could live with an older answer, and others must never get one.

## Then: how it's done

- `cqrs.md` (12,349 tokens): CQRS: design version
  - Decide which parts get one model for changes and separate ones for reading, and how old each answer may be, so that a plan can be checked against it.
  - Open it when: The rules and the screens need different shapes of the same data, and a change to one keeps forcing a change to the other; or some readers may not see everything, such as a public page beside a staff list; or code that only reads repeats part of a rule, such as checking for overlaps again to work out what is free; or one object has grown a version for each screen, code picks fields by who is asking, or lists load whole objects to show a few fields; or measurements show that reads slow down changes, even with an index and a narrower query; or somebody proposes a stored list, a search store or a read replica. For a cache, open `cache/storage/stored_answers.md`.
- `enterprise.md` (8,088 tokens): Enterprise application patterns: design version
  - Decide where the rules, the operations and the storage work of a part belong, with the smallest design that keeps its promises.
  - Open it when: A part keeps data and decides about it, and the design has to say who owns those decisions; or the objects and the tables want different shapes; or the same rule sits in several paths, or two paths give different answers; or several kinds of callers need the same operation with the same follow-up.
- `event_sourcing.md` (13,028 tokens): Event sourcing: design version
  - Helps you decide which parts keep their history as the record of truth, and design them so that the history stays complete, readable, and deletable where it has to be.
  - Open it when: People keep asking how things stood at a past moment, and a missing answer costs money or loses a dispute; or the data is a list of movements that add up, such as money, stock, points or entitlements; or an audit, a regulation or a dispute needs a complete history, even after someone repaired data by hand; or a balance and its movements disagree, and a nightly job reconciles them; or the third history table or the third "as of" report appears for the same records; or code asks again and again what a status was before, to spot corrections that the model can't express; or code without a design stores events, and you have to find out what they decide.
- `functional_core.md` (9,264 tokens): Functional core, imperative shell: design version
  - Helps you decide which rules become pure decisions, what the code around them has to guarantee, and what only the owner can settle.
  - Open it when: Several ways in, such as a website and a phone desk, share a rule, or somebody will ask later why it answered the way it did. Those rules need this most; or a rule depends on a deadline, an order or a draw; or several rules affect each other, and they change often; or the owner asks for "dependency rejection" or an "impureim sandwich" (gather, decide, act). It's the same idea; or existing code shows several of these together: the same rule in two handlers, a rule's test that needs a database or a changed clock, a message that goes out above the commit, bugs that only appear around midnight, on a second try or under load. One of them alone is weak.
- `stored_answers.md` (2,520 tokens): Stored answers (caching): design version
  - Settle how old each answer may be, who would notice, and what people get when none is stored, before somebody adds a cache.
  - Open it when: "Can't we just cache it?"; or a developer shows that people wait because the same answer is worked out again and again; or people see an old price or an old status, and nobody ever decided that they may; or the design has a cache or a network of copies (CDN), and no age beside it.
- `two_changes_at_once.md` (943 tokens): Two changes at once: design version
  - Say in the design what the second person sees, so that the developer can choose the guard that gives exactly that.
  - Open it when: The design says "only one of them gets it", and nothing about the other one; or a developer asks whether the second one may wait, or reports that the database refuses more often than anybody thought; or a plan answers a rule that must never break with "it's in a transaction".

## What only the developer has

`active_record`, `audit_log`, `data_mapper`, `domain_model`, `identity_map`, `lazy_load`, `repository`, `search_box`, `service_layer`, `table_module`, `transaction_script`, `unit_of_work`.

The developer chooses among these. When a promise depends on one, name it in the design entry, with the promise it keeps. The developer then opens the skill for it.
