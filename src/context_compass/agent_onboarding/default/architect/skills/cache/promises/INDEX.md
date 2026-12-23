# promises: what people may count on, and what follows when it falls short

For the architect. Open one of these, not all of them. While you work out a design, open each one that was chosen.

## First: which one fits?

When something is open that the plain way doesn't settle.

- `agent_onboarding/default/general/skills/cache/promises/which_one_fits_certification.md` (4,330 tokens)
  - Find out which proof the other side really needs, before anybody promises a certificate.
  - Open it when: A customer won't sign without a certificate, or the owner asks whether one would pay. When they only ask or send a list, `cache/promises/a_customers_security_questions.md` (project manager) comes first; or somebody says "certified by spring", or a contract names a standard; or one customer after the other wants to check how the service is run; or the same conflict over risk or money keeps coming back, and nobody may settle it.
- `agent_onboarding/default/general/skills/cache/promises/which_one_fits_slas_and_slos.md` (3,969 tokens)
  - Decide whether to promise a number to a customer, keep one of your own, do both, or look at each case, and what follows a miss.
  - Open it when: A customer wants a number in writing: "Up 99.9% of the time. Can we sign that?"; or "We've had three bad weeks. Do we still release on Thursday?"; or people are about to depend on the software, and nobody has said what they may expect; or there is a number, and nobody can say what happens when it's missed.

## Then: how it's done

- `a_customers_security_questions.md` (665 tokens): A customer's security questions: design version
  - Say what the design really promises a customer, and notice when a change would make an answer wrong.
  - Open it when: The project manager brings you a customer's questions about the design: who can see what, where data goes, what gets deleted; or you're about to change something that a customer has an answer about.
- `service_levels.md` (4,795 tokens): Service levels: design version
  - Find a promise about the running service that the design, the suppliers and the hours of help can keep, and a stricter target that warns the team first.
  - Open it when: A customer wants a number in writing, such as "up 99.9% of the time"; or the first go-live is planned, and nobody has said what people may expect; or the promised numbers are kept, and people still complain; or a new offer, a new supplier, other hours or a new kind of user touches a promise that is in force.
- `suppliers.md` (3,302 tokens): Suppliers: design version
  - Find out what another company really promises, and design for what it doesn't.
  - Open it when: A promise of yours rests on another company, such as the one that hosts the software, takes the payments or sends the messages; or the owner is about to accept a company's terms. The standard terms of a web service count too; or a company announces a change, or your own promise changes; or a company kept its terms, and your users still got nothing.
