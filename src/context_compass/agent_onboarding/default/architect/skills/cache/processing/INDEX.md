# processing: how work in steps is divided

For the architect. Open one of these, not all of them. While you work out a design, open each one that was chosen.

## First: which one fits?

When something is open that the plain way doesn't settle.

- `agent_onboarding/default/general/skills/cache/processing/which_one_fits_processing_and_coordination.md` (6,050 tokens)
  - Find out what the job has to remember between its steps, and pick the smallest shape that can remember it.
  - Open it when: A job gets a new stage, crosses an outside system, or has to go on from a half-finished result; or an item has to wait for a person, a timer or a reply before it can finish; or a rerun after a failure takes so long that the job misses its deadline; or the `processing` setting is `open` or `choose`, and this job has no answer yet.

## Then: how it's done

- `pipes_and_filters.md` (13,226 tokens): Pipes and filters: design version
  - Design a job as separate steps that pass records, and decide what happens to every item, including the bad, late and repeated ones.
  - Open it when: Data moves one way through steps that have different owners or change for different reasons; or you design an import, an export, a message flow, media processing or a report that runs in the background; or one step needs its own capacity, hardware or permissions; or items vanish, arrive twice or get stuck, and nobody can say in which step; or a job without a design passes records from step to step, and you have to work out what it promises.
