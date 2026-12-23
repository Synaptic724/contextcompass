# Roles and rights: design version

Purpose
- Settle who may do what to which records, so that the owner can read it, change it and check it.

Use it when
- "Kim runs the north branch, and should see everything there except the wages."
- The roles multiply: "manager north", "manager south", "manager without prices".
- The owner wants to decide who may do what, without asking a developer.
- People share single things with each other, such as a folder or a plan.
- "The help desk has to see what the customer sees."

Don't use it when
- Everybody who is signed in may do the same, or sees only what is their own. Write that one sentence into the design, and you're done.
- It's about who somebody is, and how they get in: `cache/access/logins_and_sessions.md`.
- Customers mustn't see each other's data. That separation comes first, and roles work inside it: `cache/access/many_customers_in_one_system.md`.

Ask first
- "Who did what last week? Who must never do that?" Write whole sentences: who does what, to which records, and while what is true. "Admin" isn't an answer.
- "Who does it when that person is ill?" This shows which rights need an end date.
- "Who may give somebody a right? Who takes it away when they change jobs?"
- "What do you want to change yourself? What should nobody be able to change, not even you?"
- "Somebody loses a right at noon. When does it have to stop working?"
- "May everybody who can read the list also take it away as a file?"
- "Does anybody on your staff act for a customer? What must only the customer do?"

What it costs

Take the first way that can say all your sentences. Add the next one only for the sentences that it can't say.

| Way | A sentence that it can say | When it's too little |
| --- | --- | --- |
| **A fixed owner** (the plain way) | "Everybody sees their own orders" | Somebody else needs in: a stand-in, a boss, the help desk |
| **Roles** (RBAC), each with a reach | "The office refunds orders, in its own branch" | Role names carry places or customers, although the roles have a reach |
| **Rules about facts** (ABAC) | "Refunds up to 500, while the order is open" | Somebody has to know in advance who can see a certain record |
| **Relations** (ReBAC) | "Everybody with whom the folder was shared, and their teams" | Values decide, such as an amount or a date |

| | Fixed owner | Roles with a reach | Rules about facts | Relations |
| --- | --- | --- | --- | --- |
| Who keeps it up | Nobody | The owner: who has which role, where, and until when | A developer, and whoever keeps the facts right | Everybody who shares something |
| "Who may see this?" | The record says it | It can be read off | Each person has to be tried | It can be asked |
| A list or a total | One condition | One condition | One condition, when the facts are in the database | A join. With an engine outside, a step of its own |
| How it goes bad | Nobody can stand in | Rights pile up | Nobody understands the rules anymore | A share that everybody has forgotten |

- **They combine.** A role says what, its reach says where, and a fact says while what. A relation is often where the reach comes from.
- **A table of your own is enough for relations** while few things lie inside others. An engine such as OpenFGA or SpiceDB pays when sharing goes through several levels, or when several programs need the same answer. It's a second store, and every change of the data has to reach it.
- Engines for rules, such as Cedar or Open Policy Agent, aren't the place where the facts live. They get them with every question. Open Policy Agent can also keep a copy, and then it decides by that copy, which can be minutes old.

How it shapes the parts
- One rule, kept in one place, answers two questions: may this person do this to this record, and to which records may they do it? The part that owns the data asks it every time.
- A job, a service or an AI agent that works for somebody has that person's rights, and no more.
- What can be allowed is fixed in the software, because the code has to know it. Who is allowed is data:

| Fixed in the software | The owner may change |
| --- | --- |
| The list of rights, each with a sentence that says what it opens | Which role holds which right |
| What nobody may do, such as changing a printed report | New roles, each made from a fixed one by adding to it |
| Which two steps take two people. Whoever asks for a payment doesn't approve it | Who has which role, where, and until when |
| That somebody can always give rights | |

- The owner gets three pages. For a person: what they may do, and through which role. For a record: everybody who may see it. For a right: everybody who has it. Each change says who made it, and when.

Rules

The developer works by the same rules in the same words.

