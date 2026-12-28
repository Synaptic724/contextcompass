# Stored answers (caching): coding version

Purpose
- Use an answer again, without anybody getting one that's too old or somebody else's, and without a crash when the store is empty.

Use it when
- You're about to write `@lru_cache`, `redis.get` or `Cache-Control`.
- "I've changed the price, and the old one still shows."
- Somebody saw a page that belongs to another person.
- After each release or restart it's slow for minutes, or the database goes down.
- People get the new version only after they press reload.

## Don't use it when
- Somebody sees another person's data right now. That's an incident (`team_onboarding/default/software_development/general/team/incident_loop.md`). Come back for the repair.
- Nobody has measured what's slow (`subjects/make_it_faster.md`). A missing index is the smaller repair.
- Nearly every question is a different one. Hardly anything gets found again, and each request takes one step more.
- The design doesn't say how old the answer may be. Ask the architect. It changes what people see.

## Where to keep it
Take the first one that's enough:

| Place | Good for | What comes with it |
| --- | --- | --- |
| The program's memory | Small things that everybody asks for, such as a price list | Every copy of the program has its own. Two requests can get two answers, clearing reaches one copy, and each start begins empty |
| A shared store (Redis, Valkey, Memcached) | One answer for all copies of the program, also across a release | One more system that can be down |
| A network of copies (CDN, such as Cloudflare or CloudFront) | Files, and pages that are the same for everybody | Its defaults decide what is kept, and what counts as the same question |
| The browser, or the device | Files that never change. Reading without a connection, with the age shown | Nobody can take it back. When people also change something there: `cache/data/copies_that_meet_again.md` |

The ages add up. 60 seconds in the program and 60 in the browser can be two minutes.

## What it looks like in code
In the memory of one program, safe with several threads:

```python
import random
import threading
import time
from typing import Callable, Dict, Optional

class SourceDown(Exception): ...  # it didn't answer. That's not the same as "there is none"

class Place:
    def __init__(self) -> None:
        self.lock, self.good_until, self.usable_until = threading.Lock(), float("-inf"), float("-inf")
        self.answer: Optional[str] = None  # None is an answer too: there is none

class StoredPrices:
    GOOD, GOOD_NONE, AT_MOST, SIZE = 60.0, 5.0, 600.0, 10_000  # three times in seconds, and the number of places
    def __init__(self, look_up: Callable[[str], Optional[str]], clock: Callable[[], float] = time.monotonic) -> None:
        self._look_up, self._clock, self._guard = look_up, clock, threading.Lock()
        self._places: Dict[str, Place] = {}

    def forget(self, question: str) -> None:
        with self._guard:  # a lookup that's still running has the old place, so nobody finds its answer
            self._places.pop(question, None)

    def get(self, question: str) -> Optional[str]:
        with self._guard:
            place = self._places.setdefault(question, Place())
            if len(self._places) > self.SIZE:
                self._places.pop(next(iter(self._places)))  # the oldest one goes
        with place.lock:  # one looks it up, and the others wait for that answer
            asked_at = self._clock()  # the age counts from before the lookup
            if asked_at >= place.good_until:
                try:
                    place.answer = self._look_up(question)
                    none = place.answer is None
                    place.good_until = asked_at + (self.GOOD_NONE if none else self.GOOD) * random.uniform(0.8, 1.0)
                    place.usable_until = asked_at + (self.GOOD_NONE if none else self.AT_MOST)
                except SourceDown:
                    place.good_until = self._clock() + 1.0  # those who wait don't all try again, one after the other
            if asked_at >= place.usable_until:
                raise SourceDown(question)  # and never "there is none"
            return place.answer
```

Give the lookup a time limit, because the others wait for it. `functools.lru_cache` has no end in time, `functools.cache` has no limit at all, and both can run the function twice when two threads ask at once.

## In a shared store
This goes wrong although everybody keeps the right order:

| Reader | Writer |
| --- | --- |
| Finds nothing, and reads 10.00 from the database | |
| | Saves 12.00, and clears the store |
| Stores 10.00 | |

Now 10.00 stays until its time is up. Let the store refuse it:

1. Nothing is there: `SET price:cup <mark> NX PX 10000`. The mark is `mark:` and a random value, so that nobody takes it for a price. It lasts longer than a lookup may take. If the command works, the lookup is yours. If not, somebody else has it: wait a moment, and read again.
2. Look it up in the main database, and not in a copy that lags behind.
3. `SET price:cup 10.00 IFEQ <mark> PX 60000`. This stores only while your mark is still there.
4. Whoever changes the price saves first, and then runs `DEL price:cup`. That takes the mark away too.

- `IFEQ` needs Redis 8.4 or Valkey 8.1. Before that, a script does it. In Memcached, it's a compare-and-swap (`cas`).
- When the version of the data is cheap to read, put it into the question: `price:cup:v12`. Then nothing has to be cleared.

## What a browser and a network of copies may do

| The answer | Send as `Cache-Control` |
| --- | --- |
| A file whose name changes with its content, such as `app.7f3a.js` | `public, max-age=31536000, immutable` |
| The page that names these files | `no-cache`, and an `ETag` beside it |
| Anything that depends on who asks | `private, no-cache` |
| What must not lie around, such as health or payment details | `no-store` |
| The same for everybody, and a little old is fine | `max-age=60, stale-while-revalidate=30`. That can be 90 seconds. By the standard, `s-maxage` beside it switches the second part off |

