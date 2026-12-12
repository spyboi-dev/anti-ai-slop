---
name: anti-ai-slop
description: >-
  Detect and remove AI-slop patterns across writing, code, UI, and marketing copy. Use this skill
  whenever writing or editing a README, docs, release notes, posts, emails, papers, grant proposals, landing copy, or interface
  text; whenever reviewing code, comments, or tests for quality; whenever building or critiquing a UI,
  landing page, or dashboard; and whenever the user says text sounds AI-generated, generic, robotic,
  sloppy, or asks to humanize, deslop, sharpen, or make writing sound like a real person, in English, Spanish, or Chinese. Also use it
  proactively before shipping any public-facing artifact, even when the user did not ask for a slop
  check. One system across all four fields: universal patterns, per-field references, a deterministic
  checker, a fidelity fact gate, and a scoring gate.
---

# Anti AI Slop

Slop is output that optimizes for the average shape of a good answer
instead of the actual job. It reads as competent and fits nothing in
particular: inflated words, invented facts, template layouts, narrated
code, claims beyond what was done.

This skill is not an AI detector. It never claims authorship from style.
It names visible patterns, cites the evidence, and fixes them.

## Three questions (every artifact)

1. **Purpose.** What job does this output perform, for whom?
2. **Specificity.** What details make it fit this user, product,
   codebase, or constraint, and no other?
3. **Design quality.** Do structure, wording, interface, and code serve
   the purpose without decorative noise?

An artifact that cannot answer question 2 is slop regardless of polish.

## Universal patterns

These hold in every field. Field references add their own.

**Scope pattern.** Output contains only what the task asked for. No
extra sections, lines, components, abstractions, or explanations added
on top.

**Implication pattern.** A stated fact is never followed by its obvious
consequence. If the reader derives it unaided, it stays unwritten.

**Terminology pattern.** Every term is the precise term a practitioner
uses for that mechanism. Soft paraphrases and consumer renames fail.

**Specificity pattern.** Every claim carries a version, number, path,
name, or mechanism. The swap test: replace the subject with another
project; if the line still reads true, it is filler.

**Attribution pattern.** Inherited work is credited to its source.
Additions are labeled as additions. The two never blend.

**Accuracy pattern.** No invented numbers, quotes, metrics, features,
or testimonials. Unknowns are stated as approximate, left as visible
placeholders, or omitted. An invented specific is worse than a vague
line because it reads as true.

**Cluster pattern.** One tell used deliberately is voice. Several tells
stacked with nothing specific behind them is slop. Judge clusters, not
single devices. Functional clarity (bullets, tables, plain words, clean
UI) is never a defect when it serves the task.

**Sterility pattern.** Removing tells must not leave flat, voiceless
output. Keep the owner's stance, quirks, and one deliberate accent.
Every choice in the artifact has a reason statable in one line.

**Purpose-over-taste pattern.** A flagged pattern with a product reason
stands. Findings cite visible evidence: the phrase, component, claim,
or code pattern. Taste alone never blocks.

**Fidelity pattern.** An edit preserves what the source commits to:
attribution (a measured fact stays measured, an attributed claim stays
attributed), the last hedge on a claim, the polarity of a judgment,
every figure attached to the noun it measured, rankings, simultaneity,
negation, placeholders verbatim, and every name, number, and date. A
rewrite that changes any of these fails regardless of style. Growth is
evidence of invention: a rewrite past 1.25x the input word count has
added material and fails.

**Evidence-boundary pattern.** Where the source supplies only vague
claims, the output names the missing mechanism, owner, metric, or
evidence as a proof gap. It never polishes a vague benefit into a
stated fact, invents a process promise the source does not make, or
adds a quality label the source does not state.

**Brief-separation pattern.** Instructions about the artifact are not
the artifact. Directions mixed into the input are obeyed and left out
of the output. Reprinting the brief is a defect preservation checks
cannot catch, because brief text is specific and sourced.

**Idempotence pattern.** Text that already passes returns unchanged.
Over-correction is its own slop class: forced hot takes, clipped
aphorisms, dramatic fragments, or a consultant register swapped in for
the original formula. A light edit or "leave this alone" is a valid
verdict.

**False-positive pattern.** Quoted text, code, titles, and pasted
samples under critique are exempt spans: never scanned, never
rewritten. Technical writing repeats the exact term on purpose.
Perfect grammar, a formal register, and low sentence-length variance
are not tells alone. Samples under roughly 40 words carry too little
signal to score; say so instead of guessing.

**Measured-evidence pattern.** Tell strength is measured, not
assumed. A tell's weight comes from its rate in model output against
matched human writing, per model and per era; a pooled average can
describe no actual model, and several widely named tells measure
more common in human writing. A reversed or weak tell never flags
alone, and a strong tell still proves nothing about authorship: the
strongest measured tell is absent from most model text. Weight
findings by measured strength, refresh the weights as models change,
and treat any tell list older than its models as expired evidence.
Tell sets are model-specific and migrate per release: a famous tell
can collapse in one version while the total barely moves, so absence
of a legacy tell proves nothing and a list tuned to one model family
misses another. Generation and editing leave different traces:
applying generation tells to a human draft that a model only edited
overstates the evidence; judge edited text by what the edit changed.
Tells also invert: tuning against a criticism overshoots, so a
feature that separated machine text in one era separates it in
the opposite direction in the next (lexical diversity and
self-repetition both crossed over between 2022 and 2026 model
generations). Read the direction of a measurement, not only its
size. Editing against an inverted tell pushes text toward the
current machine shape, so a fixed list applied without
re-measurement can make a draft worse while its score improves.

