# phased: fixed phases, or a few fixed things

For the project manager. Open one of these, not all of them.

## First: which one fits?

When something is open that the plain way doesn't settle.

- `agent_onboarding/default/general/skills/cache/phased/which_one_fits_regulated_or_fixed_scope_delivery.md` (6,292 tokens)
  - Pick the lightest way to deliver that keeps the outside commitment and still produces the evidence it needs.
  - Open it when: Someone outside the team holds the work to a fixed scope, a fixed date, or an approval before use; or the `dev_cycle` setting is `open` or `choose`, and a contract, a regulator, a sponsor or a supplier is part of the work; or the setting is `locked`, the cycle seems to fit badly, and you need the reason before you say so; or the release depends on a decision that can only be made in someone else's time slot.

## Then: how it's done

- `hybrid.md` (9,955 tokens): Hybrid delivery: planning version
  - Hold a few commitments fixed and keep the rest open, so that what the team learns reaches the fixed decisions in time.
  - Open it when: Some decisions are expensive to reverse, and people already act on them. Others get better with evidence from the work; or a fixed date, a contract, money in steps or an outside check sits next to work that nobody can specify yet; or a building, hardware or a supplier moves more slowly than the software; or the owner asks for stage gates around sprints, or the config locks `dev_cycle` to it.
- `v_model.md` (10,675 tokens): V-model: planning version
  - Plan every check together with the work it proves, so that a broken join or a missed need shows up while it's cheap to fix.
  - Open it when: The owner asks for the V-model, or the config locks `dev_cycle` to it; or someone who doesn't watch the work has to rely on its evidence, such as a regulator, a sponsor, a customer or an auditor; or parts from different builders, or outside systems, have to fit together, and a broken join is costly and hard to see from either side; or a mistake at one level is expensive to find at another.
- `waterfall.md` (11,672 tokens): Waterfall: planning version
  - Run work in phases against agreed versions, so that others can rely on it before it is finished.
  - Open it when: Others act on the agreement before the work is done, so a late change costs them: a supplier, a contract, a second team; or the requirements can be written down now, and learning more won't change them; or someone outside has to see that each requirement was approved and checked; or the owner asks for waterfall, for sign-offs, or for a fixed scope at a fixed price; or the config locks `dev_cycle` to it.
