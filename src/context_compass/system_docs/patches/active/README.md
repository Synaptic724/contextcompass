# Active Patch Lane

Purpose
- Hold temporary patch artifacts for the current implementation lane.
- Keep patch docs separate from canonical `system_docs/src_*` docs until merge.

Usage
1) Copy `_template_patch_id/` to a new patch folder:
   - `system_docs/patches/active/<patch_id>/`
2) Fill in:
   - `architecture_patch.md`
   - `component_patch_<component>.md` (one per changed component)
   - `code_description_patch_<component>.md` (conditional)
3) Link artifacts in active ticket `Artifact Links`.
4) Validate artifacts manually:
   - verify required patch files exist for the patch id,
   - verify artifact links are present in active ticket `Artifact Links`,
   - verify patch contracts and ticket notes are consistent.
5) On closure:
   - merge durable deltas into canonical docs,
   - remove temporary patch folder unless explicit retention is approved.

Notes
- Patch artifacts are temporary by default.
- Ticket state remains the canonical execution tracker.

With a team on
- The design uses this folder too. The architect writes `architecture_design_patch.md`
  and `component_design_patch_<part>.md`, which go into the design docs once the code is
  in. The forms are in `templates/`.
- The design files need the owner's sign-off, and their top says whether they have it.
  The files for the docs about the code need none.
- A folder stays while something in it waits to be built or worked in. Then it is deleted.
