# Changelog

## 1.17.0 (2026-12-12)

- Technical-span pattern: fenced and inline code, URLs,
  paths, commands, headings, and table rows survive a prose
  edit verbatim. Instruction and memory files are the sharp
  case; edit intensity scales prose only, and an in-place
  overwrite keeps a backup until the span check passes.
  check_slop.py --source now reports technical spans in the
  source that the draft lost; a missing span gates the exit
  code and lands in SARIF as technical-span-missing.
- Length-stable lexical pattern and MTLD in the
  distributional statistics: mean sequential run holding
  type-token ratio at or above 0.72, forward and backward,
  reported only at 100 words or more. Plain type-token
  ratio compares nothing across lengths; MTLD and
  moving-average TTR are the figures that travel, still
  diagnostics under the measured-evidence pattern.
- Directionality in ui.md and the UI scan: physical
  left/right properties counted against logical
  properties; four or more physical with no logical flags
  physical-direction, because that layout breaks under
  RTL. Directional icons flip; media controls and charts
  do not.
- Corpus grows to 29 fixtures (RTL physical-direction
  pair); gates hold at recall 1.0, precision 1.0, zero
  false positives. Evals grow to 65 cases (instruction-
  file preservation, MTLD comparison, RTL direction,
  edit intensity). Iteration 17: 285 assertions total,
  new-case 12/12 (self-graded under the self-scorer
  pattern); span, MTLD, and direction evidence comes
  from the checker on fixtures. Trigger queries: 50
  should, 11 should-not. The rule pack records the
  technical-span and directionality checks at 1.17.0.
  Package and plugin versions synced to the release.

## 1.16.1 (2026-12-12)

- README Use section trimmed: structural-share catalog removed;
  the measurement-checks line already covers it.

## 1.16.0 (2026-12-12)

- Structural-share, identity-deferral, and run-length
  patterns from a register-controlled measurement (2026:
  10 generated landing pages against 8 pre-LLM human texts
  including three selling READMEs). Labeled bullets ran
  53 to 100% of bullets against 0 to 11% human;
  exactly-three lists 6.3 to 15.9 per 1,000 words against
  0 to 2.0; longest-run flow separated completely.
  Eighteen documents demonstrate, not validate: shares
  report denominators and require counts beside density.
  First-person and lexical-diversity gaps collapsed under
  the register-matched baseline, so baselines stay
  adversarial. check_slop.py reports structural statistics:
  labeled-bullet share, fragment share, mean longest run,
  sentences clearing a ten-word run, comma-couplet and
  imperative headings, opening identity.
- Looseness-calibration and anti-convergence patterns:
  calibration against frozen strong snapshots beside slop
  fixtures, visible-copy scoping, count plus density,
  suppressions and baselines never count as fixes;
  direction excludes the category default and its
  predictable opposite.
- Claude Code plugin route: .claude-plugin/plugin.json
  points at the root skill (skills: "."), marketplace.json
  lists it, so no second copy of SKILL.md exists to drift.
  README shows the two install commands.
- Corpus grows to 27 fixtures (structural slop and clean
  pair; the slop fixture carries clean vocabulary and
  flags on labeled-bullet share alone). Gates hold at
  recall 1.0, precision 1.0, zero false positives. Evals
  grow to 61 cases (labeled-bullet wall, identity
  deferral, anti-convergence, looseness calibration).
  Iteration 16: 273 assertions total, new-case 14/14
  (self-graded under the self-scorer pattern); structural
  evidence comes from the checker on the corpus pair.
  Trigger queries: 48 should, 11 should-not. The rule pack
  records the structural checks at version 1.16.0.

## 1.15.0 (2026-12-12)

- Code scan ships: check_slop.py runs Python files through
  an AST complexity scan (per-function cyclomatic
  complexity, nested functions scored separately).
  Findings: code-peak-complexity (peak at 20 or more),
  code-entrypoint-accumulation (main holds the peak),
  code-complexity-cluster (three or more at 20 or more).
  Absolutes decide; the complexity-share ratio rides
  beside them, because trivial helpers dilute it while
  the peak grows (measured: ratio 0.82 to 0.49 while peak
  climbed 18 to 32, no function split). Findings gate
  the exit code and land in SARIF. Corpus gains a code
  pair (25 fixtures, gates hold at recall 1.0, precision
  1.0, zero false positives).
