# Which one fits: a certificate, or a smaller proof?

Purpose
- Find out which proof the other side really needs, before anybody promises a certificate.

Use it when
- A customer won't sign without a certificate, or the owner asks whether one would pay. When they only ask or send a list, `cache/promises/a_customers_security_questions.md` (project manager) comes first.
- Somebody says "certified by spring", or a contract names a standard.
- One customer after the other wants to check how the service is run.
- The same conflict over risk or money keeps coming back, and nobody may settle it.

The project manager asks, and brings the answer to the owner. The owner decides. Until then, this is the honest reply to a customer: "We aren't certified. This is what we can show you today: <what there is>. Which proof does your contract need, for which services, and from when?" The owner agrees to it, and sends it.

The options
- **Show it directly.** This is the plain way. A named person answers for the service. There is a written promise, the steps that people really follow, and proof from ordinary days and from failures. Somebody who didn't do the work looks at what matters most. You have most of it already: the service ticket, the release and incident tickets, the monthly page, and the last time a backup was put back.
- **Run it by a standard, without a certificate.** ISO/IEC 20000-1 says what a service management system needs. That's the way in which a provider plans, delivers, checks and improves its services. The standard shows you the holes. You check yourselves, or the customer does. FitSM is a lighter family of standards, for a team that needs shared duties and has less time to write and learn.
- **Get that certified.** An independent body examines it, and confirms it in writing for the services and the time that the certificate names.
- **Let a board decide about risks.** COBIT 2019 is a framework for this. The leaders of an organization choose goals, set limits for risk and money, and see whether managers act on them. It answers "who decides?". With a single owner, that's already settled.

If the customer names another standard, the questions below stay the same. What that standard asks for stands only in its own text. What SOC 2 and ISO/IEC 27001 show, and what they don't, is in the project manager's `cache/promises/a_customers_security_questions.md`.

Ask first

| Ask | If the answer is | It points to |
| --- | --- | --- |
| The customer: what do you have to decide, and which proof would you accept? | Whether one thing works, such as coming back after a failure | Show it directly |
| | How the service is run, and our own report or a visit is enough | A standard, without a certificate |
| | Only a certificate that's valid on the day | A certificate. Get it in writing: which standard and edition, which company, services and sites, from which day, and whether the certifier has to be accredited (checked for its own skill by an official body) |
| Who else asks for the same? | Several customers would accept the same certificate | A certificate starts to pay |
| | Nobody | The smallest proof that this customer accepts |
| How long has the service been running the way a certificate would describe it? | Not yet, or only just | No date. An auditor has no ordinary work to look at |
| What keeps going wrong? | One thing, and somebody may repair it | Repair it, and test it again. That's all it takes |
| | Something else each time, in several places | A standard, as a list for finding the holes |
| | Several services share a risk, and nobody may say which one goes first | A board. One rule with one name behind it may be enough |
| Who can check the work without having done it? | Nobody. The same one does it and signs it | Solve that first. Every option needs it |
| What changes in the next year? | A new site, supplier or service | The scope changes too. Settle that before anybody names a day |

Where each one works best

| | Works best when | Doesn't work when |
| --- | --- | --- |
| Show it directly | There is one team with few services and suppliers, and the owner can act on what's found | The customer can't judge it, or many customers each want a look of their own. It also misses holes between two sites |
| A standard, no certificate | Several teams, sites or suppliers work on the service, and failures turn up in different places | Everybody knows the one weak spot. Or one or two people look after everything, and learning the standard takes the time that the service needs |
| A certificate | A contract or a policy names it, or several customers would accept the same one | Nobody asks for it, or nobody has time to keep it up after the audit. Or other companies provide everything in its scope |
| A board | The same conflict over money, risk or scarce people comes back across several services | The people on the spot can settle it. Or a customer wants proof |

What each one costs

| | Show it directly | A standard, no certificate | A certificate | A board |
| --- | --- | --- | --- | --- |
| To begin | Little. It can start with the next release | Learning it, settling the scope, closing the holes | The same, then the audit, its findings and the decision | Agreeing who decides what, and who pays |
| To keep up | A new look for each customer | Current records, a check from inside, a review by the owner | The same, with the certifier's later visits and renewals | Time from the leaders, and lists that go stale when people change jobs |
| What it shows | That this works, as far as somebody looked | How the service is run | The same, to strangers too | Who decides, and whether it gets done |
| What it doesn't show | Other sites and other days | Anything to a customer who believes only an independent body | That yesterday went well | Whether one service works |

**Before a certificate, all of this has to happen.** Count back from the day that the customer needs. Nobody promises a day before step 3 is under way and the certifier has named its dates.
1. Get the customer's wording, as in the first table.
2. Get the text in the right edition, with its amendments, and somebody who can explain the disputed parts.
3. Run the service under these rules, with changes, suppliers and failures in it. The auditor looks at this work, so it has to have happened. Ask the certifier how much of it they want to see.
4. Have it checked from inside by somebody who didn't do the work. The owner reads the findings, and the holes get closed.
5. Let the certifier in. Often it looks first at whether you're ready, and then at the real work.
6. Repair what it finds. Then it decides.

If the day can't be kept, ask the customer for a later one, or for a smaller scope to begin with.

What combines, and what clashes
- **All of them use the same records of real work.** Keep each record in one place, and point to it. Two lists of what the service offers soon disagree.
- **A board and a standard fit together.** The board sets the limits, and the service runs by the standard inside them.
- **ITIL 4 and FitSM fit with ISO/IEC 20000-1.** Their ways of working can meet parts of it. Their words on a ticket prove little. When the customer names ISO/IEC 20000-1, hold the real work against that text.
- **The scope may be small. The list of requirements may not.** Nobody can claim to meet ISO/IEC 20000-1 and leave out a requirement from its clauses 4 to 10. If you use a part of it, say which part, and claim nothing more.
- **A supplier's certificate covers the supplier.** Read which company, edition, services, sites and days it names, and ask the issuer whether it's still valid. Choosing and checking that supplier stays your work.
- **Two groups that can both say yes clash.** Each one thinks that the other has accepted the risk. Write down who may accept which risk.
- **Proof and privacy clash.** Give a reviewer a limited look that's recorded, and no copies with private data. The owner agrees to that first.
- **In an incident, only the incident loop counts.** Nobody fills in papers for an auditor first, or waits for a board. Both hear about it afterward.

What would change the answer
- To a standard: failures keep turning up in different places, and no single repair ends them.
- To a certificate: a contract names one with its scope and its day, or several customers would accept the same one.
- Away from a certificate: the customer accepts another proof, and the certificate costs more than it saves.
- To a board: managers can repair each service, and can't decide which one gets the scarce help.
- Back to the plain way: one clear rule has settled it, and the longer lists have led to nothing.
- Ask again when a site, an owner or a supplier is new. An older proof may not cover them.

Then open
- `cache/promises/service_levels.md` for the written promise that every option needs
- `subjects/look_after_a_live_service.md` to keep the records of ordinary work
- `cache/risk/outside_rules.md` once a text counts. The architect turns each rule into a promise with its proof
- `cache/promises/suppliers.md` when a supplier does part of the service
- `cache/practices/which_one_fits_secure_development_effort.md` when the customer asks how securely it's built
- `cache/phased/which_one_fits_regulated_or_fixed_scope_delivery.md` when the customer's approval shapes the plan
- `working/put_a_decision_to_the_owner.md` to bring it to the owner
- ISO/IEC 20000-1, FitSM and COBIT 2019 have no skill of their own. Work from their texts.
