# In somebody's browser: coding version

Purpose
- Make a page work in browsers, on devices and on lines that you don't have, and hear of it when it doesn't.

Use it when
- "The button does nothing on the iPad at the desk", and in your browser it works.
- "On the train, the page stays white."
- "I answered a message on my phone. When I came back, the form was empty."
- You're about to use something new in a browser, or to set which browsers the build is for.

## Don't use it when
- It fails in your own browser too. That's `subjects/find_the_cause.md`.
- It's broken since the release, and a reload repairs it. That's `cache/practices/release.md`.
- People have to go on working without a line. That's `cache/data/copies_that_meet_again.md`. Here, a broken line just mustn't lose anything.

## Which browsers have to work
1. The design names the oldest device and the weakest line. When it doesn't, bring numbers to the architect. The owner decides, because it's about who can't get in.
2. Your own numbers count most, and they lie in one direction. Where the page is broken, nobody comes back. And a count that a script makes leaves out everybody whose script didn't run.
3. Without numbers, start with what all large browsers have had for 30 months ("Baseline widely available"). That says nothing about old devices, or about pages that open inside another app. So add by name what people have to use, such as the tablet at the desk.
4. Set it where the build, the style tools and the lint rules read it, such as in `browserslist`, or in Vite's `build.target`. What you don't set has a floor of its own. As of December 2026, Vite 8 builds for Safari 16.4 and later, and Angular 22 supports the 30 months before May 2026.
5. Look up each new thing that you use for the oldest version, such as on MDN or caniuse. A lint rule can ask that at each change.

**An iPad's browser is as old as its system.** Chrome and Firefox run on Safari's engine there, so another browser doesn't help. As of December 2026, an ordinary iPad has to be of the 9th generation or later for iPadOS 27. Older ones keep the Safari that they have.

| The browser doesn't know | What happens | What to do |
| --- | --- | --- |
| A tag, or one line of a style | Only that is skipped | Nothing, if people can still do their task |
| A selector | The whole style rule is skipped | Give the new selector a rule of its own |
| A function | The script stops at that line | Ask first, such as `if ("share" in navigator)`, and have a way without it. A build like Vite's doesn't add missing functions |
| A piece of syntax, such as `(?<=` in a pattern between slashes | The whole file does nothing, not even its first line. With `new RegExp(...)`, the script only stops there | Let the build translate it, and read its warnings. Some of it can't be translated |

## What it looks like in code
This stands in the head of each page, before all other scripts. It's JavaScript in old words, so that it runs where the rest doesn't:

```html
<script>
(function () {
  var seen = {}, sent = 0;
  function report(what, where) {
    if (seen[what + where] || sent >= 5) return;
    seen[what + where] = true; sent += 1;
    navigator.sendBeacon("/browser-reports", JSON.stringify({ what: String(what).slice(0, 300), where: where,
      page: location.pathname, version: "1.4.2", browser: navigator.userAgent, touch: navigator.maxTouchPoints }));
  }
  addEventListener("error", function (event) {
    var file = event.target.src || event.target.href;
    if (file) report("not loaded", file);
    else report(event.message, event.filename + ":" + event.lineno);
  }, true);  // true, because a file that didn't arrive shows only this way
  addEventListener("unhandledrejection", function (event) { report(event.reason, "promise"); });
}());
</script>
```

- With a Content-Security-Policy, it needs the nonce.
- In `browser`, `Version/16.4` is Safari's version. The system's version isn't right there any more. An iPad calls itself a Mac, and `touch` above 1 gives it away.
- "Script error." without a file means that the script came from another address. Serve it from your own.
- Anybody can send to that address. Limit size and number, and never show a report as HTML. A message can hold what somebody typed.
- **A script that never arrived reports nothing.** So count: the page asks for one tiny picture, and the script for a second one as soon as it runs. The difference is the people you don't hear from.

## Rules