- Patching-incentive pattern: iterative degradation is
  an incentive shape, not an ability gap (zero
  spontaneous refactorings across 25 checkpoint
  transitions under default prompting; 6 of 6 under an
  isolated refactor instruction). Constraints from the
  first checkpoint flatten the complexity slope at lower
  cost; periodic external refactoring doubled cost and
  cut pass rates. Code gains the patching-incentive
  section: entrypoint accumulation, broken-windows path
  dependence, absolute peak metrics.
- Cap-gaming gains ratio dilution and the threshold
  cliff. Two-instrument gains the representation rule:
  a score names its feature set and tokenization
  (tokenizer control alone moved a measured pipeline
  0.76 to 0.81; surface features capture tendencies,
  structural signals separated strongest).
- Package resolution records install behavior: npm
  install-time scripts and PyPI sdist-only latest
  releases, stated per package; on a suspicious_new
  name the install code is part of the finding. Live
  run: an established package verified with its
  postinstall stated, an invented name not_found.
- Terminal install route: pyproject.toml packages the
  checker as anti-ai-slop-check, so uvx runs it from
  the repo with no clone. Verified by installing into
  a clean venv and running both modes.
- Evals grow to 57 cases (patching incentive, ratio
  dilution, install-script package, representation
  report). Iteration 15: 259 assertions total, new-case
  17/17 (self-graded under the self-scorer pattern);
  complexity and registry evidence comes from the AST
  and the registries. Trigger queries: 46 should, 11
  should-not. The rule pack records the code checks
  and install behavior at version 1.15.0.

## 1.14.0 (2026-12-11)

- Package resolution ships: check_slop.py extracts package
  names from install commands (pip, poetry, npm, pnpm,
  yarn, bun, cargo) and, with --online, resolves each
  against PyPI, npm, or crates.io. Statuses: verified
  (age 365 days or more), exists, suspicious_new (under
  90 days), not_found, check_failed with the source named.
  Existence alone never clears a name, because a
  hallucinated name can be registered by an attacker;
  age, repository, and downloads carry the verdict.
  Imports are never resolved: an import name is not a
  distribution name. Findings gate the exit code and land
  in SARIF as package-not-found and
  package-suspicious-new. Live run: two real packages
  verified with age and repository evidence, two invented
  names not_found.
- Package-existence pattern: hallucinated names persist
  (19.7% of 2.23M samples, USENIX Security 2025; 4.62 to
  6.10% in a 2026 five-model replication, 127 names all
  five invent identically), and most are conflations of
  two real names, which edit-distance checks miss.
- Length-flip pattern: rhythm rules flip with length.
  At about 75 words uniform rhythm is the stronger shape
  and manufactured variance is the tell; variance targets
  belong to long-form text. Copy gains the short-form
  rule, including never splitting a dash into a period
  to fake burstiness.
- Material-bank pattern: specificity comes from the
  author's own material gathered before drafting; detail
  from model stock is fabrication. Corrections from the
  author's edits record as rules with the edit that
  taught them. Collective-voice pattern: model
  imitations of an author resemble each other less than
  the author's own texts do (744-sample paired corpus,
  2026), so voice work measures against the author's
  spread across samples.
- Code gains clone and fallback shapes: versioned
  `_v2` clones as two owners for one job, try-import
  stub fallbacks and attribute-probing chains as hedges
  that convert deployment errors into wrong behavior,
  one pattern-class per cleanup commit, and justified
  findings recorded exempt instead of re-flagged.
- Distributional statistics gain hapax ratio, word
  entropy, and non-stopword ratio (interpretable-feature
  measurement, 2026: hapax carried the most weight;
  the 22.2% false-positive rate on independent writing
  keeps all three diagnostics under the base-rate
  pattern). The rule pack records the package checks
  and the lexical diagnostics at version 1.14.0.
- Evals grow to 53 cases (package verification,
  length-flip rhythm, versioned-clone cleanup,
  material-bank specificity). Iteration 14: 242/242
  assertions pass, new-case assertions 15/15
  (self-graded under the self-scorer pattern); package
  evidence itself comes from the registries. Trigger
  queries: 44 should, 11 should-not. Corpus gates hold
  at recall 1.0, precision 1.0, zero false positives.

## 1.13.0 (2026-12-11)

