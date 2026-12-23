# Screens built from components: coding version

Purpose
- Build a screen in React, Vue, Svelte, Angular or the like so that each value has one home, nothing runs twice, and nobody gets somebody else's data.

Use it when
- You build or change a screen that is made of components.
- What somebody typed in one row stands in another row after the list has changed.
- It runs twice, or the same request goes out again and again.
- It's right after a reload, and wrong after clicking around.
- The page flickers at the start, or the console reports a "hydration mismatch".
- The form is empty after an error, or it works in development and not when it's built.

## Don't use it when

- The page shows something and has a form or two. HTML from the server with a few lines of script does that. All current browsers have dialogs and popovers built in, and since December 2026 also a soft change from one page to the next. Components pay when many parts of one screen change together without a reload.
- The question is what happens to a draft, a refusal or a late answer. That's `subjects/structure_a_screen.md`, and it holds here too. This page says where those states live, and what the framework does with them.

## Where each value lives

| What it is | Where it lives | The usual mistake |
| --- | --- | --- |
| It can be worked out: a total, a filtered list, "is it complete?" | Nowhere. Work it out while drawing | A second state that an effect keeps in step. It's drawn with the old value first |
| Only this component needs it, such as "is it open?" | In the component | A store for the whole app |
| Two components need it | In the closest parent of both, which hands it down and hears of changes | Each one has a copy |
| Filter, sorting, page, open tab | In the address. A reload, the Back button and a shared link then work | In the component. But nothing personal goes in an address, because addresses are logged and passed on |
| It belongs to the server: orders, prices, rights | In a copy with an age, one for the whole screen | Copied into a component's own state, where it gets old |
| The item that somebody has chosen | Its ID. Look the item up while drawing | The whole item. After the next load, it's an old copy of something that may be gone |
| Typed, and not sent | In the form. If losing it would hurt, also in the browser's storage, saved while they type | Only a question on leaving the page. On a phone, it often doesn't come |

- **A value from above that you copy into state keeps its first value.** Read it from above each time. When you only want the start, call it `initialDay`, so that everybody sees it.
- **Two flags that must never both be true become one status,** such as `typing`, `sending`, `sent`.
- **Nothing sensitive goes into the browser's storage.** Every script on the page can read it, and so can the next person at that computer.

## What it looks like in code

A question whose answer can come late. The answer carries its question with it, so an old answer never stands under a new day. JavaScript, for all current browsers:

```js
export function loadTimes(day, show) {
  const stop = new AbortController();
  fetch(`/api/times?day=${encodeURIComponent(day)}`, { signal: stop.signal })
    .then((answer) => {
      if (!answer.ok) throw new Error(`times: ${answer.status}`); // fetch doesn't fail on a 404
      return answer.json();
    })
    .then((times) => ({ day, times }), (error) => ({ day, error }))
    .then((result) => { if (!stop.signal.aborted) show(result); });
  return () => stop.abort();
}
```

| | Ask again when `day` changes, and stop the old question |
| --- | --- |
| React 19 | `useEffect(() => loadTimes(day, setResult), [day])` |
| Vue 3.5 | `watch(day, (d) => { onWatcherCleanup(loadTimes(d, (r) => { result.value = r })) }, { immediate: true })`. When `day` is a prop, `() => day` stands in the first place |
| Svelte 5 | `$effect(() => loadTimes(day, (r) => { result = r }))` |
| Angular 22 | `resource` with `params` and `loader` does all of this, and gives you the stop signal |

- The screen is waiting as long as `result?.day !== day`. That's worked out, so there's no "loading" flag that can be wrong.
- This is the smallest way. When several screens share the data, or it has to stay fresh, take what your framework has for loading, or a library for server data such as TanStack Query. Don't write a third one.

**The same thing has other names in each framework, and old code is everywhere.** Read the version in the lock file, and then the maker's documentation for that version. As of December 2026:

