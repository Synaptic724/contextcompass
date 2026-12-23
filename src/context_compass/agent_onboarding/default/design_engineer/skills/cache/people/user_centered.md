# User-centered design: docs version

Purpose
- Keep what people can rely on visible in the documents, and notice when the code stops giving it to them.

Use it when
- A design entry or a design ticket names user-centered design
- A change touches what people see, hear or are told, or how they get back to it

What to write down, and what shows that the code has left it

| Write down | The code has left it when |
| --- | --- |
| Which record each shown value comes from: what holds now, or the result of one request | A heading about now is filled from an earlier request, a cached list or an old message |
| That done, refused and not known yet are told apart | The success message appears when the request is sent, or one word such as "confirmed" stands for two things |
| Every route to the outcome: devices, keyboard, assistive technology, the way back, staff | A route is gone, and nobody decided it |
| That selection and keyboard focus follow the item, not its row | They're kept as a row number, or a screen reader gets another order than the screen shows |
| Which part owns the current state and decides a change, for every channel | A channel keeps its own copy, or checks on its own |
| How far each test reaches | It stops at the last page, and never reads the saved record or what staff see |
| What was seen with real people, what is assumed, and what is still open | A document says that people understand it, because a test passes |

- Write which record and which decision a word belongs to: "where the parcel goes now", not "status".
- When the code breaks a promise, restore the promise: report it as a fault in the code. When somebody wants another promise, the architect changes the design first, with the owner.
- New words with the same meaning are ordinary upkeep. Dropping a route that people use alone changes a promise.