- Online reference resolution ships: check_slop.py --online
  resolves each DOI and arXiv identifier (Crossref for
  publisher metadata, OpenAlex for coverage and retraction
  state, the DOI handle API for existence, the arXiv API
  for preprints) and compares any cited title beside the
  identifier with the resolved title. Statuses stay
  distinct: verified (similarity 0.90+), possible_match
  (0.75-0.90, author checks), mismatch (the identifier
  belongs to a different work), needs_correction (field
  conflict or retracted), resolved (no cited title to
  compare), not_found, check_failed with the source named.
  A failed source never counts as fabrication; an entry
  with no identifier gets no fabrication verdict. Online
  findings gate the exit code and land in SARIF as
  reference-mismatch, reference-needs-correction, and
  reference-not-found. Live run on four identifiers:
  verified, mismatch, not_found, resolved all correct;
  two bugs found and fixed in the run (handle-API 404,
  cross-reference title bleed).
- Base-rate pattern: a tell's weight is its lift over the
  matched population's base rate. In 15,594 pre-ChatGPT
  student essays against 600 model essays (2026), one core
  sign appears in 13.4% against 15.0%; two or more
  distinct core signs in 0.3% against 2.0%. The checker
  reports distinct sign classes beside density; counting
  rules fixed before the count, with an independent
  recount, join the measurement discipline.
- Code gains the volume-quality pattern: volume predicts
  structural degradation in agent output, more capable
  models produce more bloated and coupled code, and
  neither passing tests nor detailed prompting mitigates
  it (Zhu, Tsantalis and Rigby, ASE 2026). The control is
  a pre-generation budget: module boundaries, coupling,
  volume per task.
- Verification-order and citation-integrity text now
  describe the shipped online step. README names it. The
  rule pack records the online sources, thresholds, and
  statuses plus the base-rate rule, at version 1.13.0.
- Evals grow to 49 cases (online reference resolution,
  base-rate single sign, volume-quality code, retracted
  citation). Iteration 13: 227/227 assertions pass,
  new-case assertions 20/20 (self-graded under the
  self-scorer pattern); the online evidence itself comes
  from independent indexes. Trigger queries: 42 should,
  11 should-not. Corpus gates hold at recall 1.0,
  precision 1.0, zero false positives.

## 1.12.0 (2026-12-11)

- Judge-limit pattern: model judges agree with human slop
  labels at kappa 0.01-0.03, under-flag about fivefold,
  and extract spans at precision 0.14 and recall 0.11
  (Shaib et al., arXiv:2509.19163, rev. 2026-01-24).
  Deterministic exit codes gate; model scores steer;
  severity and confidence report as separate axes; a
  structural finding carries its artifact or is not a
  finding. Inversion and mirror tests join the common
  sense tests.
- Verification-order pattern and offline reference-shape
  checks in check_slop.py: DOI and arXiv identifier
  shape, ISBN-13 checksum, malformed reference
  candidates. Shape decides nothing about resolution;
  the report states resolution was not checked, and a
  cited title must match its resolved title.
- Audit-convergence and cap-gaming patterns: a
  non-convergent audit is generating, not detecting
  (four-week fleet census, 2,810 issues: weekly model
  audits with zero run-to-run overlap, near-limit bands
  growing under structure caps, one copy changed without
  its mirror as the largest class). Code gains gate
  placement, near-limit band ratchets, mirror drift with
  a four-question pre-PR check, and reviewer-brief axes.
- Rebuild pattern: opt-in rebuild of model-drafted
  sections from a keyword claim ledger by a writer that
  never sees the original, deletions recorded, protected
  numbers and citations verified, shared-wording share
  reported. Never for author-written text or Methods and
  Results. --source now reports new numbers and the
  shared four-word-sequence share.
- Academic register gains evidence-status form (one
  study singular past tense, a body plural, mechanisms
  modal; 466 prior-literature sentences coded by
  evidence status), defined-term stability with the
  reader-confusion test, reporting-verb choice from what
  was measured, connective preservation (human authors
  open about a third of sentences with a connective,
  models about 6%), clause chaining, paraphrastic
  repetition, empty preview sentences, a
  reader-expectation final check, and preserved academic
  forms. The checker reports flattened-evidence,
  clause-chaining, repeated-phrase, and reporting-verb
  candidates.
- Distributional statistics gain moving-average
  type-token ratio (window 50), mean adjacent
  sentence-length delta, and compression ratio, all
  labeled diagnostics under the cap-gaming pattern. The
  rule pack records the judge-limit basis, the reference
  checks, and the diagnostic rule.
- Corpus grows to 23 fixtures (reference-shape slop and
  clean pair); gates hold at recall 1.0, precision 1.0,
  zero false positives. Evals grow to 45 cases
  (verification order, evidence-status form, rebuild,
  cap gaming and mirror drift). Iteration 12: 207/207
  assertions pass, new-case assertions 23/23
  (self-graded under the self-scorer pattern). External
  comparison on three tasks: tells-left ties clean for
  baseline and skill; claims changed separates them
  (baseline 3 of 3 tasks, skill 0 of 3). Trigger
  queries: 38 should, 11 should-not.