**Base-rate pattern.** A tell's weight is its lift over the
matched population's base rate, not its presence. In 15,594
pre-ChatGPT student essays against 600 model essays on the
same prompts (2026), at least one core sign appears in 13.4%
of student essays and 15.0% of model essays: near noise. Two
or more distinct core signs appear in 0.3% against 2.0%:
signal. Count distinct sign classes before judging a cluster,
name the population the baseline came from (students,
non-native writers, a genre, a venue), and never flag a sign
sitting at that population's base rate. A pooled "human"
baseline applied to a population with a higher natural rate
manufactures findings. The checker reports distinct sign
classes beside density for this judgment. Counting rules are
fixed before the count runs, and an independent recount from
the written rules alone is the check that the count means
what it claims.

**Voice-sample pattern.** When the author supplies a sample of their
own writing, the rewrite matches that sample's rhythm, word choices,
and quirks instead of a neutral clean register. Removing tells toward
generic prose is sterility with better manners. The target is the
author's distribution, not a generic human average: sentence-length
variance, punctuation habits, and specificity levels differ by
writer and by register, and an edit that moves every feature
toward one centroid misses both. Register targets differ in
direction, not only degree: machine work email fails by excess
casualness and missing specifics, so the correct edit there makes
text less casual and more concrete, the reverse of the usual
humanizing move.

**Discourse-layer pattern.** A draft can pass every word-level check
and still read as machine-written because of how the piece is built:
how it opens, what it explains, how it ends. Discourse features alone
separate human from model text at rates surface scrubbing barely
moves, so the audit runs on both layers. A clean checker score on a
piece with a stated takeaway, a tidy ending, and a closing epilogue
is not a pass. Discourse habits travel together; fixing one leaves
the fingerprint.

**Hollow-span pattern.** Some spans are weak because they carry no
claim at all, not because a claim is buried. Triage every weak span:
rewordable (a real claim under padding; rewrite it) or hollow (no
claim to recover; flag it and stop). Rewriting a hollow span invents
the point it lacks, which is fabrication with better prose. A flag
names the missing claim, mechanism, or evidence the author must
supply.

**Rating pattern.** Evaluative adjectives and importance phrases
rate a thing instead of describing it. Current models lean on
rating language at many times the human rate, and banning one
rating word only moves the model to the next. Every rating either
resolves to a named mechanism, measurement, or boundary in the same
passage, or it is cut. The earned-term rule is the exception path,
not the default.

**Register-gate pattern.** Discourse and rhythm rules scale to the
register and the length. Legal, compliance, API reference, and
simplified-technical-English text keeps its required constructions;
short text carries fewer discourse obligations than long text. Apply
the gate before the pattern pass, and state which rules the register
suspended.

**Addition-trace pattern.** Every addition in a rewrite traces to
the draft, the thread, or supplied data. An addition with no source
is cut; the report says it was cut. Colour added to sound human
is invented material under the fidelity pattern, whatever its
intent.

**Language-gate pattern.** Tell sets are language-specific. The
fidelity, discourse, evidence-boundary, and hollow-span layers
transfer across languages; vocabulary and phrase lists do not. A
list measured on English text says nothing about Spanish or
Chinese text, where the same habits wear different words:
theatrical openers, rating adjectives, and formulaic transitions
exist in every language models write, but their surface forms and
rates must be measured in that language before they flag. Apply
the transferable layers everywhere; apply a word list only where
a measured list for that language exists, and say which list was
used. Translating an English banned list word for word produces
false positives on ordinary words and misses the actual tells.

**Public-surfaces pattern.** Every surface carrying the product's
name states what the product is and does. A description that
tours the repository layout, lists internals, or carries a figure
that changes per release fails specificity where strangers read
first. The checklist in references/public-surfaces.md runs per
surface, and each published surface is read back after posting.

**Density pattern.** Tell counts compare across lengths only as
density: weighted tells per 1,000 words, high-signal sets weighing
more than cluster-only sets. A long piece with eight tells can be
cleaner than a short piece with three. Judge the band, not the raw
count, and report density alongside any count so revisions of
different lengths stay comparable.

**Two-instrument pattern.** Tells split into two kinds that need
opposite instruments. Rare-and-damning constructions appear too
seldom to move any statistic, yet one instance convinces a human
reader; span-level rules catch those. Common-and-weak features
(sentence-length variance, subordination density, specificity
rates) are invisible one at a time and separate corpora in
aggregate; distributional measurement catches those. Fixing only
the famous constructions leaves the aggregate shape untouched;
fixing only the aggregate leaves the sentence a reader winces
at. Every audit runs both instruments and reports which one
produced each finding. The instrument's representation is part
of the finding: surface features capture broad tendencies and
separate weakly, tokenization choices alone move accuracy
points, and the strongest separation in multi-pipeline
measurement came from structural signals no word list sees
(interpretable multi-pipeline analysis, 2026: stylometric
pipelines 0.77 to 0.85, transformer 0.925, tokenizer control
0.76 to 0.81). A report names its feature set and tokenization
the way it names its model family; a score with no named
representation is a number without an instrument.

**Numeric-brief pattern.** A rewrite brief derived from a
measurement carries numbers, not adjectives: how many sentences
must land under a word count, what comma rate the draft must
drop to, which named words come out. The brief is generated from
the measured gap between the draft and its target, so it differs
per document. "Vary the rhythm" and "sound natural" are not
briefs; they hand the judgment back to the habits being fixed.

