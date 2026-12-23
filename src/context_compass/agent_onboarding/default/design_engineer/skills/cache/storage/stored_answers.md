# Stored answers (caching): docs version

Purpose
- Keep a true list of what is stored for a while, and notice when an answer can get older than the design allows.

Use it when
- A design entry or a design ticket names stored answers, a cache or a network of copies (CDN).
- A patch adds one. A library, a header or a proxy's setting is enough.

What to write down, and what shows that the code has left it
- **Each stored answer:** where it's kept, what makes up the question, how long it stays, what clears it, and which part answers for it.
- **Every way in that changes the data behind it,** and whether it clears the answer. An import often doesn't.
- **The ages along the whole way,** added up, beside the promise of the design.
- **In "Running It":** how to clear one answer, whose yes that takes, and what happens when all of them are gone.
- The code has left the design when:
  - something is kept that isn't on the list, such as an `lru_cache` or a `Cache-Control` header
  - the question leaves out what changes the answer, such as the customer
  - an answer has no end, or a later one than the design allows
  - a decision reads a stored answer
  - an outage shows up as "there is none"
