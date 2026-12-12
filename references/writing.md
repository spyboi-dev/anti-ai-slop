# Writing

Write like a real dev who shipped the thing. Professional, minimal, exact.
This reference carries the prose patterns; the core in SKILL.md carries
the universal ones. Both apply.
Every line earns its place or gets cut.

## Patterns

**Scope pattern.** Output contains only what the task asked for. No extra
sections, lines, examples, caveats, or explanations added on top. When one
line is asked to change, one line changes.

**Implication pattern.** A stated fact is never followed by its obvious
consequence. If the reader can derive it from the fact alone, the
consequence stays unwritten. Definitions are not restated as explanations.

**Terminology pattern.** Every technical noun is the precise term a
practitioner uses for that mechanism. Soft paraphrases, consumer-friendly
renames, and verb phrases that describe an interface instead of naming
the capability all fail this pattern.

**Specificity pattern.** Every claim carries a version, number, path,
name, or mechanism. A sentence that survives unchanged when moved to a
different product is filler and gets cut or made specific.

**Attribution pattern.** When a project builds on an upstream source, the
feature list reproduces the upstream feature set. Additions from this
project appear in a separate, labeled group. The two groups never blend,
and upstream work is never presented as ours.

**Structure pattern.** Sections exist only where they carry facts the
reader needs to act. A fact stated in one section is not restated in
another. Headings over two-sentence sections get merged or cut.

**Register pattern.** Professional means correct structure and correct
terms, written by the builder. Adjectives never do the work of facts.
Marketing vocabulary fails on sight.

**Limitation pattern.** A limitation appears as one short factual line in
its proper place (Status or Limitations). No defensive framing, no
justification, no limitation explained where nobody asked.

## Common sense rules

- **Reader model.** Assume the reader is a competent dev. Anything a
  competent dev derives unaided stays unwritten: what a permission
  allows, what a setting does, what happens after an install step.
- **One fact, one place.** A fact stated once is never restated in
  another section, sentence, or bullet.
- **Cause before decoration.** Name the mechanism first; effects only
  where the reader acts on them.
- **Numbers over adjectives.** Where a quantity exists, the quantity
  appears and the adjective does not.
- **Delete test.** Remove the line. If nothing the reader needs is lost,
  the line stays removed.
- **Swap test.** Replace the project name with another project's. If
  the line still reads true, it is filler.
- **Screenshot test.** Every claim must match what the software
  actually does today, verifiable from the code or a device log. No
  aspirational features, no planned behavior written as shipped.
- **Credit test.** Anything inherited is attributed to its source;
  anything claimed as ours is traceable to our commits.
- **Length test.** The text is as short as the facts allow. A shorter
  correct version always beats a longer correct version.

## Slop patterns

Structural:

- Negative listings: two or more negations where a direct statement
  works. State what it is.
- Binary contrasts: "not X, it's Y" shapes. State Y. Classify before
  cutting: a contrast whose both sides are evidenced in the prior
  prose is earned and may stand once; a contrast with one evidenced
  side is compressed, so expand it by naming the unsupported side
  directly; a contrast with neither side evidenced is decorative
  closure and gets cut or replaced. The test is evidence per side,
  not topic mention.
- Colon reveals: a noun phrase, a colon, a dramatic lowercase payoff.
  Colons serve lists and labels only.
- Rule of three: groups of three items, adjectives, or clauses by
  default. Use the count the content actually has.
- Uniform rhythm: three or more consecutive sentences of similar length,
  or chains of short declarations. Vary length; connect related thoughts
  with syntax that shows the relation.
- Hedging seesaw: a claim qualified in both directions until it commits
  to nothing. State the position; qualify only genuine uncertainty, in
  one clause.
- Identical paragraph structure repeated down the page. Vary openings
  and lengths; a paragraph may end without a transition.
- Bullet excess: bullets where a sentence carries the same content, or
  long uniform bullet runs. Bullets only for genuinely parallel items.
- Passive construction where an actor exists. Name the actor.
- Corporate pep tone: cheerleading, journey language, enthusiasm in
  place of evidence.
- Filler qualifiers: words that intensify without adding information.
  Adverbs default to deletion; one survives only when it changes the
  meaning.
- Importance puffery, faux-insight setups, throat-clearing openers,
  fake-profound endings, summary-recap endings.
- Significance inflation: framing a fact as part of a legacy, trend, or
  turning point. The fact stands alone.
- Notability name-dropping: listing outlets, names, or numbers with no
  specific claim attached.
- Superficial trailing analysis: participle clauses ("highlighting...",
  "reflecting...", "showcasing...") that pretend to explain meaning.
  Cut the clause or state the consequence plainly.
- Promotional register: advertisement adjectives and benefit language
  in place of description.
- Vague attribution: claims assigned to unnamed experts, studies, or
  reports. Name the source or cut the claim.
