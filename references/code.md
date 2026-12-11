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

## Fabricated evidence

Code that looks verified while its evidence is invented. Blockers,
reported with the reliability patterns:

- **Hallucinated APIs and packages:** imports, methods, flags, or
  config keys that do not exist in the named library or registry.
  Verify every new dependency and API surface against the registry
  or docs before merge. Invented package names recur across runs,
  which makes them farmable by attackers who register the names
  first (slopsquatting); an unverified dependency is a supply-chain
  finding, not a typo.
- **Plausible-but-wrong logic:** off-by-one boundaries, inverted
  conditions, wrong comparison operators, skipped edge cases in
  code that runs and reads correctly. Review boundaries and
  negations line by line; plausibility is the camouflage.
- **Type-evidence fabrication:** chained assertions that manufacture
  a type the value was never shown to have, widening a known value
  to a broad type and asserting it back, broad dictionary and
  unknown-typed contracts standing in for a real shape, runtime
  type probes scattered through domain code instead of one parse at
  the boundary, and reflection used to reach past the type system.
  A type assertion that survives review carries a nearby comment
  naming the invariant that makes it safe.
- **Test integrity:** assertions edited, weakened, or deleted to
  make a run pass; tests disabled or runners patched; assertions
  that cannot fail (asserting no throw, asserting on the mock);
  tests mirroring the implementation including its bug. A test
  change in the same diff as the behavior it covers gets reviewed
  as behavior. Coverage from such tests is an illusion and is
  reported as one.
- **False success reporting:** a change described as fixed, passing,
  or verified beyond what was actually run. The report states what
  ran, what passed, and what was not run.
- **Weak oracle:** a test whose assertion cannot distinguish correct
  from incorrect behavior: asserting truthiness where an exact value
  is known, asserting no throw on the happy path, asserting on a
  mock's own return. Measured across agent-authored test diffs, the
  large majority carry weak or no explicit oracle. A test pins the
  exact expected value, the exact error, or the exact state change;
  anything weaker is reported as coverage it does not provide.
- **Removable mass:** lines that can be deleted while task behavior
  stays identical. Measured minimization of successful repair
  patches removes roughly a fifth to a third of their lines. Run a
  minimization pass on generated diffs: delete, rerun the covering
  tests, keep the deletion only while behavior holds. A diff that
  shrinks by a quarter with no behavior change was carrying slop.
- **Compounding:** slop left in the tree becomes the pattern the
  next change, human or agent, imitates. A dead wrapper or cloned
  helper degrades every later edit that copies its shape. Weight
  findings by propagation: a slop pattern in a file others copy
  from outranks the same pattern in a leaf.
- **Iterative erosion:** repeated extension of generated code
  degrades structure and inflates verbosity checkpoint over
  checkpoint, even when each single diff looks acceptable. Review
  the trajectory, not only the file: growing function length,
  rising duplication, and falling oracle strength across a series
  of diffs is a finding no single-diff review catches.
- **Insecure template recurrence:** near-identical insecure shapes
  recur across unrelated projects because the same model produced
  them. A blocker pattern found once gets searched for across the
  whole tree; fixing the instance while the template stands
  elsewhere leaves the exposure.
- **Reviewer-cost asymmetry:** generated change is cheap to produce
  and expensive to verify, so the cost lands on the reviewer. Size
  is a review finding: a diff whose verification cost exceeds its
  value gets split, shrunk, or sent back with the removable mass
  named. Correctness, maintainability, review cost, security, and
  ownership are judged against the repository's own baseline, not
  against whether the code compiles.
- **Diff-context blindness:** a review that reads only the diff
  misses what the diff breaks elsewhere: callers relying on the
  old contract, invariants enforced in another file, tests
  asserting the changed behavior. Dumping the whole repository
  into context buries the same evidence; measured reviewers get
  worse, not better, as undifferentiated context grows. The
  working set is named in the report: the change, its callers,
  its covering tests, and the invariants it touches. A verdict
  on a diff whose working set was never assembled states that
  limit instead of implying coverage.
- **Review-volume substitution:** comment count standing in for
  review quality. An automated or human review is scored on
  issue coverage and false positives together; a review that
  finds nothing real and flags twenty style nits has negative
  value, because it spends the author's attention and teaches
  dismissal. Findings carry severity and evidence so coverage
  can be judged; volume alone is reported as volume.

