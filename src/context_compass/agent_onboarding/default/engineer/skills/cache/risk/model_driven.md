# Model-driven design: coding version

Purpose
- Change generated systems at their source, keep hand-written code safe from the generator, and prove that the targets do what the owner means.

Use it when
- The file that you're about to change says that it's generated, or a build step writes it.
- The design entry or the design ticket names model-driven design.
- You build or change a model, a small language, a template or a generator.
- You write the code for something that a target can't get from the model.

## Don't use it when
- One shared function or service can serve every caller. Put the rule there, and generate nothing.
- The rule appears once, is a sequence of steps, or works out a value. Write it by hand, at a seam that the design names.
- You would build a generator for one or two structures. Write them directly against a written agreement, with tests.
- Your template needs a special case for almost every target.

## What it looks like in code

The words, in short:
- A **model** is data in a defined language. A **transformation** turns it into a **target**, such as a schema, classes, a document or a more specific model.
- A **seam** is a named place where hand-written code does what can't be derived.
- A **declared input** is anything else that the build needs, kept by name under version control.
- A **trace** says which part of the model and which rule produced a part of the target.
- **Drift** is any difference between a target and what the model and the declared inputs would produce.

**A rule on its way to two platforms.** The rule: a place holds one parcel, and only parcels with a live status count.

```python
from dataclasses import dataclass

@dataclass(frozen=True)
class OnlyOne:
    """At most one `entity` has the same `field`. Only the `live` statuses count."""
    entity: str
    field: str
    live: tuple[str, ...]

@dataclass(frozen=True)
class Platform:
    name: str
    has_partial_index: bool

@dataclass(frozen=True)
class Derived:
    sql: tuple[str, ...] = ()
    traces: tuple[str, ...] = ()
    seams: tuple[str, ...] = ()

def check(rule: OnlyOne, fields: dict[str, set[str]]) -> list[str]:
    """Does the rule obey the language? This can't tell whether it's the right rule."""
    problems = []
    if rule.field not in fields.get(rule.entity, set()):
        problems.append(f"{rule.entity} has no field {rule.field!r}")
    if not rule.live:
        problems.append(f"{rule.entity}: say which statuses count")
    return problems

def derive(rule: OnlyOne, platform: Platform) -> Derived:
    counted = "status IN (" + ", ".join(f"'{status}'" for status in rule.live) + ")"
    name = f"one_{rule.entity}_per_{rule.field}"
    if platform.has_partial_index:
        sql = f"CREATE UNIQUE INDEX {name} ON {rule.entity} ({rule.field}) WHERE {counted}"
        return Derived(sql=(sql,), traces=(f"OnlyOne({rule.entity}.{rule.field}) -> {name}",))
    return Derived(seams=(f"{name}: check by hand, counting only rows where {counted}",))
```

One platform carries the rule. The other gets a seam, and the seam still names the condition. So whoever writes that check knows which parcels count. If `derive` returned nothing for the second platform, all its output would still look complete.

**Your code in its own file.** Regenerating rewrites the base class and never touches the subclass (Generation Gap).

```python
from dataclasses import dataclass

@dataclass
class ParcelBase:
    """Generated from parcel model 3 by generator 1.4. Don't edit. Change the model."""
    parcel_id: int
    weight_grams: int

class Parcel(ParcelBase):
    """Hand-written, in a file of its own."""

    def needs_two_people(self) -> bool:
        return self.weight_grams > 25_000
```

| Where your code lives | Survives a rebuild over the old files | Survives a clean rebuild | The risk |
| --- | --- | --- | --- |
| In its own class and file (Generation Gap) | Yes | Yes | A generated change can break the subclass. The compiler or a test shows it |
| Between markers in the generated file (a protected region) | Yes | Only if a declared input holds the same text | The only copy sits in a derived file |
| In the generated file, in a method without the "generated" marker | Yes | No, for the same reason | Removing a marker by accident freezes that method |