- False agency: inanimate subjects performing human actions ("the
  complaint becomes a fix"). Name the actor.
- Narrator distance: describing the scene from outside instead of
  stating the fact in the room. Direct statement beats narration.
- Quotable lines: sentences shaped like pull-quotes or slogans.
  Rewrite as plain statements.
- Stated lessons: the point restated as a moral or takeaway after the
  evidence already made it. State the point once; let examples sit
  uninterpreted.
- Tidy arcs: every thread resolved, every section ending on a
  transition. Real text ends where the facts end.
- Shape convergence: every piece built from the same template. Vary
  structure across pieces; a new default is still a default.
  Cross-draft templating is the same defect across a body of work:
  identical openings, paragraph shapes, and closings reused piece
  after piece.
- Copula avoidance: elaborate substitutes for plain "is" and "has"
  where the plain verb is the accurate one. Say what the thing is.
  Context decides: keep the construction when the verb enumerates,
  defines, or locates; replace it when it only inflates a copula.
- Earned terms: a detector hit is a hypothesis, not a verdict. When
  the same sentence or nearby context supplies the mechanism, failure
  mode, measurement, or boundary that earns the term, the term stands
  and the finding names that support. A watch-list word alone never
  earns a synonym-only rewrite.
- Rhythm without relation: short declarative chains whose cadence
  implies a relation the text never names. Replace rhythm with
  relation: subordinate syntax naming cause, concession, or condition
  (because, although, when) over stacked independent clauses.
- False ranges: "from X to Y" spans where X and Y sit on no shared
  scale. List the actual coverage instead.
- Formulaic challenges sections: outline-shaped difficulty sections
  that resolve into boosterism. State the difficulties as facts.
- Diff-anchored writing: docs and comments narrating a change
  instead of the current state. Outside changelogs and migration
  guides, describe the thing as it is; the edit history stays out.
- Prompt echo: an opening sentence restating the request or question
  before answering it. Answer.
- Cataloguing lead-ins and signposting: announcing the list, section,
  or argument before delivering it. Deliver it.
- Paragraph-reshuffling immunity: parallel self-contained blocks
  that can swap order without breaking anything. Make each paragraph
  depend on the last, or cut the interchangeable ones.
- Paragraph-closing recaps: sections ending by summarizing what the
  paragraph just said. End on the strongest specific point.
- Symbolic gloss: narrating what a fact means or represents instead
  of trusting the fact. State the fact; the reader interprets.
- Treadmill restatement: long passages rephrasing one idea.
  Per-sentence test: what is new here? Delete rephrasings.
- Argument residue: rebutting an objection raised nowhere in the
  piece. Cut the phantom rebuttal, or address a named real objection.
- Leftover hedge debris: qualifiers beside claims whose confidence
  they no longer match. Delete hedges that pull against their claim;
  never delete the last hedge carrying real uncertainty.
- Hedged-enumeration openers: announcing a vague set of considerations
  instead of committing to the answer. Answer first.
- Infomercial hooks: fake dramatic-pause setup lines before a plain
  point. Delete the setup; the point stands alone.
- Elegant variation: one referent renamed through several noun
  phrases to avoid repetition. Pick the clearest term and repeat it.
- Fragmented headers: a heading followed by one line restating it.
  Cut the restating line or replace it with a fact.
- Opener repetition and transition clusters: consecutive paragraphs
  opening on the same word or connector. Vary by restructuring, not
  by swapping synonyms.
- Mechanical alternation and uniform paragraph length: rhythm
  engineered to a quota instead of following the argument. Burstiness
  comes from content weight, not sentence-length arithmetic.
- Overattribution: a source list presented as proof. Pick one source
  and state what it reported.
- Lazy extremes: universal quantifiers doing vague work where a
  scoped claim is available. Scope the claim.
- Outcome speculation tails: closing clauses predicting benefits no
  evidence in the piece supports. Cut, or label as the author's
  expectation.
- Rather-than contrast: choosing one option by contrasting it
  against the rejected one as the default sentence shape. The
  strongest measured tell across current models (roughly 4x the
  matched human rate, present in every model tested). State the
  chosen thing and its reason; name the rejected option only when
  the reader is actually choosing between them. One deliberate use
  is voice; density is the finding.
- Nominalization density: verbs frozen into nouns with a light verb
  carrying them ("perform an evaluation of" for "evaluate"). Real
  but weaker than the headline tells, and it taxes parsing. Restore
  the verb; keep the noun where the noun is the defined term.
- Noun piles: three or more nouns stacked as modifiers, leaving the
  reader to work out what modifies what. Break the pile with a verb
  or a preposition that states the relation.
- Distant dependencies: subject and verb, or a pronoun and its
  referent, separated by so much material that the reader must hold
  the sentence open to parse it. Move the parts together or split
  the sentence at the dependency.
- Dropped-connector relatives: relative clauses with the connector
  removed where the removal creates a momentary misparse. Restore
  the connector when its absence costs a re-read.
- Abstract metaphor nouns: strategy-flavored nouns (substrate,
  wedge, vector, surface, flywheel) standing in for a named
  mechanism. Name the mechanism; keep the metaphor only when the
  piece defines and uses it literally.
- Demonstrative kickers: short sentences opening on a demonstrative
  that pronounce a verdict on the previous sentence instead of
  adding a fact. Merge the verdict into the sentence it judges, or
  cut it.
- Importance flagging: sentences announcing that a point matters
  instead of stating why it matters. State the consequence; the
  announcement is the implication pattern wearing a flag.
- Correlative bloat: paired constructions (not only/but also,
  both/and, either/or) where one side carries no content the other
  lacks. Keep the side with the fact.
- Self-answered questions: a rhetorical question immediately
  answered by the same writer. State the answer as a statement.
  Measured weaker than folklore claims; flag in clusters, never
  alone.
- Reversed tells: several widely named tells (staccato fragments,
  stacked transitions, bold and lists in technical answers, the
  not-X-but-Y shape in short replies) measure more common in human
  writing than in current model output. They remain style defects
  where they waste the reader's time, but they carry no weight as
  evidence of machine origin and never justify a rewrite alone.
- Genre conventions: a construction the genre requires is not a
  tell. Passive voice in a methods section, defined-term repetition
  in a spec, and numbered steps in a procedure stand. Judge the
  pattern against the genre's own competent examples, not against
  prose in general.
- Self-thoroughness phrases: lines asserting the piece's own rigor,
  depth, or completeness. The work shows it or it does not.
- Discourse tells: shape-level habits that survive a clean surface
  edit. Stated takeaways (the lesson announced after the evidence
  made it), manufactured closure (every thread tied off because the
  template ends, not because the facts do), a closing epilogue
  paragraph that restates the piece in miniature, atmospheric
  openers (scene or mood set before any claim, in text whose job is
  not scene-setting), front-loaded context (background the reader
  does not need until later, or never), single-track structure (one
  thread with no echo, counterpoint, or second line of evidence
  where the subject has one), emotion and scene rendered through
  body and sense detail as the default register, and vague unnamed
  references (things, aspects, various factors) where the piece
  knows the name. Judge the set together: discourse habits travel
  in clusters, and one structural fix leaves the rest standing.
  Long-form and narrative text carries these obligations; short
  functional text (a changelog line, an error message) does not.
- Evaluative rating: adjectives and phrases that grade a thing
  (dependable, practical, valuable, clearer) or announce its
  importance in place of describing it. Measured at the highest
  current rates in recent model output. Replace the grade with the
  mechanism, number, or boundary that earns it, or cut it. Banning
  the word without removing the rating move changes nothing.
- Cadence band: consecutive sentences landing in the same narrow
  length band (roughly 17-24 words) paragraph after paragraph. The
  band is the tell, not any single sentence. Break it by following
  content weight: a short sentence where the point lands, a long
  one where the relation needs room. Engineered alternation to a
  quota is the same defect in reverse; newer models fake variance
  bimodally, alternating very short and very long by pattern rather
  than by need.
- Sentence-start monotony: more than half the sentences in a
  paragraph opening on the same word or the same grammatical frame.
  Restructure the sentences; synonym swaps keep the frame.
- Subordination density: clauses stacked per sentence until every
  sentence carries the same comma load. Measured as the strongest
  current separator between model and human prose in matched
  corpora: machine sentences pack more clauses per full stop, the
  residue of noun-heavy instructional style. The checker reports
  commas per sentence; a draft holding two or more across a whole
  piece needs sentences that end where the thought ends. Split by
  relation, not by quota: a sentence with one job takes one clause
  load.
- Specificity absence: prose addressed to a generic reader about a
  generic case, with no first person, no proper nouns, and no
  numbers the writer happens to know. Human writing names
  colleagues, systems, dates, and amounts because the writer was
  there; model writing routes around specifics it does not hold.
  The checker reports first-person and proper-noun density as
  evidence. The fix is supply, not style: names, dates, and
  figures from the source go in, or the passage is flagged hollow.
- Variance over mean: mean sentence length separates almost
  nothing; variance carries the signal and held across model
  generations. A rewrite that hits a target average while keeping
  every sentence near it has fixed the wrong number. Judge the
  spread (checker length_cov and short-sentence share), and let
  content weight set each length.
- Lexical-diversity inversion: varied vocabulary and low
  self-repetition measured as human traits in 2022 and as machine
  traits in 2026, after tuning overshot. Rich vocabulary no longer
  clears a draft, and plain repetition no longer convicts one.
  Never dumb down word choice or insert repetition to chase the
  old direction; the checker reports type-token ratio with its
  direction stated, and the finding weighs it as current-era
  evidence only.
- Email overshoot: work email written past human casualness,
  contractions and informality markers stacked beyond what a
  colleague produces, while names, attachments, and figures go
  missing. The register target runs opposite to the usual
  humanizing move: cut the performed casualness, restore the
  specifics (who, which system, what amount, by when). Warmth in
  email comes from accurate detail, not from tone markers.
- Formalization drift: a rewrite whose every axis moves toward
  the formal centroid at once: words lengthen, nominalizations
  and passive constructions rise, commas accumulate, while
  contractions, questions, and first person thin out. Any one
  axis can be a legitimate edit; the uniform direction is the
  finding, because paired measurement shows model rewriting
  drifts that way regardless of the source register. Judge the
  delta against the source, not the draft against a generic
  baseline. The checker reports contraction, question,
  long-word, and passive-construction rates for both sides of
  the comparison. Keep condition: a brief that asks for a
  formal register owns the drift, and the report says so.
- Voice-profile deviation: when the author supplies a sample,
  the draft is measured against that sample's own spread, not
  against a human average. Function-word rates, sentence
  length spread, contraction and question rates, paragraph
  length, and punctuation habits carry the comparison; a
  metric outside the sample's range is a finding with the
  sample figure named. A profile built from a few pages
  supports those features only: it cannot state how the
  author argues or intends, and a sample a model already
  edited profiles the editor too. The author judges
  resemblance; the numbers steer.
- Grammatical standardisation: uniformly complete, correct,
  mid-complexity sentences with no fragment, aside, or compression
  a human writer under real constraints produces. Correctness is
  not a defect; unbroken uniformity across a long piece is evidence
  to weigh in a cluster, never alone.
- Hollow spans: paragraphs with no claim, example, number, or
  consequence to recover. Flag them for the author with the missing
  material named. Never rewrite a hollow span into a confident one.
- Source-availability hedging: paragraphs about information being
  scarce, followed by plausible filler. State what is not documented,
  or omit the section. Never dress a guess as a finding.
- Sentence-load failure: sentences carrying no claim, example,
  constraint, number, consequence, or argumentative move. Every
  sentence carries load or gets cut.
- Cluster rule: one tell used deliberately is voice; several stacked
  tells with nothing specific behind them is slop. Judge clusters, not
  single devices.
- Sterility: removing every tell and leaving flat, voiceless text. Keep
  the writer's stance, one deliberate accent, real friction where it
  exists. Every choice in the text has a reason statable in one line.

Machine artifacts (blocking; delete or repair, never waive):

- Chatbot correspondence pasted as content: greetings, offers to
  continue, requests for direction, knowledge-cutoff disclaimers.
- Collaborative framing: text addressing the reader as a chat partner
  or narrating the act of writing instead of the subject.
- Reasoning scaffolding: internal step-by-step planning left in the
  deliverable. Keep the conclusion and its evidence.
- Citation markup leaks: internal reference tokens from chat tools
  preserved through copy-paste. Delete the markup; add a real
  reference where the claim needs one.
- Tracking parameters from chat tools in URLs. Strip them.
- Unfilled placeholders: bracketed fill-in fields, template tokens,
  and dated blanks left in shipped text. Fill from the source or
  delete; placeholders that belong to a downstream system stay
  verbatim (see Preservation).
- Invisible and confusable characters: zero-width marks, soft
  hyphens, non-standard spaces, and look-alike letters from other
  scripts inside words. Normalize to plain text outside code spans
  and verbatim quotations.
- Decorative horizontal rules used as section filler in short text.
- Degenerate repetition: repeated multi-word spans at loop density,
  where generation repeated itself. Cut to one instance.
- Raw markdown in non-markdown contexts, and markdown syntax mixed
  into formats that have their own markup.

Preservation (applies to every rewrite):

- Attribution stays put: a measurement never becomes an attributed
  claim, an attributed claim never becomes a measurement.
- The last hedge on a claim survives. Hedge stacking is fixed by
  removing one hedge, never all of them.
- Polarity stays put: a criticism never rewrites into praise.
- Figures stay on their nouns, especially in headings and captions
  where a reader sees them alone.
- Rankings, simultaneity, sequence, and negation are content, not
  list decoration.
- Placeholders belonging to a downstream system stay byte-identical.
- Growth past 1.25x the input word count is invented material,
  however plausible. Cutting is allowed; growing is not.
- Vocabulary confidence is tiered: a small evidence-grade set flags
  alone, a wordiness-grade set flags at lower weight, a density set
  flags at two or more per paragraph, and ordinary words flag only
  inside a cluster or standing in for a fact. The era list rotates
  with model generations; refresh it per release. Word lists are
  time-dated detectors: re-profile against a current human-versus-
  model corpus before adding or removing entries, because a
  high-risk word's model frequency decays once it becomes known.

Punctuation and formatting:

- Em dashes: none in short copy; at most one per 500 words elsewhere.
- Exclamation marks: at most one per 1,000 words. Ellipses only for
  genuine trailing off, never as transitions.
- No emoji in headings or as bullets. No decorative bold. No markdown
  in plain-text contexts.
- No boldface emphasis scattered mid-sentence, no bold-label bullet
  lists as a default shape, no title-case headings where sentence case
  serves.
- Statistical tells: metronomic sentence lengths, low vocabulary
  diversity, repeated three-word phrases. Vary rhythm and wording the
  way the structure rules require.

Accuracy:

- No invented numbers, quotes, anecdotes, or studies. Unknown figures
  are stated as approximate or omitted.
- Named sources beat "research shows". Verifiable names, versions, and
  dates beat generalities.

Watch vocabulary (mid-2026 model dialect; flag in clusters, refresh
per release): practical, prioritize, quietly, steady, dependable,
clearer, echoed, universally, holistic, nuanced, elucidate, poised,
load-bearing, align with, serves as, stands as, boasts.

Banned vocabulary (and variants): delve, tapestry, landscape
(figurative), testament, vibrant, pivotal, crucial, intricate,
meticulous, bolster, garner, underscore, interplay, multifaceted,
foster, leverage, utilize, commence, facilitate, encompass, paramount,
groundbreaking, cutting-edge, game-changing, transformative,
revolutionize, seamless, robust (outside engineering), comprehensive
(describing own output), endeavor, aforementioned, harnessing,
spearheading, navigating (figurative), showcasing, highlighting,
emphasizing, enhancing, unprecedented, remarkable, stunning, profound,
epic (non-literal), synergy, pain points, moving forward, rest assured,
elevate, empower, streamline, supercharge, unlock, realm, beacon,
paradigm shift, ever-evolving, myriad, cornerstone, reimagine,
catalyst, invaluable, bustling, nestled, unpack, deep dive, actionable,
impactful, learnings, bandwidth, net-net, value-add, thought leader,
embark, blazing fast, lightning fast, next-generation, best-in-class,
world-class, production-grade, battle-tested, drop-in replacement,
out of the box, state-of-the-art.

Banned phrases: "in today's ...", "it's worth noting", "it's important
to note", "let's dive in", "at its core", "in the realm of", "when it
comes to", "a testament to", "not just X, but Y", "this is where X
comes in", "whether you're a ... or a ...", "at the end of the day",
"the bottom line is", "here's the thing", "without further ado", "in a
nutshell", "buckle up", "take it to the next level", "bridge the gap",
"move the needle", "in conclusion", "i hope this helps".

Banned openers: "Certainly,", "Absolutely,", "Great question!",
"Moreover,", "Furthermore,", "Additionally,", "Interestingly,",
"Notably,", "Importantly,", "Indeed,", "As an AI...".

Search-shaped slop: a piece built to be found rather than used.
The introduction restates the question and the body never quite
answers it; every subtopic gets the same depth because the piece
was generated from a heading list, not from knowledge of which
parts matter; examples stay plausible and unverifiable (unnamed
companies, unnamed experts, unnamed studies) because specifics can
be checked; the conclusion repeats the introduction's headings;
dates, figures, and images disagree with each other or with the
sources they cite. None of these prove authorship; humans produce
all of them under deadline. The fix is structural: answer the
question in the first section, weight depth by importance, name
the model, price, date, and trade-off, and cut the restating
summary. Verification is lateral: leave the piece and check what
independent sources say about its claims, its author, and its
primary source; a claim whose cited source does not say it fails
however clean the prose.

Non-English text: the lists above are English measurements and
apply only to English. For other languages run the transferable
layers (fidelity, discourse shape, hollow spans, evidence
boundaries, rating-by-adjective) and use a vocabulary list only
where one has been measured for that language. Theatrical openers
and formulaic transitions have per-language surface forms; flag
the habit, name the evidence in the text, and never import an
English list by translation.

## README shape

```
# Project name

What it is, where it runs, what distinguishes it. Two lines at most.

## Features

Upstream group first (when built on upstream), additions group second,
each one line per capability, each line carrying its specific.

## Install

Download, install method, version requirement, first-launch cost.

## How it works

Mechanism only: runtime, protocol, ports, storage, sizing.

## Build

Build system and trigger, one line.

## Credits

Upstream, runtime, libraries, with licenses.
```

- Volatile figure in a static surface: a number that changes faster
  than the surface carrying it (coverage percentages during active
  development, counts, versions under daily release) goes stale in
  place and turns a true claim false. The figure lives in the
  document that updates with it (audit doc, changelog, release
  notes); the static surface states what is measured and links
  there. Date-stamping the figure does not fix it when the reader
  acts on the surface, not the date. Judge volatility from the
  project's own release cadence: a figure the next release changes
  (a version pin, an asset size, a coverage percentage) is volatile
  even when it is accurate today. Stable specs (ports, floors,
  size options, mechanism constants) stay.

- Usage in prose: a README or doc that describes how to use the
  thing in sentences instead of showing the command or an example
  prompt. Announcement lines ("the checker also runs on its own",
  "point it at a file and it...") and reader-imperatives that
  narrate usage ("ask your agent to...") carry no information the
  command block does not. Show the command or the example prompt;
  prose around it states only what the command cannot (input
  types, output, limits). A list of file types standing in for
  "any file" is the same pattern. The shown example carries the
  product's scope: an example narrower than the scope (one file
  type for a four-field tool) reads as the scope. Use a generic
  object, or an example whose breadth matches the claim.

