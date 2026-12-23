# language_models: an AI model that does part of the work

For the architect. Open one of these, not all of them. While you work out a design, open each one that was chosen.

## First: which one fits?

When something is open that the plain way doesn't settle.

- `agent_onboarding/default/general/skills/cache/language_models/which_one_fits_call_workflow_or_agent.md` (4,630 tokens)
  - Give a language model no more of the work than it needs, and see what each step up costs.
  - Open it when: Somebody says "Put an AI in it", "Can't the AI do that?" or "An assistant should answer our customers."; or a drawing has several agents in it, and nobody has tried a single call yet; or a fixed row of calls to a model gets a new branch every week, or a case comes that has no way through it; or an agent works, but it's slow or expensive, or it takes the same steps every time.

## Then: how it's done

- `a_language_model_inside.md` (5,616 tokens): A language model inside: design version
  - Settle what the model may decide, what only code or a person decides, and what happens when it's wrong, slow or away.
  - Open it when: A part of the product asks a language model to read, sort, write or answer something; or the design says "A person checks it anyway."; or in the drawing, an arrow goes from the model straight to a refund, a message or a record; or somebody asks "What do we do when the AI is down?"; or customers' data would go to a provider, which is the company that runs the model.
- `answers_from_your_own_documents.md` (3,968 tokens): Answers from your own documents: design version
  - Decide how the software finds the text that an answer stands on, who may get which text, and what it says when nothing is there.
  - Open it when: The owner says "it should answer questions from our handbook", or from the contracts, the manuals, the old tickets; or people look through a pile of files for an hour, and want an answer in place of a list; or somebody says "the model reads a million tokens now, so just give it everything".
- `test_a_models_answers.md` (1,971 tokens): Test a model's answers: design version
  - Settle what "good enough" means when a language model's answers differ: which mistakes, how many, and which one never.
  - Open it when: The owner says "The answers have to be right", and a language model writes them; or you're about to write "95% correct" into the design, and nobody has said what the other 5% may look like; or somebody asks how many mistakes the model may make.
- `text_from_outside.md` (3,761 tokens): Text from outside that a model reads: design version
  - Design a model that reads mail, pages or files from strangers so that an instruction hidden in them can't do real harm.
  - Open it when: A language model will read something that a stranger can write: a mail, a web page, an uploaded file, a review; or "It should go through my inbox and answer for me."; or the only protection is a sentence that tells the model to ignore instructions in the text; or a model that reads such text gets a new tool, a new source or a memory.
- `what_it_remembers.md` (2,083 tokens): What a model remembers: design version
  - Decide what outlives a conversation, for whom, and who can see it, correct it and delete it.
  - Open it when: Somebody says "it should remember me", or "I already told it that last week"; or several people use one assistant, and what one of them says may turn up for another; or a piece of work waits for a person, and goes on days later.

## What only the developer has

`change_the_model`, `tools_for_a_model`.

The developer chooses among these. When a promise depends on one, name it in the design entry, with the promise it keeps. The developer then opens the skill for it.