| | React 19 | Vue 3.5 | Svelte 5 | Angular 22 |
| --- | --- | --- | --- | --- |
| Worked out | Plain code in the function | `computed` | `$derived` | `computed` |
| A row's identity | `key={o.id}` | `:key="o.id"` | `{#each orders as o (o.id)}` | `@for (o of orders(); track o.id)` |
| Start again for another record | `key` on the component | `:key` on it | `{#key id}` around it | `linkedSignal` for each value |
| What has changed | The compiler does what `useMemo` was for, if the build has it on | Props that are taken apart stay live, since 3.5 | `$:`, `export let` and a plain `let` as state are the old way. One component can't mix the two | `*ngFor` is on its way out. A plain field that a timer changes isn't drawn again any more. An updated app can still have the old way: look for `provideZoneChangeDetection` and `ChangeDetectionStrategy.Eager` |

## Rules

| Rule | Why | What breaks without it |
| --- | --- | --- |
| **The key of a row is the ID of its item.** Never its position, and never a number that is made while drawing | The framework tells rows apart by it | After a delete, text and focus stand in the wrong row. With a random key, each drawing throws the fields away |
| **Another record makes the screen start again.** Put the record's ID on it as the key | Frameworks and their routers keep a component when only the record in the address changes | What was typed for customer A goes to customer B |
| **What somebody sets off belongs in the handler. An effect only keeps something outside in step with the screen** | An effect runs because the component is there. It can't know why | After a reload, the message comes again, or the order goes out again |
| **An effect that starts something also stops it.** Return the stop, and don't keep the second start away with a flag | It runs again when its inputs change. In development, React's strict mode starts each one twice to find missing stops | Two timers, two connections, an old answer on a new screen |
| **No state changes in an effect just because other state has changed.** Work it out, or set both in the handler | Every round draws again | It's drawn twice, or without end |
| **An effect depends on plain values.** Not on an object or a function that is made while drawing | Each drawing makes a new one, also when nothing in it has changed | It connects again with every letter |
| **Read what an effect depends on before its first `await`** | Vue and Svelte don't notice what is read later | A change does nothing |
| **Define a component at the top of the file, never inside another one** | It would be a new kind of component at each drawing | What somebody typed is gone at the next drawing |
| **Empty all copies when somebody signs out,** and ask again when a page comes back through the Back button (`pageshow` with `persisted`) | A browser can show the old page from its memory | The next person at that computer reads it |
| **The server counts a repeated click once** | People double-click, and a switched-off button needs a working script | Two orders |

## What the current versions do by themselves

- **React empties a form whose `action` is a function,** as soon as that function ends without an error. It concerns all fields that React doesn't control, and a refusal that you return counts as an end. Send the typed values back with it, and make them the fields' `defaultValue`.
- **React's second start of each effect** happens in development only. Since 19.3, it also happens on pages that the server drew first.
- **A library for server data has settings that you didn't choose.** TanStack Query takes an answer as old at once, and asks again when the window gets the focus. It tries a failed read three more times, so the error shows about seven seconds late. A failed write isn't tried again. Set each of them on purpose.
- **The key of a stored answer holds everything that the question depends on,** also the person and the language. What is missing there mixes people up.

## When the server draws the page first

The browser then takes over a finished page (hydration). The same code runs in two places.

| Rule | What breaks without it |
| --- | --- |
| **The first picture is the same in both places.** It has no clock, time zone, random number, window size or stored setting in it. Show a placeholder of the same size, and fill it after the takeover. Or give the server the setting before it draws, such as in a cookie | It flickers, or a click goes to the wrong element. React explains it in development only. When it's built, another text or element is just error 418 in the console, and another attribute says nothing |
| **Nothing about a person stands in a variable that lives as long as the server.** Make stores and clients anew for each request | The next visitor gets it |
| **Hand over only the fields that the screen shows** | The whole customer record stands in the source of the page |
| **Settings for the browser are public.** A prefix such as `VITE_` or `NEXT_PUBLIC_` copies the value into the files at the build, and only another build changes it | The key for the payment service is on the internet |
| **A server function that the browser can call is an open address.** Check the input and the rights in each one | Anybody calls it with any order number |
| **Only what is the same for everybody is built ahead** | One person's page for all |
| **Links are links, and forms are forms.** They work before the script is there | The page looks finished, and the first click is lost |
| **Its security updates go before everything else.** This part takes input from strangers. In December 2025, a hole in React's server components let anybody run code on the server, without signing in | Somebody else runs your server |

