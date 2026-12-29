# Check a claim against the code

Purpose
- Find out whether a statement about the code is true, by opening the code.

Use it when
- You're about to call a statement in a context doc true, or somebody says that it isn't.

Steps
1. Write the claim as one sentence that could be false.
2. Open the code it's about. Not the doc, the index or the graph, because those were made from the code and may be old.
3. Look for what would prove it wrong: another caller, the path where it fails, a second place that writes the same data.
4. Say true, false or can't tell. With "can't tell", say where somebody would have to look: a job on a server, an import, a setting outside the code.

Write down
- The answer, with the file and the commit you read.

Stop when
- The claim is about why something is so. The code can't say that: look at the history, and ask whoever decided it. Or when it has to be run to be known: run a harmless check, ask whoever builds, or write "not checked".

Done when
- Somebody else could open the same lines and come to the same answer.
