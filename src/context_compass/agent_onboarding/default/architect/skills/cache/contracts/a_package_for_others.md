# A package for others: design version

Purpose
- Design a library or a framework that other people install, call and extend, so that you can still change it once they have it.

Use it when
- "Other people will build on this." They install it, call it, replace a piece of it, or hook their own code into it.
- You ask where it runs and what that costs each month, and the answer is "in their programs".
- Somebody outside wants to write their own version of a part, and you will never see that code.
- Nobody can say what belongs in the main package, and what in an extra.

## Don't use it when
- Everybody who uses it is in this repository. Change it together with all its callers.
- It's a web API. Open `cache/contracts/api_design.md`.
- It's a product that you run yourselves, with plug-ins you know. Open `cache/extension/microkernel.md`.

**A framework for your own team** needs three things from here: the order of the groups, the list of what is public, and rule 8. You may rename, because you move every caller along. The first user from outside ends that. You no longer see who relies on what. Settle that before you publish.

## Ask first

| Ask the owner | What the answer decides |
| --- | --- |
| Who calls it, who extends it, and what works inside the running program, such as an AI agent? Name one of each | The groups. One without a name comes last |
| How do they do the job today, without it? May I see that code? | The need. Nobody has used this yet, but everybody has done without it. That's your "last time" |
| The callers want fewer lines, and the extenders want one more hook. Who wins? | The order. Ask with real pairs. Recommend the callers, because whoever extends it calls it too |
| What may others replace, and what stays ours? | What is open, and what is closed |
| What should nobody have to install for it? A compiler? | The main package |
| How long must something written for today's version keep working? | The promise |
| When a stranger's extension breaks, who helps them? | If nobody does, open less |

## What it costs
- A public name is a promise for years.
- Each way to extend needs docs and tests for strangers. Each package needs its own releases.

## How it shapes the parts

**The order of the groups**
- Write it as one sentence: "In a conflict, callers come before extenders, both come before us, and neat design comes last." A cost to an earlier group weighs more.
- What only extenders need stands in a module of its own. An agent inside the program knows only the names, descriptions and errors that it gets to see.
- Know what one group costs the other. A factory in front of the simplest call slows callers down. People start at one main object, and find the rest when its methods lead there.

**Library or framework**
- In a library, their code calls yours. That's enough when you do one step in their program.
- In a framework, your code calls theirs. Take it when the order of the steps is what you give them. They no longer decide when their code runs.
- Two frameworks clash over what exists only once in a program: the main loop, the log settings, the handler for Ctrl+C. If you need both, offer the steps as plain calls, and the frame on top.

**What is public**
- Write the list. In Python, four signs have to agree: the docs, `__all__`, the underscore and the types. Silence doesn't make a thing private.
- People rely on whatever they can see, such as an order or the text of an error. So hand out objects that hold only what you promise, give each error a field that programs can read, and write down what isn't promised.
- A trial part has to be switched on by its name. With only a note in the docs, people rely on it all the same.

**What others may extend.** The first way promises least, the last one most:

| Way | What you can still change | What breaks them |
| --- | --- | --- |
| They pass in a function | What you do before and after | One more argument, or another thread |
| They pass in an object with a few methods | Ask for a second, optional set, under names that nobody uses | A new method in the first set |
| They answer a hook with a name, several at once | Add a hook. Add an argument, if each gets only what it asks for | Another order or meaning |
| They inherit from your class | Add a method with a default. Which method calls which is a promise | A new name that they already use |

- Start at the top. With a base class, let your public method call the one that they fill in. Then you can check before and after.
- An extension that is found by itself after the install (an entry point) is still one of these four. The group's name is then a promise too. When two have the same name, the order must not decide.
- For each one, settle the eight things in `cache/extension/microkernel.md`.

**How a stranger finds out that they broke a rule.** Put each rule as high in this table as it will go:

| Who notices | When | Which rules |
| --- | --- | --- |
| The library | When it's plugged in | The name is taken, a method is missing, the arguments don't fit, the contract's version is unknown. It refuses, and says why |
| The library | On every call | The check is cheap, and a break would hurt the caller. The error names the extension |
| The tests that come with the library | When the author runs them | Behavior: a second call, a refusal, several threads |
| Nobody | Never | What no test can see. One list in the docs, with what goes wrong and how to look for it |

- **The author runs these tests, in their own project.** You may never see the code. So the suite is part of the product: a public module, or a package of its own. It takes one import, their object and a few samples. They declare what theirs can't do, and skip those tests.
- The suite demands only what the docs promise. When the two differ, the docs win.
- A new test can fail an extension that nobody has touched. So the suite has a version, and the notes name each new test. "It passes" is the author's word, for one version.
- You run it on what you wrote yourself, and on a sample extension outside the package. Before a release, also run the tests of a few public extensions with the new version, in a sandbox. That's strangers' code.
- Python checks less than it seems. An abstract class refuses a missing method, but lets wrong arguments and results through.

**Main package, extra, or a package of its own**

| Where | What belongs there |
| --- | --- |
| Main package | What nearly every caller needs, and what installs everywhere without a compiler |
| Extra | One feature needs one more package. All the rest works without it, and the error says what to install |
| Own package | It has other users or other release days, and the interface between the two has settled |

- **What goes in stays in.** Moving it out, even into an extra, breaks whoever relied on it. When in doubt, begin with an extra.
- **Your dependencies are theirs.** A Python environment holds one version of each package, so two libraries that want different ones can't be installed together. Take few. Name the lowest version that works, and no upper limit unless you know of a break.
- **Compiled code** needs a ready build for each system and processor, and mostly for each Python version. Without one, it's built on the user's machine, or fails there. Where you can, put a plain version into the main package and the fast one into its own, behind an extra, and run the same tests on both.
- **A split costs** versions that have to match, releases that wait for each other, and one guide that covers all the parts and says what to install. What always changes together stays together, and some makers plan to merge theirs again. So draw the line inside the repository first. Split when the parts need different days.