Take the first one where the language allows it. SQL has no inheritance, so use protected regions there, and keep their text as a declared input.

**A lifecycle that runs straight from its model.** For a small one, a generator only adds a build step.

```python
LIFE: dict[tuple[str, str], str] = {
    ("announced", "arrive"): "stored",
    ("stored", "collect"): "collected",
    ("stored", "send_back"): "returned",
}
FIRST, FINAL = "announced", {"collected", "returned"}

class NotAllowed(Exception):
    """The parcel can't do this from the state that it's in."""

def next_state(state: str, event: str) -> str:
    if (state, event) not in LIFE:
        raise NotAllowed(f"cannot {event} a parcel that is {state}")
    return LIFE[(state, event)]
```

Check the table on every change: every state can be reached from the first one, a final state has no way out, and no other state is a dead end. If a step depends on a condition, such as "within three days", that condition is a guard. Put it into the table, or name it as a seam. Never hide it in the code that picks the event.

**A small language for definitions that the business owns.**

```text
kind chilled: keep 3 days on a cold shelf
kind bulky: keep 10 days on a floor shelf
```

- Say one kind of thing. The next kind of definition gets its own small language.
- Use the words of the business.
- Report the line and the problem in the reader's words: "line 2: there is no 'flor' shelf".
- Check the definitions against the other models, such as the shelves that exist.
- Refuse a name that is defined twice.
- Give the language a version, and not only the definitions.
- If only developers maintain the definitions, a few plain functions in your own language do the same job. You get the editor and the error messages for free.

An interpreted definition also applies to old records. If a price, a rate or a length of time has to stay as it was, copy it onto the record when it's written, or give each definition a start date.

## Rules

The architect works with the same ten rules, in the same words.

1. **The model is the source of what is derived from it. Change a derived part through its model, its language, its transformation or a declared input, and then regenerate.**
   - Why: the next rebuild writes over everything else.
   - What breaks: your fix disappears. Or people stop rebuilding to save it, and the model turns into a document that is wrong.
2. **Write every model in a defined language, and have a tool check it against that language on every change.**
   - Why: a tool can only carry what it can read, and it can only refuse what the language forbids.
   - What breaks: a wrong name travels into every target. A model that passes can still say the wrong thing. That takes rule 8 and rule 10.
3. **Keep every transformation explicit, versioned and repeatable. The same inputs give the same output.**
   - Why: a real change has to stand out in the difference.
   - What breaks: a timestamp, or an order that depends on the machine, makes every rebuild look like a change. People stop reading, and drift hides in the noise.
4. **When a target can't carry a rule, record a seam with an owner and a test. Never drop the rule silently.**
   - Why: without the seam, nothing in the output shows that a rule is missing.
   - What breaks: one platform lets through what all the others refuse, and nobody knows.
5. **A rule keeps its condition and its bounds in every target, or in the seam that replaces it.**
   - Why: "one parcel for each place" and "one stored parcel for each place" are two rules.
   - What breaks: a place that was emptied can never be used again. Or two bookings that only touch at noon count as a conflict.
6. **Hand-written code lives only at declared seams.**
   - Why: a business rule in a template or a protected region reaches no other target, and nobody owns it.
   - What breaks: the model looks complete, and the real rule sits in a file that nobody reads.
   - A protected region is fine for an addition without business meaning, such as an index for speed.
7. **A clean rebuild from the declared inputs reproduces every target.**
   - Why: a protected region survives because the generator reads it back from the old output. In an empty folder, there is no old output.
   - What breaks: a new machine builds without your index, or only one person can build at all.
8. **Test the running target against expected results that didn't come from the same model.**
   - Why: one wrong transformation makes the schema, the classes and the generated tests agree with each other, and all of them wrong.
   - What breaks: everything is green, and the first customer finds the mistake.