## Scoring

Rate the draft 1-10 on each dimension before shipping:

- Directness: statements, or announcements about statements
- Rhythm: varied, or metronomic
- Trust: respects the reader's intelligence, or hand-holds
- Authenticity: reads as the builder's voice, or generic
- Density: anything cuttable remains

Below 35 of 50: revise and rescore.

## Workflow

1. Read the full text before editing.
2. Apply the patterns. Minimum effective change; correct lines stay.
3. Run the checks and the scoring. Fix every failure before shipping.
4. For repos: plain commit message, push, report the hash.

## Checks

- [ ] Scope: nothing present that the task did not ask for
- [ ] Implication: no fact followed by its derivable consequence
- [ ] Terminology: every term is the practitioner term
- [ ] Specificity: every claim carries a concrete anchor
- [ ] Attribution: upstream features and additions are separate
- [ ] Structure: every section carries needed facts, nothing repeated
- [ ] Slop: no negative listings, contrasts, colon reveals, filler,
      banned words/phrases/openers, em dashes
- [ ] Structure: no rule-of-three defaults, no uniform sentence runs,
      no parataxis chains, no hedging seesaw, no passive where an actor
      exists
- [ ] Measured tells: rather-than density, list-of-three density,
      and nominalization density checked against the checker output;
      reversed tells not weighted as evidence