## 1.11.1 (2026-12-11)

- README Use section trimmed: check-type catalog replaced with
  the two check categories; rule-pack version constant synced
  to the release.

## 1.11.0 (2026-12-11)

- Variance-gap pattern: model text can match human means
  while missing human spread (40-metric forensic
  benchmarking, 2026: lexical metrics converge while
  structural and punctuation gaps widen). Audits report
  spread beside every mean; the checker computes length
  IQR and a variance_gap verdict (mean in band, cov under
  0.35, IQR at most 6).
- Claim-evidence pattern and an academic register section
  in writing.md: assertive claims bind to citation, figure,
  dataset, or method in the same passage; significance
  openers cut; venue calibration against the author's
  accepted work; citation integrity; grant aims bind to
  feasibility facts with first-page primacy; editing never
  removes a disclosure. check_slop.py reports academic
  statistics: citation density, evidence-gap candidates
  (assertive claims with no citation or number in the
  sentence), significance openers.
- Code gains issue survival: introduced issues tracked to
  closure, not only delta metrics (302,600 AI-authored
  commits: 22.7% of introduced issues still present at the
  latest revision). Cleanup reports introduced, closed,
  and surviving counts.
- UI scan gains layout-property animation, heading-order
  skips, div-built modals, and confirmshaming opt-outs,
  with matching patterns in ui.md.
- Rule pack gains per_model_weights: measured ratios with
  the model families each held in, reversed and model-split
  tells named, refresh rule stated. CI gains a rendered
  job: Playwright Chromium runs the dump producer live on
  a fixture and render_check.py gates the result, plus a
  rule-pack freshness check.
- Corpus grows to 21 fixtures (academic slop and clean
  pair, dark-pattern UI pair); gates hold at recall 1.0,
  precision 1.0, zero false positives. Evals grow to 41
  cases (academic claim-evidence, variance gap, issue
  survival, dark-pattern UI). Iteration 11: 184/184
  assertions pass, new-case assertions 15/15 (self-graded
  under the self-scorer pattern). Trigger queries: 34
  should, 11 should-not.

## 1.10.0 (2026-12-10)

- Chinese rates are now frequency-measured: the 2026 open
  corpus study (629 articles, 2.83M characters, five models
  against human writers) tested 26 cited features and kept
  11. Writing gains zero-anaphora paragraph openers (4.4x),
  colon filler lists (9.4x; cue phrases 3.8x), ordinal
  subheadings (3.1x), personified metaphor vehicles (7.3x),
  and concrete-number preservation (human text carries
  roughly 3x the figures). Reversed tells named as
  never-flag: metaphor frequency (0.42x), rhetorical
  questions (0.06x), sentence-length uniformity (0.87, no
  difference). Per-model spread up to 47x stated; no pooled
  rate presented as a universal tone.
- Tell-expiry pattern: weighted tells carry model family
  and measurement date, re-profiled on each model-family
  release and at least quarterly. The rule pack records
  tell_metadata (measurement basis per language, refresh
  rule) and the Chinese reversed never-flag set.
- Code gains trajectory slop: agent work judged by delta
  in volume, complexity, and maintainability debt against
  the task requirement (2,268-run measurement: pass rates
  stayed narrow while deltas ranged widely). One final
  cleanup pass barely reduces it; monitor-triggered
  cleanup at breakpoints reduces it most at lower cost.
- Copy gains social density rules: first-screen hook
  checked on the truncated render, emoji and vocabulary
  judged by density band, reveal bridges and staccato
  stacks, forced rhythm as its own tell.
- Rendered harness ships its producer: scripts/
  dump_styles.mjs (Playwright) emits the computed-style
  dump render_check.py consumes, with effective-background
  resolution and focus probing. Syntax-checked; the
  consumer regression passes on a synthetic dump. Live
  producer run pending a Playwright install.
- check_slop.py --lang zh gains colon-list lines and cue
  phrases, ordinal headings, zero-anaphora openings,
  concrete numbers per 1,000 characters, translationese
  set, and em-dash rate, with the reversed tells named in
  output. Corpus grows to 17 fixtures (measured-Chinese
  slop and a clean pair carrying metaphor, rhetorical
  questions, and concrete figures); gates hold at recall
  1.0, precision 1.0, zero false positives. Evals grow to
  37 cases (measured Chinese, trajectory code slop, social
  caption density, tell expiry). Iteration 10: 169/169
  assertions pass, new-case assertions 14/14 (self-graded
  under the self-scorer pattern).