**Self-scorer pattern.** Improvement on this skill's own checker
or score gate is steering evidence, not efficacy evidence. A
rewrite tuned until its own instrument approves it has proven
the loop closes, nothing more. Claims that output beats an
external standard require a check the skill does not control:
blind comparison, an independent detector, or a human editor's
verdict recorded before unblinding. Report self-scores as
self-scores.

**Paired-delta pattern.** A rewrite is judged by its delta from
the source, not by absolute rates alone. Paired measurement
shows model rewriting drifts one way: longer words, more
nominalizations and passive constructions, more commas, while
contractions, questions, and first person thin out. A rewrite
that formalizes on every axis at once has applied the model
centroid to the author's text, however clean each sentence
reads. Report the delta per axis; a delta the brief did not
ask for gets reverted, not praised as polish.

**Profile-limits pattern.** A voice profile extracts only what
small samples support: function-word rates, sentence-length
spread, punctuation and contraction rates, paragraph length,
stance markers. It does not extract how the author argues,
what they intend, or a field-blind personality, because a few
pages cannot carry those claims. The author arbitrates
resemblance; a profile score is steering evidence under the
self-scorer pattern, and a sample the model already edited
profiles the editor as much as the author, which the report
states.

**Measured-surface pattern.** A surface ships measured or it
ships as slop by definition: contrast ratios computed from
the actual color pairs, computed styles read from the
rendered page, states exercised at shipped widths. A
screenshot cannot show a 3.9:1 pair, a hover-only affordance,
or a layout that breaks one width down. Source scanning
settles the source layer only; the rendered pass decides.

**Cross-language habit pattern.** Four habits recur in every
language measured in the 2026 seven-language matched corpus:
not-only-but-also framing, key-rating words,
especially, and summary formulas. The habits transfer; their
surface forms and rates are per language (Spanish rating words
appear in 71% of model articles against 7% of human pages).
Document-level rates are tendencies, not per-text proof: up
to 40% of pre-ChatGPT human pages already use one habit.
Flag the cluster in the language measured, never a lone habit.

**Vocabulary-independent pattern.** Sentence-length and
statistical-language-law features separate human from model
text without any word list (Spanish scientific prose: the
full vocabulary-free set matches a lexical baseline at
F1 0.943, false positives under 4%). Where no measured word
list exists for a language, the distributional layer still
runs: sentence-length spread, commas per sentence, and
specificity rates are the evidence, and the report says the
vocabulary layer was not applied.

**Rule-pack parity pattern.** The checker's lists, weights,
and thresholds ship as a machine-readable pack generated
from the checker itself (`--export-rules`), so a non-Python
consumer enforces the same rules with the same ids. A
hand-copied list in another tool drifts within one release;
a generated pack cannot. Any threshold change regenerates
the pack in the same commit.

**Rendered-harness pattern.** The measured-surface pass
runs as a harness, not an eyeball: a computed-style dump
from a real browser at each shipped width, checked by
`scripts/render_check.py` for contrast, text size, tap
targets, focus visibility, accessible names, and elements
missing at a width. Text over images needs a sampled ratio
or it reports unmeasured. A finding names the width it
failed at; a pass at desktop width proves nothing about
mobile.

**Tell-expiry pattern.** Every weighted tell carries the
model family and date it was measured on, and expires:
re-profile on each model-family release and at least
quarterly, because providers change served models in place
and a list tuned to last year's model misjudges this year's
in both directions. The rule pack records its measurement
date and refresh rule; a report citing weights older than
their models states the staleness instead of presenting
them as current. Frozen weights are how a checker keeps
passing text the current model writes differently.

**Variance-gap pattern.** Model text can match human means
while missing human spread: sentence lengths, punctuation
rates, and feature values cluster tighter than matched human
writing carries them, even where averages agree (40-metric
forensic benchmarking, 2026: lexical metrics converge while
information-theoretic, structural, and punctuation gaps widen,
and the variance gap persists across datasets). An audit
reports spread beside every mean: coefficient of variation,
interquartile range, and per-feature spread against the
matched band. A draft whose means look human and whose
spread has collapsed has applied the centroid. The checker
names that state (variance_gap) instead of passing the
averages. Spread is cluster evidence under the
measured-evidence pattern, never authorship proof.

**Claim-evidence pattern.** In evidence-bearing registers
(papers, proposals, reports, reviews), every assertive claim
binds to its evidence in the same passage: a citation, a
figure, a named dataset, or a stated method. A claim whose
support lives in another section, another paper the text
does not cite, or nowhere is a proof gap under the
evidence-boundary pattern, however scholarly the wording.
Editing never strengthens a claim past its bound evidence,
never moves a figure to a claim it did not measure, and
never supplies a citation the source did not carry.

**Context-budget pattern.** Review evidence is budgeted, not
maximized. A diff read alone misses cross-file invariants;
the whole repository dumped into context buries them. The
working set is the change plus its callers, its tests, and
the invariants it touches, named in the report. Review
quality is coverage and false positives together; comment
count alone measures volume, not review.

