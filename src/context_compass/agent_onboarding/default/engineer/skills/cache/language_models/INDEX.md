# language_models: an AI model that does part of the work

For the developer. Open one of these, not all of them.

## First: which one fits?

When something is open that the plain way doesn't settle.

- `agent_onboarding/default/general/skills/cache/language_models/which_one_fits_call_workflow_or_agent.md` (4,630 tokens)
  - Give a language model no more of the work than it needs, and see what each step up costs.
  - Open it when: Somebody says "Put an AI in it", "Can't the AI do that?" or "An assistant should answer our customers."; or a drawing has several agents in it, and nobody has tried a single call yet; or a fixed row of calls to a model gets a new branch every week, or a case comes that has no way through it; or an agent works, but it's slow or expensive, or it takes the same steps every time.

## Then: how it's done

- `a_language_model_inside.md` (8,560 tokens): A language model inside: coding version
  - Build the code around a call to a language model, so that nothing behind it has to trust the answer.
  - Open it when: You add or change a call to a language model, or the code that uses its answer; or the log says 200, and there's no answer in it. Or the JSON ends in the middle; or the same mail got two different answers, and both of them did something; or somebody asks what a call will cost before it's built; or anybody can edit the instructions for the model, and nobody knows which version gave an answer.
- `answers_from_your_own_documents.md` (5,847 tokens): Answers from your own documents: coding version
  - Build the search, the rights and the updates under an answer, and find out which half is wrong when the answer is.
  - Open it when: The answer is wrong or says "I don't know", and the right text is in the files; or somebody got an answer out of a file that they may not open, or out of one that was deleted last week; or you cut documents into pieces, fill an index for a model, or add a new kind of file; or you change the embedding model, which turns a text into numbers (a vector) for a search by meaning.
- `change_the_model.md` (3,463 tokens): Change the model: coding version
  - Move to another language model without a surprise: the same cases on both, every setting looked at, and a way back that works.
  - Open it when: "This model will be retired on January 14", or the provider names a successor; or a newer model is said to be better or cheaper, and somebody wants to switch; or the answers have changed since the first of the month, and nobody on the team changed anything; or a request that worked yesterday comes back with "model not found", or with an error about a setting.
- `test_a_models_answers.md` (6,100 tokens): Test a model's answers: coding version
  - Find out whether a language model's answers are good enough, and whether a change made them better or worse, although no two runs are the same.
  - Open it when: You changed the instructions, and somebody asks "Is it better now?"; or "It worked when I tried it", and nobody has tried more than five inputs; or a test of the model's answer passes and fails on the same commit; or a user shows you a bad answer, and it must not come back; or you're about to let one model grade another one.
- `text_from_outside.md` (5,193 tokens): Text from outside that a model reads: coding version
  - Build the code around a language model so that a planted instruction reaches nothing that matters, even when the model obeys it.
  - Open it when: Your code hands a model something that a stranger can write: a mail, a web page, an uploaded file, the result of a search; or a model's answer goes into a page, a query, a command, a file or a mail, just as it is; or "We told it to ignore instructions in the text", and nothing else stands in the way; or the model did something that nobody had asked for, after it had read a text.
- `tools_for_a_model.md` (4,901 tokens): Tools for a model: coding version
  - Give a model tools that it picks correctly, that survive a second call, and that can't do more than the person it works for.
  - Open it when: You write a function that a model may call, or a server for the Model Context Protocol (MCP); or the model takes the wrong tool, makes up an argument, or calls the same one again and again; or one result of a tool fills the whole request; or somebody wants to connect an MCP server that a stranger wrote.
- `what_it_remembers.md` (4,503 tokens): What a model remembers: coding version
  - Keep each request small, save outside of it what has to last, and go on after a stop without doing anything twice.
  - Open it when: In a long conversation, the assistant forgets what was agreed, and gets slower and more expensive with every turn; or after a long talk or run, the provider says that the prompt is too long; or a run died between two tool calls, or the person's yes comes two days later; or you build notes that a model writes about a person or its work.