- [ ] Discourse: opening, thread structure, and closure judged as a
      set; no stated takeaway, manufactured closure, epilogue
      paragraph, atmospheric opener, or front-loaded context the
      register does not require
- [ ] Rating: every evaluative grade resolved to mechanism,
      measurement, or boundary, or cut
- [ ] Cadence: no long run of sentences in one length band, no
      sentence-start monotony, no quota-engineered alternation
- [ ] Distributional: commas per sentence, length variance, and
      short-sentence share checked against the checker output;
      bimodal shape (tiny and long sentences, hollow middle) not
      accepted as healthy variance; specificity supplied, not
      styled around
- [ ] Language gate: Spanish and Chinese drafts checked with
      their own tell sets (--lang es / --lang zh), English lists
      off, regional variety and script preserved
- [ ] Hollow spans flagged with the missing material named, never
      rewritten into claims
- [ ] Parse cost: no noun piles, distant dependencies, or
      dropped-connector relatives that force a re-read
- [ ] Content: no significance inflation, name-dropping, trailing -ing
      analysis, promotional register, vague attribution, false agency,
      quotable lines, stated lessons, tidy arcs
- [ ] Score: 35 or above across directness, rhythm, trust,
      authenticity, density
- [ ] Accuracy: no invented numbers, quotes, or anecdotes; sources
      named
