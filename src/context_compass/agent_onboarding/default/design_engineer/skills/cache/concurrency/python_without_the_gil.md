# Python without the GIL: docs version

Purpose
- Write down which parts several threads may use, and how, so that nobody finds out by trying.

Use it when
- A patch or a hand-over adds a thread, a thread pool or a lock, or changes the build of Python.

What to write down, and what shows that the code has left it
- **For each part that threads can reach:** one thread only, an object of its own for each thread, or one object for all of them. "Thread-safe" alone says too little. Left when a second thread calls a part that is for one.
- **Each guard:** the lock, the facts that it covers, and everything that goes through it. Left when a job writes past it, or when a method returns the real list and not a copy.
- **The order of the locks,** once, in `src_architecture`. Left when a step takes two of them the other way around, or a new lock isn't on the list.
- **What gets swapped as a whole, and never changed in place.** Left when somebody changes it in place.
- **The build,** under "Running It": the exact version, with or without the GIL, how to see that the GIL is really off, which packages aren't ready, and the way back. Left when the checks run on another build than the live system. Also when the log says "The global interpreter lock (GIL) has been enabled".
- **A comment such as "the GIL protects this" is an open finding.** Nothing in the code guards that value.