## 1.9.0 (2026-12-10)

- Cross-language habit pattern: four habits measured in all
  seven languages of the 2026 matched corpus (not-only-but-
  also framing, key-rating, especially, summary formulas),
  each with a keep condition; document rates are tendencies,
  not per-text proof. Vocabulary-independent pattern:
  sentence-length and statistical-law features separate
  human from model text with no word list, so the
  distributional layer runs where no measured list exists.
  Spanish rating rates are now frequency-measured (71%
  against 7%); Chinese remains convergent-reported, and
  the skill says which. Translationese persistence: the
  model signature survives translation, weaker than in
  generation, so translated drafts get the same audit.
- Rule-pack parity: check_slop.py --export-rules emits
  rules/slop-rules.json generated from the checker (schema
  anti-ai-slop-rules/1), so non-Python consumers enforce
  the same lists, weights, and thresholds with stable ids.
- Rendered harness: scripts/render_check.py checks a
  browser computed-style dump at each shipped width
  (contrast, 12px text floor, 24px tap targets, focus
  visibility, accessible names, missing-at-width), with
  text over images unmeasured until sampled.
- UI scan gains zoom-disabled, positive-tabindex, tiny-
  text, focus-outline, 100vh, and icon-only-control
  checks; contrast failures report the nearest passing
  foreground. Checker gains cross-language habit counts
  and measured Spanish rating statistics.
- Corpus grows to 15 fixtures (accessibility slop and
  clean pair); gates hold at recall 1.0, precision 1.0,
  zero false positives. Evals grow to 33 cases (measured
  Spanish, rule-pack parity, rendered harness,
  cross-language habits). Iteration 9: 155/155 assertions
  pass, new-case assertions 16/16. Trigger queries: 30
  should, 11 should-not.

## 1.8.0 (2026-12-10)

- Paired-delta pattern: a rewrite is judged by its delta from
  the source. Paired measurement shows model rewriting drifts
  one way (longer words, nominalizations, passive
  constructions, and commas up; contractions, questions, and
  first person down); a uniform drift the brief did not ask
  for gets reverted. Profile-limits pattern: a voice profile
  extracts only small-sample-supported features (function-word
  rates, sentence spread, punctuation habits), and the author
  arbitrates resemblance. Measured-surface pattern: contrast
  ratios computed from actual pairs, states exercised on the
  rendered page; a screenshot cannot show a failing ratio.
  Context-budget pattern: review reads the change plus its
  callers, tests, and touched invariants, and review quality
  is coverage with false positives, not comment count.
- check_slop.py: --voice-sample reports per-author profile
  deviations against the sample's own spread, with sample-size
  guards (paragraph and function-word metrics gated on
  counts that carry signal). --source reports rewrite delta
  with a formalization-drift verdict across seven axes.
  Distributional statistics gain contraction, question,
  long-word, and passive-construction rates. UI scan computes
  contrast ratios for solid pairs declared in one rule, flags
  pairs under threshold (4.5:1 body, 3:1 large text), and
  counts translucent or gradient pairs as unmeasured.
- Writing: formalization-drift and voice-profile-deviation
  patterns with keep conditions. UI: measured-contrast and
  rendered-state evidence under access blockers. Code:
  diff-context blindness and review-volume substitution.
- Corpus grows to 13 fixtures (contrast slop and clean pair);
  gates hold at recall 1.0, precision 1.0, zero false
  positives. Evals grow to 29 cases (voice profile,
  formalization drift, measured contrast, diff-context
  review). Iteration 8: 139/139 assertions pass, new-case
  assertions 20/20. Trigger queries: 28 should, 11 should-not.
- README checker line now names voice-profile, rewrite-delta,
  and computed contrast reports.

## 1.7.0 (2026-12-10)

- Distributional layer: tells split into rare-and-damning
  constructions (span rules) and common-and-weak aggregate shape
  (distributional measurement). New two-instrument, numeric-brief,
  and self-scorer patterns in SKILL.md. Measured-evidence gains
  tell inversion: tuning overshoots, so lexical diversity and
  self-repetition flipped direction between 2022 and 2026 model
  generations; editing against an inverted tell makes a draft
  worse while its score improves. Voice-sample gains per-author
  distribution targets and register direction (machine work email
  fails by excess casualness; the fix makes it less casual).
