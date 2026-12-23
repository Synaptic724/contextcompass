# Which one fits: What should lead a design around data?

Purpose
- Decide what to design first in a part that is about data: what the facts mean, how a stream is read, how a slow read is laid out, or nothing special.

Use it when
- A part stores, imports or reads data, and it isn't clear whether the facts, the file or the speed should drive the design.
- Somebody asks for a "data model", or for "data-oriented" or "data-centered" design, and may mean something else by it.
- Stored facts contradict each other, an import gives wrong results or a read is too slow, and people want to redesign the data for it.

The options
- **Keyed schema and a direct transformation**, the plain way: agree on the few facts and rules, declare them in the schema, and write a short import or query with tests.
- **Data modeling**: settle the facts, what identifies them, how they relate and which rules always hold, apart from any single operation. First as meaning (the conceptual model), then as tables with keys (the logical model).
- **Data-oriented design**: start from what an operation reads and writes, how much and how often. Then choose the layout and the steps for it.
- **Data-centered design**, with Jackson Structured Programming (JSP): derive the loops and branches of a program from the structure of its ordered inputs and outputs.
- They answer different questions. One system can lead with the facts in its core, with the streams in an import and with the access pattern in one slow read.

Ask first
- Look at what's already decided: the `data` setting, the design entry and the design ticket. With `open`, offer what fits, with the plain way beside it. With `choose`, do the same with only the names on the list. With `locked`, use what's on the list. When it fits badly, say so once, with the reason, and the owner decides. With `none`, take the plain way.
- Ask what the words mean. "Data-centered" can mean JSP, which shapes one program. It can mean a store that several parts share, which is a decision about integration. It can also mean plain create, read, update and delete screens. When a project locks JSP, that says nothing about how its data is stored.
- Then follow one real delivery, or one real record, from where it comes in to whoever uses it, and ask:

| Ask | When the answer is | It points to |
| --- | --- | --- |
| What is hard here? | What a record means, and several operations rely on it | Data modeling |
| | How the input has to be read | Data-centered design, once the questions about groups and completeness are answered |
| | How long it takes | Data-oriented design, once a trace shows where the time goes |
| | None of these | The plain way |
| What is still the same thing after it moves or is corrected? | People and jobs follow it through the change | An identity that doesn't depend on time, place or position. Data modeling, when several operations share it |
| | Nobody follows it. The result is a list that gets thrown away | The plain way, with the key that the list needs |
| Which rules must hold the moment a write is accepted, even while somebody else writes? | Some, such as "never booked twice" | One protected write: a check at the commit that every writer goes through. It looks at the authority, the one place whose data counts, and never at a copy that can lag behind. Every option needs it |
| | None. It's a view to read, and it may lag | A derived view with an agreed age |
| How are the records grouped and ordered when they arrive, and how in the result? | The same way | A direct loop |
| | The groups close at other points, or the order differs | Data-centered design, to find where a loop would close a group too early. A staged table and an ordered query may then be enough |
| When a group is empty or missing, how can you tell which? | The sender marks empty groups, or confirms that the delivery is complete and that "left out" means empty | The plain way can rely on that |
| | You can't tell | Settle it with the sender first. No program can repair it |
| What proves that a delivery is finished, and may a part of it be used before? | Only the whole delivery counts | Stage it: load it beside the live data, check it, and switch over in one protected write. Until then, the last good version stays in use and the failure is visible |
| | Each group proves itself, and the owner allows it group by group | Apply each checked group through the same protected write |
| Which operation misses which agreed target, and where does a real trace say the time goes? | Into moving many items, after the query is selective and indexed | Data-oriented design, for that operation |
| | The target is met, or the time goes to a lock or another system | Keep the layout, and fix what was measured |
| | Nobody has set a target | Agree on one first |
| How old may a copy be, and who may see what's in it? | Old within a limit | A narrow copy to read from. Writes still ask the authority |
| | It has to be current | Ask the authority directly |
| Will old and new programs read the data side by side during a change? | Yes | Both forms, until every reader has moved |
| | No, everything can stop together | A direct migration that was rehearsed |

Where each one works best

| Option | Works best when | Not when |
| --- | --- | --- |
| The plain way | One small team owns the data and the job. Facts, identities and order are stable. A short routine with constraints covers corrections, empty input and rollback | Several readers assume different things about a fact, a new format breaks the grouping of the loop, or a target is still missed after basic tuning |
| Data modeling | Several operations depend on lasting identities, relationships or writes that can conflict. A change to one word reaches screens, reports and old records. Worth it even for a small database when a lost distinction does real harm | One program owns the data, and the data is small, short-lived and unregulated. For a few stable facts, a short record of facts and rules is enough. Add history only for facts that somebody will ask about later |
| Data-oriented design | One operation handles many items again and again, does simple work on each, uses few of their fields and misses its target. The set of items is stable | Varied rules apply to few items, items change all the time, or whole items are read each time. First select fewer fields, tune the query and add an index |
| Data-centered design (JSP) | A bounded stream has nested groups, optional records, meaningful empty groups or an end record, and the output closes its groups under other conditions. Imports, exports, reports, message handling | The file is flat, or a query already delivers the right order: one loop is enough. It decides nothing about screens, storage or rules between two writers |

