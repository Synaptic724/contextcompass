# processing: how work in steps is divided

For the developer. Open one of these, not all of them. In a team, the architect chooses. Open this to understand a choice, or to push back on it.

## First: which one fits?

When something is open that the plain way doesn't settle.

- `agent_onboarding/default/general/skills/cache/processing/which_one_fits_processing_and_coordination.md` (3,327 tokens)
  - Find out what the job has to remember between its steps, and pick the smallest shape that can remember it.
  - Open it when: A job gets a new stage, crosses an outside system, or has to go on from a half-finished result; or an item has to wait for a person, a timer or a reply before it can finish; or a rerun after a failure takes so long that the job misses its deadline; or the `processing` setting is `open` or `choose`, and this job has no answer yet.

## Then: how it's done

- `pipes_and_filters.md` (6,387 tokens): Pipes and filters: coding version
  - Build a job as filters that share nothing but the records they pass, so that no item vanishes, goes out twice or waits unseen.
  - Open it when: The design entry or the design ticket says that the part uses pipes and filters; or you add, move, merge or replace a step in an import, an export, a message flow or a send job; or you put a queue between two steps, run a step in copies, or change the format of a record; or an item vanished or went out twice, or one bad row stopped the whole job.