- Writing: subordination density (commas per sentence),
  specificity absence, variance over mean, lexical-diversity
  inversion, and email overshoot patterns. Chinese (zh) section
  under the language gate: sweeping openers, mechanical
  connectors, sequence scaffolding, contrast symmetry,
  nominalized verb forms, modifier chains, rating phrases,
  translationese, script and register preservation, each with a
  keep condition. Rates convergent-reported, not yet
  frequency-measured, and the skill says so.
- check_slop.py: distributional statistics (commas per sentence,
  length variance, short-sentence share, bimodal shape,
  first-person and proper-noun density, type-token ratio);
  --lang zh tell sets with contrast, sequence, and
  modifier-chain statistics; UI scan gains uniform hover-scale,
  stock AI icon, and decorative blob checks.
- Code: frontend framework patterns (derived-state effects,
  fetch-in-effect, trivial memoization, unstable keys, disabled
  hook rules, needless client boundaries, clickable
  non-controls, utility-class drift), each with a leave-it-when
  condition, plus rendered-evidence cleanup proof.
- UI: direction before passes (character, color homes, one
  signature detail from the product's materials, then a fixed
  pass order), uniform hover motion, stock AI iconography.
- Corpus grows to 11 fixtures (distributional slop with clean
  vocabulary, Chinese slop and clean pair); the corpus gate now
  flags the distributional cluster. Gates hold at recall 1.0,
  precision 1.0, zero false positives.
- Evals grow to 25 cases (Chinese gate, distributional tells,
  React code slop, tell inversion). Iteration 7: 119/119
  assertions pass, new-case assertions 21/21. Trigger queries:
  24 should, 11 should-not.
- README checker line now names distributional checks and the
  three languages.

## 1.6.4 (2026-12-09)

- README rescan: removed the example echo ("rewrites what fails"
  stated in both the example prompt and the prose) and the
  repeated "The" paragraph opener.

## 1.6.3 (2026-12-09)

- README example prompt is generic ("this file"). The README.md
  example read as the skill's scope. Usage-in-prose pattern now
  states the example carries the product's scope.

## 1.6.2 (2026-12-09)

- Usage-in-prose pattern: docs that describe usage in sentences
  instead of showing the command or an example prompt. Checker
  gains announcement-phrase hits. Eval case 21 guards it.
- Self-application rule: a round report citing only checker output
  for the skill's own text is invalid; findings are listed per
  README section.
- README Use section now shows an example prompt.

## 1.6.1 (2026-12-09)

- README Use section rewritten: the old text listed three file
  types to say "any file", then spent a sentence announcing the
  checker runs standalone. Both facts now stated once, plainly.

## 1.6.0 (2026-12-09)

- Public-surfaces checklist adopted: references/public-surfaces.md
  covers repo description, topics, README first screen, package
  description, release notes, and the install command, with
  per-surface pass rules and a read-back evidence record. New
  public-surfaces pattern in SKILL.md; routing row added.
- SARIF output: check_slop.py --sarif emits SARIF 2.1.0 with
  stable rule ids and line locations for text and UI modes, so
  findings land as code-scanning annotations. Exit code still
  gates CI.
- Spanish under the language gate: writing.md gains the Spanish
  section (stock openers and closers, connector pileup, rating
  calques, translationese, regional preservation, register
  restraint). check_slop.py --lang es swaps in Spanish tell sets
  and keeps English lists off; rates are convergent-reported, not
  yet frequency-measured, and the skill says so.
- Blind A/B protocol in eval.md: label-stripped, randomized,
  scored before unblinding, with a scope gate and recorded pairs.
- Corpus grows to 8 fixtures (Spanish slop and clean pair);
  gates hold at recall 1.0, precision 1.0, zero false positives.
- Evals grow to 20 cases (public surfaces, Spanish, SARIF CI).
  Iteration 6: new-case assertions 13/13 pass, regression gates
  green. Trigger queries: 21 should, 11 should-not.

## 1.5.0 (2026-12-09)

- UI scan: check_slop.py now scans HTML/CSS deterministically
  (stock purple accents, gradient text, colored and heavy
  shadows, glass on resting surfaces, radius and type-scale
  drift, raw hex scatter, layering escalation, transition abuse,
  missing reduced-motion path, placeholder labels, dead links),
  with token-drift checks against a DESIGN.md token block,
  reasoned waivers with stale-waiver reporting, and a
  first-viewport band (ship, deslop, reshape).
- UI: depth model (borders and tint steps; one neutral shadow
  for floating layers only), graphic coherence with the belongs
  test, repair-before-removal for proof elements, token-layer
  discipline, surface types with variance/motion/density dials,
  and the first-viewport count.
