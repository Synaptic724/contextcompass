# testing_discipline

Purpose
- The engineer testing discipline: what makes a test valuable, how to choose unit,
  component and integration tests, the coverage policy, and truthful reporting.
- Read at every start, because testing is part of every change.

## Unit first, component second, integration third

We are building confidence, not just coverage. **All changes must be accompanied by tests** unless explicitly exempted.

### 1) What We Value in Tests Ranked

If you take nothing else from this section, take this:

> **A test is valuable if it would fail for a real regression and would *not* fail for a harmless refactor.**

Here is the ranking we use when judging test quality. Higher ranks are strictly preferred.

#### Rank S - System Contract Tests (Highest Value)

These tests prove end-to-end correctness of a *meaningful* contract boundary without re-implementing the system.

**Signals:**

* Exercises real wiring across multiple components (minimal real set).
* Catches regression in control flow, data flow, and lifecycle behavior.
* Fails for real breakage, not for refactors.

**Examples:**

* A "root revalidation" flow that uses real blueprints and validates outcomes.
* A concurrency primitive integration test that proves ordering/invariants.

> Use these sparingly and intentionally. They cost more to maintain.

#### Rank A - Behavioral Unit Contract Tests (High Value)

These are the backbone of the repo: small tests that validate contracts, invariants, and error behavior.

**Signals:**

* Asserts behavior through **public methods** and **documented outputs**.
* Validates meaningful branches and error paths.
* Avoids coupling to private fields/implementation details.

**Examples:**

* "Given these inputs, return/raise exactly X."
* "After cleanup, public methods raise or behave as documented."
* "Last-write-wins semantics for a registry."

#### Rank B - State Transition Tests (Medium-High Value)

Tests that validate a clear state machine / lifecycle, especially around concurrency and cleanup.

**Signals:**

* Proves valid transitions and prevents illegal transitions.
* Focuses on lifecycle invariants (cleaned vs active, idempotence, ordering).
* Uses introspection APIs (`describe()`, snapshots) rather than poking raw private fields.

#### Rank C - Collaboration/Boundary Mock Tests (Medium Value)

These validate that we call collaborators correctly. They're useful when the collaborator is expensive, external, or nondeterministic.

**Signals:**

* Mocks are used at **real boundaries** (I/O, network, filesystem, subprocess, time, OS).
* Asserts calls that matter (ordering, arguments, exactly-once / at-most-once) *when that is part of the contract*.

**Warning:**

* These become brittle if you over-specify calls.

#### Rank D - Regression Reproduction Tests (Targeted Value)

A test that exists to lock down a specific bug. Great when it's truly a regression guard.

**Signals:**

* Title references the bug symptom.
* Minimal reproduction.
* Assertions match the corrected behavior.

#### Rank E - Line-Coverage Fillers (Low Value)

Tests that exist mainly to execute lines but don't assert meaningful behavior.

**Signals:**

* Asserts "it didn't crash" with no contract outcome.
* Asserts values that are incidental.

> We avoid these unless they are stepping stones toward higher-rank tests.

#### Rank F - Attribute/Existence Checks (Very Low Value)

This is the bottom. These tests almost always waste time and fail for harmless refactors.

**Examples (bad):**

* `assert obj._some_private_field is not None` (unless the field is part of a documented public contract, which is rare)
* `assert hasattr(obj, "x")` / `assert "x" in obj.__dict__` / `assert isinstance(obj._pending_changes, dict)`

**Why this is bad:**

* Doesn't prove correctness.
* Over-couples tests to implementation.
* Encourages "coverage mirage."

**Only acceptable when:**

* The attribute is explicitly part of a public, documented contract (rare), or
* You are validating cleanup nulling **as part of a lifecycle safety contract** and there is no better public signal.

### 2) Rules Unit Tests First Mock and Isolated

The default approach is **mocked / isolated unit tests**.

* **Mock external boundaries** (I/O, filesystem, network, subprocesses, clocks, OS calls, databases, thread scheduling, random sources).
* Validate **contracts** (inputs/outputs/raises), **invariants**, and **side effects** (including cleanup ordering) at the smallest reasonable unit.
* Prefer **contract-level assertions** over implementation-detail assertions.
* Avoid flakiness: tests must run reliably on repeated runs.

#### Contract-level assertion checklist

When writing a unit test, you should be able to answer "yes" to most of these:

* The test asserts an observable outcome (return, raise, snapshot, or state transition).
* The test would fail if a real regression happened.
* The test would still pass after a harmless refactor (renaming locals, reordering statements, or changing internal data structures).
* Mocks are only used at true boundaries.
* Assertions focus on *behavior* rather than "internal shape".

If not, the test is probably Rank E/F.

#### Habits that keep a test honest