What each one costs

| | Plain way | Data modeling | Data-oriented design | Data-centered design (JSP) |
| --- | --- | --- | --- | --- |
| Before you start | Least: a few facts, rules and examples | Time with whoever knows what the facts mean | A target, a trace and a baseline to beat | The sender's real format, and both structures drawn |
| First delivery | Fast for a well-known scope | Slower. Later readers reuse the decisions | Slower. Equal results have to be shown before a gain counts | A short pass that can save a rewrite. A flat file ships sooner without it |
| Later changes | Meanings and checks drift apart as new paths appear | Meaning survives new readers. Too fine a split leaves a rule hard to enforce | Each extra layout adds a refresh rule, and goes stale when the use changes | A changed grouping can mean restructuring the program |
| Speed | An indexed query for only the needed fields is a serious baseline | Reads need joins | Fast scans. Building and refreshing the copy gives some of it back | Little memory when the orders match. Another order needs a sort or a store |
| What tests have to show | The cases that hide in conditional loops | Allowed and forbidden data, and two writers at once | The same answers as the baseline first, then the cost of reads and updates | Empty, missing, malformed and cut-off input |
| Protected data | Few copies. Imports and reports still need limits and logging | Shows which facts are sensitive and who needs them | A narrow copy can leave protected fields out. Every copy is one more thing to guard | Shows what leaves in each output. Access is still limited elsewhere |

- Judge them on the same input, the same result and the same promises. A gain that comes from dropping a check, an order or an access rule isn't a gain.
- With a tight budget, do only what the answers point to, in the one part that needs it.

What combines, and what clashes
- **Model, stream and layout combine.** The model says what a fact is. JSP turns a checked stream into those facts. A data-oriented copy speeds up one read of them. Only the model's own tables are the authority.
- **JSP and a direct loop are alternatives.** Both can give the same output. Try both at the first awkward boundary: an empty group, the last group, a file that was cut off. If the loop handles them, keep the loop.
- **Every fast copy depends on something:** a named authority, a mapping and an allowed age. Without them it turns into a second truth.
- **A fast layout clashes with one home for each fact,** because it copies and reorders fields. Let the copy be something that can be thrown away and rebuilt.
- **Another order in the output costs time or memory, whichever option leads.** Somebody has to hold the items and sort them, and nobody can hand out a finished group before its input is complete. To see it early, list the items of input and output without their groups. In the same order, only the group boundaries differ. In another order, plan a sort or a store in between.
- **An import and live writes meet at the commit.** Data that passed its check while staged can be wrong when it goes live, because a booking came in meanwhile. Check it again in the protected write that the live writers use.
- **A rule about what may be committed comes before a faster read.**

What would change the answer
- Before you settle, try the option that is ahead on the case that would break it. For facts: two clashing writes at the same moment, and an old record after a rule has changed. For streams: a file that was cut off, beside one with a confirmed empty group. For a layout: the use that hurts it most, such as constant changes, with the refresh included.
- Back to the plain way: the work shrinks to a short-lived import with stable identities, one owner and few rules. Or one checked operation already tells empty from missing, refuses conflicts and keeps the history that its readers need.
- Toward data modeling: names that were unique stop being unique, for example with a second site. Readers disagree about a word. A writer appears that goes around the checks.
- Toward JSP: the sender starts to nest or mix groups, the reader wants another order, or a late record can undo earlier work. An agreed ordered query, or a checked intermediate file, can take the need away again.
- Toward data-oriented design: the tuned query misses its target, and the new layout improves the whole operation, not only a small benchmark, with the same answers.
- Away from data-oriented design: other reads, more updates, a lagging copy or its upkeep eat the gain. Make sure that the authority can rebuild everything before you move any reader.

Then open
- `subjects/data.md` for the plain way.
- `cache/data/data_modeling.md` when the facts lead.
- `cache/storage/which_one_fits_choosing_a_database.md` when the question is where the data lives.
- `cache/data/data_oriented.md` when an access pattern leads.
- `cache/data/data_centered.md` when the streams lead.
- `cache/data/schema_evolution.md` when old and new programs overlap during a change.
- `cache/domain/which_one_fits_structuring_business_logic.md` when the rules are the hard part, more than the data. It weighs functional design, which is also in the `data` setting.
- `cache/data/structured_analysis.md` when the work is mostly data that moves through steps, and someone has to approve each rule on paper.
- `cache/domain/which_one_fits_modelling_a_crud_application.md` when the question is how much to model behind ordinary create, read, update and delete screens.
- `cache/communication/which_one_fits_integrating_parts_of_a_system.md` when "data-centered" meant a store that several parts share.
