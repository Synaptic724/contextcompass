# Which one fits: Where should a team record an architecture decision, and how much should it say?

Purpose
- Keep the reason for a choice where the next agent will look for it, in the smallest form that still lets them check it.

Use it when
- You're settling a choice that later work will rely on, and you have to decide where and how to write it down.
- The same "why is it like this?" comes back with every change, or nobody can say which rule is in force.
- One list of decisions is getting too big to review, or several agents keep editing it at the same time.
- The owner asks for ADRs (architecture decision records), or names a form such as MADR.

The options

There are two choices here, and they don't depend on each other. Any form can live in either place.

How much it says:
- **No record.** The change history, and a code comment that says why.
- **A dated paragraph.** The decision, its reason, what it covers and its status, next to the design that it explains.
- **A short record** (the Nygard form). One text for one decision: title, context, decision, status and consequences.
- **A fuller record** (MADR, Markdown Architectural Decision Records). It adds the options that were considered. It can also add what drove the choice, the good and bad points of each option, how the choice will be checked, and who took part.

Where it lives:
- **A log inside the design.** A decisions section in the HLD or in a part's SDD, with one entry for each decision.
- **Separate records.** One file for each decision, each with a plain number that never changes, such as 7, and one `INDEX.md` for all of them. They live in `system_docs/design/decisions/`, also before there is an HLD.

Either way, keep them where the agents that change the system will find and review them. For most software, that's next to the code.

Ask first

Start with this question: could someone later break a promise about the business, the ownership of data, an interface or a quality, and believe that their change is local? If not, you need no record. If so, keep something that others can cite. The size of the code change says nothing. One line that changes who may write an order can matter more than a rewrite of a private helper that keeps its contract.

| Ask | If the answer is | It points to |
| --- | --- | --- |
| What will a later change rely on, and what would undoing the choice cost? | It's a private detail with tests, and easy to undo | No record. Keep the link to an earlier decision, if there is one |
| | Other parts or releases rely on it, or undoing it changes a promise | At least a dated paragraph, with what it covers and its consequences |
| How many options could a reasonable person pick? | There is one main trade-off, and one thing clearly settles it | A paragraph or a short record. Write down what settled it, and what would change it |
| | Several real options have different consequences, or people dispute the facts | MADR, for this decision only |
| Where will a reader look six months from now? | In one design that the same team keeps current | A log inside the design |
| | In code, tickets, several repositories or a handover. Or several parts have to cite the choice on their own | Separate records with one index |
| | There's no HLD yet | Separate records. Or the ticket with the decision, if the design entry points to it |
| Does it take effect at once, for everything? | Yes, in one release | Say so in a few words |
| | It starts later, covers only some cases, or is rolled out in steps | Any form, but it has to say when it was accepted, what it covers and when it takes effect. Check separately that it was switched on |
| What will show that the system follows it? | One check that can be repeated | Link its result, and say which version was tested |
| | Several environments, suppliers or paths each need their own evidence | A confirmation section, which MADR has. Record each result on its own, with its limits |
| Does another accepted decision cover the same thing? | They cover different actions or dates | Say what each one covers, and keep both visible |
| | Both claim the same case, and they disagree | No form solves this. The owner settles it when it's about what was promised or agreed to, and the architect when it's about how something is built |

Four moments can differ: when it was decided, when it was written down, when it should take effect, and when someone saw it working. Write down every one that differs. MADR's date field only says when the decision was last updated.

Where each one works best

| Option | It works best when | It doesn't when |
| --- | --- | --- |
| No record | The choice leaves every promise as it was, and can be reviewed with its code and tests | Someone could undo a promise without noticing |
| Dated paragraph | There is one lasting choice among many small ones, in a short design that one team keeps current | Many places cite it, because the link breaks when the paragraph moves. Or several decisions overlap or start on different dates |
| Short record | Several parts need to cite the same choice, and the trade-off can be explained in a short talk | Several options were close. "Chosen because it's simpler" hides why the others lost |
| MADR | Several options meet the goal, and differ in cost, privacy, reliability or rollout. A later reader has to see why the others lost | The choice is routine, so its optional parts are filled in as a ritual. Or the options are added afterward, which looks as if they had been weighed |
| Log inside the design | One design serves everyone who needs it, and its few decisions seldom change at the same time | Readers have to replay the whole log to learn what holds now. Or people who may read the design may not read the evidence |
| Separate records | Several teams or repositories change things at the same time, or different releases and places follow different decisions | The index is missing, or a few decisions in one small design get scattered over many files |

