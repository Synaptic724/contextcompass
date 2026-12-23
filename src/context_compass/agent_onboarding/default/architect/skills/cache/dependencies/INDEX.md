# dependencies: what the business rules may depend on

For the architect. Open one of these, not all of them.

## First: which one fits?

When something is open that the plain way doesn't settle.

- `agent_onboarding/default/general/skills/cache/dependencies/which_one_fits_dependencies_inside_an_application.md` (3,274 tokens)
  - Choose which code inside one application may know about its screens, its storage and its outside providers, and who owns the interfaces between them.
  - Open it when: A second channel needs the same rule, a provider is about to change, or a small change to a rule can only be tested with the whole application running; or a part gets its structure, and the `dependencies` setting is `open` or `choose`. With `choose`, compare only the names on its list, with the plain way beside them; or one change keeps reaching code that has nothing to do with it; or a developer shows that a layer or an interface does no work.

## Then: how it's done

- `clean.md` (5,450 tokens): Clean architecture: design version
  - Decide whether business-wide rules, the rules of single tasks and the technology get separate homes, and design what crosses between them.
  - Open it when: Some rules hold for the whole business and others for one task only, and they change for different reasons; or several channels need the same outcome, each in its own words or with its own next step; or screens, frameworks or providers will change while the rules stay; or the config, a design entry or a design ticket names clean architecture; or you check a plan for a part that uses it, or a developer says that it doesn't fit.
- `hexagonal.md` (6,531 tokens): Hexagonal architecture (ports and adapters): design version
  - Decide which outside needs get a port (an interface that the application defines), and write down what each port promises.
  - Open it when: Several channels need the same rules, or an outside system is likely to change or to fail; or a rule can only be tested with the database or a web request running; or an outage at a provider stops an operation that doesn't need that provider; or sensitive data has to go along known, logged paths; or the `dependencies` setting is locked to hexagonal, or the owner asks for ports and adapters; or a plan adds, changes or removes a port, or a developer says that one doesn't fit.
- `onion.md` (5,796 tokens): Onion architecture: design version
  - Decide whether a part gets an independent model of the business at its center, and design that model and its contracts so that the rules outlive the screens and the storage.
  - Open it when: Several operations or channels share the same business rules, and the technology around those rules changes on its own; or one rule exists in two places, and the copies disagree; or an old and a new form of the same data have to work side by side; or the config, a design entry or a design ticket names onion; or you check a plan for a part that uses it, or a developer says that it doesn't fit.
