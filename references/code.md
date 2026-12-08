# Code

Reading cost exceeds writing cost. Code that compiles and passes every
metric can still be slop when it reads like a tutorial instead of a
maintained codebase. This reference is the taste layer linters cannot
express: rules with a smell, not a shape.

## Comments

- **Narration:** a comment restating the statement below it. The code
  already says it; the comment will go stale.
- **Empty docblocks:** documentation that repeats the signature.
- **Placeholders left behind:** TODOs naming no task, "your code here",
  "add error handling" markers shipped as final.
- **Closing labels:** end-of-block markers on braces.
- **Decorative banners:** separator art, step-by-step narration, emoji
  markers, section labels restating the obvious.
- **Density:** a comment on every trivial line.

A surviving comment explains why, names an invariant, or warns about a
non-obvious constraint: business logic, architecture, security,
performance trade-offs, protocols, API contracts, workarounds, edge
cases. One line; two only when the second carries a new fact.

## Naming

- **Generic placeholders:** data, result, temp, value, item, info,
  helper, numbered variants of real names.
- **Over-descriptive run-ons:** names that narrate their own derivation.
- **Suffix abuse:** Helper, Manager, Util, Wrapper, Service attached to
  things that are none of those.
- **Type in name:** the type repeated inside the identifier where the
  language already states it.
- **Synonym cycling:** the same concept renamed across files for
  variety. One concept, one name, everywhere.

## Over-engineering

- **Premature interface:** an abstraction with one implementation and no
  second one in sight.
- **Single-method class:** a type whose only job is holding one
  function.
- **Speculative generality:** parameters, hooks, and config for cases
  that do not exist.
- **Wrapper chains:** layers that forward calls without adding
  behavior, validation, or translation.
- **Pattern tourism:** design patterns applied where a function or a
  plain struct carries the same load.

## Defensive overdose

- **Generic catch:** exception handling with no recovery path, logging
  and continuing as if handled.
- **Undistinguished errors:** one handler for failures that need
  different responses.
- **Missing timeouts:** external calls with no bound.
- **Validation theater:** checks on values the type system or the
  caller already guarantees.
- **Null-check carpets:** defensive branches on paths that cannot be
  null.

## Tests

- **Mock-everything:** every dependency mocked, so the test exercises
  the mocks instead of the behavior.
- **Assertion-free tests:** tests that run code and assert nothing
  observable.
- **Snapshot padding:** large snapshots nobody reads, standing in for
  assertions.
- **Happy-path only:** no failure case where the code has failure
  modes.
- **Test narration:** test names and comments restating the test body.

## Style fingerprints

- Uniform function lengths and identical file skeletons across modules.
- Comment density far above the surrounding codebase norm.
- Absence of scars: no workarounds, no dated decisions, no references
  to real constraints. Maintained code carries its history.
- Copy-paste growth: duplicated blocks where a shared function was the
  obvious move.

## Blockers

These outrank style findings. Report first, fix before merge:

- **Secret exposure:** hardcoded or logged credentials, tokens,
  private keys, or sensitive personal data; exceptions and debug logs
  carrying full headers, URLs, prompts, environment, or records.
- **Missing boundary checks:** no authentication or authorization at
  a trust boundary; validation performed after the input is parsed,
  interpolated, opened, queried, or sent.
- **Injection surface:** shell, SQL, template, path, archive,
  deserialization, or eval-style execution on unvalidated input;
  unrestricted file or network access.
- **Fake success:** swallowed failures, placeholder implementations,
  or fallback data hiding a broken production path.
- **Unbounded destruction:** destructive actions without scope
  limits, confirmation, backup, or rollback where the failure model
  needs them.
- **Unpinned remote execution:** build or dependency steps fetching
  and executing unpinned remote code.

## Reliability patterns

- **Retry cargo cult:** unbounded retries, no timeout or
  cancellation, no backoff, retries on non-idempotent operations, no
  terminal failure path.
- **Error erasure:** broad or empty catches and generic null/false
  returns concealing the cause (extends Defensive overdose).
- **Dependency inflation:** a package added for a trivial operation,
  a duplicate library, an unmaintained or unpinned dependency.
- **Configuration cosplay:** flags, factories, plugin systems, or
  injection added without a real variation point.
- **Nondeterminism:** tests depending on wall-clock time, randomness,
  network, filesystem order, locale, or shared mutable fixtures.
- **Async gaps:** missing cancellation, leaked tasks or resources,
  races on shared state, blocking calls inside async paths.
- **Boundary confusion:** domain logic mixed with transport,
  persistence, CLI, or vendor SDK details so failures cannot be
  isolated or tested.
- **Comment theater:** comments claiming a property (secure, robust,
  production-ready) the code does not enforce. A property claim in a
  comment requires the invariant in code.
- **Diff-anchored comments:** comments narrating what changed instead
  of the current invariant. Version-scoped files (changelogs,
  migrations) excepted.

Priority order in review: data loss, privilege, execution,
disclosure, correctness, then style. Logging, retries, interfaces,
and configuration are judged against the failure model and the
variation point, never added or removed by default. Never execute
code under review to audit it; state what was scanned, what was not
run, and what risk remains.

## Verdict bands

Per rule, per file:

- **CLEAN:** pattern absent.
- **SUSPICIOUS:** present in small amounts; flag and discuss.
- **INFLATED:** present extensively; verbose but functional; remediate.
- **CRITICAL:** extensive fingerprint presence; full review before
  merge.

Report as a ledger: file, verdict, top findings, suggested action.
Severity is reader cost, not detection confidence. Behavior fixes are
out of scope here; slop fails at human utility, not correctness.