- **`no-cache` means "ask before you use it".** It may be kept. `no-store` means "don't keep it", and leaves alone what is kept already.
- **Say something for every answer.** Otherwise, they may keep it and guess how long. That goes for a 404 and a permanent redirect (301) too.
- **A cookie doesn't make an answer private.** Say `private`. Without it, people who ask at the same moment can get one answer together, even with `no-cache`. And with `public`, `s-maxage` or `must-revalidate`, others can get the answer to a request that carried a sign-in (`Authorization`).
- **The network's own settings can overrule the header, even `private` and `no-store`.** CloudFront keeps every answer for at least its minimum time. In its ready-made `CachingOptimized`, that's one second, with the same answer for everybody. Cloudflare can be told to ignore the header. So pages that depend on who asks need a rule there that stores nothing.
- **What counts as the same question is a setting.** As of December 2026, CloudFront leaves out everything behind the question mark by default, and Cloudflare ignores `Vary: Accept-Language`. Put the language into the path, or set it up and try it.
- **An address that doesn't exist gets a 404.** If `/account/x.jpg` shows the account page, a network of copies can keep it because of its ending, and give it to anybody.
- **The Back button shows a page from memory, without asking.** In Chrome, that goes for `no-store` too, for three minutes at most, or until a cookie changes. So send `Clear-Site-Data: "cache"` with the sign-out, and load again when `pageshow` says `persisted`.

## Rules
The architect has the first five in the same words.

| Rule | Why | What breaks without it |
| --- | --- | --- |
| **Whatever decides asks the source.** | A stored answer was right once | The last seat is sold twice |
| **The question holds everything that changes the answer:** who asks, for which customer, in which language. | The store knows only the question | Kim sees Lee's orders |
| **Every stored answer has an end,** also when a change clears it. | Somebody forgets a change, or crashes before the clearing | An import that clears nothing, and a price that stays for weeks |
| **"There is none" and "nobody knows" are two answers.** | The first may be stored, for a shorter time. The second is only remembered as a failure, for a moment, so that not everybody asks again | An outage shows "no orders". Or everybody goes on asking a source that's down |
| **It works with an empty store, only slower.** Limit how many may go to the source at once | Without the store, the full load arrives there | The cache restarts, and the database goes down |
| **Save first, then clear.** Don't write the new value into the store | The other way around, somebody fetches the old state in between. And two new values can arrive in the wrong order | It's old again at once |
| **One looks it up.** The others wait, or get the old answer | When a popular answer runs out, all of them ask | A wave each time |
| **Spread the ends** with a random part | What came together runs out together | It's slow every full hour |
| **Old and new programs share the store during a release.** When the form changes, give it a number in the question | Each of them reads what the other one wrote | Error pages. With a new number, the store is empty on that day |
| **Store text and numbers, and no live objects.** | Reading a `pickle` runs what's in it | Whoever writes into the store runs code in your program |
| **The store has a size, and a rule for what goes when it's full.** | Redis and Valkey have no limit by default. With a limit alone, they refuse new values once it's reached | It's killed at night, or takes nothing new |

- Build the question from a list or a tuple. Glued together, `1` and `23` is the same as `12` and `3`.
- Check the right before you look into the store. Otherwise, somebody who lost it goes on reading until the answer's end.

## Steps
1. **Plan.** For each answer: the question, how old, who clears it, and every way in that changes the data, such as imports and scripts.
2. **Build.** First the lookup without a store, with its tests. Then the store in front of it, in one place.
3. Count what was found, what wasn't, and what reached the source.
4. **Hand over.** Each answer with its place and its age, how to clear it, and what happens when the store is gone.

## Tests that prove it
- Two people ask for the same address, one after the other, through the real path with the network of copies. Each gets their own.
- Twenty ask at once. The source hears it once, also when it's down, and nobody waits longer than one lookup takes.
- Change the price while a lookup is running. Afterward, the new one comes.
- The source is down: the old answer up to its limit, then an error, and never "there is none".
- Switch the store off, under the load of the busiest hour. The source holds.

## What a break looks like

| You see | Look for |
| --- | --- |
| The old and the new price, by turns | Answers in the memory of several copies |
| The old price, until its end | A lookup from before the change, or a change that clears nothing |
| The new version only after a reload | The page that names the files is kept |
| An old answer, and your program gives the right one | The headers `Age` and `Cache-Status`, where they're sent. They tell who answered on the way |

## When to push back
- The design says "always current", and has a cache. Show the time between the change and the clearing.
- Little gets found again. Show the count, and take the store out.
- Nobody dares to switch it off. Show what the source can carry alone.

## Watch for
- **Emptying the store on the live system.** That's a change there, and it takes the owner's yes, or a line in `live_system.md` that covers it. Every request goes to the source at once. Clear the one answer that's wrong, and not all of them.
- Personal details. A stored answer is one more copy that a deletion has to reach (`cache/data/deleting_personal_data.md`).
- Sessions or orders in the same store. When it's full, it throws things away, or takes nothing new.

## Done when
- The design names the age of each answer, and a probe through the page that people use shows that it holds.
- The tests above pass, also the one with the store switched off.

## Then open
- `cache/storage/cqrs.md`: when a stored answer needs a form of its own
- `cache/failure/timeouts.md`: for the call to the store
- `cache/failure/load_shedding.md`: when the source gets more than it can carry
- `cache/access/many_customers_in_one_system.md`: when customers share the store