The same choice at three weights. A parcel service decides that only Pricing sets the price of a parcel:
- One team keeps one small design: a dated paragraph in Pricing's SDD, with a link to the check.
- Checkout, Returns and Invoicing each have to cite the rule in their own changes: a short record.
- The team is split between a shared helper, a database procedure and an interface that Pricing owns: MADR. A later reader then sees why two of them lost, and what will show that nobody else sets a price.

What each one costs

| | Dated paragraph | Short record | MADR | Log inside the design |
| --- | --- | --- | --- | --- |
| Writing it | Almost nothing | A little for each choice | More, because real options have to be compared | What its entries cost |
| Keeping it true | Little, if the changes that rely on it link to it | Statuses and an index | The same. Repeated standard text hides the decision | One place. Old and current text can grow into one large review |
| Finding it | Easy in a small design. The link is fragile | A fixed number that anyone can cite | The same, and equal headings make records easy to compare | Right beside the design that it explains |
| Checking the code against it | Point to the check, if there is one | The consequences lead to the checks. Add a link when one matters | It has a place for the planned check. The result still has to be linked | Link the entry to the rule in the design, and to the check outside it |
| Speed | Fast when the reason is clear | Fast. Work goes on as soon as it's accepted | Slow. That saves rework on a costly choice, and only delays a routine one | One change updates the design and the log. Edits that collide hold up others |
| Knowing what applied when | Weak, because one piece of prose can't show several dates | Links show what replaced what. Add dates when they matter | Fields for the people and the options. Add the dates that are missing | Good when current and old entries are labeled. Lost when old text is edited |

What combines, and what clashes

Combines:
- **Short and full records in one log.** Use the fuller form only where the options were close. Every record has one number and one status, and all of them are equally easy to find.
- **The design as the way in.** It can hold the records of a small system itself, or an index of separate ones.
- **A plain summary for the owner,** with links to the same records.

Clashes:
- **Two copies of one decision,** such as one on a ticket and one in a file. After the first edit, nobody can tell which one counts. Keep one, and link to it.
- **Old and current text without labels.** The design says what holds now. The log says why, and keeps what was replaced, turned down or only proposed. Editing an old entry erases the rule that applied at the time.
- **A planned check that's read as a result.** Keep three things apart: the decision, the change to the design, and the evidence from the running system.
- **Numbers and dates used as rank.** A number is a name. The newest record doesn't win over another accepted one.
- **Secrets and people's data,** in any form. Name the kind of data. Keep evidence that not every reader may see in a place of its own.

What would change the answer

- **From a paragraph to a log or short records:** each change brings the same question about the reason, or a reader can't find the rule from where they work. Give the choice a fixed reference. Keep who accepted it, when, and what it covers.
- **From a short record to MADR, for one choice:** an option that lost keeps coming back because the reason is unclear. Or an assumption now decides whether a quality goal is met.
- **From a log to separate records:** several people keep editing the same section, its history can't be reviewed anymore, or others have to cite single decisions. Keep the name and the history of every entry, keep the old links working, and keep one index.
- **From MADR to short records, for new simple choices:** the optional parts keep repeating the same rule. Leave the old records as they are.
- **The decision itself is open again:** a new contract, a failed check or a bad outcome takes away its reason. Decide the new rule and what it covers before you change the design. A test result never replaces the approval.

To see whether your choice works, give cases like these to an agent that wasn't there. If the records don't hold the answer, something is missing from them.

| The reader finds | The records have to show |
| --- | --- |
| A rule that was accepted and isn't switched on yet | That the earlier rule still governs, and what will switch on the new one |
| An old order that's changed after the switch | Which rule covers old orders. The date of the newer record doesn't tell |
| Code that goes against the record | Whether a later decision allows it in this version. If none does, the record still counts, and the code has left it. The data that it wrote may be wrong too |
| A note that was written the day after an emergency | When the decision was really made, and by whom |
| An old entry marked as replaced, although only a part of it was | Which part still holds |

Then open
- `cache/describing/decision_records.md` when you chose short records or MADR, and whenever a decision is changed or replaced. (architect)
- `cache/describing/design_models_and_patches.md` when the log lives inside the design, or the decision changes the design. (architect, design engineer)
- `subjects/record_a_decision.md` to write one down in the middle of design work. (architect)
- `cache/judging/which_one_fits_checking_design_conformance.md` when the question is how to check that the code follows the decision.
