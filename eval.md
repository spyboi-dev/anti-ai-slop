# Eval

Run after every edit. Answer pass or fail per check. Any fail: fix and
rerun. Score last; a passing checklist with a failing score still
revises.

## Universal

- [ ] Purpose stated: the artifact's job and audience are identifiable
- [ ] Specificity: details exist that fit only this subject
- [ ] Scope: nothing present that the task did not ask for
- [ ] Implication: no fact followed by its derivable consequence
- [ ] Terminology: every term is the practitioner term
- [ ] Attribution: inherited work credited, additions labeled
- [ ] Accuracy: no invented numbers, quotes, metrics, or features
- [ ] Clusters judged, single deliberate devices left alone
- [ ] Voice preserved: stance and quirks intact, not sterile
- [ ] Self-application: this skill's own README and public text pass
      the checker and the score gate. A skill that fails its own rules
      ships nothing.
  A round report that cites only checker output for the skill's
  own text is invalid: the report lists pattern findings per
  README section, including sections with no findings.

## Common sense tests

- [ ] Reader model: nothing written that a competent reader derives
- [ ] Delete test: every line survives removal scrutiny
- [ ] Swap test: no line reads true for a competitor unchanged
- [ ] Screenshot test: every claim matches shipped behavior
- [ ] Credit test: claimed work traceable to its source
- [ ] Length test: no shorter correct version exists
- [ ] One fact, one place: nothing stated twice
- [ ] Numbers over adjectives wherever a quantity exists
- [ ] Inversion test: every claim's negation is assertable
- [ ] Mirror test: duplicated facts have one source or a
      binding test
- [ ] References verified before style: identifier shapes
      checked, resolution state reported, cited titles
      matched where resolution ran; a failed source named,
      never counted as fabrication; retracted works flagged
- [ ] Base rate named: findings weighed against the matched
      population's baseline, distinct sign classes counted,
      no single class at base rate flagged alone
- [ ] Findings carry severity and confidence as separate
      axes, each with its artifact

## Field checks

- [ ] Writing reference checks pass (writing.md)
- [ ] Code verdict bands assigned, no CRITICAL unresolved (code.md)
- [ ] UI tells cleared or waived with stated reasons; fabrication
      tells absent (ui.md)
- [ ] Copy claims traceable; headlines pass the swap test (copy.md)

## Score

Directness, rhythm, trust, authenticity, density: 1-10 each.
Ship at 35 or above. Below 35: revise and rescore.

## Detect mode

When asked to audit without rewriting: name each pattern found, quote
the evidence, give the fix in a few words. No score, no authorship
claim, no rewrite. Offer the edit after.

## Self-scorer caution

A score from this skill's own checker or rubric steers a rewrite;
it does not prove the rewrite beats any external standard.
Optimizing against the instrument that grades the result is the
oldest self-deception in this field. Efficacy claims need a
check the skill does not control: the blind A/B protocol below,
an independent detector, or a recorded human verdict. Reports
label self-scores as self-scores, and a round that only improves
its own numbers has shown the loop closes, nothing more.

Distributional gate: a text artifact passes only when both
instruments pass. Zero banned hits with a uniform length band,
high commas per sentence, and no specifics is a distributional
failure the word lists cannot see; the checker reports the
statistics, the pattern pass judges the cluster.

## Blind A/B protocol

For comparing two candidate outputs (two rewrites, two UI
variants, two model drafts) without anchoring on which came from
where:

1. Strip labels, order, and metadata. Present both candidates
   under neutral ids, order randomized.
2. Score each against the same assertions and the 35/50 gate
   before unblinding. Record per-assertion results per candidate.
3. Unblind only after scores are written. The winner is the
   higher assertion pass count; a tie goes to the candidate with
   fewer fidelity risks (invented specifics, hollow spans filled
   with claims).
4. Record the pair, the randomization, and the scores. A
   comparison run unblinded, or scored after the preferred
   candidate is known, is not evidence.

Scope gate: both candidates must answer the same task. A
candidate that adds unrequested sections loses on scope before
style is compared.

## External comparison protocol

The blind A/B compares candidates this skill produced. An
efficacy claim against an external standard needs the
stronger form, run on a fixed task set:

1. Same input artifact, same task prompt, same model for
   every candidate. Only the skill under test varies.
2. Score deterministically where possible: tells remaining
   under the checker, and claims changed against the
   source (numbers, attributions, hedges, rankings altered
   or invented). A candidate that removes tells by
   changing claims loses on fidelity before style counts.
3. Human or independent judging, where used, is blind and
   recorded before unblinding, because model judges agree
   with human slop labels at near-zero kappa and cannot
   grade their own field.
4. Report tells-left and claims-changed side by side per
   candidate. A single blended score hides the trade the
   comparison exists to expose.
5. Repeat runs report overlap: an evaluation whose
   findings share nothing run to run is not converging and
   its numbers are steering evidence only.
