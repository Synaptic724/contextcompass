# dependencies: what the business rules may depend on

For the developer. Open one of these, not all of them. In a team, the architect chooses. Open this to understand a choice, or to push back on it.

## First: which one fits?

When something is open that the plain way doesn't settle.

- `agent_onboarding/default/general/skills/cache/dependencies/which_one_fits_dependencies_inside_an_application.md` (3,274 tokens)
  - Choose which code inside one application may know about its screens, its storage and its outside providers, and who owns the interfaces between them.
  - Open it when: A second channel needs the same rule, a provider is about to change, or a small change to a rule can only be tested with the whole application running; or a part gets its structure, and the `dependencies` setting is `open` or `choose`. With `choose`, compare only the names on its list, with the plain way beside them; or one change keeps reaching code that has nothing to do with it; or a developer shows that a layer or an interface does no work.

## Then: how it's done

- `clean.md` (5,808 tokens): Clean architecture: coding version
  - Build a task so that its rules and its results stand on their own, while every screen, store and provider only translates.
  - Open it when: The design entry or the design ticket of your part names clean architecture; or you add or change a use case, a controller, a presenter or a storage adapter in such a part; or two channels of such a part give different answers to the same request; or a use case is about to return a status code, a page text or a database row.
- `hexagonal.md` (6,515 tokens): Hexagonal architecture (ports and adapters): coding version
  - Build a part whose rules know nothing about frameworks, databases or providers, and prove that every adapter (the code behind a port) keeps its port's promise.
  - Open it when: The design entry or the design ticket says that the part uses hexagonal architecture; or you plan or build a port (an interface that the application defines), an adapter, a stand-in for tests or the wiring; or you're about to import a framework, a driver or a client library next to a business rule of such a part; or a rule of such a part can only be tested with a database or a web request running; or a provider of such a part gets added or replaced.
- `onion.md` (5,882 tokens): Onion architecture: coding version
  - Build a model of the business that runs without its screens and storage, and adapters that keep every promise it relies on.
  - Open it when: The design entry or the design ticket of your part names onion; or you write or change a mapper, a store or a provider behind a contract that the core owns; or the rules of such a part are right and the result is wrong. Then a wrong fact often came in before the rule ran; or in such a part, you are about to give the model a library type, or to write rows from a job or a script.
