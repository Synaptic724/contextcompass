# Pattern language: design version

Purpose
- Helps you design along linked decisions, so that the problem that one choice creates is settled while it can still shape the design.

Use it when
- Many decisions hang on each other, and one choice creates the next problem.
- The config, the design entry or the owner names a pattern language. Ask which kind they mean.
- The same kind of system gets built or extended again and again.
- Late surprises lead back to an early decision, or several features work around the same problem.
- You have to find out what else a change touches.

## Don't use it when

A pattern is a problem that keeps coming back in some setting, with the core of a solution. A pattern language links patterns, so that each choice leads to the next question. Patterns without the links are a catalog.

The plain way is to decide directly, with the same facts, the same people and the same checks. It can reach the same design. It is enough when:

- **There are a few independent decisions with known answers.**
- **You need one solution for one known problem.** Look that pattern up in a catalog, and use it.
- **The whole design fits on one page, and it rarely changes.**
- **Nobody with experience in the field can judge which force matters most.** A published language can't do that for you.

How much of it to take:

- **A short language for this project,** as soon as decisions clearly hang on each other. It costs little.
- **A shared language for several projects,** only when the same kind of system comes back and somebody will maintain it.

A rule from law or policy can be a pattern that every feature passes through. That doesn't replace the review that the law asks for. If the config locks this method and it fits badly here, say so once, with the reason. The owner decides.

## Ask first

| Question | What the answer points to |
| --- | --- |
| What do you mean by "pattern language"? | See the kinds below. Each one leads to a different design |
| What is this thing, in one sentence? | The entry pattern, the one that describes the whole project |
| Which facts switch a branch on or off? | The conditions on the links, such as "the parts run on separate machines" |
| When two needs conflict, which one wins? | If it is about a promise to people, the owner decides. If it is about structure, you do |
| Who does this work every day, and what goes wrong for them? | Forces that nobody else knows |
| Who can change a decision that the users object to? | If nobody can, sharing the words with users gives them no say. Name who decides each disputed point |
| Will this kind of system be built again, and who will look after the language? | A project language or a shared one |
| Does another method also set the order, such as ranked quality goals? | Decide which order leads |

What people mean by it:

| Kind | What they expect to see |
| --- | --- |
| A catalog | Named solutions where they fit. No path from one to the next |
| A language for one kind of system | A design that was reached along the links, with the branches that were left out and why |
| A tested sequence | One order of steps, tried on real cases, in which no later step undoes an earlier one |
| A language that users design with | Patterns that the people who live with the result chose and changed themselves |
| A language for how people work together | One change at a time, watched, and taken back when it makes things worse |

The rest of this skill is about the second kind.

## What it costs

| | With a pattern language | Deciding directly |
| --- | --- | --- |
| Later changes | Each part has its reason, so that a successor can change it without breaking that reason. A language that nobody keeps up to date misleads | Can be just as clean. The reasons stay in heads or in loose notes |
| Tests | Each problem that a pattern creates names a test | The same tests are possible. The problems may be found later |
| Rules for every feature | A rule such as "log every access" can be a pattern that every path passes through | The same rule. Nothing makes each feature meet it |
| Work | Writing, reviewing and maintaining patterns and links. Most of all for a shared language | Less at the start |
| People | Newcomers and users get words to argue with. They have to learn them | Less to learn, more to find out again |
| Time | Slower at the start when the language has to be written. Faster when a good one exists | Faster at the start |

It does nothing for speed or load by itself. A pattern can name the trade-off, but the number is a measurement.

Don't promise a better first answer. Promise the question at the right step, a known way of failing that can be tested, and a way back to the decision that caused a problem.

## How it shapes the parts

- **Each decision becomes part of the context of the next one.** So decide first what most other decisions hang on. The published order is only a default. Your order follows the point at which each problem shows up in your project.
- **A fork changes what comes after it.** Two designs can start with the same patterns and part ways at one choice. From there on, the same later question can need another answer.
- **A pattern fixes a relationship and leaves the form open.** "Checked and recorded in one step" can be a transaction, a constraint in the database or a single writer. Leave the form to the developer unless it is costly to undo.
- **Keep the patterns at the level of problems, not classes.** Then the code and the tests can still shape the inside.
- **One part can carry several patterns.** See rule 9.

**Each link asks you something.**

| Link | What it asks | What you do |
| --- | --- | --- |
| Necessary, perhaps under a condition | Your choice created this problem. How will you settle it? | Follow it when its condition holds. If nobody knows whether it holds, that is an open question. Something that you already have may settle the problem. Then write that down and go on |
| Optional | Is there a force left that is worth this cost? | Follow it only when somebody has confirmed that the force is there and worth the cost |
| Competing | Which of these fits this operation? | Choose one, and write down which and why. For another operation the other one may fit |
| Cooperating | Is the combination better than each one alone? | Combine them. A well-known combination has a name, but the name doesn't hold its open questions. List them |
| Feedback | Has a later finding broken an earlier premise? | Go back to that decision |
| Reference | Nothing. It is background | Nothing. It doesn't bind you |