| Rule | Why | What breaks without it |
| --- | --- | --- |
| **The page says something before its script is there.** When a script draws everything, put a sentence into the empty element: "The page is loading. If it stays like this, reload it, or call 555-0100." React and Vue remove it when they start | A script can fail, or never come | A white page |
| **`noscript` isn't for that** | It shows only when scripts are switched off. In a count from 2013, 1.1% of the visits ran no script, and four out of five of those had it switched on | They see nothing, and you think that they see your notice |
| **Scripts get `defer` or `type="module"`. Nothing in the head comes from another company** | A plain script stops the page until it's there. When its server hangs, that can take more than a minute | White on the train, and at your desk it's fast |
| **Each request has a time limit,** such as `signal: AbortSignal.timeout(15000)`. Browsers from before April 2024 need an `AbortController` and `setTimeout`. When the time is up, the result is unknown, and not "failed" | It may have arrived, and only the answer got lost | A wheel that turns forever, or two orders |
| **`navigator.onLine` is only a hint** | A network without internet counts as online | A button that is switched off for no reason |
| **Save a draft when the page goes out of sight** (`visibilitychange` to `hidden`) | That's the last event that surely comes. `beforeunload` often doesn't on a phone, and a browser can throw a hidden page away. Safari deletes what a script stored after 7 days in which nobody clicked or typed on the site | The empty form |
| **Back in sight, check again:** the sign-in, the data, the time left. Go by the clock, and not by a timer | Timers slow down or stand still while nobody looks | This morning's price |
| **What opens a window, copies, shares or pays runs right in the tap,** and not after an answer from the server | The browser allows it for a few seconds at most, and one such call can use up the tap | The button does nothing, and shows no error |
| **Nothing hangs on `:hover`** | On a touch screen it may never come, or never go | A menu that nobody can open |

## A device that you don't have

| Way | Good for | What it can't show |
| --- | --- | --- |
| Whoever has it does the task on the test place, and you read the reports | The real thing | The same again tomorrow |
| A rented real device, such as from BrowserStack, Sauce Labs or AWS Device Farm | One certain version | Your users' line. It costs money, so the owner has to agree |
| A simulator with an older system. Apple's needs a Mac | Faults of that version | How fast it is |
| WebKit in Playwright | Many of Safari's faults, at each change | An old iPad. It's newer than any Safari |
| The phone view in your browser | The layout | Anything else. The engine is still yours |

## Tests that prove it
- Block each script in turn, and let one hang without an answer. The text is there, and says what to do.
- Take the line away while it saves, and bring it back. The draft is there, and the order exists once. The slow line in the developer tools only delays requests, and loses none.
- Fill in half, hide the page, load it anew. The draft is there.
- Put a wrong sign into one built file on the test place. A report comes.

## What a break looks like

| You see | Look here first |
| --- | --- |
| One old device where nothing works | Its reports: a `SyntaxError`, and the file |
| One button, only in Safari | What it waits for before it opens or copies something |
| White, and suddenly complete | A script or a style in the head that hangs |
| Stuck after a click, until a reload | A part of the program that loads later, and didn't come. Catch that, and offer the reload |

## When to push back
- "It has to work everywhere." Ask for the oldest one by name.
- The device is older than the floor of your framework. Show both versions, and what each way costs: a newer device, a build for older browsers, or a plain page for that desk.
- "Nobody has complained." Show the difference between the two pictures.

## Done when
- The oldest versions stand in the design, and in one setting that the build uses.
- Somebody did the main task on the oldest real device, or the ticket says that nobody has.
- An error that you made on purpose has arrived.

## Then open
- `subjects/structure_a_screen.md` for the draft, and `cache/failure/idempotency_keys.md` before you send something again
- `cache/screens/built_from_components.md` when the server draws first, or for the Back button
- `cache/screens/usable_by_everybody.md` for the same page without a mouse
- `cache/running/monitoring.md` for an alarm when the reports rise