- [ ] Fidelity: attribution, last hedge, polarity, figures on their
      nouns, rankings, placeholders, names, numbers, dates preserved;
      output inside 1.25x input length
- [ ] Artifacts: no chatbot correspondence, citation markup, tracking
      parameters, unfilled placeholders, invisible characters
- [ ] Brief: instructions about the text obeyed, not reprinted
- [ ] Voice: reads as written by the dev who built it
- [ ] Common sense: passes the reader-model, delete, swap, screenshot,
      credit, and length tests

## Chat replies

These patterns govern public copy. Chat replies stay normal: concise,
direct, results stated plainly. The minimal public style does not apply
to conversation.

## Spanish (es)

Applies under the language gate. The fidelity, discourse, hollow-
span, and cluster layers transfer unchanged. The surface sets
below are the Spanish forms of the same habits, reported
convergently across Spanish editing sources, with rating
rates frequency-measured in the 2026 seven-language matched
corpus; judge clusters and never flag a single word.

- **Stock openers and closers.** Sweeping era frames, importance
  announcements, and formulaic summaries that arrive before or
  after any claim. Cut the frame; start at the claim.
- **Connector pileup.** The same additive or contrastive
  connector opening consecutive paragraphs, or several stacked in
  one paragraph. One connector per move; vary or drop.
