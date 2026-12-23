# Site reliability engineering (SRE): design version

Purpose
- Find the few targets that are worth holding a feature for.

Use it when
- The owner says "SRE", "SLO" or "error budget".
- The project manager needs a target, or the count stayed clean while people had a failure.

What changes for you
- **Few targets, each below 100%, and taken from what people need.** For a small service, one to three are enough. List what people come for, such as ordering and getting the confirmation. Ask: "If this fails, who notices, and how soon?" What nobody notices needs a count the most.
- `cache/promises/service_levels.md` shows how to find the number. Write down its reason, and what people can still do when the service fails.
- **Count what people get, and write down what the count can't see.** First say what they should get, then how it's counted, then the gap in one sentence. Give the gap to somebody, or an outage hides in it.
- What must never happen gets no target. Each case is an incident.
- A new target or a new way of counting is a design change, with a version and a day.
- A supplier that a target rests on has to keep at least the same number. Otherwise, the design needs a way around it.
- Before something new goes live, ask: What do people do with it that has to be counted? Which supplier does it rest on? What must never happen?
- In a plan, check three things. The count starts from what was due, a missing record stays in it as unknown, and a bad day that people remember shows up.
