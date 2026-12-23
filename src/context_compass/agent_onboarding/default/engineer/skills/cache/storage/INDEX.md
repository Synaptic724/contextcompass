# storage: where rules live, and how data is saved and read

For the developer. Open one of these, not all of them.

## First: which one fits?

When something is open that the plain way doesn't settle.

- `agent_onboarding/default/general/skills/cache/storage/which_one_fits_history_or_current_state.md` (3,480 tokens)
  - Helps you choose, part by part, which record decides the next change: the current rows, or the history of accepted changes.
  - Open it when: A balance, a schedule or an entitlement can disagree with the record of its changes, and nobody has said which one wins; or the owner asks for a full history, an audit trail or event sourcing; or history tables, "as of" reports or a job that reconciles a balance keep growing around one part; or a design or a plan stores events, and it isn't clear whether they decide anything.
- `agent_onboarding/default/general/skills/cache/storage/which_one_fits_keeping_logic_pure.md` (3,069 tokens)
  - Helps you decide where a rule gets its facts, where it decides and where its answer takes effect, and how far all of that stays away from the database, the web framework and outside providers.
  - Open it when: A rule has many cases or changes often, and nobody can check it without a database, a stand-in provider or a changed clock; or somebody will ask later why a decision came out the way it did; or somebody proposes a functional core or ports and adapters, and it isn't clear which problem that solves; or the same rule is about to be written again, for another way in.
- `agent_onboarding/default/general/skills/cache/storage/which_one_fits_separate_reads_and_writes.md` (3,100 tokens)
  - Choose between one model for everything and separate read models, and settle where a read model is kept and how current it has to be.
  - Open it when: Screens and business rules want different shapes, and a change to one keeps changing the other; or a list or a search is slow, and somebody proposes a second model, a read table or a search store; or somebody proposes CQRS (Command Query Responsibility Segregation): one model for changes, and others for answers; or the code has conditions about who is looking, many variants of one object, or list screens that load whole objects; or some readers could live with an older answer, and others must never get one.

## Then: how it's done

- `active_record.md` (1,849 tokens): Active Record: coding version
  - Keep the rules about one row and the storage of that row together, in one small object.
  - Open it when: An object matches one row of a table or view, and its rules need only that row; or the design entry or the design ticket names Active Record for this part; or several procedures repeat the same check on the same kind of row.
- `audit_log.md` (2,021 tokens): Audit log beside current state: coding version
  - Save every change together with who made it, when, why, and what the row looked like before and after, while the current rows stay the truth.
  - Open it when: The design entry or the design ticket names an audit log for this part; or somebody will ask who changed a record, when, and from what to what; or you add a job, an import, an admin screen or a repair script that changes data with an audit log; or a log of changes exists, and some changes are missing from it.
- `cqrs.md` (7,365 tokens): CQRS: coding version
  - Build separate models for changing and for reading, so that a late or broken read model can't break a rule, and never passes off a wrong answer as a good one.
  - Open it when: The design entry or the design ticket says that this part uses CQRS; or a command is about to look at a list, a search or a report before it decides; or you are about to add a read table, a view, a search index, a cache, a replica, or a process that keeps one up to date; or a list shows what is gone or hides what is free, and you have to fix it; or a query is about to change something; or a client has to handle a timeout, a retry or a late answer to a change.
- `data_mapper.md` (1,960 tokens): Data Mapper: coding version
  - Translate between objects and tables in one place, so that the rules and the storage can change apart.
  - Open it when: The model has another structure than the tables, or an old schema has to stay as it is; or the design entry or the design ticket names Data Mapper for this part; or a change to a table keeps forcing changes in the rules, or a new rule needs a new column only to be expressed.
- `domain_model.md` (2,099 tokens): Domain Model: coding version
  - Give each business decision to the object that has the facts, so that every caller gets the same answer.
  - Open it when: The same decisions about states and relations come back in several operations, and the rules combine; or the design entry or the design ticket names Domain Model for this part; or handlers check a status and then set the fields themselves.
- `event_sourcing.md` (8,195 tokens): Event sourcing: coding version
  - Helps you build an event-sourced part whose history can be trusted: never edited, safe with two writers at once, harmless when something comes twice, and silent when it's replayed.
  - Open it when: The design entry or the design ticket says that the part is event-sourced; or you add or change an event, a command, a view, a snapshot or an outside effect in such a part; or a message went out twice, a view shows an old state, or a retry was told "no" about something that it did itself.
- `functional_core.md` (5,748 tokens): Functional core, imperative shell: coding version
  - Helps you build a rule that you can test and replay with plain values, inside a shell that saves and announces its result safely.
  - Open it when: The design entry or the ticket names a functional core; or you're about to read a clock, a database or a setting inside a function that also holds a business condition; or a rule's test needs a database, a stand-in or a patched clock; or you're about to copy a rule into another handler; or a bug only shows up around midnight, on a second try or under load.
- `identity_map.md` (1,878 tokens): Identity Map: coding version
  - Make sure that one stored thing is one editable object, however often one operation looks it up.
  - Open it when: One operation reaches the same editable object by several paths, such as a lookup, a list and a relation; or the design entry or the design ticket names Identity Map for this part; or an edit gets lost inside one operation, or two parts of it see different values of the same thing.
- `lazy_load.md` (1,953 tokens): Lazy Load: coding version
  - Fetch related data on first use where that saves work, and notice where it multiplies the queries.
  - Open it when: A path that runs all the time rarely needs some related data, and loading it always costs too much; or the design entry or the design ticket names Lazy Load for a relation; or a list got slow, and the same query runs once for each row.
- `repository.md` (1,906 tokens): Repository: coding version
  - Give callers domain objects through named questions, so that one place decides what each question means.
  - Open it when: Several callers ask the same question about domain objects, and each one builds its own filter; or the design entry or the design ticket names Repository for this part; or the model has many classes, or the queries behind it are long and many.
- `service_layer.md` (2,331 tokens): Service Layer: coding version
  - Give all callers the same named operations, with the same results and the same follow-up.
  - Open it when: Several kinds of callers, such as a website, a service desk and incoming messages, need the same operation; or the design entry or the design ticket names Service Layer for this part; or one operation has several effects that belong together, and callers arrange them one by one; or there is one kind of caller today, and the plan already has the next one.
- `table_module.md` (1,819 tokens): Table Module: coding version
  - Keep the rules for a set of rows in one module that works on the rows as they are.
  - Open it when: Screens, jobs and tools already work on a set of rows, and several decisions apply to those rows; or the design entry or the design ticket names Table Module for this part; or a caller selects one day, one list or one batch, and then runs several operations on it.
- `transaction_script.md` (2,352 tokens): Transaction Script: coding version
  - Write one procedure that takes a request from its input to its result, and see in time when the rules have outgrown it.
  - Open it when: A request is a short line of checks, calculations and writes that a reader can follow from top to bottom; or the design entry or the design ticket names Transaction Script for this part; or the same branch shows up in two procedures, and you have to decide what to do about it.
- `unit_of_work.md` (2,153 tokens): Unit of Work: coding version
  - Collect the changes of one operation, write them together, and give one clear answer when they conflict.
  - Open it when: One operation changes several objects, and the caller has to remember a growing list of saves and their order; or the design entry or the design ticket names Unit of Work for this part; or a failure in the middle of an operation leaves half of it stored.