- **Rating calques.** Importance and role phrases translated from
  English stock phrases. Resolve to mechanism or measurement, as
  with the rating pattern, in native phrasing.
- **Translationese.** English-shaped passives where Spanish uses
  impersonal constructions, gerunds of posteriority, possessives
  with body parts, false friends, Title Case headings, and
  capitalized months and weekdays. Fix to native grammar, not to
  a synonym swap.
- **Regional preservation.** The draft's variety stands: pronoun
  systems, regional vocabulary, and spelling norms of its locale
  (es-ES, es-MX, es-AR, es-419) survive the edit. Normalizing a
  draft to another variety is a fidelity failure.
- **Register restraint.** Academic Spanish hedges with modal and
  impersonal constructions; certainty stacking reads as machine
  register. Match the register gate to the genre.

Checker: `check_slop.py <file> --lang es` reports the Spanish
opener, connector, calque, and rating sets plus connector-opening
repetition. English lists stay off in that mode.

## Chinese (zh)

Applies under the language gate. The fidelity, discourse, hollow-
span, and cluster layers transfer unchanged. Rates below are
frequency-measured: the 2026 open corpus study (629 articles,
2.83 million characters, five models against human writers)
tested 26 cited features and kept 11. Judge clusters and never
flag a single connector. Patterns are editing clues, not
prohibited words: each carries a keep condition, and a pattern
that appears once, attached to a fact, stands. Per-model rates
vary by up to 47x on one feature, so no pooled Chinese rate
describes every model; the report names the measurement, not
a universal AI tone.

- **Sweeping background openers.** Era and development frames
  that build atmosphere before any claim. Cut the frame and start
  at the claim. Keep the background when it states a condition
  or a time the following claim depends on.
- **Mechanical connectors.** Summary and emphasis connectors
  opening sentence after sentence, or stacked inside one
  paragraph, doing transition work no relation needs. One
  connector per actual move; drop the rest. Keep a connector
  that carries a real turn, qualification, or the author's
  judgment.
- **Sequence scaffolding.** Ordered first-second-last chains
  imposed on material with no real order, or mirrored paragraph
  symmetry where each block renames the previous one. Order
  follows the facts; genuinely ordered steps keep their markers.
- **Contrast symmetry.** Negation-then-redefinition shapes that
  rename one concept as another for closure. Rewrite as the
  direct statement. Keep the contrast when both sides name a
  real, evidenced distinction.
- **Nominalized verb forms.** Verbs frozen behind generic
  carrier verbs and through-means constructions, where the plain
  verb states the action. Restore the verb; keep the carrier
  form where it is the established term in the register.
- **Modifier chains.** Long stacked modifiers ahead of a noun,
  layered 的 constructions forcing the reader to hold the
  sentence open. Break the chain: state the relation with a
  verb or split the sentence. The checker reports the deepest
  的 count in any sentence as evidence.
- **Rating phrases.** Importance and role phrases grading a
  subject instead of describing it. Resolve to mechanism,
  measurement, or boundary in native phrasing, or cut, as with
  the rating pattern.
- **Translationese.** Passive shapes, repeated pronouns, and
  business buzzwords carried over from English where Chinese
  uses another construction. Fix to native grammar, not to a
  synonym swap.
- **Zero-anaphora paragraph openers (measured 4.4x).** A new
  paragraph opens with a comment whose referent is never named,
  so the judgment floats free of the thing judged. Name the
  subject or merge the paragraph into the one it comments on.
  Keep the opener when the referent is named in the same
  sentence.
- **Colon filler lists (measured 9.4x; cue phrases 3.8x).** A
  boilerplate line ending in a colon, followed by list items
  that carry the actual content. The colon line adds no claim;
  cut it and let the items stand, or state the claim the list
  proves. Keep the colon when the lead-in states a real
  condition the items depend on.
- **Ordinal subheadings (measured 3.1x).** Numbered section
  headings imposed on material with no sequence. Headings name
  their content; numbers appear only where order matters.
- **Personified metaphor vehicles (measured 7.3x).** Abstract
  ideas cast as actors in a metaphor while concrete subjects
  stay unmetaphorized. Rewrite with the real subject doing the
  real action. Metaphor itself measured reversed (human
  writers use it 2.4x more), so metaphor frequency never
  flags; only the personified-abstract vehicle does, in
  cluster.
