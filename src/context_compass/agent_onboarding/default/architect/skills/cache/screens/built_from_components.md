# Screens built from components: design version

Purpose
- Settle where each page is put together, how much runs in the browser, and which data a screen may keep.

Use it when
- An owner or a plan names React, Vue, Svelte, Angular or "a single-page app".
- Nobody has said whether pages come from the server, from the build or from the browser.
- People have to find the pages with a search engine, or use them on a slow phone.

Don't use it when
- People read, fill in a form and send it. Take plain pages from the server with a little script. A framework is too much there: more code to load, more to keep up, and people wait longer.
- The question is who handles the input and who redraws. That's `cache/screens/screen_patterns.md`.

Ask first

| Ask the owner | What the answer settles |
| --- | --- |
| "How many parts of one screen change together while somebody works?" | Few: plain pages. Many, as on a planning board: components |
| "Does everybody see the same page, or each person their own?" | The same: it can be built ahead |
| "Do people come from a search engine, or after signing in?" | From a search engine, the text belongs in the first answer, because not every robot runs scripts |
| "Which phone, and which connection?" | A slow one takes little script |
| "What does the team know, and who keeps it up in three years?" | Frameworks change a lot. An existing system stays with the one it has |

Where a page can be put together

| Way | Fits when | What it costs | What goes wrong without an error |
| --- | --- | --- | --- |
| Plain pages from the server, with a little script | People read, fill in and send | The least. Each step loads a page | An open page gets old |
| Built ahead | Everybody gets the same, and it seldom changes | A new release for each change of the content, unless the framework can renew single pages | Somebody's own data in a page for all |
| Only in the browser | A tool that people work in for hours, after signing in | Nothing shows until the script is there. The title, the focus and the Back button have to be built | Slow on a weak phone. A search engine may see an empty page |
| The server draws first, then the browser takes over | The first picture has to come fast, and the screen does a lot afterward | The most. The same code runs in two places, a server has to run, and its security updates go before everything else | It looks finished and doesn't react yet. Or the next visitor gets somebody else's data |

- **Choose page by page.** One application can have all four.
- For an internal tool, a few tenths of a second at the start don't pay for the last way.

What to write in the design
- For each page: the way, and the reason.
- **What stands in the address,** so that a reload, the Back button and a shared link work: filters, sorting, the open item. Nothing personal goes in an address, because addresses are logged and passed on.
- For each kind of server data on the screen: how old it may be. On the screen it's a copy, and never the truth.
- What has to survive a closed browser, such as a long form, and how sensitive it is. The browser's storage isn't a safe place.
- A limit for speed on the device that the owner named. Usual for web pages: the main content within 2.5 seconds, and an answer to a click within 0.2, for three visits out of four.
- The server counts a repeated click once. It's a promise of the model, and not of the button.

What to look for in a plan
- Each value has one home, and nothing is stored that can be worked out.
- Going from one record to the next leaves nothing behind that somebody typed.
- Each function of the server that the browser can call checks the rights by itself.
- The plan names the version of the framework, and who installs its updates.
- No store for the whole application, unless many screens really share the values.

Watch for
- "Everybody uses it" as the reason. Ask which screen needs it, and try that one first.
- A single-page app for speed. The first visit gets slower, and only the next steps get faster.

Done when
- Each page has its way and a reason, and the owner knows what the way costs.
- The design says what is in the address, how old the data may be, and what survives a closed browser.

Then open
- `cache/screens/screen_patterns.md` for screens that have to follow changes, or keep half-typed input.
- `cache/existing/which_one_fits_choosing_a_technology.md` when the framework itself is still open.
- `cache/storage/stored_answers.md` for how old an answer may be, and `cache/data/copies_that_meet_again.md` when people work without a connection.
- `cache/screens/how_it_looks.md` and `cache/screens/several_languages.md` before the first screen is built.