- Language-gate pattern: tell sets are language-specific; the
  fidelity and discourse layers transfer, word lists apply only
  where measured for that language. Density pattern: weighted
  tells per 1,000 words, reported by the checker, with
  measured-tell rates excluded on short samples.
- Writing: search-shaped slop (restated question, equal-depth
  subtopics, unverifiable examples, restating summary, citation
  and image mismatch) with lateral verification; non-English
  guidance under the language gate.
- Labeled corpus gate: evals/corpus with slop and clean fixtures
  for text and UI; scripts/run_corpus.py scores recall,
  precision, and false positives against gates in labels.json
  and runs in CI. Current: recall 1.0, precision 1.0, zero
  false positives.
- adapters/PROMPT.md: paste-anywhere prompt generated from the
  skill core for tools without skill support.
- Evals grow to 17 cases (UI scanner findings, repair-not-remove,
  search-shaped slop). Iteration 5: 81/81 assertions pass.

## 1.4.0 (2026-12-09)

- Discourse-layer pattern: a draft can pass every word-level check
  and still read as machine-written from its shape. The audit now
  runs on both layers, and a clean checker result settles the
  sentence layer only. Writing gains the discourse tell set (stated
  takeaways, manufactured closure, closing epilogue, atmospheric
  openers, front-loaded context, single-track structure, sensory
  rendering, vague unnamed references), judged as a cluster.
- Hollow-span pattern: weak spans are triaged as rewordable or
  hollow before any rewrite. Hollow spans are flagged with the
  missing material named, never rewritten into claims.
- Rating pattern: evaluative adjectives and importance phrases
  grade instead of describing. Each rating resolves to mechanism,
  measurement, or boundary, or is cut. Writing adds cadence-band,
  sentence-start monotony, and grammatical-standardisation checks.
- Register-gate pattern: discourse and rhythm rules scale to
  register and length, with suspended rules stated. Addition-trace
  pattern: every rewrite addition traces to the draft, thread, or
  supplied data, or it is cut and reported.
- Measured-evidence pattern extended: tell sets are model-specific
  and migrate per release, legacy-tell absence proves nothing, and
  generation versus editing traces are judged separately.
- Report structure gains hollow-span flags and a required
  cost-of-applying-every-finding line in audit mode.
- Code: weak-oracle tests, removable-mass minimization,
  compounding through imitation, iterative erosion across diff
  series, insecure template recurrence, and reviewer-cost
  asymmetry.
- check_slop.py: evaluative-rating and formulaic-closer phrase
  sets, cadence statistics (17-24 word band share, longest band
  run, sentence-start share, colon/semicolon/comma density).
- Evals grow to 14 cases (discourse layer, hollow span, evaluative
  rating). Iteration 4: 66/66 assertions pass. Trigger queries:
  18 should, 11 should-not.
- CI: a slop-check workflow runs the checker on README.md and
  SKILL.md and parses the eval fixtures on every push and pull
  request.

## 1.3.0 (2026-12-09)

- Measured-evidence pattern: tell weight comes from matched-human
  measurement per model and era. Reversed or weak tells never flag
  alone; the strongest measured tell still proves nothing about
  authorship. Voice-sample pattern: match a supplied author sample
  instead of a neutral register. Workflow gains a self-audit pass
  over the rewrite before rescoring.
- Writing: rather-than contrast (strongest measured tell),
  nominalization density, noun piles, distant dependencies,
  dropped-connector relatives, abstract metaphor nouns,
  demonstrative kickers, importance flagging, correlative bloat,
  self-answered questions, reversed-tell caution, genre
  conventions. Dialect watch gains load-bearing.
- Code: fabricated-evidence blockers (hallucinated APIs and
  packages with slopsquatting risk, plausible-but-wrong logic,
  type-evidence fabrication, test integrity, false success
  reporting), performance shape (N+1, eager pass chains,
  rate-limit blindness, domain invariant breaks), change shape
  (god functions, shotgun diffs, reinvented standard library,
  dead code, commit and PR prose), cleanup discipline (behavior
  locked before removal, deletions land separately from additions).
- UI: untouched library defaults, decorative bounce easing,
  macrostructure before styling, multi-width rendered
  verification, convergence test (the swap test for surfaces).
- Copy: encore paragraph.
- check_slop.py: measured-tell statistics (rather-than count,
  lists of three, nominalization density, light-verb
  constructions, self-answered questions, long-sentence share),
  abstract-metaphor and importance-phrase hits. The lists-of-three
  counter excludes four-item lists and matches three-word items.
