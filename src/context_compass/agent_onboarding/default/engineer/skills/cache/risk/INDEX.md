# risk: which claim has to hold, and which doubt has to be settled next

For the developer. Open one of these, not all of them. In a team, the architect chooses. Open this to understand a choice, or to push back on it.

## First: which one fits?

When something is open that the plain way doesn't settle.

- `agent_onboarding/default/general/skills/cache/risk/which_one_fits_critical_correctness.md` (2,759 tokens)
  - Choose the evidence that answers the open doubt about a rule that must not break, and stop when more of it can't change the decision.
  - Open it when: A rule must never break, and somebody has to say whether the evidence is good enough to build or to release; or several writers, retries or late replies can touch the same data; or people argue about "more tests" against "a model" or "a proof"; or a new writer, a new outside service or a split write touches a guarantee that was settled before; or a deadline is close, and one question about an important rule is still open.
- `agent_onboarding/default/general/skills/cache/risk/which_one_fits_how_much_design.md` (3,351 tokens)
  - Find the choices that are expensive to get wrong, settle those before building, and leave the rest to working software.
  - Open it when: It isn't clear what has to be decided before there is code; or one side wants to start building, the other wants to design more, and both have good reasons; or one unknown could rule out the design; or several quality goals pull on the same structure.
- `agent_onboarding/default/general/skills/cache/risk/which_one_fits_models_or_handwritten_code.md` (2,695 tokens)
  - Decide whether a shared rule or structure is written by hand in each place, partly generated, or derived from a model that the team maintains.
  - Open it when: One change has to reach several places, and they keep drifting apart; or someone proposes a generator, a schema-first tool or a small language of your own; or a generator already exists, and nobody is sure that it still pays; or you're deciding for one repeated part of a design. The answer doesn't have to cover the whole system.

## Then: how it's done

- `attribute_driven.md` (4,993 tokens): Attribute-driven design: coding version
  - Build a part so that the goals behind its structure really hold, and push back with the goal that fails.
  - Open it when: The design ticket says attribute-driven design (ADD), or the design entry of your part names goals with measures and ranks; or you want to add a mechanism that the design doesn't name, such as a cache, a queue, a retry, a lock or another service; or a test or a measurement shows that the design can't reach a goal; or you find a mechanism in the code, and nobody can say what it is for.
- `constraint_based.md` (5,131 tokens): Constraint-based design: coding version
  - Build the chosen design so that its hard constraints really hold, and show it with a case when one of them can't.
  - Open it when: The design entry or the design ticket names constraint-based design, or lists hard constraints that have to hold together; or two writers could break a hard constraint of the design at the same moment; or your change touches a limit, a key, a way to write, or a fact that the design took as given; or you found a case that the design allows and a hard constraint forbids; or the software itself has to make a plan, such as a roster, a timetable or routes.
- `formal_specification.md` (4,618 tokens): Formal specification: coding version
  - Write a model that is able to fail, read what it finds, and tie the checked design to the code that runs.
  - Open it when: The design entry or the ticket names a checked property, a check record or a counterexample; or you build or change a step, a lock, a transaction or a retry that an expensive rule depends on; or you fix a race, or something that happens twice; or you find a writer that the model doesn't know; or the architect needs a design checked before it is agreed.
- `model_driven.md` (4,799 tokens): Model-driven design: coding version
  - Change generated systems at their source, keep hand-written code safe from the generator, and prove that the targets do what the owner means.
  - Open it when: The file that you're about to change says that it's generated, or a build step writes it; or the design entry or the design ticket names model-driven design; or you build or change a model, a small language, a template or a generator; or you write the code for something that a target can't get from the model.
- `risk_driven.md` (5,742 tokens): Risk-driven design: coding version
  - Run the check that settles a risk, report what it really showed, and build so that the failure can't slip back in.
  - Open it when: The design ticket names a risk and asks you for a check, such as a prototype, two saves at the same time, or a list of everything that writes; or you are about to write "the tests cover it" about a rule that has to hold in every case; or two callers can look at the same thing and then change it; or your change adds a writer, a reader of protected data, a copy or a second database to a part that has a "holds while" in its design. That is what a judgment about a risk depends on; or your code depends on an outside system that nobody here has called yet; or you want to add a retry, a backup or a fallback to make a risk go away.
- `threat_modelling.md` (4,560 tokens): Threat modeling: coding version
  - Build a protection that holds on every route, and show with tests what is allowed, what is refused and what is still open.
  - Open it when: The design entry or the ticket names a threat, a trust boundary, a protected action or a field that may not leave; or you add a route to a protected change: a webhook, a link in a message, a job, an import, a staff tool; or you send, store or log personal or sensitive data; or you change an account, a grant, a role or an access record; or you find a route in the code that the design doesn't mention.