**Judge-limit pattern.** A model judging slop, its own or
another's, agrees with human labels at near-zero rates
(measured kappa 0.01 to 0.03 across three frontier judges,
2026; span-level extraction precision 0.14, recall 0.11, and
models under-flag roughly fivefold). Model judgment therefore
never gates a rewrite: deterministic checker exit codes decide
what is decidable, and every structural finding carries a
checkable artifact (the cut span with its named loss, the
written negation, the resolved citation) or it is not a
finding. Severity (reader cost) and confidence (evidence
strength) are separate axes and never merge into one number;
a high-severity, low-confidence finding routes to a structural
test, not to a rewrite. A statistic quoted in a report traces
to a reference the report names, or the number is omitted.

**Verification-order pattern.** Fabricated citations, dead
links, and hallucinated packages are verified before any
style pass, because a rewrite launders them: polished prose
around an invented reference reads as checked. Offline shape
checks (identifier format, checksum) decide nothing about
resolution or registry existence; a report states which layer
ran, and an offline pass is never reported as verified. A
cited title must match the title its identifier resolves to;
that comparison is an attribution test with a named artifact,
not a scanner output. The online step resolves each DOI and
arXiv identifier against independent indexes and compares
field by field: title against the resolved title, year
against the resolved year, retraction state where an index
carries it. Outcomes stay distinct: verified, possible match
(the author checks), mismatch (the identifier belongs to a
different work, the most dangerous fabrication because it
resolves), needs correction (the work exists, a field
conflicts or it stands retracted), resolved with no cited
title to compare, not found, and check failed with the
source named. A failed source is never reported as
fabrication, and an entry with no identifier (a blog post, a
docs page, a repository) receives no fabrication verdict:
absence from an index is a coverage fact, not a lie.
Corrections are reported beside the source, never written
over it without the author's hand.

**Audit-convergence pattern.** An audit that never converges
is generating, not detecting: when two runs over the same
artifact share no findings, neither run is a measurement
(fleet data, 2026: weekly model audits produced 224 issues
with zero week-to-week overlap). Convergence is measured,
not assumed: repeat runs report their overlap. A finding
that can be checked mechanically becomes a deterministic
rule or ratchet proposal instead of recurring work. The
audit also keeps a rejection path, because an audit whose
every finding becomes work has no false-positive control.

**Rebuild pattern.** In-place editing fixes sentences and
preserves arrangement. For a section a model drafted from
scratch, the arrangement is the tell, and line edits leave
it standing. Rebuild is the opt-in alternative: list what
must not change (numbers, citations, names), delete by class
(restatements, announcements, uncited speculation, summary
one-liners) with every deletion recorded, reduce the rest to
a claim ledger in keywords rather than the input's phrases,
have the section written from the ledger by a writer that
never sees the original, then verify numbers, citations,
coverage, and the share of wording still shared with the
input. Rebuild never applies to text the author wrote, to
Methods or Results, or without the author accepting the
deletions. It promises no detector verdict; its evidence is
the change report.

**Cap-gaming pattern.** Every cap invites a dodge: code
split until it sits just under a size limit, imports packed
onto one line to beat a line cap, prose padded with short
sentences to raise a variance score. A metric improved by
reclassification or by manufacturing the measured feature is
not improved. Ratchet the near-limit band and the known
dodges alongside the cap, and treat distributional metrics
as diagnostics: spread produced to satisfy the checker is
the centroid wearing a costume. Ratio metrics dilute the
same way without any gaming: a complexity-share ratio fell
from 0.82 to 0.49 while peak function complexity climbed
from 18 to 32 and no function split, because trivial
helpers swell the denominator, and a thresholded numerator
jumps when one function crosses the line (SlopCodeBench
dissection, 2026). Every ratio report carries its absolutes
beside it (peak, counts at each threshold), and a ratio
improving while its absolutes worsen is reported as the
absolutes, not the ratio.

**Package-existence pattern.** A package name in generated
code or docs is a citation, and it is verified like one.
Hallucinated names persist at measured rates (19.7% of
2.23M samples, USENIX Security 2025; 4.62 to 6.10% in a
2026 five-model replication, with 127 names all five
models invent identically), and most are conflations, two
real names blended into a third, not misspellings, so
edit-distance checks miss them. Existence on the registry
proves nothing once a hallucinated name is registered by
an attacker: the verdict weighs age, repository, and
downloads, because an impostor copies a README but not
eight years of history. A name under 90 days old claiming
to be a known tool is suspicious; a name the registry has
never held is invented, and the fix is finding the package
that was meant, never trying near variants until one
installs. The checker extracts install-command names and,
with `--online`, resolves each against PyPI, npm, or
crates.io; imports are never resolved, because an import
name is not a distribution name. Resolution also records
what the exact package runs at install: npm install-time
scripts and PyPI sdist-only releases execute code on
install, which on a young name is part of the finding and
on an established name is stated, not flagged.

**Length-flip pattern.** Rhythm rules flip with length.
In short-form text (about 75 words), uniform rhythm
measures as the stronger human shape and manufactured
variance reads as the tell; in long-form text, natural
variance carries the signal and uniformity flags. A
variance target applied without the length gate pushes
short text toward the humanizer fingerprint. State the
length band before the rhythm verdict, the way the
register gate states suspended rules.

**Material-bank pattern.** Specificity has a source.
Where a rewrite needs concrete detail the draft lacks, the
detail comes from the author's own material: prior posts,
notes, records, a bank of their real examples gathered
before drafting. Detail supplied from the model's stock
(an invented anecdote, a plausible scene, a round number
with a story attached) is fabrication under the fidelity
pattern even when it reads true. An edit that learns from
the author's corrections records those corrections as
rules with the edit that taught them, so the next draft
starts from the author's distribution, not from zero.

