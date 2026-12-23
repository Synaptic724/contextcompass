# domain: which words, rules and responsibilities belong together

For the developer. Open one of these, not all of them. In a team, the architect chooses. Open this to understand a choice, or to push back on it.

## First: which one fits?

When something is open that the plain way doesn't settle.

- `agent_onboarding/default/general/skills/cache/domain/which_one_fits_modelling_a_crud_application.md` (2,870 tokens)
  - Decide, part by part, whether plain record editing is enough, or whether the words, the rules or the endings have to be worked out first.
  - Open it when: Most of the system creates, reads, updates and deletes records (CRUD), but one part has rules that people argue about; or two people hear the same word and do different things; or after a refusal or a lost reply, nobody knows what happened or what to do next; or somebody wants a rich model everywhere, or forms over tables everywhere.
- `agent_onboarding/default/general/skills/cache/domain/which_one_fits_modelling_autonomous_agents.md` (2,876 tokens)
  - Decide whether some parties need a model of their own choices, or whether services with a durable workflow do the same job with less.
  - Open it when: Somebody can refuse, start work or propose another way, and that changes what the system can do next; or someone asks for "agents", for a multi-agent system, or for parts that negotiate; or one shared workflow keeps changing because an outside party changed its own rules; or a language model will choose between actions inside the system.
- `agent_onboarding/default/general/skills/cache/domain/which_one_fits_structuring_business_logic.md` (3,056 tokens)
  - Pick one home for each business rule, so that every path that needs the rule gets the same answer.
  - Open it when: More than one path needs the same decision, and nobody can say which code owns it; or a preview, a report or an explanation of an old decision needs the rule, and may not change anything; or several operations change one lasting thing, such as an order, and it's unclear which changes are allowed; or a procedure that was easy to read has started to repeat another one.
- `agent_onboarding/default/general/skills/cache/construction/which_one_fits_tests_and_object_responsibilities.md` (2,892 tokens)
  - Choose what to settle first in a piece of work: the call, the owner of a decision, the life of a thing, or nothing at all.
  - Open it when: A piece is about to start, and it's open whether a failing test or a sketch comes first; or the architect and the developer disagree about how much to settle before there is code; or a caller can't tell two outcomes apart, nobody owns a decision, or an old message arrives after a change.

## Then: how it's done

- `agent_oriented.md` (5,817 tokens): Agent-oriented design: coding version
  - Build participants that choose, commit and recover, so that nothing happens twice and nobody gets a wrong answer about it.
  - Open it when: The design entry or the design ticket names agent-oriented design, Tropos, Gaia, Prometheus, BDI or Contract Net; or you build something that waits for a party that can refuse, answer late or never answer; or you build the holder of a case, an award or an inquiry; or a language model picks an action, and your code carries it out.
- `domain_driven.md` (5,779 tokens): Domain-driven design: coding version
  - Build a part so that its code reads the way the owner talks, and so that no screen, import or second request can save a state that the design forbids.
  - Open it when: The design entry or the ticket names this method, an aggregate (what one rule ties together) or an invariant (a rule that has to be true at every save); or two requests can change the same thing at the same moment; or you're about to write to data from a new place: an import, a job, an admin screen; or you need a word that the glossary doesn't have; or data comes in from another context or from an outside system.
- `object_oriented.md` (5,188 tokens): Object-oriented analysis and design: coding version
  - Build objects that guard their own life, put each shared limit behind one step, and give every path the same answer.
  - Open it when: You build or change something that has states, and more than one path can change it; or the design entry or the design ticket says that this part uses object-oriented analysis and design (OOAD); or two requests can want the same last thing; or you find the same test on the same state in a second file; or you replace something that other code already calls.
- `responsibility_driven.md` (4,760 tokens): Responsibility-driven design: coding version
  - Turn the responsibilities in the design into code where every rule has one home, every channel asks it, and a change to one object stays inside it.
  - Open it when: You add or change a rule that several places reach, or a new channel to an old rule; or the design entry or the design ticket says that this part uses responsibility-driven design (RDD); or one "manager" class reads the fields of the others and decides everything; or the same business condition shows up in a page, a message handler and a job; or you have to decide where a check belongs, or who recovers from a failure.
