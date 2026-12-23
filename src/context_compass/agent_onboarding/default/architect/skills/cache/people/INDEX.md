# people: whose outcome changes, and how anyone will know

For the architect. Open one of these, not all of them. While you work out a design, open each one that was chosen.

## First: which one fits?

When something is open that the plain way doesn't settle.

- `agent_onboarding/default/general/skills/cache/people/which_one_fits_discovering_user_needs.md` (6,599 tokens)
  - Pick the right first move when the team has to learn something about users before it changes a screen or a service.
  - Open it when: The team has to learn something about users before it can decide what to build, and it isn't clear how to find out; or people give up on a task, take routes that nobody planned, or keep asking staff for help; or nobody has settled what a person gets after a refusal, a conflict or a lost answer; or two people read the same rule differently; or the `people` setting is `open` or `choose`, and the owner wants to see the options.

## Then: how it's done

- `behavior_driven.md` (9,560 tokens): Behavior-driven development (BDD): design version
  - Settle what the software should do by showing the owner pairs of cases that differ in one fact, until every result is agreed.
  - Open it when: Two people who know the job can give different answers for the same action, and both sound right; or a rule has a limit, a deadline, a repeat, or something that can change in the meantime; or a wish hides its outcome behind a word such as "handles", "valid" or "rejects"; or a new rule meets an old one, and each is reasonable alone; or the rule will change after the release, and somebody will have to know why it was so; or the config locks it, or the owner asks for BDD, Gherkin, Specification by Example or acceptance tests before the code.
- `use_case_driven.md` (11,907 tokens): Use-case-driven design: design version
  - Work out every way that a goal can end, and let those endings decide which parts there are and what each one promises.
  - Open it when: A request looks like one step, but it can end in several ways that matter to different people or channels; or two people or two channels can go for the same thing at the same time; or a reply can get lost, and somebody then has to find out what happened to their request; or people use one word, such as "confirmed", for different effects; or several teams or an outside supplier need one stable view of the outcome; or who may see, do or refuse what has to be explained the same way across many paths; or the config locks it, or the owner asks for use cases, Use-Case 2.0 or UML use cases.
- `user_centered.md` (13,950 tokens): User-centered design: design version
  - Shape the design around what people have to get done, and let what they really do change it while that is still cheap.
  - Open it when: Nobody can show what people really do with the service, what stops them, or how they find out whether it worked; or people give up, take routes that nobody planned, or keep asking staff for help; or people get interrupted, use different devices, or depend on a keyboard, a screen reader, magnification or a phone call; or a request names a layout or a feature, and nobody can say which need it serves; or the result has to survive across screens, messages, staff and days; or the owner asks for user-centered or human-centered design by name, or the config locks it.