9. **Compare a live target with the model as often as you like. Change it only after an agent that didn't make the change has read the difference. When it deletes or rewrites data, the owner reads it too.**
   - Why: a tool that forces a match also deletes what the model doesn't know.
   - What breaks: a column that somebody needed is gone, and its data too. Force a match only on a copy, never on production.
10. **Only the owner settles what a rule means. The person who edits the model doesn't.**
    - Why: a model has to say something, so a guess gets in without a sound.
    - What breaks: your guess is now a rule in every target at once.

## Steps

**Plan**
1. Find out what owns the text that you want to change. Follow the header or the trace back to the model and the rule. The text belongs to the input from which a clean build makes it again. If there is none, the text is a patch that nobody declared. Treat it as drift.
2. Name the kind of change: the model, the language, a transformation, a platform choice, or hand-written code at a seam. A change to the language reaches every model written in it. A change to a transformation reaches everything that it produces.
3. List every target that depends on it. Then list what the change won't reach: seams, existing records, and older versions that stay in use.
4. If the language can't say it, stop and ask the architect. It's a change to the language or a seam, and that is a design decision.
5. If the meaning changes, wait for the owner's yes.

**Build**

6. Change the source. Run its check. After a change to the language, check every existing model again.
7. Regenerate every target that depends on it, over the committed files. Read the difference line by line. A line that you can't explain is a finding.
8. Write the hand-written part at its seam, with a test of its own.
9. Write the migration by hand, and have it reviewed. The generator makes the end state, not the way there.
10. Rebuild into an empty folder, and compare it with the files that you're about to commit.
11. Run the independent tests against the real targets.
12. Commit the source and its regenerated output together.

**Hand over**

13. Name the versions before and after, of the model, the language and the generator.
14. List the regenerated targets, the seams that came or went with their owners and tests, and the migration.
15. Say what you didn't check on the real target.

**When you find drift**
1. Keep the changed file before anything regenerates over it. The hand edit may be the only trace of a real need.
2. Find the input that owns the changed part.
3. Find out who decides. The model can be the side that is wrong or incomplete. If the meaning changed, that's for the owner, through the architect. If only the technique changed, it's for whoever owns that platform or template.
4. Repair the source, and regenerate every target that depends on it, not only the one that drifted.
5. Never regenerate just to make the check pass. That wipes out what you would need to find the cause.

## Tests that prove it

These show that the targets follow the model:

| Test | What it catches |
| --- | --- |
| Every model passes its language's check. A broken one fails with a message that names the problem | A wrong name on its way into every target |
| Generate twice from the same inputs, and compare byte by byte | Output that depends on the machine or the time |
| In every build, regenerate over the committed files. Any difference fails the build | Hand edits, and a changed model that nobody rebuilt from |
| Regularly, rebuild into an empty folder, and compare | Text that exists only in the output |
| Read the live target back, and compare it with the model. Change nothing | A rule that got lost in an urgent repair, while every file is still correct |

```python
from difflib import unified_diff

def drift(committed: str, regenerated: str) -> list[str]:
    """The lines that a rebuild would change. An empty list means that there is no drift."""
    lines = list(unified_diff(committed.splitlines(), regenerated.splitlines(), lineterm=""))
    return [line for line in lines[2:] if line.startswith(("+", "-"))]

def only_in_output(regions: dict[str, str], declared: dict[str, str]) -> list[str]:
    """The protected regions that a clean rebuild would lose."""
    return sorted(name for name, text in regions.items() if text and declared.get(name) != text)
```

These show that the model is right. Write them from the owner's sentences, before you look at generated output, and run them on the real target:

| Test | What it catches |
| --- | --- |
| Two writers want the last place at the same moment. One succeeds | A rule that the transformation or a migration lost |
| Free a place, and use it again. It works | A lost condition |
| One ends exactly when the next one begins. Both are accepted, if the owner said so | A range that counts both ends |
| A kind that nobody defined is refused | A target built from an old list |
| Reading a sensitive field leaves an entry in the access log | A mark that no code acts on |
| A late event on a finished record is refused | A lifecycle that was changed without a decision |
| Several records without the optional field, on the real store | A rule that treats "empty" as a value, and lets in only one |
| Old records and older versions, after the change | A migration that loses facts, or an old app that misreads the new case |