**Links that come up often in software.** Read them as questions. Check each condition in your project.

| Once you choose | This comes next |
| --- | --- |
| Domain Object: the first division follows the areas of the business | Explicit Interface and Encapsulated Implementation, which belong together. Layers competes as the first division. It can still order the inside of one area |
| Explicit Interface, when the parts run on separate machines | Broker or Messaging, which compete. A Broker hides where the called code lives. With Messaging, an answer no longer comes back on the same call |
| Messaging, or anything else whose answer arrives by itself | Correlation Identifier: the answer carries the same value as the request |
| Correlation Identifier | Can this identifier have more than one open request? Then go back to where the request is taken in, and give each request its own number there (Content Enricher) |
| An answer that can't carry a number, such as a one-letter text message | Keep at most one open question for each address. Put what would overlap into one message, and say there what an answer does to each request in it. Send unclear answers to a person |
| Splitting one request into several | Aggregator, if the answers have to become one again. It needs three decisions: which answers belong together, when all of them are in, and how to combine them |
| Iterator, for a list that is read across a network | Batch Method competes. Together they make Batch Iterator. It leaves open what a position means when the list changes, how large a stride is, and what happens when one page fails |
| Window Per Task: one window for each job that people do | Few Panes Per Window and Standard Panes. Then Short Menus. Then Nouns and Verbs: first select a thing, then act on it |

## Rules

The developer has the same rules in the same words. After each one comes what it asks of you.

1. **The design names its language, the language's revision and the entry pattern.** Without them, nobody can tell which links guided the work.
2. **Each design move names the pattern it applies, and shows that the pattern's context holds here.** A pattern outside its context is a guess with a name. Write the fact that you checked, not "applies".
3. **Each move states its forces, and says which it settles and which it gives up.** Forces are the needs that pull against each other. They separate the right solution from a near miss. If you can't name what you gave up, you haven't found the forces yet.
4. **Every necessary link is followed, or closed with a written reason.** An open one is a problem that your design created and left for somebody else.
5. **Every pattern that was left out has its reason: its condition doesn't hold, a competing pattern was chosen, the problem doesn't arise, or it is an open question.** The reason also says what would bring the pattern back.
6. **A local pattern is written in the standard form and marked as local. A published pattern keeps its published name.** Readers have to see what has proved itself elsewhere, and what is your own idea. When you really change a published pattern, give it a new name and mention the old one.
7. **A later finding may reopen an earlier decision. The fix goes where the cause is, and the reopening is written down.** A design with no way back hides its mistakes under workarounds.
8. **The whole is checked, not only each move.** Every move can pass its own check, and the parts can still fail where two features meet.
9. **Patterns that share a reason share one element. A named pattern isn't a reason for a part of its own.** The condition is the shared reason. Don't cram unrelated jobs into one part.

**What may vary:** the headings of a written pattern, where the patterns come from, how the map is drawn, where the language is kept, the order of patterns that don't hang on each other, and how much say the users get.

## Steps

**Choose the language for this project**

1. Collect what covers the field: published patterns, and your own from earlier projects. Note which is which.
2. Choose the entry pattern. If no pattern describes the whole project, write one.
3. Follow the smaller patterns that it names. If you wrote the entry yourself, find them in its forces, one force at a time:
   - A force that the solution must settle gives a necessary link.
   - A force that is worth settling only at a cost gives an optional link.
   - If the force exists only under a certain fact, that fact is the condition of the link.
4. Do the same with each pattern that you take in. Take in a larger pattern only when the project can really change it.
5. Where a problem has no pattern, write one. Where a pattern almost fits, change it.
6. When you doubt a condition, don't guess. Leave the pattern out, and write down the question, who answers it and how.
7. Stop when nothing new comes in.

**Work through it, one pattern at a time**

1. Check that the pattern's context holds here.
2. Settle its forces with the people who own them.
3. Write down the decision, and what it gives up.
4. Read what it leaves open. That is the next question.

Patterns without a link between them can come in any order. If two patterns each seem to need the other one first, look for a premise that both rest on. Decide that one first.

**Go back when a later finding breaks an earlier decision**

1. Find the cause. It is often one step before the place where it shows. Code that has to guess is the typical sign.
2. Lay out the options: change the earlier decision, keep it and send the unclear cases to a person, or ask people to do something more.
3. When an option changes what people were promised, the owner decides.
4. Write down which decision was reopened, what reopened it, and what else had to change.

