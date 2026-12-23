# Component-based design: docs version

Purpose
- Keep needs, promises and bindings in writing, so that anybody can judge a replacement without reading code.

Use it when
- A design entry says what a part provides and requires, or names a cardinality such as `1..1` or `0..n`.
- A change touches an interface, a gateway to an outside service, startup code or what `stop()` has finished.

What to write down, and what shows that the code has left it
- Each component: what it provides, what it requires and how many, and which data only it writes. Left when code imports another component's inside, or when two components write one table.
- Each interface: owner, version, who provides it, who uses it, and every promise. Left when a refusal, an error, a log line or `stop()` has changed and the interface version hasn't.
- Each binding: which provider, bound when, and why. Left when the startup code passes in something else, or when a component creates its own provider.
- Each outside service: its one gateway. Left when its client is imported anywhere else.
- Each optional requirement: what still works without it. Left when the code calls it without a check.
- Each contract suite: the providers and stand-ins that it runs against. Left when it has never run against one of them.
- Each part that holds work: what `start()` and `stop()` establish, and what happens to uncertain work. Write "drained" only together with which work and which instance.
- Keep two numbers apart. The interface version names the promises. The release names the build.
- Words such as "faster shutdown" or "internal improvement" are a reason to look. Ask whether a sentence in the docs has become false.
- An import check doesn't see queries on somebody else's table, or raw web calls. Look for those by reading.
- Bindings and start order go into `src_architecture`, and interfaces with their promises into `src_components`. The checks that run in every build go into `tests_architecture`, and the suites into `tests_components`.