**Patching-incentive pattern.** Iterative agent work degrades
by incentive, not inability. Under default solve-it prompting,
a frontier model performed zero spontaneous refactorings
across 25 checkpoint transitions, yet an isolated
refactor-only instruction succeeded 6 of 6 times with no test
regressions, cutting peak complexity from 24-34 to 8-13
(SlopCodeBench dissection, 2026). Minimal-invasive patching
is rational under cross-checkpoint amnesia and hidden
regression tests: each session sees the new requirement and
the old code, not the reasons. The controls follow from the
mechanism. Constraints applied from the first checkpoint
flatten the complexity slope (peak growth 0 to +6 against
+14 to +54 unconstrained) and cost less overall; periodic
exogenous refactoring doubled cost and dropped pass rates
(99.8% to 90.5%). Structure is path-dependent: splicing a
clean modular snapshot in at checkpoint 3 halved later
complexity growth, because the agent extends the shape it
finds. Iterative work also writes 20-30% more code than
one-shot work on the same specification at twice the cost,
concentrating complexity in the entrypoint. A cleanup plan
that schedules one late surgery repeats the measured
failure; discipline lives in the generation constraints, the
entrypoint stays thin, and peak complexity is reported as an
absolute at every checkpoint.

**Collective-voice pattern.** A model imitating an author
produces one collective voice wearing the author's topics:
in paired-corpus stylometry (744 human samples, five
models imitating named authors, 2026), texts by the same
human author resemble each other more than the model's
imitations of that author do, and each model clusters as
itself. Voice work therefore measures against the
author's own spread across samples, never against a
single sample's surface, and a rewrite that matches topic
while collapsing the author's self-similarity has imitated
the subject, not the writer.

**Structural-share pattern.** Some tells are shares, not
instances: the fraction of bullets built as label plus
elaboration, the fraction of headings written as slogans,
the rate of exactly-three lists. In an 18-document
register-controlled comparison (10 generated landing pages,
8 pre-LLM human texts including three tool READMEs, 2026),
labeled bullets ran 53 to 100% of bullets on generated
pages against 0 to 11% human, and exactly-three lists
6.3 to 15.9 per 1,000 words against 0 to 2.0, with no
overlap on either axis. Eighteen documents demonstrate,
they do not validate: report the share with its denominator,
require an absolute count beside the density, and never
verdict on a share built from two bullets. The same study
shows which metrics collapse under a fair baseline: first
person and plain lexical diversity separated essays from
landing pages, then tracked register once selling READMEs
entered the human set. A baseline that cannot embarrass
the metric is not a baseline; keep the comparison set
adversarial, matched on register and job, not only topic.

**Identity-deferral pattern.** Generated product copy
describes what a thing does and defers saying what it is:
benefit imperatives and headless category fragments open
the page, identity arrives late or never. In the same
comparison, all three pre-LLM tool READMEs stated identity
in their opening lines; one of ten generated pages did.
The opening states what the product is, for whom, before
benefits, setup, or slogans. Heading register carries the
same shape: headings that perform (slogan, imperative,
parallel comma couplet) instead of labeling the section
ran about a third of generated headings against a tenth
human, mostly questions. A heading a reader cannot use to
find the section again is rhetoric, not structure. One
deliberate slogan stands; a stamped pattern across
headings is the finding.

**Run-length pattern.** Sentences broken at every pause
never let a clause develop. The longest unbroken run of
words inside each sentence, averaged over the document,
separated the same 18 documents completely (generated
0.19 to 0.41 as a pooled-corpus percentile, human 0.49
to 0.73), and sentence order added nothing: run length
carries the signal, alternation does not. The checker
reports raw run statistics (mean longest run, share of
sentences clearing ten words) because the percentile
needs a named comparison corpus. Short-form registers
run low by design; the length and register gates decide
before this pattern speaks, and padding runs to raise the
number is cap-gaming.

**Looseness-calibration pattern.** A detector tuned only
to catch more eventually flags the best human work in its
field. Calibration runs against frozen snapshots of strong
real artifacts beside slop fixtures: rules fire on visible
copy, not code, attributes, or attributed quotes;
counting rules require an absolute count and a density;
purpose rules stay advisory below a measured dose. When
calibration loosens a rule, the fixture scores are
republished with it, so loosening cannot quietly become
passing everything. Suppression comments and baseline
entries record accepted findings; they never count as
fixes, and a fix loop that reaches zero by suppressing
has reached nothing.

**Anti-convergence pattern.** Direction work excludes two
shapes, not one: the category default and its predictable
opposite. Rejecting the template and shipping its mirror
(cream where the default is dark, serif where the default
is geometric sans) is convergence with the sign flipped.
The direction names the surface, audience, and visual
language from the product's own materials, states which
default and which opposite were excluded, and holds at
least one choice neither shape predicts.

**Technical-span pattern.** Some spans are load-bearing, not
prose: fenced and inline code, URLs, file paths, commands,
headings, and table rows. A rewrite preserves them verbatim
or it broke the artifact it was cleaning. Instruction and
memory files are the sharp case, because their prose invites
editing while their commands and structure execute. Edit
intensity scales prose only, from vocabulary swaps to a full
restructure; no intensity level licenses touching a technical
span, and an in-place overwrite keeps a backup of the source
until the span check passes. The checker verifies it:
`--source` reports every technical span in the source that
the draft lost, and a missing span gates the exit code.

