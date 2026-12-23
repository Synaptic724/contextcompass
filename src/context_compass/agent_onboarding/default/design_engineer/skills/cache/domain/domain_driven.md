# Domain-driven design: docs version

Purpose
- Describe the code one context at a time, in the glossary's words, so that a wrong word, a save around the rules or an unknown link stands out.

Use it when
- The design names contexts (areas where each word has one meaning), aggregates (things that one rule ties together) or a glossary.

What to write down, and what shows that the code has left it
- Write one section for each context: the data that it owns, what it offers to others, and the events that it publishes, with the version of each format.
- Write for each aggregate its root (the one object that every change goes through), the rules that every save keeps, in the design's words, and what makes a save fail when another change got in first.
- Write for each link between contexts who adapts, what crosses and where it's translated.
- Say which contexts are plain scripts. That's allowed in supporting parts.
- The code has left the design when:
  - a name isn't in the glossary, or the glossary says to avoid it
  - anything but the repository writes an aggregate's data: an import, an admin screen, a one-off script
  - one save changes two aggregates, and the design records no exception
  - code or SQL names another context's internals, or an outside system's words appear inside a context
  - a link is in the code and not on the map, or on the map and not in the code
  - a rule in the design has no test, or an invariant has no test where two changes race
  - an event or a message carries a private field, or an event goes out before the save commits
- Another style, another way to store things or a missing pattern doesn't mean that the code has left the design.
- Say in a patch whether a rule, a border, a published event or a meaning changes. The architect and the owner agree on that first.
- Never rewrite the design to make the code look right. Report the difference, and keep it visible until somebody decides.
