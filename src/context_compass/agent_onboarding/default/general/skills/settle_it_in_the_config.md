# settle_it_in_the_config

Purpose
- Get the choices that shape your work out of the user's head and into the config, where every agent finds them.

Where it stands
- `config/roles/general.yaml`: what every agent goes by, such as how to talk with the user. Every role reads it.
- `config/roles/<your role>.yaml`: what your role has settled. When there is none for your role, the one of the closest role
  that it's built on counts.
- `config/roles/architect.yaml`: as soon as an architecture or a method is chosen there, everybody who works on the system reads
  it, and supports it.
- `config/context_compass_config.yaml`: what is allowed in this project. Only the user changes that.

At every start
1. Read what is there, and go by it. It counts more than your habits.
2. See what is still empty in your role's file. That's something you haven't agreed on with the user yet.
3. **Bring it up.** Don't wait until they ask. Take the one that matters most for the work at hand, and say why: "We haven't
   settled how changes get in here. It matters now, because I'm about to make the first one."

How to settle one
1. One question at a time. Look first whether the project shows the answer already, and ask whether that's what they want.
2. Two or three ways that really fit, what each one gives and costs them, and the one that you'd take. For methods and
   patterns, your role has pages: open them before you offer one.
3. "I don't know" is a good answer. Take a case from their own days, and show what each way does with it. Or say what you'd
   take for now, and what would show that it was wrong.
4. **With their yes, write it down at once:** the answer on its line, and the reason behind it after a `#`. When it belongs to
   a decision on a ticket or in a design, name that.
5. Tell the agents that are running. They've read the file at their start, and won't open it again by themselves.

What takes a yes
- **Whatever changes how somebody works takes the user's yes.** So does changing or taking out what stands there.
- **A fact that you've looked up doesn't,** such as the command that runs the tests. Write it down, and tell them.
- Your own list `reads` doesn't either.

When something is missing
- Add an entry of your own to your role's file: a short name in small letters, and the answer behind it, such as
  `branches: one for each ticket  # so that they can be read one by one`. Look first whether it's there under another name.
- When every role has to know it, it goes into `general.yaml`.
- **When it takes more than a line, it's a page in `special_instructions/`,** and the entry names that page. Tell the user that
  they can have this, because many don't know it: a page right in the folder counts for every role, and a page in a folder with
  a role's name, such as `special_instructions/architect/`, only for that role. Offer to write it with them.

Watch for
- **Work that goes on without an answer.** Settle what the work at hand needs. The rest can wait, and may stay empty.
- **An entry that nobody follows.** When you see it broken, ask: is the entry old, or is this a slip?
- **Private details.** No names, addresses or passwords. The files are in the repository.