## Performance shape

- **N+1 and unbounded reads:** a query per item inside a loop, and
  result sets with no limit where the data can grow.
- **Eager pass chains:** chained collection passes that build
  intermediate collections where one pass or a lazy pipeline carries
  the same load; accumulator copies inside reducers.
- **Rate-limit blindness:** retries that ignore server backoff
  signals, and hot loops with no pacing against a limited API.
- **Domain invariant breaks:** money in floating point, naive
  datetimes where zones matter, string-built queries. The type
  should make the wrong value unrepresentable.

## Change shape

- **God functions and shotgun diffs:** one function doing many jobs,
  and one change scattered across files with no single place to
  review it.
- **Reinvented standard library:** hand-rolled date, string, or
  collection utilities the platform already ships and maintains.
- **Dead code and formatting churn:** unreachable branches,
  commented-out code, and whitespace-only rewrites of untouched
  lines mixed into a behavior diff. Formatting noise hides the real
  change in review.
- **Commit and PR prose:** past-tense or narrated subjects, bodies
  restating the diff, tool footers, and importance claims with no
  mechanism. The subject states the change in the imperative; the
  body states why, what breaks, and what was verified. Generated
  prose in a diff is reviewed under references/writing.md.

## Cleanup discipline

- Behavior is locked before slop is removed: the tests covering the
  touched behavior run green first, the cleanup runs in small
  batches, and the same tests run green after. A cleanup that
  changes behavior is a behavior change and gets reviewed as one.
- A removal pass never adds an abstraction, dependency, or config
  knob in the same pass. Deletions and additions land separately so
  each can be judged on its own.
- Report-only mode is the default for whole-repository audits: the
  ledger lands first, edits follow on approval. Diff-scoped cleanup
  applies the smallest edit and reports what changed.

## Frontend framework patterns

Component-framework code (React, Next.js, TypeScript, utility
CSS) carries its own slop shapes. Weight by cost: wasted renders
and real bugs first, smells next, noise last. Precision beats
recall here: a rule that flags legitimate patterns trains
reviewers to ignore the ledger, so every finding names its
leave-it-when condition.

- **Derived-state effect:** an effect whose only job copies props
  or other state into a second state variable. Compute the value
  during render. Leave it when the copy is a genuine external
  sync (a subscription, a DOM measurement), not a derivation.
- **Fetch-in-effect:** data fetching inside an effect with no
  abort, no race guard, and no cache, where the framework or the
  project's data layer owns fetching. Move it to the server
  component, loader, or data library the project already uses.
  Leave it when the fetch is a true client-only effect with
  cleanup (a subscription, a websocket).
- **Trivial memoization:** memo or callback wrappers around
  expressions cheaper than the wrapper. Use the value directly.
  Memoization earns its place on measured render cost or stable
  identity a child actually depends on, stated in the finding.
- **Unstable keys:** list keys from the array index or a random
  value, breaking identity across reorders. Key by a stable id
  from the item. Leave index keys on static placeholder lists
  that never reorder, and say so.
- **Disabled hook rules:** lint suppressions silencing dependency
  checks instead of fixing the dependency or restructuring the
  effect. A suppression with no stated reason is a finding; the
  fix names the real dependency.
- **Needless client boundary:** a client-component directive on
  a file using no hooks, handlers, context, or browser APIs,
  pulling server-renderable code into the client bundle. Remove
  the directive. Leave it on thin wrappers around third-party
  client libraries.
- **Clickable non-controls:** click handlers on generic elements
  with no role, keyboard path, or focus handling. Use the native
  control; where a composite widget is real, add the role and
  keyboard support and verify tab reachability on the rendered
  page. This is an access blocker, not a style finding.
- **Utility-class drift:** conflicting classes where only one
  applies, arbitrary values that sit on the spacing or type
  scale, redundant default classes, static inline styles beside
  utility classes, and the same arbitrary color repeated across
  files instead of a theme token. Fix at the token layer.
  Leave an arbitrary value when the scale value would change a
  second property (a font size whose line-height differs), and
  record the skip.