1. **Ask for a right, never for a role.** Roles change with the business. The right stays.
2. **One rule decides about one record and about a whole list.** A list, a total, a search and an export then show what the single page would show. Give the export a right of its own when taking the data away is worse than looking at it.
3. **Rights only add up.** A second role never takes anything away. What nobody may do stands beside the roles, and no role lifts it.
4. **Nobody gives what they don't have, and the last one who can give rights can't lose that.** Two people should have it, because one of them can fall ill.
5. **A right that's taken away is gone at once, also in open sessions, stored answers, running jobs and links.** Where that can't be done, the design says how long it takes, and the owner agrees. What was read until then stays read.
6. **Whoever acts for somebody else stays visible as themselves.** Otherwise the log says that the customer did it.
7. **A new right is in no role until the owner puts it in.** No role holds "everything", because that also covers what is built next year.

When staff act for a customer

| Settle | A start |
| --- | --- |
| What they can do | Look. Every action beyond that is on a list |
| What only the customer does | Everything that asks for a fresh sign-in, such as the password, the mail address, the second factor and keys. Also giving rights. And from there, nobody acts for a third person or for an administrator |
| What is recorded | Both names, the reason, the beginning and the end, and each action, whichever way it came in |
| When it ends | By itself, after 30 to 60 minutes. What they started ends with it |
| Who hears of it | The customer, by mail or in a log that they can read. For private data, the customer says yes first |

What a law or a contract says about looking at a customer's data isn't covered here. Ask the owner.

Steps
1. Write the sentences with the owner. Then take the first way that can say all of them.
2. Make the table: rights down, roles across, and in each cell a reach or "no". Read the "no" cells aloud. When one of them isn't kept, nobody complains, so nobody notices.
3. Go through everything that shows more than one record: list, search, total, export, report, mail.
4. Settle how long a right may go on working after it was taken away.
5. Settle who gives rights, who takes them, and who compares all of them with the table again. That's due whenever somebody leaves or changes jobs.

What to write in the design
- In the SDD of the part that keeps the rights, or in the HLD: the table, what nobody may do, who gives and takes, the delay, and how staff act for customers. At a school:

| Right | Teacher | Office | Head |
| --- | --- | --- | --- |
| Read grades | Own pupils | All | All |
| Change grades, until the report is printed | Own pupils | No | All |
| Export grades | No | No | All |
| Give roles | No | No | All, except their own |

- In the design entry: "Nobody sees in a list what they couldn't open", and "A right that was taken away stops within <time>".

What to look for in a plan
- A role name in a condition.
- A list that's read first and filtered afterward. Its pages come out half empty, and its total gives away what is hidden.
- A way in that the plan doesn't name, such as a search, a report or a job.
- A right that's kept in a session, a token or a stored answer, and no word about when it ends.
- A new right that old roles get without a word.
- One account that the whole help desk shares.
- Tests only for what is allowed. Every cell of the table gets one, also each "no".

Watch for
- "Admin" as a role for daily work.
- A role for one person. That's a name, and not a job.
- Groups that come from the sign-in service. A change there can arrive late. As of December 2026, Microsoft Entra names 60 to 90 minutes for a token, and up to a day for a changed group. Have a developer look it up for the service that you use, under "token lifetime".
- Another way of deciding while people already work with the first. Let both run side by side, compare what they say, and switch when nothing differs anymore.

Example

A language school with two branches wants "teachers see their pupils, and the office sees everybody". The sentences bring out more. Each office only looks after its own branch, so "office" is one role with a reach, and not two roles. A stand-in gets the pupils of one class until Friday. Grades can change until the report is printed, and that holds for the head too. Parents see their own child, which is a relation that the school keeps anyway. And the front page said "412 pupils" to a teacher who has 30. Now it says 30.

Done when
- The owner has read the table, also the "no" cells, and has said who gives rights and how fast one ends.
- Every sentence stands in the table, or is a rule beside it.
- A developer can turn each cell into a test without asking.

Then open
- `subjects/security.md` for where a check belongs, and what happens when the proof is unclear
- `cache/access/many_customers_in_one_system.md` when companies that mustn't see each other share the system
- `cache/access/logins_and_sessions.md` for how an open session ends
- `cache/risk/outside_rules.md` when a law or a certifier asks for two people
- `cache/language_models/answers_from_your_own_documents.md` when a model answers from files that not everybody may read
- `subjects/record_a_decision.md` when the owner has picked a way