- **Concrete-number preservation (measured 0.35x).** Human
  Chinese carries roughly three times the concrete figures.
  A number in the source is never replaced by a summary
  phrase in the edit, and a claim with a known figure states
  it. This is the specificity pattern with a measured rate.
- **Reversed tells, never flag.** Rhetorical questions in
  body text measured 0.06x (humans 17x more), metaphor
  frequency 0.42x, and sentence-length uniformity showed no
  difference (0.87) once segmentation was fixed. Editing
  these out of Chinese text moves it toward the machine
  shape. The checker reports them as reversed and they never
  count as findings.
- **Script and register preservation.** Simplified and
  Traditional text keep their script and regional usage; the
  edit never converts one to the other. Technical, official,
  and academic registers keep their formality: removing tells
  never rewrites a formal draft into a chatty one.

Checker: `check_slop.py <file> --lang zh` reports the opener,
connector, rating, closer, and translationese sets, contrast
and sequence counts, nominalized-verb rate, modifier-chain
depth, repeated connector openings, colon-list lines and cue
phrases, ordinal headings, zero-anaphora openings, concrete
numbers per 1,000 characters, and em-dash rate, with the
reversed tells named as never-flag. English lists stay off
in that mode.


## Academic and proposal registers

Scholarly text fails by evidence shape before it fails by
wording. The register gate keeps scholarly conventions
(passive methods voice, hedged claims, citation density);
the patterns below judge what the conventions carry.

- **Claim-evidence binding.** Every assertive sentence
  (shows, demonstrates, establishes, confirms) carries its
  support in the sentence or the one beside it: citation,
  figure, dataset, or method. A claim bound to nothing is
  flagged as a proof gap with the missing support named;
  the edit never invents the citation or borrows a figure
  from a neighbouring claim. The checker reports assertive
  claims with no citation marker or number in the sentence
  as evidence-gap candidates.
- **Significance opener.** The field has attracted attention
  and achieved success is rating language in scholarly dress:
  it grades a literature instead of locating the gap. Open
  on the specific unresolved question, the conflicting
  measurements, or the population nobody sampled. Keep a
  significance sentence only when it names the decision the
  result changes.
- **Venue calibration.** The target is the author's own
  accepted work in the venue, not a generic scholarly
  average: sentence spread, hedge rate, citation habits,
  and section shapes differ by field and journal. A voice
  sample from accepted papers outranks this reference on
  conflict, under the profile-limits pattern.
- **Citation integrity.** Citations survive editing
  verbatim: author, year, and the claim each citation
  supports stay bound. An edit that drops a citation,
  attaches it to a stronger claim, or merges two citations
  into one support fails the fidelity pattern regardless of
  prose quality. Where identifiers exist, resolution runs
  before the style pass (`--online`): a DOI that resolves to
  a different work than the cited title is a mismatch, not a
  pass; a retracted work or a conflicting year is
  needs-correction with the resolved record named; a source
  that errored is check-failed, never fabrication; an entry
  with no identifier gets no fabrication verdict. The
  corrected record is reported beside the citation; the
  source text changes only by the author's hand.
- **Grant feasibility binding.** In proposals, every aim
  binds to a feasibility fact: preliminary data, named
  personnel, equipment, timeline, or prior delivery. An aim
  with ambition and no feasibility fact is hollow under the
  hollow-span pattern. The first page carries the claim and
  its feasibility together; a reviewer who reads one page
  meets both.
- **Disclosure boundary.** Editing for clarity and voice
  never becomes concealment: the audit does not remove
  AI-assistance disclosures, does not add fake novelty,
  findings, or citations, and leaves the venue's disclosure
  obligation to the author, stated once where the venue
  requires it. Removing tells is craft; removing the
  disclosure is misconduct, and this skill does the first
  only.
- **Evidence-status form.** A cited claim is written in the
  grammatical form its evidence supports. Established
  knowledge stands as plain fact; a body of studies takes a
  plural reporting form; one study takes a singular subject
  in the past tense; conflicting reports are set against
  each other; a mechanism takes a modal. Model drafts
  flatten every tier into established fact, including a
  plural attribution hung on a single citation. The checker
  flags plural-attribution sentences carrying at most one
  citation marker as flattened-evidence candidates; the
  audit reads the citation count behind the claim before
  choosing the form, and where the status is not recorded
  it uses a neutral reporting form rather than guessing.
- **Defined-term stability.** A defined term (exposure,
  outcome, scale, named group, statistical quantity, and
  words that differ in technical meaning) keeps one name
  through the whole text. The test is reader confusion:
  wording a reader could take for a different entity is
  fixed; wording that passes the test stays free, because
  forced uniformity is its own mechanical tell. The mirror
  failure is over-repeated non-term phrases: avoiding a
  stock phrase by locking onto one replacement and repeating
  it across paragraphs. The checker lists 3- to 4-word
  phrases appearing four or more times across paragraphs
  as candidates; defined terms and long noun phrases
  repeated in full are exempt.
- **Reporting-verb choice.** Each reporting verb is chosen
  from what the study measured (self-report takes a
  reporting verb, a measured result takes a result verb),
  never unified across parallel clauses for smoothness and
  never varied only to differ. The checker lists a
  reporting verb used twice in one sentence or in three
  consecutive sentences as a candidate; the repeat stands
  when the results rest on the same kind of evidence.
