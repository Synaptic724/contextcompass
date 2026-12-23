# risk: which claim has to hold, and which doubt has to be settled next

For the architect. Open one of these, not all of them. While you work out a design, open each one that was chosen.

## First: which one fits?

When something is open that the plain way doesn't settle.

- `agent_onboarding/default/general/skills/cache/risk/which_one_fits_critical_correctness.md` (5,017 tokens)
  - Choose the evidence that answers the open doubt about a rule that must not break, and stop when more of it can't change the decision.
  - Open it when: A rule must never break, and somebody has to say whether the evidence is good enough to build or to release; or several writers, retries or late replies can touch the same data; or people argue about "more tests" against "a model" or "a proof"; or a new writer, a new outside service or a split write touches a guarantee that was settled before; or a deadline is close, and one question about an important rule is still open.
- `agent_onboarding/default/general/skills/cache/risk/which_one_fits_how_much_design.md` (6,093 tokens)
  - Find the choices that are expensive to get wrong, settle those before building, and leave the rest to working software.
  - Open it when: It isn't clear what has to be decided before there is code; or one side wants to start building, the other wants to design more, and both have good reasons; or one unknown could rule out the design; or several quality goals pull on the same structure.
- `agent_onboarding/default/general/skills/cache/risk/which_one_fits_models_or_handwritten_code.md` (4,900 tokens)
  - Decide whether a shared rule or structure is written by hand in each place, partly generated, or derived from a model that the team maintains.
  - Open it when: One change has to reach several places, and they keep drifting apart; or someone proposes a generator, a schema-first tool or a small language of your own; or a generator already exists, and nobody is sure that it still pays; or you're deciding for one repeated part of a design. The answer doesn't have to cover the whole system.

## Then: how it's done

- `attribute_driven.md` (13,070 tokens): Attribute-driven design: design version
  - Turn ranked and measured goals into a structure, one round at a time, so that every part and every mechanism can say which goal it is there for.
  - Open it when: Several quality goals pull on the same structure, and a good choice for one could break another; or a choice will be expensive to undo once code depends on it: the data store, the deployment, the links to other systems, the security boundaries; or several developers have to agree on interfaces and shared data before they build; or a law or a contract has to be shown to hold on every path; or someone proposes a structure or a product, and nobody can say which need it serves; or the owner asks for attribute-driven design (ADD), or the `risk` setting locks it.
- `constraint_based.md` (10,947 tokens): Constraint-based design: design version
  - Find the designs that keep every fixed condition together, rule the others out with proof, and choose among the rest with the owner.
  - Open it when: Several choices depend on each other. One that looks fine alone breaks a rule once it's combined with another; or one design has to cover many combinations, such as sites, kinds of order and ways in; or it would be expensive to build a combination that can't work; or the limits seem to contradict each other, and nobody can say which ones; or the rules around one shared thing keep changing, and each change touches the others; or the software itself has to make a plan, such as a roster, a timetable or routes.
- `formal_specification.md` (10,010 tokens): Formal specification: design version
  - Find the order of events that breaks an important rule while the design is still on paper, and say exactly what a clean result covers.
  - Open it when: Breaking the rule costs money, data or trust, and whether it holds depends on the order of events: several writers, retries, lost replies, crashes; or each step looks right on its own, and nobody can list all the orders; or somebody proposes a fix for a race, or for something that happens twice; or a promise says that something happens "eventually", and a job or an outside service has to make it happen; or a new structure, such as a second site or a second owner, could allow a combination that nobody wants; or a working core has to change, and the question is "is this safe?".
- `model_driven.md` (9,941 tokens): Model-driven design: design version
  - Decide which repeated decisions live in one model, what is derived from it and what stays hand-written, so that a change reaches every place it has to reach.
  - Open it when: The same structures or rules have to reach many places, such as a schema, classes, interfaces and documents, and they keep drifting apart; or several platforms or languages have to stay consistent for years, and someone can own the generator; or a privacy or safety rule has to reach every place, and you have to be able to show that it does; or someone in the business owns definitions, and has to read and confirm them; or the code already has generated parts, and you have to work out what they promise.
- `outside_rules.md` (5,882 tokens): Rules from outside: design version
  - Turn what a law, a contract or a certifier asks for into promises that the software keeps, and that a stranger can check.
  - Open it when: A law, a contract or a certifier asks for something, or the owner wants to know whether one does; or an auditor or a customer wants to see where each rule is met; or a rule changes on a certain day, or a new edition comes out; or somebody says "we need the certificate by summer"; or the software starts to keep health data or take payments, and nobody has asked whose rules come with that.
- `risk_driven.md` (12,893 tokens): Risk-driven design: design version
  - Put design work where a failure would hurt, settle each big risk with a check, and stop when the owner accepts what is left.
  - Open it when: You can't say why one part gets a deep design and the next one gets none; or a few spots are hard, and most of the work is routine; or a rule covers the whole system, such as "no seat is sold twice" or "every read is logged", and no test of a single feature would show that it breaks; or the needs keep changing, so a complete design up front would soon be out of date; or the owner asks for risk-driven design, the risk-driven model or "just enough architecture", or the settings lock it.
- `threat_modelling.md` (10,268 tokens): Threat modeling: design version
  - Find where a design trusts something that nobody has checked, while the design can still change, and settle each finding with the owner.
  - Open it when: A change adds a crossing where control, authority or proof changes: an outside service, a new role, a new channel, a new copy of data; or a message from outside can change something, and it isn't clear whose decision it stands for; or personal or sensitive data goes somewhere new: a provider, a log, an export, a backup; or an action is hard to undo, and more than one route leads to it; or an incident happened, or a provider's terms changed.

## What only the developer has

`files_from_strangers`, `licenses_of_free_code`.

The developer chooses among these. When a promise depends on one, name it in the design entry, with the promise it keeps. The developer then opens the skill for it.
