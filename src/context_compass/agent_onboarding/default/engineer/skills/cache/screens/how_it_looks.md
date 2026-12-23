# How a screen looks: coding version

Purpose
- Make every screen look as if one person had made all of it, also when nobody on the team is a designer.

Use it when
- You're about to write a color, a distance or a text size as a number.
- Somebody says "it looks cheap", "every page looks different" or "can you make it nicer?"
- It looks good with three tidy orders, and nobody has seen it empty, full, slow or broken.
- It has to work on a phone, or in a dark look.

Don't use it when
- The project has a design system, its own or a public one such as Material or Carbon. Take its parts and its names, and build nothing beside it. The checks below still count.
- Two people use one internal page. Take the browser's own look, short lines, and labels above the fields.

What is fixed, and what is a habit

Sizes are in CSS pixels. The numbers are from WCAG 2.2, the guidelines for accessible web pages, levels A and AA. What a law asks for isn't covered here. Ask the owner.

| | Fixed | A good habit |
| --- | --- | --- |
| **Contrast** | Text has 4.5 to 1 with what's behind it. Large text has 3 to 1: from 24 pixels on, in bold from 18.5. So do the edges of fields, and icons that say something. It isn't rounded | 7 to 1 for small text |
| **Color** | Never the only sign. Add a word or a shape | One job for each color |
| **Text** | It can grow to 200%, and nothing is lost | 16 pixels or more, also in fields. Below that, an iPhone zooms in. Few typefaces, and few sizes from one scale. Lines of 75 characters at most. In CSS that's about `60ch`, because `ch` is the width of a zero |
| **Narrow window** | At 320 pixels, nobody scrolls sideways. Tables and maps may | Start with one column |
| **Buttons** | 24 by 24, or that much room around them | 44 to 48 for fingers |
| **Focus** | It can be seen, and nothing covers it completely | A color of its own, used for nothing else |
| **Movement** | What moves by itself for more than 5 seconds can be stopped. Nothing flashes more than 3 times a second | Mostly shorter than half a second, and less of it when the device asks for that (`prefers-reduced-motion`) |
| **What appears on hover** | Somebody can close it without moving away, move the pointer onto it, and it stays until they leave | Seldom |
| **Distances** | Nothing is lost when somebody sets the lines to 1.5 times the text size, and the space after a paragraph to 2, between letters to 0.12 and between words to 0.16 | One scale for all of them, in fours and eights, or in fives |

What it looks like in code

Every value has a name that says what it's for. This CSS works in all current browsers:

```css
:root {
  color-scheme: light dark;                  /* fields and scroll bars follow, too */
  --surface: light-dark(#ffffff, #16181d);
  --text: light-dark(#1b1d22, #e8eaee);
  --action: light-dark(#1d4ed8, #8fb4ff);
  --danger: light-dark(#b42318, #ff9c92);    /* only for what went wrong, or destroys something */
  --space-s: 0.5rem; --space-m: 1rem; --space-l: 2rem;
  --size-text: 1rem; --size-title: 1.5rem;
}
.order { background: var(--surface); color: var(--text); padding: var(--space-m); max-width: 60ch; }
```

A test holds every pair of colors that is used together against its number, in both looks:

```python
def luminance(color: str) -> float:
    """How bright a color like "#1d4ed8" is, by the formula of WCAG 2.2."""
    assert len(color) == 7, f"write it as #rrggbb, without transparency: {color}"
    parts = [int(color[i:i + 2], 16) / 255 for i in (1, 3, 5)]
    r, g, b = [p / 12.92 if p <= 0.04045 else ((p + 0.055) / 1.055) ** 2.4 for p in parts]
    return 0.2126 * r + 0.7152 * g + 0.0722 * b


def contrast(one: str, other: str) -> float:
    dark, light = sorted((luminance(one), luminance(other)))
    return (light + 0.05) / (dark + 0.05)


assert contrast("#767676", "#ffffff") >= 4.5 > contrast("#777777", "#ffffff")  # 4.48 isn't enough
```