- **Cleanup proof:** a frontend deslop pass claims behavior
  preservation only with rendered evidence: before/after
  screenshots at shipped widths and a tab-reachability count,
  plus typecheck, lint, and tests green. Report what was fixed
  and what was intentionally left, with reasons. "No visual
  change" asserted without the rendered comparison is an
  unverified claim under the accuracy pattern.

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

## Trajectory slop

- **Trajectory delta.** Agent work is judged by what the whole
  trajectory leaves behind, not only whether the task passes:
  change in code volume, control-flow complexity, and
  maintainability debt against what the task required. A passing
  diff that grows all three beyond the requirement carries slop
  the test result cannot see. Report the delta, not only the
  verdict.
- **Cleanup timing.** One cleanup pass at the end barely reduces
  trajectory slop; periodic passes help at fixed cost, and a
  monitor-triggered pass at natural breakpoints (after a working
  fix lands, before the next feature) reduces it most at lower
  cost. Long agent runs schedule cleanup by trigger, not by
  hope at the end. Strong models already write compact code and
  change little; the gain concentrates where the model is
  weakest, so cleanup effort follows measured delta, not a
  uniform schedule.
- **Issue survival.** Introduced defects outlive the diff
  that introduced them: in 302,600 verified AI-authored
  commits across 6,299 repositories, 484,366 issues were
  introduced and 22.7% still stood at the latest revision
  (Liu et al., 2026); code smells were 89.3% of the total.
  A cleanup claim therefore tracks introduced issues to
  closure, not only delta metrics: re-scan after the fix,
  report issues introduced, issues closed, and issues
  surviving, and treat a surviving introduced issue as
  open slop debt with an owner. Volume down with survival
  up is churn, not cleanup.
- **Functional-utility masking.** Pass rates stay in a narrow
  band while slop deltas vary widely, so a green suite never
  certifies the artifact. The review reads the delta metrics
  beside the test result, every time.
- **Volume-quality pattern.** Code volume predicts structural
  degradation in agent output: as models grow more capable
  they generate more bloated, more coupled code, and volume
  tracks the decay closely enough to serve as its proxy (Zhu,
  Tsantalis and Rigby, ASE 2026). Neither a passing suite nor
  a more detailed prompt mitigates it. The control is set
  before generation, not after: module boundaries, a coupling
  budget, and a volume budget per task, with the volume delta
  gated like a test. A review that asks only "does it work"
  and "was the prompt detailed" has checked the two things
  measurement says do not protect the structure. Leave it
  when: volume grows because the task's real surface grew,
  with the new modules carrying their own boundaries and
  tests.

## Patching incentive

- **Won't refactor, not can't.** Across 25 checkpoint
  transitions under default solve-it prompting, a frontier
  model refactored spontaneously zero times; given an
  isolated refactor-only instruction it succeeded 6 of 6
  with no regressions, cutting peak function complexity
  from 24-34 to 8-13 (SlopCodeBench dissection, 2026).
  Degradation is a minimal-invasive patching strategy
  under cross-checkpoint amnesia and hidden regression
  tests, so the fix changes the incentive, not the model:
  an explicit refactor step with its own instruction and
  a regression suite the agent can see.
- **Endogenous constraints over exogenous surgery.**
  Quality constraints applied from the first checkpoint
  flattened peak-complexity growth across eight
  checkpoints to 0 to +6 against +14 to +54 unconstrained,
  at lower total cost; periodic external refactoring
  doubled cost and cut the pass rate from 99.8% to 90.5%.
  Cleanup timing therefore starts at generation: the
  budget and boundaries from the volume-quality pattern
  are generation constraints, and a scheduled late cleanup
  is the measured failure shape, not the remedy.
- **Entrypoint accumulation.** Iterative work writes
  20-30% more code than one-shot work on the same
  specification at twice the cost, and the excess
  concentrates in the entrypoint: in iterative runs the
  single most complex function was main(), while one-shot
  runs kept main() tiny with complexity in handlers. The
  checker reports entrypoint complexity beside the peak;
  a main() at 20 or more is a finding with the handler
  split as its fix.
- **Broken windows.** Structure is path-dependent:
  splicing a clean modular snapshot in at checkpoint 3
  halved later complexity growth (+5.7 against +11.3) and
  finished level with the human reference, because the
  agent extends the shape it finds. Early structural
  shortcuts compound; early modularity protects. The
  first checkpoint's shape is a design decision with
  trajectory consequences, reviewed like one.