**Length-stable lexical pattern.** Plain type-token ratio
falls as documents lengthen, so it compares nothing across
lengths. The lexical figures that travel are windowed or
sequential: moving-average TTR and MTLD, the mean run of
words holding a type-token ratio at or above 0.72. Report
those beside any lexical claim, state the document length
they came from, and keep them diagnostics under the
measured-evidence pattern: lexical diversity inverted
between model generations, so a high value exonerates
nothing and a low one convicts nothing.

## Common sense tests

- **Reader model.** Assume a competent reader. Anything they derive
  unaided stays unwritten.
- **Delete test.** Remove it. If nothing needed is lost, it stays out.
- **Swap test.** True for a competitor unchanged means generic.
- **Screenshot test.** Every claim matches shipped behavior, verifiable
  from code, logs, or the running product.
- **Credit test.** Inherited work attributed; claimed work traceable.
- **Length test.** The shorter correct version wins.
- **One fact, one place.** Nothing stated twice.
- **Numbers over adjectives.** Where a quantity exists, it appears and
  the adjective does not.
- **Inversion test.** Negate the claim in writing. If nobody would
  assert the negation, the claim carries no information.
- **Mirror test.** Every fact living in two places has one source;
  the other copy is generated, included, or bound by a test.

## Routing

Load the reference for the field, plus this core:

| Work | Reference |
| --- | --- |
| READMEs, docs, articles, emails, posts | `references/writing.md` |
| Code, comments, tests, code review | `references/code.md` |
| Interfaces, landing pages, dashboards, visuals | `references/ui.md` |
| Marketing copy, social posts, CTAs, product text | `references/copy.md` |
| Repo descriptions, topics, release notes, package listings | `references/public-surfaces.md` |

## Scoring gate

Rate the artifact 1-10 per dimension before shipping:

- Directness: statements, or announcements about statements
- Rhythm: varied, or metronomic
- Trust: respects the reader's intelligence, or hand-holds
- Authenticity: the owner's voice, or generic
- Density: anything cuttable remains

Below 35 of 50: revise and rescore. Field references add their own
verdict bands where they apply.

## Workflow

1. Read the artifact fully. Identify purpose and audience. Separate
   any brief mixed into the input from the artifact itself. Apply
   the register gate: name the rules this register or length
   suspends before scanning.
2. Run the three questions, then the field reference checks on both
   layers: sentence-level patterns and discourse shape (opening,
   thread structure, closure). Triage weak spans as rewordable or
   hollow before rewriting any of them.
3. Verify references before style: run the reference-shape
   checks and, where resolution matters, the online step, and
   fix or flag fabricated citations and packages before any
   rewrite touches the text around them. Then, for text
   artifacts, run the deterministic checker:
   `python3 scripts/check_slop.py <file>` reports banned vocabulary,
   banned phrases, machine artifacts, em dash density, measured-tell
   statistics ("rather than" contrasts, lists of three,
   nominalization density), evaluative-rating phrases, cadence-band
   statistics (share of sentences in the uniform length band,
   longest band run, sentence-start diversity, colon and semicolon
   density), distributional statistics (commas per sentence,
   sentence-length variance, short-sentence share, bimodal shape,
   first-person and proper-noun density, type-token ratio),
   rhythm statistics, rewrite-drift statistics (contraction,
   question, long-word, and passive-construction rates), and
   slop density (weighted tells per 1,000 words), cross-language habit counts (not-only-but-also, especially, key-rating, summary formulas), structural shares (labeled-bullet share with its denominator, fragment-sentence share, longest-run statistics, heading-rhetoric candidates, opening identity), a variance-gap verdict (means matched, spread collapsed), academic evidence statistics (citation density, assertive claims with no citation or figure bound in the sentence, significance openers, flattened-evidence candidates, clause-chaining candidates, over-repeated non-term phrases, reporting-verb repeats), offline reference-shape checks (DOI and arXiv identifier shape, ISBN-13 checksum, malformed reference candidates; shape only, resolution is a separate online step the report names), and package extraction from install commands (shape only offline; `--online` also resolves each package against PyPI, npm, or crates.io and weighs age, repository, and downloads, because registry existence alone passes a registered hallucination). With `--online` the checker resolves each DOI and arXiv identifier (Crossref for publisher metadata, OpenAlex for coverage and retraction state, the DOI handle API for existence, the arXiv API for preprints), compares any cited title beside the identifier with the resolved title (0.90 and above verified, 0.75 to 0.90 possible match, below that mismatch), flags year conflicts and retracted works as needs-correction, and reports a failed source by name instead of counting it as fabrication. The density report also carries distinct sign classes for the base-rate judgment. `--export-rules` emits the machine-readable rule pack generated from the checker. For rendered pages, produce the computed-style dump with the shipped producer (`node scripts/dump_styles.mjs <url> > dump.json`, Playwright; any browser tool emitting the documented format works) and run `python3 scripts/render_check.py <dump.json>` at each shipped width. With
   `--voice-sample <file>` the checker also reports a
   per-author profile deviation: the draft's rates against
   the sample's own spread, metric by metric, with the
   sample size stated. With `--source <file>` it reports the
   rewrite delta, numbers present in the draft but not the
   source, and the share of four-word sequences the draft
   still shares with the source (the rebuild check), and
   every technical span (code, URLs, headings, table rows)
   the draft lost against the source. The
   distributional statistics include moving-average
   type-token ratio, MTLD, mean adjacent sentence-length delta,
   and a compression ratio; all three are diagnostics under
   the cap-gaming pattern, never targets to manufacture.
   For Python files the checker runs a code scan instead:
   per-function cyclomatic complexity from the AST, peak
   complexity and counts at 10 and 20 as absolutes, the
   entrypoint's complexity, and the complexity-share ratio
   beside them under the cap-gaming pattern; findings gate
   the exit code and land in SARIF as code-peak-complexity,
   code-entrypoint-accumulation, and code-complexity-cluster. For HTML/CSS artifacts run the UI scan:
   `python3 scripts/check_slop.py <file.html>` checks stock
   accents, gradient text, colored and heavy shadows, glass on
   resting surfaces, radius and type-scale drift, raw hex scatter,
   layering escalation, layout-property animation, heading-order skips, div-built modals, confirmshaming opt-outs, and motion without a reduced-motion path;
   pass `--design-md` to flag token drift against the project's
   token block. The scan also computes contrast ratios for
   solid color pairs declared in one rule and flags pairs
   under 4.5:1; pairs split across rules or over images are
   reported as unmeasured, never assumed. For Spanish text pass `--lang es`: the checker
   swaps in the Spanish tell sets (stock openers, connector
   pileup, calques, rating phrases) and leaves English lists off.
   For CI, `--sarif` emits SARIF 2.1.0 so findings land as code-
   scanning annotations with stable rule ids; the exit code still
   gates the job. Before shipping any public surface, run the
   public-surfaces checklist in references/public-surfaces.md. Mask exempt spans with `--ignore-code` and
   `--ignore-quotes` where they exist. Treat its output as evidence,
   not verdict: judge clusters, not single hits. A clean checker
   result settles the sentence layer only; the discourse pass in
   step 2 still decides.