**Check the whole**

1. Walk one real case that crosses many decisions through the whole design.
2. Take one relationship away, on paper. If nothing breaks, or something simpler does its job, drop it or merge it.
3. Change one premise. Only the decisions that hang on it should move.

**Change it later**

1. Decide what is wrong:

| What is wrong | What to change |
| --- | --- |
| The code broke a pattern's rule | The code. The design and the language stay |
| A fact has changed, or a premise was wrong for this project | The design, with a new revision of its language. If the finding joins two patterns that had no link, add the link |
| Several projects fail at the same step | The shared language. The exception of one project stays in that project |

2. Name the pattern that the change touches. Follow its links downstream, and review each pattern that you reach. The trace knows only the links that somebody wrote down.
3. Ask whether the change needs a pattern that the language doesn't have.
4. Ask whether the change forces an earlier decision to be undone (the backtracking check). If that happens every time somebody follows this order, the order is wrong. If it happens once, through a fact of this project, write down the exception. A big change that leaves the early decisions standing is a good sign for your order.
5. Take a pattern out when its problem is gone, when something simpler does the job, or when it turned out not to work. Write down why. Keep the old revision with the records that were made under it.

**Read a system that has no design**

1. Start from what each part promises now.
2. Ask upward: which decision made this part necessary? Ask downward: what does it still leave open?
3. Write the answer as a possible route. The code shows what is there, and not why.
4. Take the gaps and the surprises to the owner, who says what was meant.

**Take in a new pattern that a developer hands you**

1. Ask for the cases. One of them should be a case in which it failed, or in which something simpler was enough.
2. Ask where else the problem could come up. If nowhere, it is a note in this design, and not a pattern.
3. Write it in the standard form, mark it as local, and say how sure you are.
4. Let the people who do the work read it. Ask them which force is missing. That makes the text better. Whether the design works needs its own proof.
5. Move it into a shared language only when several projects show the same lesson.

## What to write in the design

**For the whole system, in the HLD**

- The language's name, its revision and the entry pattern. One paragraph says what it covers, where it starts, and how its patterns work together.
- The pattern list: each pattern, local or published, what led to it, whether it was taken, and why.
- The map, to show the shape: one node for each pattern, and an arrow from the pattern that raises a problem to the one that settles it. The arrow carries the kind of link and its condition. A pattern that was left out carries its reason. In a flowchart, draw a necessary link as a solid arrow and an optional one as a dotted arrow. Join two that compete with a dotted line. Give a pattern that was left out a dashed border. The list and the map change together.
- The route: each step, its pattern, what was decided, and what it left open.
- What was reopened, by what, and who decided.
- Each open question, with a name and the way it will be answered.

**For one part, in its design entry**

- The patterns that it carries, and the facts that show that their context holds.
- What must stay true, such as "nothing else writes refunds".
- What settles each necessary link.
- Where the full text of each local pattern stands. The developer reads it before planning.

**Each local pattern, in the standard form**

| Part | What goes in | Example: returns in an online shop |
| --- | --- | --- |
| Name | A noun phrase for the key idea of the solution | Single Refund Desk |
| Context | When the problem comes up, and which patterns came before | The warehouse and the support team can both start a refund |
| Problem | What has to be settled, as a question | How do two requests in the same moment never refund one return twice? |
| Forces | What pulls in different directions. At least two | Two people act at once. Support has a customer waiting. A rule that is copied into two screens drifts apart. The team is small |
| Solution | An instruction that fixes the relationship | Every refund goes through one part. It checks and records in one step. Nothing else writes refunds |
| Resolution | Which forces it settles, and which it gives up | It settles the first, the third and the fourth. It settles the second as long as the step is quick. It gives up independence: both screens need this part to be up |
| Resulting context | The new questions that it creates | What does support say after a refusal? Which other features pay money back? |
| Related patterns | Other answers to the same problem, and patterns for the new questions | Refusal With a Next Step |
| Known uses | Where it worked, and where it didn't | None outside this shop. So it is a candidate |

A pattern isn't a decision. The pattern says how such a problem gets settled. The decision says what this system chose, on which facts, and what would reopen it. Write both down.

## What to look for in a plan

- **The pattern, and the facts in the code that show its context holds.** "The design says so" isn't a check.
- **The necessary links of this piece,** and what settles each one.
- **A test for the problem that the pattern creates,** not only for the solution.
- **What is already there.** A framework or a database may do the job. Ask whether the developer checked that it really does.
- **A new class for each pattern name.** Ask which of them share a reason.
- **A pattern that isn't on the list.** Add it with its reason, or drop it.
- **A route that goes around the relationship,** such as a script that writes by itself.
- **A guess or a special case downstream.** Ask which earlier decision makes it necessary.
- **An open number,** such as the size of a batch. Ask how it will be measured.
- **"It's the standard pattern" as the only reason.** Ask for the forces.