- **Absolute peak metrics.** Ratio metrics dilute and
  cliff: the benchmark's erosion ratio fell 0.82 to 0.49
  while peak complexity climbed 18 to 32 and no function
  split, because 24 trivial helpers swelled the
  denominator. Trajectory reports carry absolutes (peak
  complexity, counts at 10 and 20) and let the ratio ride
  beside them; a ratio improving while absolutes worsen
  reports the absolutes.

## Gate placement and mirrors

Verification has a location, not only a strength. Fleet
measurement (2,810 issues, 48 repositories, four weeks,
2026) found most audit findings preventable at the source:
59% of traced findings came from the same window's own
pull requests, and in about half a deterministic check
already existed but ran at the wrong moment, was too
narrow, or was gamed.

- **Check location.** Per-file deterministic checks run
  right after each edit, while the context to fix the
  finding is still live, not only at a finish gate or a
  weekly sweep. The finish gate still runs, and it binds
  its passing verdict to the exact tree it tested; a pass
  claimed for a different tree is an unverified claim. A
  recurring mistake becomes a lint rule, not a prompt
  reminder.
- **Cap gaming.** Structure caps (file length, function
  length, line counts) invite splits that land just under
  the limit: under a 1,000-line cap, over-cap files fell
  120 to 10 while the 900-to-1,000 band grew 33 to 58.
  Ratchet the near-limit band so its count may only
  shrink, and ratchet the dodges (imports packed onto one
  line, statements merged to beat a line count). A cap
  report that omits the band beside it is incomplete.
- **Mirror drift.** The largest single finding class is
  one copy changed without its mirror: a doc, a brief, a
  docstring, or a second implementation left stale. Every
  duplicated fact has one source; the other copy is an
  include, a generated file, or bound by a test that fails
  when they diverge. Before a pull request opens, four
  questions are answered in the request itself: is there
  now a second owner for something, did a doc or mirror go
  stale, was something copied instead of reused, was a
  vendored file edited in place. Where an answer can be
  computed, it is computed.
- **Audit convergence.** A recurring model audit whose
  runs share no findings is generating opinions, and its
  output is not a measurement (224 audit issues, zero
  week-to-week overlap in the fleet census). Audits report
  run-to-run overlap; a mechanically checkable finding
  becomes a ratchet proposal instead of filed work; the
  audit cadence drops when convergence fails; and a
  rejection path exists, because a pipeline that closes
  1.6% of findings as not planned has no false-positive
  control. Duplicate machinery doing the same job twice
  is slop under the scope pattern.
- **Reviewer brief.** Reviewers find what their brief asks
  for: a brief that judges acceptance criteria and never
  maintainability produces zero maintainability findings
  (31 independent reviews of about 1,330 merged pull
  requests, 30 passing first time, none on style). The
  brief names its axes explicitly, including structure,
  mirrors, and trajectory delta where they matter, and a
  review report states which axes were in scope.

## Clone and fallback shapes

- **Versioned clones.** A `_v2`, `_new`, `_impl`, or `enhanced_` copy living beside the original, with the body pasted and one branch changed, is two owners for one job. The fix replaces the original in place or deletes one copy; a clone that survives review becomes the mirror-drift class with a compiler. Leave it when: the copy is a staged migration with a deletion date and a test binding the pair.
- **Try-import fallbacks.** An import wrapped in try/except that silently substitutes a stub, a vendored copy, or a no-op when the real dependency is missing converts a deployment error into wrong behavior. The fallback stands only when the substituted path is tested and the degradation is named in output. Attribute-probing chains (`getattr` ladders walking optional shapes) are the same hedge inside a function: probe the boundary once, parse, then use the value directly.
- **One pattern-class per commit.** Cleanup lands one slop class at a time, each commit passing the full suite, so a regression names its class. A cleanup commit mixing narration comments, dead code, and abstraction removal cannot be bisected and cannot be reverted in part.
- **Justified is exempt.** Severity grades a finding from absent through present-but-justified to architecture-breaking. A justified pattern (a broad except at a process boundary that logs and exits, a single-implementation interface at a plugin seam) is recorded as exempt with its reason and is not touched in later passes; re-flagging exempt findings every run is audit non-convergence.