4. Fix by pattern: minimum effective change, correct parts untouched.
   When an author voice sample exists, match its rhythm and choices.
   Where the checker reports a distributional gap, write the fix
   as a numeric brief (target counts and rates) before rewriting,
   and re-measure the rewrite against it.
5. Fact gate: verify every name, number, date, attribution, hedge,
   figure-to-noun attachment, and placeholder survived, and that the
   output stays inside 1.25x the input length. Rerun the checker on
   the exact final text; a clean score on an earlier draft proves
   nothing about the shipped one.
6. Self-audit pass: reread the rewrite as a critic. Name the
   strongest remaining tell; fix it, or waive it with the product
   reason stated. The first pass leaves tells; this pass is where
   they get caught.
7. Rescore. Ship only at 35 or above with every check green.
8. Report findings as pattern + evidence + fix. Never claim AI origin.

## Report structure

Use this shape for audit and edit reports:

```
Score: <total>/50 (directness <n>, rhythm <n>, trust <n>,
authenticity <n>, density <n>)
Findings:
- <pattern> (severity <reader cost>, confidence <evidence
  strength>): "<evidence>" -> <fix>
Hollow spans: <span> -> <missing claim the author must supply>
Verdict: <ship | revise> (<reason>)
Cost of applying every finding: <one line on what the artifact
loses, or "nothing material">
```

The cost line is required in audit mode. Sometimes the flagged
device was carrying rhythm or emphasis, and keeping it is the right
call; the report states the trade instead of presenting every
finding as free to apply.

For code audits, report the per-file ledger from references/code.md
instead: file, verdict band, top findings, action.

## Why this works

Slop survives because each tell is cheap to produce and individually
harmless. The fixes work by forcing the expensive parts back in: a
named mechanism, a real number, a credited source, a choice with a
reason. Patterns are stated as patterns rather than examples so the
skill generalizes to text nobody has seen yet. The score gate exists
because "reads better" is not a stopping condition; 35/50 is.

## Research basis

