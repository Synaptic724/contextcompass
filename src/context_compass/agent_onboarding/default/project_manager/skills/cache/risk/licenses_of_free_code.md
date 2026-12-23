# Licenses of free code: planning version

Purpose
- Bring each question about a license to the owner while another package can still be chosen.

Use it when
- A customer, a buyer or an investor asks which free software is in the product.
- What only your own people have used is about to go to others, or its code gets published.
- A developer brings a package without a license, or with a strange one.

Don't use it when
- It's about a contract with a company: `cache/promises/suppliers.md`.

Ask first
- The owner: "Who gets it: only your own people, customers who install it, or visitors of a website?" Most duties begin when a copy goes out. A web page sends one to every visitor.
- The owner: "Which licenses do you agree to once and for all?" The developer brings the usual ones, each with what it asks for. Every other one comes back as a question.
- The owner: "Which lawyer do you ask?" What a license means in a certain case is a question of law. No agent answers it.

The rules that make it what it is
1. **The team finds the facts, and the owner decides.** The facts are the license, the version, what you do with the code, and what goes out to whom.
2. **The answer changes with the use.** Ask again before it goes to others, gets sold or gets published.
3. **Before it's built in, a "no" costs nothing.** Afterward, somebody has to take it out again.

How to run it with this team
- **Plan.** One small piece before the first version goes out: the list, the texts that have to go along, and the open questions.
- **Look.** A license can change with a small update. So the check runs at every build, and not once.
- **When somebody asks for the list,** it's made from the exact version that they have. Where nothing is settled, it says so. The owner sends it.

Watch for
- "It's free, so we can use it." Pictures and fonts have licenses too, and some tools are free only for small companies.
- "We don't use any." Every build brings along packages that nobody chose.
- "The AI wrote it, so it's ours." It can repeat somebody's code, and whether you hold any rights in it is a question for the lawyer.

Done when
- Each part of the build has a license that the owner has agreed to, or a question with a name and a day.

Then open
- `cache/promises/a_customers_security_questions.md` when the list is one of many questions.
- `cache/existing/which_one_fits_make_buy_or_reuse.md` when another package is needed.
- `working/put_a_decision_to_the_owner.md` for a license that isn't on the agreed list.