## Watch for

- **A copied story.** You know many worked examples by heart. Each step in them depended on something. Where that doesn't hold here, the step is a branch to leave out. A broker inside a single program is the classic sign.
- **Invented forces.** The packer who says "people put two returns into one box" knows something that no published pattern tells you. Ask the people who do the work. Don't fill the gap yourself.
- **Links misread.** When you read every link as necessary, the design gets bigger than its problems. When you read a necessary link as optional, its problem comes back as a defect.
- **Trust without evidence.** One use by the people who wrote the pattern shows that it can be built. Several uses in one team may only show that it was the easy choice. Independent uses under similar forces count most. A case where it failed shows where its context ends.
- **The right link with the wrong answer.** Your list can be complete, and a premise can still be false. Only a test with the awkward case finds that.
- **Shape taken for intent.** In code that already exists, a class that looks like a pattern doesn't show why it was built.
- **Two sets of words.** Keep pattern names for design moves, and the business's own words for the business.

## Example

A small online shop takes items back. Customers announce a return on the website or in a chat with support. The parcel arrives days later.

**The pattern list, revision 1**

| Pattern | Reached from | Taken? | Why |
| --- | --- | --- | --- |
| Returns for a Small Shop (local) | The entry | Yes | It describes the whole |
| Single Refund Desk (local) | The entry, necessary | Yes | The warehouse and support can both refund the same return |
| Refusal With a Next Step (local) | Single Refund Desk, necessary | Yes | Support has to tell the customer what to do now |
| Refund After Inspection (local) | The entry, necessary | Yes | The owner would rather refund late than refund broken items |
| Refund on Arrival (local) | Competes with Refund After Inspection | No | The competing pattern was chosen |
| Correlation Identifier (published) | The entry, necessary if the parcel arrives apart from its announcement | Yes | Each parcel has to find its return |
| Aggregator (published) | Correlation Identifier, optional if one return comes in several parcels | No | The problem doesn't arise: one parcel for each return |
| Broker (published) | The entry, necessary if the parts run on separate machines | No | The condition doesn't hold: it is one program |
| Refund Queue (local) | Single Refund Desk, optional if refunds are slow at peak times | No | Open question: nobody has measured it. The developer will |

**Going back.** First the warehouse matches a parcel to a return by the customer. Then a packer mentions a customer with two open returns, a lamp and a kettle. The lamp arrives, and the kettle gets refunded. A customer can have more than one open return, so the customer doesn't identify a return. The cause isn't in the warehouse. It is in the step before, where the return gets announced.

| Option | What changes for people | Decision |
| --- | --- | --- |
| Customers write a return number on the parcel | They forget it, and nobody knows whose parcel it is | No |
| Match by customer, and send unclear parcels to support | Nothing for customers. Support handles each unclear parcel | Kept as the fallback |
| The shop prints a label with the number of the return | Nobody can send something back unannounced any more | Yes. The owner decided, because it changes a promise |

Revision 2 changes the announcement, and the list says why.

**The whole.** Walk through a week in which the lamp comes back broken and the kettle is fine. The warehouse and support both open the kettle's return at the same moment. Expect a refusal with a next step for the lamp, one refund for the kettle, and a refusal for whoever asks second. Take the Single Refund Desk away on paper, and the kettle gets refunded twice. So it stays.

## Done when

- The design names the language, its revision and the entry pattern.
- Each pattern in it has a checked context, its forces, and what it gives up.
- No necessary link is open.
- Each pattern that was left out has one of the four reasons.
- One real case has been walked through the whole design.
- Each open question has a name beside it.
- No part exists only because a pattern has a name.

## Then open

- `subjects/patterns.md`: when you need one pattern, and no path between several.
- `cache/risk/attribute_driven.md`: when ranked quality goals should choose the patterns. Decide whether its order or the links come first.
- `cache/risk/risk_driven.md`: to follow the links only where the risk is.
- `cache/domain/domain_driven.md`: when the areas of the business and their words aren't clear yet.
- `cache/domain/responsibility_driven.md`: to give the roles in a pattern to parts, in detail.
- `cache/people/user_centered.md`: when users should supply and check the forces. Published forces aren't facts about your users.
- `cache/deployment/which_one_fits_modular_monolith_or_microservices.md`: when the first division of the system is still open.
- `cache/construction/test_driven.md`: when tests will shape the inside of the parts.
- `cache/describing/decision_records.md`: for one decision that people will ask about later.
- `cache/describing/design_models_and_patches.md`: when a change reopens the design.