## Steps

1. **Plan.** Find the versions, and whether the server draws first. Give each value a home from the table above.
2. List what starts by itself: requests, timers, connections. Write down what stops each one.
3. **Build.** Start with the markup and fixed data. Then the state, and the effects last.
4. Switch on the framework's lint rules and its strict mode, and follow them. React's recommended rules find several of the mistakes above.
5. **Hand over.** Say which data can be old, what is kept in the browser, and in which browsers you tried the built version.

## Tests that prove it

| Claim | Test |
| --- | --- |
| A row keeps its text | Type in the second row, delete the first one, and look at the text and the focus |
| Another record starts empty | Type something for A, and go to B by a link, not by a reload |
| A refusal keeps the form | Let the server refuse, in the real form |
| Both first pictures are the same | Open the page with another time zone and language than the server has, in a development build. The test fails on any message in the console |
| Nobody gets somebody else's data | Two people send many requests at once to one running server. Each answer has only its own name in it |
| No secret went out | Search the built files for its value |

- Find things by role and name, as people do. What a test can't find that way, a screen reader may not find either.
- The usual stand-in for a browser (jsdom) has no layout. Whether something is covered, cut off or out of sight takes a real browser.

## What a break looks like

| What you see | Look here first |
| --- | --- |
| The same request again and again | What the effect depends on: an object or a function that is new at each drawing, or state that the effect changes itself |
| Right after a reload, wrong after clicking around | Code that ran once at the start, while the component stayed. Work the value out, or give the component a key |
| Twice in development, once when it's built | The framework's own check. Look for the missing stop |
| An empty list and no error | The status of the answer. A 500 was read like a normal one |
| An error that comes seconds late | The repeats of the library for server data |
| Old data after Back, or a name after signing out | A copy that nobody emptied |
| It works for you, and not on the live system | A setting that was fixed at the build, or the time zone and language of the server |

## When to push back

- The design names a framework for pages that show something and send a form. Build one of them as plain HTML, and show that it does the same.
- It asks for a single-page app. Show what has to be built again by hand: the title, the focus, the Back button, a lost connection.
- It wants a change to show "at once". Ask what people see when the server refuses it.
- It wants a page with somebody's name on it built ahead.

## Watch for

- **A store for everything.** Whoever reads a shared value is drawn again when it changes.
- **Thousands of rows.** A page with more than about 1,400 nodes counts as too big, and answers clicks more slowly. Let the server filter, and show one page of them.
- **A second copy of a business rule in the browser.** It may warn people earlier. The server decides.

## Done when

- Each value has one home, and nothing is stored that can be worked out.
- Each effect has its stop.
- The console stays empty, also with the built version.
- The tests for the row, the other record and the refusal have failed once without their fix.

## Then open

- `subjects/structure_a_screen.md` for drafts, late answers and an unknown outcome.
- `cache/screens/usable_by_everybody.md` for the focus and the title after a change without a reload.
- `cache/screens/in_somebodys_browser.md` for old devices, weak lines, and errors that only other people get.
- `cache/screens/how_it_looks.md` and `cache/screens/several_languages.md` before the first color and the first text.
- `cache/failure/idempotency_keys.md` when a click must count once.
- `cache/storage/stored_answers.md` for how old a copy may be, and `cache/data/copies_that_meet_again.md` when people work without a connection.
- `cache/access/keys_and_secrets.md` when a secret was in the browser's files, and `cache/practices/update_a_library.md` when the framework needs an update.