You need both kinds. The first kind also passes when the model is wrong. If you wrote the transformation, someone else should write the second kind.

## What a break looks like

| Sign | What it means |
| --- | --- |
| A commit changes a generated file, and no model, template or declared input | Somebody edited the output. The next rebuild undoes it |
| The drift check fails, or somebody turned it off | The model is no longer the source |
| A protected region has text that no declared input holds | A clean rebuild loses it |
| A rebuild without a change shows a difference | The output isn't repeatable |
| `UNIQUE`, `CHECK` or a trigger in a protected region | A business rule that the model doesn't show |
| A template full of conditions for one entity | A rule that hides in the template |
| A product's data type in the independent model | A platform choice has leaked into the rules |
| Expected values in a test that the generator wrote | A test that confirms its own mistake |
| A mark in the model that no output and no seam uses | Decoration. It protects nothing |
| A model that is far older than the code, or a generated folder that no build step writes | The method was given up. Say so, and don't regenerate over months of hand edits |

## When to push back

Bring proof, and say what it proves:

| What the developer brings | What it proves | What happens next |
| --- | --- | --- |
| A rule that the language can't say | No target can get it from the model | Change the language, or record a seam |
| A real target that refuses an allowed record, or accepts a forbidden one | The rule, its condition or its bounds got lost on the way | Repair the transformation, or record a seam. The rule stays as it is |
| The same kind of hand-written rule at a third seam | The rule comes back | Weigh adding it to the language |
| More seams than derived rules, or an exception in almost every change | The generator no longer pays | Generate less, or write it by hand |
| A rebuild in an empty folder that gives something else | An input isn't declared | Find it and declare it, before anyone relies on the generator |
| One implementation that can serve every caller | The repetition is gone | Write the rule once, and stop generating it |

Push back too when the design fills a required field with a pretend record. The rules apply to it as well. With one pretend shelf for all parcels that need none, the second such parcel is refused. Ask for an optional field instead.

## Watch for
- **The bug shows in a generated file.** That's where you want to fix it, and it's the wrong place. Go to the source.
- **Commit the generated files, or build them each time?** Committed files show a reviewer what a model change does, and they need a drift check that fails the build. Files that are built each time leave no room for hand edits, and the review no longer shows the effect.
- **A renamed element.** Give each generated file and region an identity that doesn't come from its name. Otherwise a protected text gets lost with the old name.
- **Reading a target back into a model.** You only get what the target kept. A rule that it couldn't carry isn't there, and nothing tells you.
- **Putting a lost constraint back.** First look for records that broke the rule in the meantime. Count with the rule's own condition and bounds. Otherwise you "repair" canceled or adjacent records that were fine.
- **Clever output.** People read generated code when they debug and review. Generate plain code, with a header that names the model version and the generator version, and with a trace for each part.
- **A language that grows loops, expressions and places for any code.** It has become a worse programming language.

## Done when
- Every derived change came through a source, and every target that depends on it was regenerated.
- The language check, the drift check and a clean rebuild pass.
- The independent tests pass on the real targets, and none of their expected results came from the generator.
- Every rule that a target can't carry has a seam, an owner and a test.
- The migration was reviewed, and old records and older versions were tried.
- The hand-over names the versions before and after, and what wasn't checked.

## Then open
- `cache/construction/test_driven.md` when you write the generator or the code at a seam.
- `cache/data/schema_evolution.md` when existing records or older versions have to come along.
- `cache/describing/state_machines.md` when the lifecycle gets guards or more states.
- `cache/objects/interpreter.md` when a program runs a small language directly.
- `cache/contracts/contract_first.md` when only an interface is generated.
- `cache/practices/ci_cd.md` when you put the drift check into the build.
