# domain: which words, rules and responsibilities belong together

For the architect. Open one of these, not all of them.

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

- `agent_oriented.md` (6,404 tokens): Agent-oriented design: design version
  - Decide where a participant with its own choice belongs in the design, and settle its goal, its rights, its messages and its open work.
  - Open it when: A party can refuse, start work or propose another way, from facts that it keeps to itself, and that changes what can happen next; or the parties, or what they can offer, change while a case is open. A case is one piece of work from start to end; or one shared workflow gets rewritten each time a party changes its own rules; or open work can outlive the one who holds it, and nobody knows who follows it up; or the owner names Tropos, Gaia, Prometheus, BDI or Contract Net, or asks for "agents"; or a language model will choose between actions inside the system.
- `domain_driven.md` (6,261 tokens): Domain-driven design: design version
  - Settle with the owner what the words mean, where each meaning holds, and which rules every save must keep, and put the design effort where the hard rules are.
  - Open it when: People use the same word and then do different things; or rules interact and keep changing, and somebody who knows the work can explain them; or two people acting at the same moment could break a rule that may never be broken; or an outside system's words are turning up in the design; or the owner asks for it by name, or the design entry or the ticket names it.
- `object_oriented.md` (6,265 tokens): Object-oriented analysis and design: design version
  - Settle what keeps its identity, how it may change during its life, and who owns each decision, so that every path into the system gets the same answer.
  - Open it when: One thing lives on across many requests, takes commands from several entry points, and shares hard limits with other things; or people disagree about identity: is a moved delivery still the same delivery, does an answer to the old message still count, is a canceled place free again?; or the same rule was fixed more than once, in different update paths; or several changes are coming, and they all touch the same few business things; or the owner asks for object-oriented analysis and design (OOAD) by name.
- `responsibility_driven.md` (5,997 tokens): Responsibility-driven design: design version
  - Give every decision one owner that has the facts, and choose on purpose where control sits, before anyone decides which data is stored.
  - Open it when: The same rule is reached from several places, such as a website, a counter, a reply to a message and a nightly job; or several parts have to work together to keep one promise; or one "manager" makes every decision, and nearly every change touches it; or rules, channels or kinds of things are expected to change; or someone has to be able to show where each rule lives, and where data is checked and logged; or the owner asks for responsibility-driven design (RDD) or CRC cards by name.