* **See each new test fail first, for the right reason.** It reached the code, and its assertion shows the wrong result. A test that never failed may not be able to. When one passes the first time, make sure that a wrong version would fail it.
* **Take the expected result from the contract, never from the code.** A result that the code worked out repeats the code's mistake, and the test passes. One exception: a test that records what old code does now. That stays an observation until the user says that it was meant.
* **Only a decision changes an expected result.** When an old test fails, find out first: did the code break the contract, did the contract change, or is the setup wrong? Fitting the test to the code hides the break.
* **Show a rule with examples that differ in one fact.** The ordinary example also passes with a wrong rule. Beside it stands one that catches a wrong version that somebody could really build: just before the limit, on it, and just after it.
* **A fake refuses what the real one refuses.** Otherwise your tests pass on behavior that the real one doesn't have. Run the same tests against both, and let the fake return copies.
* **Read a stored result through a fresh connection.** Code that answers "done" without saving passes a test of the reply alone.
* **Force a race, and don't hope for one.** Stop the code between its check and its write, and let a second writer try.
* **Run the tests on your commit.** When others work in the same folder, their unfinished changes are in your run, too.
* **A pass proves only what ran.** Say what was skipped, and what stays open.

### 3) Integration Tests Second Only When Needed

Integration tests are required when behavior cannot be proven safely via mocks/unit tests.

Use integration tests when at least one is true:

* Correctness depends on real interactions across multiple components (e.g., concurrency scheduling, orchestration behavior, serializer/codec correctness across layers).
* Mocking would require re-implementing the system under test or would make the test meaningless.
* The integration is the contract (e.g., plugin wiring, adapter boundaries, real concurrency primitives).

Rules for integration tests:

* Keep them **scoped**: integrate only the minimal set of real components needed.
* Make them **explicit**: use clear naming and markers (e.g., `@pytest.mark.integration`) if the repo uses them.
* Ensure they remain **repeatable** and not environment-dependent unless explicitly documented.

### 4) Coverage Target 95 Percent or Higher Non-Negotiable

#### Agents run the tests

* Run the tests yourself, and say what ran, on which commit, and what failed or was skipped.
* Name a coverage number only when you measured it in this run, and say for which modules. A number for a part says nothing about the whole.
* What you didn't run or measure is **"Not run."**, with the reason. Never guess.

#### While you write tests, go by density

The heuristic below tells you early whether tests are missing. Measure the coverage once the change is complete.

**Default Path - Test Density (While Writing):**

Use it until you have a measured number.

* **Baseline density:** target **>= 10 tests per 100 LOC** for the changed/covered module(s).
* **Dense / high cyclomatic complexity code:** increase target to **>= 20 tests per 100 LOC** when the code shows any of the following:

  * high cyclomatic complexity (many branches/guards)
  * heavy error-path logic
  * concurrency / locking / ordering constraints
  * lifecycle/cleanup state machines
  * non-trivial invariants (dirty tracking, revalidation, promotion semantics)

These are heuristics - not a license to create filler tests. Every test must still meet the quality criteria below.

**Follow-Up Path - Measured Coverage:**

* Target: **>= 95% line coverage** for the relevant package/module(s).
* Run the suite with coverage on the finished change, and report the output.
* When you could not run it, say **"Not run."** with the reason, and do not guess.

When the coverage is below target, add tests by increasing **branch/error/lifecycle** coverage - not by adding filler assertions.

We target **>= 95% line coverage** across the library.

* Heuristic: we want at least **10 tests per 100 LOC**, but do not game it. If you have 95 percent or higher coverage but fewer than 10 tests per 100 LOC, that's acceptable.
* Coverage must not be "gamed" (no meaningless tests whose only purpose is to execute lines).

**Where we focus coverage:**

* Public API contracts
* Critical branching logic
* Error paths
* Lifecycle/cleanup behavior
* Concurrency-sensitive behavior (as testable)

If a component cannot reasonably hit the coverage target (rare), document the reason and the mitigation (integration coverage, property tests, or explicit exclusion with rationale) **and ask before applying exclusions**.

### 5) Truthful Validation Reporting

When reporting validation status:

* Only claim unit/integration/coverage runs if you actually ran them.
* If not run, say **"Not run."**
* If recommending commands, be specific and repo-consistent. Do not invent a workflow that contradicts repository docs.

### 6) Fixing Broken Base Code While Writing Tests

If you find mistakes while writing tests (bugs, incorrect docstrings, missing cleanup, race conditions):

* Raise them as issues rather than fixing them silently.
* If you have explicit permission to fix them, follow all rules in this document (docstrings, cleanup, scope control, tests).
* Do not fix unrelated mistakes outside your declared scope.
* If the mistakes block your work, explain the situation and ask for guidance.
