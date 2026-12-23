# Licenses of free code: coding version

Purpose
- Know whose code, fonts and pictures are in the product, send along what they ask for, and bring the rest to the owner before anything is built on it.

Use it when
- "May we just take this?" It's a package, a piece of code, a picture or a font from somebody else.
- A package has no license, or one that you don't know.
- "Just rewrite it in our language, and we're rid of the library."
- The product goes to people outside for the first time, or a customer asks whose free software is in it.

Don't use it when
- The license is on the list that the owner has agreed to, and the code goes out the usual way. The test below is enough.
- The question is whether a package is safe: `cache/practices/secure_development.md`.

What you find out, and what the owner decides
- **The team finds the facts, and the owner decides.** You bring four: the exact license, the version, what we do with the code, and what goes out to whom.
- What a license means in a certain case is a question of law. No agent answers it, so never write "we're allowed to".

What each family asks for

| Family | Only we run it | Others get a copy | Others use it over the network |
| --- | --- | --- | --- |
| MIT, BSD, Apache 2.0 | Nothing | Its copyright line and its text go along. With Apache 2.0, also its NOTICE file, and a note on each file that we changed | Nothing |
| MPL 2.0 | Nothing | People learn where to get the source of its files, with our changes in it. Our own files stay ours | Nothing |
| LGPL | Nothing | The texts go along. When we send the library too, its source goes along, or a way to get it. People can swap the library for a changed one | Nothing |
| GPL | Nothing | The whole program goes out under the GPL, with the source of exactly that version | Nothing |
| AGPL | Nothing, while it's unchanged | The same as with the GPL | If we changed it, or built it into our program, everybody who uses that is offered its source |
| Source to read, but not open source: Business Source License, SSPL, Elastic License, "noncommercial" | Read it. Some forbid use in production | Read it | Read it. Some forbid a hosted service, or want the source of everything around it |
| No license | Nobody may use it, also when everybody can read it | No | No |

Rules
1. **Ask who gets a copy, and not whether we sell it.** An app, an installer and a container image are copies. So is the JavaScript that a page sends to its visitors, and what a contractor takes home.
   - What breaks: "It only runs on our server", and half of it runs in every browser.
2. **Read the short name to its last letter.** BSL-1.0 is the Boost license, and open source. BUSL-1.1 is the Business Source License, and isn't. In an npm package, UNLICENSED gives nobody any right, and Unlicense gives away all of them. GPL-2.0-only goes together with neither GPL 3 nor Apache 2.0.
   - What breaks: a filter for "BSL" lets the wrong one in.
3. **OR lets you choose. AND asks for all of them.** AND binds more tightly than OR.
   - What breaks: two licenses had to be kept, and you kept one.
4. **A license belongs to a version.** So compare it at each update, and not only at the first look. Redis was open source up to 7.2, wasn't from 7.4 to 7.8, and since 8 you can take it under the AGPL. MongoDB put its new license even on repairs of old versions.
   - What breaks: a small repair brings new duties, and nobody notices.
5. **A translation keeps the license.** Writing a library again in another language counts as changing it.
   - What breaks: the library is gone, and what it asks for isn't.
6. **What you write from memory can be somebody's, word for word.** When a long piece comes out as if you had read it, look for the place where it stands. Until then, treat it as copied.
   - What breaks: no list of packages shows it.
7. **What stands on a page has a license too.** Code in an answer on Stack Overflow is under CC BY-SA. "NC" forbids commercial use, whoever you are. "ND" forbids passing on a changed one. A font under the Open Font License may go out with a paid product, with its text, but not be sold alone. Cutting letters out of it counts as a change, and then a reserved name may not stay.

What it looks like in code
- A test fails as long as this list isn't empty: `assert open_questions(AGREED) == {}`. `AGREED` holds the exact words that the owner has said yes to.

```python
from importlib.metadata import distributions
from typing import Dict, Set

def open_questions(agreed: Set[str]) -> Dict[str, str]:
    """Each installed package whose license nobody has said yes to, with what it says itself."""
    found: Dict[str, str] = {}
    for package in distributions():
        about = package.metadata
        old = [line for line in about.get_all("Classifier") or [] if line.startswith("License ::")]
        said = about.get("License-Expression") or about.get("License") or "; ".join(old) or "nothing"
        if said not in agreed:
            found[about["Name"]] = " ".join(said.split())[:80]
    return found
```

- Run it where the product is built, and not at your desk. It shows only what the authors say, such as "BSD", "Dual License" or nothing at all. It doesn't see what a package carries inside, or what the system below it brings.

Steps
1. **Before you add it,** read the license file of exactly that version, and the first lines of its files. What a code host shows beside the project is a guess by a program.
2. Is it on the agreed list? Take it. If not, bring the four facts and another package that would do. Build nothing on it before the answer.
3. Without a license: ask the authors for one, once the owner agrees to the message. Or take something else.
4. When you copy a piece, write beside it on the same day where it's from, which version, who wrote it, and its license.
5. **At each build,** collect the license texts, copyright lines and NOTICE files of all that goes out, and put them where people can find them. Then look for them in the finished file.
6. With the MPL, the LGPL and the GPL, keep the source of that version yourself, for as long as you offer the product. When people only got a written promise of the source, that's at least three years.
7. **When a customer asks for the list,** make it from the version that they have: name, version, license, origin. Forms such as SPDX and CycloneDX keep two things apart, so do it too: what the authors say (declared), and what you found (concluded). And "there is none" isn't "nobody has looked".

Tests that prove it
- Add a package with a license that nobody agreed to. The build stops.
- Open the finished app, image or page. The texts are in it.

When to push back
- **The design names a package whose family doesn't fit what goes out.** Bring its license, what we would send to whom, and a package that fits.
- **"We'll look at the licenses before the release."** Show what would have to be taken out by then.

Watch for
- A tool that is free only for small companies, such as Docker Desktop. That's a contract, so it goes to the owner.
- An agreed license, and another use. A program that only you ran is now meant for customers.

Done when
- Each part of the build has a license with a yes, or a question that somebody has.
- The texts are in what people get.

Then open
- `cache/practices/secure_development.md`: where a package comes from, and what the build contains.
- `cache/practices/update_a_library.md`: when its next version comes.
- `cache/contracts/a_package_for_others.md`: when others install yours.
- `cache/promises/a_customers_security_questions.md`: when the list is one of many questions.