- Evals grow to 11 cases (clean-file idempotence with a
  false-positive check, fabricated code evidence, measured
  tells). Iteration 3: 53/53 assertions pass, 0 false-positive
  findings on the clean fixture. Trigger queries: 16 should, 11
  should-not.

## 1.2.6 (2026-12-09)

- Writing: volatile-figure pattern. A number that changes faster
  than the surface carrying it goes stale in place; the figure
  lives in the document that updates with it, the static surface
  links there.

## 1.2.5 (2026-12-09)

- README and repo description say "marketing copy" instead of the
  bare field name "copy", which readers could not parse.

## 1.2.4 (2026-12-09)

- README rewritten after a full pattern scan: 129 to 85 words.
  Removed the internals list, the unverified competitor claims, and
  the file tour. Added the two facts a reader acts on: how to invoke
  the skill and how to run the checker directly. Checker: 0 banned
  hits; self-score 43/50.

## 1.2.3 (2026-12-09)

- Fixed SKILL.md frontmatter: the plain-scalar description contained
  a colon that YAML parsers reject, so `npx skills add` found no
  valid skill. Description is now a folded block scalar.
  check_slop.py validates frontmatter (name, description, plain
  scalar colon) so this cannot regress silently.

## 1.2.2 (2026-12-09)

- Contrast classification: earned, compressed, and decorative
  antithesis judged by evidence per side. Earned-term rule: a
  flagged word stands when nearby mechanism, measurement, or
  boundary earns it. Copula constructions judged by function.
  Vocabulary lists re-profiled against current corpora before
  entries change, since model word frequencies decay.
- Evals grow to 8 cases with an earned-contrast case.

## 1.2.1 (2026-12-09)

- Positioning: README states the four-field coverage, the artifact
  checker, and the fidelity gate as the differentiators, with
  `npx skills add` as the primary install route.

## 1.2.0 (2026-12-09)

- Pattern coverage expanded across all fields: writing +28, code
  +14, UI +11, copy +8, universal +5. New pattern classes include
  machine artifacts, copula avoidance, diff-anchored writing,
  paragraph reshuffling, code blockers, and UI state blindness.
- Core gains fidelity, evidence-boundary, brief-separation,
  idempotence, and false-positive patterns, plus a fact gate in the
  workflow: names, numbers, attribution, hedges, and placeholders
  verified on the exact final text, growth capped at 1.25x input.
- check_slop.py: machine-artifact detection (citation markup,
  tracking parameters, placeholders, invisible and confusable
  characters), copula/signpost/chatbot/treadmill/hedged-opener
  phrase sets, mid-2026 dialect watch list, paragraph statistics,
  degenerate-repetition ratio, fragmented-header detection,
  decorative-rule count, short-sample note, and --ignore-code /
  --ignore-quotes masking for exempt spans.
- Evals grow from 3 to 7 cases (fidelity preservation, machine
  artifacts, code blockers, UI state blindness). Iteration 2:
  34/34 assertions pass. README and SKILL.md score 0 banned hits
  under the new checker.

## 1.1.2 (2026-12-09)

- check_slop.py now reports structure: heading list and count, bullet
  count and ratio. The old README scored 0 banned hits while carrying
  6 headings and 11 bullets; structure is evidence the pattern pass
  judges, now visible in checker output.

## 1.1.1 (2026-12-09)

- README rewritten under the skill's own rules: 69 words, install and
  license only. The previous README listed the skill's internals as
  features and failed the implication and length tests.
- eval.md: self-application check added. The skill's own public text
  must pass its checker and score gate.

## 1.1.0 (2026-12-09)

- Restructured with Anthropic's skill-creator: pushy trigger
  description, report template, scripts/, evals/.
- Added scripts/check_slop.py: deterministic checker for banned
  vocabulary/phrases/openers, em dash density, filler adverbs,
  sentence rhythm, repeated trigrams.
- Added evals/evals.json (3 test cases with assertions) and
  evals/trigger_queries.json (14 should-trigger, 10 should-not).
- Iteration 1 evals: with-skill 14/14 assertions, baseline 13/14.
  Checker now matches verb forms (leverages, unlocks) and reports a
  watch list (robust, comprehensive, landscape, navigate, journey).

## 1.0.0 (2026-12-09)

- Initial release.
- Fields: writing, code, UI, copy. Universal patterns and eight common
  sense tests in the core; five-dimension scoring gate (35/50).