- **Connective preservation.** Transitions are never
  bare-deleted. Logical markers that make a relation
  explicit survive editing, varied by relation (result,
  contrast, concession) only against mechanical repetition.
  Human authors open about a third of sentences with a
  connective where models open about 6%, so stripping
  connectives to sound lean moves text toward the machine
  shape. The final pass checks old-to-new flow: each
  sentence links to the previous one, and contrast or
  continuity openers survive. Functional intensifiers that
  carry measurement (slightly, consistently, approximately)
  stay; ornamental ones go.
- **Clause chaining.** Independent clauses joined by a
  comma and a conjunction hide the relation between them.
  Name the relation: a causal or concessive subordinator,
  a contrast joiner for facts set side by side, or two
  sentences. The same failure stacks three or more
  predicates on one subject, splits predicates around a
  citation block, nests lists inside lists, and leaves a
  comparison's second side as two loose items after a
  "between" opener. The checker lists chained-clause
  candidates; a clean checker run does not end the read,
  so paragraph-opening sentences and sentences over 40
  words are read by hand.
- **Paraphrastic repetition.** The same claim restated in
  other words, sometimes twice, with each restatement
  vaguer than the first. State each claim once and keep
  the most specific version. A restatement that adds a
  number, comparison, condition, hedge, or citation is
  content, not repetition, and stays.
- **Empty preview sentences.** Standalone verdicts and
  throat-clearing previews that announce a consideration
  without stating it. Delete the preview and let the next
  sentence carry the point, or state the concrete reason
  the preview was gesturing at.
- **Reader-expectation final check.** Run once over the
  finished text, including the author's own sentences:
  the reader reaches the main verb quickly (subject-verb
  distance), the sentence opens with known information and
  ends on the new point, no action is buried in a noun
  where a verb belongs, and paired items stay paired
  rather than separated across the sentence. Shortening
  removes low-priority or repetitive sentences; it never
  compresses essential meaning or merges the author's
  short claim sentences to chase rhythm.
- **Preserved academic forms.** Standard scholarly forms
  are not tells: transitional phrases, logical discourse
  markers, functional intensifiers, interrogative sentence
  openers, a stock connector once per paragraph, and
  attribution phrases carrying citations. They flag only
  in excessive clusters or without supporting data, under
  the cluster pattern.
- **Rebuild procedure.** For an Introduction or Discussion
  a model drafted from scratch, in-place editing keeps the
  model's content and arrangement; rebuild (opt-in, author
  accepts deletions) runs the rebuild pattern's steps with
  two academic guards: later repeats of the study's own
  results delete only when the repeat adds no number,
  comparison, condition, hedge, or citation, with the
  first statement of each result protected and every
  deletion listed for restore; and the rebuilt section
  stays within 105% of the input length, builds longer
  sentences by joining predicates of one subject and
  fronting clauses rather than one claim per sentence, and
  cites a source again when a later sentence returns to
  it. Numbers, citations, abbreviations, and proper names
  are verified against the protected list, and the
  checker's shared-wording share is reported with the
  change list.

## Structural shares

- **Labeled-bullet wall.** Bullets built as a short label,
  a stop, then one sentence of elaboration, repeated until
  most of the list follows the mold. Plain items (file
  names, flags, steps) are list content; the mold is the
  finding. Measured share: 53 to 100% of bullets on
  generated landing pages, 0 to 11% in pre-LLM human texts
  (2026, 18 documents). Fix by writing the list the content
  asks for: items where items suffice, prose where the
  elaboration carries a claim. The checker reports the
  share with its denominator; under four bullets the share
  carries no signal.
- **Fragment share.** Verbless sentences of four words or
  fewer corroborate, they do not convict: deliberately
  punchy human marketing out-fragments some generated
  pages. Cluster evidence under the register gate.
- **Longest run.** A document whose sentences never clear
  ten words without a pause reads telegraphic however
  clean its vocabulary. Join clauses that share a subject;
  never pad a run with filler to move the statistic.
- **Adversarial baseline.** Before trusting a metric,
  ask which human register would break it. First person
  and lexical diversity looked decisive against essays and
  collapsed against selling READMEs. Report the baseline
  set with every rate.

## Cross-language habits

Four habits measured in all seven languages of the 2026
matched corpus, each with a keep condition:

- **Not-only-but-also framing.** Present in 43.5% of model
  articles against 10.8% of human pages. Keep when both
  sides carry distinct, evidenced claims; cut when the
  second side restates the first at higher volume.
- **Key-rating.** Calling things key, crucial, or essential:
  56.0% against 9.3% pooled; Spanish clave, fundamental,
  esencial at 71% against 7%. Resolves to mechanism,
  measurement, or boundary under the rating pattern, or cut.
- **Especially / especialmente.** 53.3% against 13.0%. Keep
  when the singled-out case differs measurably from the
  rest; cut when it spotlights nothing specific.
- **Summary formulas.** In short, en resumen, en síntesis:
  23.2% against 3.5%. Keep when the summary adds a judgment
  the body earned; cut when it restates the headings.

One habit is ordinary writing in every language measured.
The cluster, at density, is the finding. The checker
reports these counts under cross_language; Spanish runs
add the measured rating set and the no-solo-sino count.

**Translationese persistence.** The model signature
(lexical richness and density up, rarer vocabulary,
em-dash preference in English) persists when a model
translates, weaker than when it generates. A translated
draft gets the same audit as a generated one, with the
source text as the fidelity reference; keep the source's
register and locale forms over the translator's defaults.