Rules
1. **Name a value after its job, and write the number in one place.** `--danger`, not `--red`. Otherwise a new look means a search through every file, and one page gets forgotten. When a design tool or a phone app needs the same values, keep them in the common file format for design tokens. It's stable since version 2025.10.
2. **One job for each color.** When a normal button is red because it should stand out, nobody believes the red of an error.
3. **What belongs together stands closer together than what doesn't.** People read distance as meaning. Try more room before you add a line or a box.
4. **Put things on common edges, and what matters most at the top.** People take what is on one edge for related, and they start to read at the top.
5. **One main button on a page.** Two of them take the weight from each other.
6. **Dark isn't light turned around.** What lies on top is a little lighter than what is below it. Follow the device, and test both. When people let their system choose all colors, shadows disappear, so an edge needs a real border.
7. **Avoid a switched-off button.** It's hard to read, and doesn't say what is missing. Leave it on, and answer when somebody presses it.
8. **Keep the place free for what comes later.** Give pictures a width and a height. Otherwise the page jumps, and people hit the wrong thing.
9. **Ask for a direction before the first screen.** Without one, you take what is most common: the same font, a purple gradient, the same cards. People see at once that a machine made it. The design has the words and the examples that the owner agreed to. When it has none, ask the architect.

Each part in every state

| State | What it shows |
| --- | --- |
| Empty, because nothing is there yet | What will stand here, and the first step |
| Empty, because nothing was found | What was searched for, and how to find more |
| It can't be shown | Why, and what to do. Never the same as "empty" |
| Waiting | Nothing special for a second. Then a sign that it's working. From ten seconds on, how far it is. Gray shapes only for tables and cards, not for buttons |
| Wrong input | In words, at the field and again at the top: what to do, without "invalid" or "oops". Everything that was typed stays |
| Too much | Pages, and filters that count for the whole list. No list that goes on loading by itself, because that's a trap for people with a keyboard |
| It destroys something | A second step that says what will be gone. Red alone doesn't say it |
| Long | The longest name, and one long word without a space |

- The label stands above its field and stays there. A hint inside the field is gone as soon as somebody types. The field is about as long as the answer.

How to check a screen that you can't see well
1. Build one page with every part in every state, side by side.
2. Take pictures at 320, 768 and 1,280 pixels, light and dark, with text at 200%, with no data and with far too much.
3. **Look at cut-outs in full size.** A big picture is made smaller before you see it. Don't count and don't measure with your eyes.
4. **Measure in the page.** This finds what a picture hides. Some of it is allowed, such as a small box with a big label, so look at each one. It doesn't notice when one thing covers another:

```js
() => {
  const found = [], page = document.documentElement;
  if (page.scrollWidth > page.clientWidth) found.push("the page scrolls sideways");
  for (const e of document.querySelectorAll("body *")) {
    const { width, height } = e.getBoundingClientRect(), style = getComputedStyle(e);
    if (!width || !height) continue; // not on the screen
    const name = `${e.tagName} "${(e.textContent || e.name || "").trim().slice(0, 30)}"`;
    const target = e.matches("a, button, input, select, textarea") && style.display !== "inline";
    if (target && Math.min(width, height) < 24) found.push(`small target: ${name}`);
    const hides = /hidden|clip/.test(style.overflow);
    if (hides && (e.scrollWidth > e.clientWidth || e.scrollHeight > e.clientHeight)) found.push(`cut off: ${name}`);
  }
  return found;
}
```

5. **Let an agent that didn't build it click through the page.** Builders praise their own work. Ask what can be answered: "What do you see first?", "Which two things look alike and do something different?", "Where does it leave our names and distances?" Not "Is it beautiful?"
6. **A person looks last,** on a real phone, next to the agreed examples: does it feel like one house, and would they trust it? Keep the earlier versions, because the last one isn't always the best.

- Compare pictures automatically only when the same machine took both. Another system draws letters differently.

When to push back
- A color of the brand misses its number as text. Show it, and propose it for areas and a darker one for text.
- The design shows only the good case. Ask for the empty, the full and the broken one.

Done when
- No color and no distance stands as a number outside of the place where the names are.
- Each part has been seen in every state, narrow and dark, and the measuring finds nothing that you can't explain.
- Somebody who didn't build it has looked at it.

Then open
- `cache/screens/usable_by_everybody.md` for the keyboard, the focus and what a screen reader says.
- `cache/screens/several_languages.md` when the text will be translated. It gets longer.
- `cache/screens/built_from_components.md` when the parts are components.
- `working/let_somebody_try_it.md` for whether people can do their task with it.