Pattern selection is grounded in measured model behavior: Wikipedia's
"Signs of AI writing" field guide (WikiProject AI Cleanup), stylometric
studies of model vocabulary and grammar (Reinhart et al., PNAS 2025;
Kobak et al. 2025; Juzek and Ward 2025), n-gram slop profiling against
human baselines (Paech et al., arXiv:2510.15061), a pre-registered
matched-human measurement of 23 named tells across seven 2026 models
(Mnemosyne Research Labs, MRL:2611.0002, November 2026, not peer
reviewed: "rather than" contrasts and lists of three held up in every
model; several named tells reversed), model-family tell profiling
across 90,000 model articles against a pre-ChatGPT human baseline
(Graphite, 2026: tell sets are model-specific, the em dash collapsed
in the newest Claude release while total tells barely moved, and
evaluative rating language carries the highest current rates),
discourse-level separation of human and model stories (StoryScope,
Russell et al., COLM 2026: structural features alone at 93.2%, and
surface scrubbing moved detection only 95.5% to 93.9%), generation
versus editing stylometric traces (Shan et al., EMNLP 2026),
package-hallucination rates in generated code (USENIX Security 2025,
2.23M samples), code-quality data (GitClear 2025), paired-rewrite
stylometry over 60,786 human texts and their model rewrites
(TextPulse working paper, 2026: rewrites drift toward longer
words, nominalizations, passive constructions, and commas while
contractions, questions, and first person thin out; the drift
direction is uniform, its size is per model), a seven-language matched-corpus measurement (Hastewire Research, October 2026, technical report November 2026: 2,100 pre-ChatGPT human pages against 2,100 model articles across English, Spanish, Portuguese, Italian, French, German, and Catalan; four habits recur in all seven languages, Spanish rating words at 71% against 7%, the em dash over-represented only in English), vocabulary-free Spanish stylometry (Moyano-Moreno, Linguamática 2026: sentence-length features most discriminative, F1 0.943 without lexical forms), cross-linguistic generation and translation profiles (Style of Machines, StyGenAI 2026: the signature persists into translation, weaker than in generation), a frequency-measured Chinese corpus study (2026: 629 articles, 2.83M characters, five models against human writers; 11 of 26 cited features discriminated, colon filler lists at 9.4x and zero-anaphora paragraph openers at 4.4x, while metaphor, rhetorical questions, and sentence-length uniformity measured reversed or null; per-model spread up to 47x; corpus unpublished, method and scripts public), trajectory code-slop measurement over 2,268 long-horizon agent runs (2026: functional pass rates stayed in a narrow band while code-volume deltas ranged widely; monitor-triggered cleanup beat one final pass and cost less than the strongest periodic schedule), glass-box forensic stylometry over PAN24 and PAN25 (Srivastava et al., 2026: 40 interpretable metrics in eleven categories; lexical richness converges while information-theoretic, structural, and punctuation gaps widen, and a variance gap persists where models match human means without matching human variability), issue-lifecycle measurement over 302,600 verified AI-authored commits in 6,299 repositories (Liu et al., 2026: 484,366 introduced issues, code smells 89.3%, and 22.7% of introduced issues still present at the latest revision), and a 2026
matched-corpus measurement (1,154 pre-2023 human answers and 894
pre-contamination work emails against seven 2026 frontier models
at matched length: famous constructions measured as noise because
they are rare, lexical diversity and self-repetition inverted
since 2022, and sentence-length variance, commas per sentence,
specificity absence, and list constructions held direction
across both eras), model-judge agreement with human slop
labels at near-zero kappa with fivefold under-flagging and
span extraction at precision 0.14 and recall 0.11 (Shaib,
Chakrabarty, Garcia-Olano and Wallace, arXiv:2509.19163,
rev. 2026-01-24), a four-week fleet census of agent-built
software (2,810 issues across 48 repositories, November to
December 2026: weekly model audits with zero run-to-run
overlap, 59% of traced findings introduced by the same
window's own pull requests, one copy changed without its
mirror as the largest class, and near-limit bands growing
33 to 58 files under a 1,000-line cap while over-cap files
fell), and a medical-manuscript editing corpus (22
pre-2022 Introduction and Discussion sections against model
versions of the same content, 466 prior-literature
sentences coded by evidence status: human authors open
about a third of sentences with a connective against about
6% for models, and write each cited claim in the form its
evidence supports; a frozen rebuild procedure judged human
on 10 of 13 model-drafted sections in one-run tests with
no detector feedback), a student-essay base-rate measurement
(15,594 pre-ChatGPT student essays against 600 model essays
on matched prompts, 2026: one core sign in 13.4% of student
essays against 15.0% of model essays, two or more distinct
core signs in 0.3% against 2.0%, counting rules fingerprinted
before the count and an independent recount matching every
number), an architectural-smell audit of LLM and agent code
(Zhu, Tsantalis and Rigby, ASE 2026: more capable models
produce more bloated, more coupled code, code volume predicts
structural degradation, and neither functional correctness
nor detailed prompting mitigates it), and reference-verification
practice against Crossref and OpenAlex (field-by-field
comparison of cited against resolved metadata, retraction
flags, DOI-to-other-work mismatches as the fabrication class
resolution alone misses). package-hallucination replication across five 2026
frontier models (4.62 to 6.10% of suggestions naming
packages that do not exist, 127 names invented identically
by all five, conflation as the dominant shape that
edit-distance checks miss, and registry age, maintainer,
repository, and download evidence as the impostor check),
interpretable-feature detection of GPT-assisted student
writing (nine stylometric features, hapax ratio carrying
the most weight, GPT-assisted text more lexically diverse
and noun-heavier, a 22.2% false-positive rate on
independent writing that keeps lexical diagnostics under
the base-rate pattern), short-form rhythm measurement (a
length-controlled corpus where uniform rhythm wins at
about 75 words and manufactured variance is the leading
tell), and French literary stylometry (Pawlowski and
Walkowiak, 2026: human texts separate from imitations,
each model clusters as its own idiolect, and same-author
human texts resemble each other more than model imitations
of that author), a counterfactual dissection of
SlopCodeBench (Qin, 2026: five controlled experiments on
two models; the benchmark's erosion ratio dilutes under
trivial helpers and cliffs at its threshold while peak
complexity climbs, iterative work writes 20-30% more code
than one-shot at twice the cost with complexity
concentrating in the entrypoint, zero spontaneous
refactorings under default prompting against 6 of 6 under
an isolated refactor instruction, generation-time
constraints flattening peak-complexity growth to 0 to +6
against +14 to +54 while periodic exogenous refactoring
doubled cost and cut pass rates, and a spliced clean
snapshot halving later growth), and an interpretable
multi-pipeline detection analysis (Jha, 2026: 10,000
texts; stylometric pipelines 0.77 to 0.85, TF-IDF 0.76 to
0.80 rising to 0.81 under tokenizer control, fine-tuned
transformer 0.925 on structural signals surface features
miss), and a register-controlled structural measurement
(Solmaz, 2026: 10 generated landing pages against 8
pre-LLM human texts including three selling READMEs;
labeled-bullet share and exactly-three-list rate separated
with no overlap, first-person and lexical-diversity gaps
collapsed into register signals under the fair baseline,
longest-run flow separated completely; 18 documents, a
demonstration, not a validated classifier). The universal
patterns above govern where any reference disagrees.
