# Python without the GIL: design version

Purpose
- Settle which part owns which value, and what callers in several threads may count on, before threads really run at the same time.

Use it when
- Somebody proposes Python without the GIL ("3.14t", "free-threaded", "no GIL"), because it should get faster.
- Several threads call the same part, and its design entry doesn't say whether they may.

What changes for you
- **It's a choice for the whole process.** One package that isn't ready switches the GIL on again for every part. As of December 2026, that build is supported, and not the default. Put the choice into the HLD, with the measured gain and the way back to the normal build.
- **It pays only where parts compute much in Python, side by side.** It does nothing for waiting. The plain way is the normal build, with processes for the heavy work. Ask a developer for both times.
- **Each value that changes has one part that owns it.** When a rule needs facts from two parts, give one of them the whole step. Otherwise the step takes two locks, and can hang.
- **Each entry says one of three things:** one thread only, an object of its own for each thread, or one object for all of them.
- **Promise whole steps:** "Booking decides and books in one step", and not "ask first, then book".
- **What's read all the time and seldom changes** is handed out as a finished picture that nobody changes. Say how old it may be.
- **What mustn't go down together runs in separate processes.** A crash ends all threads of its process.
- **In a plan,** look for the owner of each shared value, one order when a step takes two locks, and tests on both builds. "The GIL protects it" isn't an answer on either one.