**How long it holds**
- How long an old form stays at least differs widely, as of December 2026. Go 1: for good. Kubernetes: a stable API until the next major version, a flag 6 or 12 months. Python: two yearly versions, better five. Django: two feature releases.
- Write down yours: the shortest time, where people hear of it, and what's left out, such as trial parts, speed and security fixes. After that time, rule 4 decides.
- Extenders need a version in which both forms work. Otherwise no extension can serve both versions.
- A warning moves few people. Python hides a `DeprecationWarning`, except in the main script.

**What it runs on**
- Choose the language versions by a rule, such as all that are maintained (Python 3.11 to 3.15 as of December 2026), or three years from their release. Set no upper limit.
- Say for each object whether one thread may use it, or several (`cache/concurrency/python_without_the_gil.md`). Types that you ship are a promise too.

## Rules
Rules 1 to 4, 7 and 8 stand on the developer's page in the same words. 5 and 6 there are about releasing.

| # | Rule | Why |
| --- | --- | --- |
| 1 | A promise is more than a name. It's also the errors, the defaults, the order, the format, and what's finished when a call returns. Say in the docs what people may rely on. | A signature shows little of it |
| 2 | The number follows from who breaks, not from the size of the change. | People's tools believe the number |
| 3 | Never rename in place. Add the new form beside the old one, let people move, and remove the old one last. | You can't change their code along with yours |
| 4 | Remove the old form when there's proof that it can go, not because its date has come. | A warning isn't a yes |
| 7 | Every rule for an extension says who notices when it's broken. | Otherwise its author hears it from their users |
| 8 | What exists only once in a program belongs to the program. | Two libraries that both set it break each other |
| 9 | Open only what two different extensions have tried. Close the rest, and say so. | You can open it later, but not close it again |

## Steps
1. Settle the groups and their order.
2. Write the first lines that each group would write, before any code. Give somebody the task without your names, and see which words they expect. Then give them the docs, and tell them which error would come. A change costs a sentence.
3. Settle the other parts above, and write the design entry.
4. **Try the docs with an extension.** Somebody who hasn't seen the code writes one from the docs and the suite alone. Then comes a second one, as different as possible. A question is a hole in the docs. A look into the code is a hole in the contract.

A fresh AI agent can do steps 2 and 4 today. If agents are one of the groups, it's a real user: give it tasks with a result that you can check. For people it only finds the holes, and doesn't show that they find it easy.

## What to write in the design
- **HLD, section 1:** the groups, their order, and how they do the job today. **Section 3:** library or framework, what's public, what's closed, and the packages. **Section 6:** what it runs on, what gets installed, how long it holds, and who answers reports.
- **Design entry:** as in the example.

## What to look for in a plan
- A new public name: for which group is it, and what does it cost the groups before that one?
- A new dependency in the main package: who needs it, and which system has no ready build?
- One more method or argument on something that others implement. Is there an optional way?
- A new rule for extensions that doesn't say who notices, or a test in the suite that asks for more than the docs.
- An import that starts a loop, sets up logs or patches another package.
- A sample extension that imports from the inside.

## Example
Shelfcode draws barcodes. These lines were written before the library:

```python
from shelfcode import CantEncode, add_kind, draw
from shelfcode.testing import check_kind

picture = draw("A-1042")          # whoever prints labels

class Ticks:                      # whoever adds a kind
    name = "ticks"
    def bars(self, text: str) -> list[int]:
        if not text.isdecimal():
            raise CantEncode(text)
        return [int(digit) + 1 for digit in text]

add_kind(Ticks())
ticks = draw("1042", kind="ticks")

def test_ticks() -> None:         # in that person's own project
    check_kind(Ticks(), good=["1042"], refused=["A"])
```

```text
### Component: Kinds of code
- Job: lets others add a kind of barcode. It doesn't read barcodes.
- Promises: a kind written for 1.0 works in every 1.x. bars() gives widths: bar,
  gap, bar ... Not promised: the look of the picture.
- Always holds: no two kinds have the same name. A refused text never gives a picture.
- Used by, and uses: 1. whoever prints labels, 2. whoever adds a kind, 3. label tools that
  list the kinds. In a conflict, the earlier one wins.
  Public: draw, kinds, add_kind, Kind, CantEncode, shelfcode.testing. The rest is closed.
- How we'll know: who notices a broken rule:
    the library, at add_kind   the name is free, bars() takes one text
    the library, each call     widths are whole numbers above 0
    the suite                  same text, same bars, also from four threads. CantEncode
    nobody                     a scanner can read it. The docs say: print one, and scan it
- Made with: plain Python, no dependencies. Extra "png": a compiled image package.
  Own package: the postal kinds, because the post changes them on its own days.
- Why: hld.md, section 4. No base class: new names could clash.
- Still open: text below the bars. Only one kind has needed it so far.
```

## Done when
- The order is one sentence, and it has settled a real conflict.
- Every rule for extensions says who notices.
- Somebody has written two different extensions from the docs alone.
- The owner has agreed to what everybody has to install, and to how long it holds.

## Then open
- `cache/extension/microkernel.md`: what to settle for each extension point.
- `subjects/contracts_between_parts.md`: to write a promise that a test can check.
- `cache/contracts/component_based.md`: when others provide a part that yours can't do without.
