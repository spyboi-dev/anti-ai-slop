#!/usr/bin/env python3
"""Deterministic slop checker for text and UI artifacts.

Text mode reports banned vocabulary, banned phrases, banned openers,
em dash density, exclamation density, sentence-rhythm statistics, and
slop density (weighted tells per 1,000 words, so texts of different
lengths compare). UI mode scans HTML/CSS for deterministically
checkable surface tells: stock accents, gradient text, colored and
heavy shadows, glass on resting surfaces, radius and font-size
drift, raw hex scatter, layering escalation, motion without a
reduced-motion path, and token drift against a DESIGN.md token
block when one is supplied. Output is evidence for the
anti-ai-slop skill's cluster judgment, not a verdict.

Usage: check_slop.py <file> [--json] [--ignore-code] [--ignore-quotes]
       check_slop.py <file> [--lang es|zh] [--sarif] [--online]
       check_slop.py <file.html|file.css> [--ui] [--design-md DESIGN.md]
--lang es|zh swaps English tell sets for that language's sets.
--sarif emits SARIF 2.1.0 for GitHub code scanning.
--online resolves DOI and arXiv identifiers against Crossref,
OpenAlex, the DOI handle API, and the arXiv API, compares any
cited title found beside the identifier with the resolved title,
and flags retracted works. Without it, reference checks are
offline shape only and resolution stays unchecked.
Exit code: 0 clean-ish, 1 hits found, 2 usage error.
"""

import ast
import difflib
import json
import math
import re
import sys
import urllib.error
import urllib.parse
import urllib.request
import zlib

BANNED_WORDS = [
    "delve", "tapestry", "testament", "vibrant", "pivotal", "crucial",
    "intricate", "meticulous", "bolster", "garner", "underscore",
    "interplay", "multifaceted", "foster", "leverage", "utilize",
    "commence", "facilitate", "encompass", "paramount", "groundbreaking",
    "cutting-edge", "game-changing", "transformative", "revolutionize",
    "seamless", "endeavor", "aforementioned", "harnessing",
    "spearheading", "showcasing", "highlighting", "emphasizing",
    "enhancing", "unprecedented", "remarkable", "stunning", "profound",
    "synergy", "elevate", "empower", "streamline", "supercharge",
    "unlock", "realm", "beacon", "ever-evolving", "myriad",
    "cornerstone", "reimagine", "catalyst", "invaluable", "bustling",
    "nestled", "unpack", "actionable", "impactful", "learnings",
    "bandwidth", "value-add", "embark",
]

BANNED_PHRASES = [
    "it's worth noting", "it is worth noting", "it's important to note",
    "at the end of the day", "when it comes to", "at its core",
    "in today's world", "in the age of", "in the world of",
    "the reality is", "the truth is", "in terms of", "with regard to",
    "in order to", "going forward", "let's dive in", "deep dive",
    "paradigm shift", "pain points", "moving forward", "rest assured",
    "this is huge", "this changes everything", "thought leader",
    "blazing fast", "lightning fast", "next-generation",
    "best-in-class", "world-class", "production-grade",
    "battle-tested", "drop-in replacement", "out of the box",
    "state-of-the-art", "net-net",
]

BANNED_OPENERS = [
    "in today's", "in the world of", "in the realm of", "in an era",
    "in a world where", "have you ever wondered", "picture this",
    "imagine a world", "when it comes to", "as we navigate",
    "in the ever-evolving", "in today's fast-paced",
]

FILLER_ADVERBS = [
    "just", "literally", "honestly", "simply", "actually", "truly",
    "fundamentally", "importantly", "crucially", "inherently",
    "inevitably", "really", "very",
]


WATCH_WORDS = ["robust", "comprehensive", "landscape", "navigate", "journey"]

# Mid-2026 model dialect (Wikipedia era list): flag in clusters only.
DIALECT_WORDS = [
    "practical", "prioritize", "quietly", "steady", "dependable",
    "clearer", "echoed", "universally", "holistic", "nuanced",
    "elucidate", "poised", "load-bearing",
]

# Strategy-flavored nouns standing in for a mechanism: flag in clusters.
ABSTRACT_METAPHORS = [
    "substrate", "wedge", "vector", "flywheel", "moat", "surface area",
]

IMPORTANCE_PHRASES = [
    "this matters", "that matters", "here's why it matters",
    "here is why it matters", "what this means is", "why this matters",
    "this is important because", "the key takeaway",
]

# Evaluative rating phrases measured at high multiples of the human
# rate in 2026 model-family profiling (Graphite): grading language
# standing in for description. Evidence for the rating pattern.
ANNOUNCEMENT_PHRASES = [
    "also runs on its own", "runs on its own", "point it at",
    "ask your agent", "ask your assistant", "you can also",
    "simply run", "just run", "also works", "works on its own",
]

EVALUATIVE_PHRASES = [
    "matters because", "this matters because", "especially valuable",
    "builds trust", "taken together", "together these",
    "another dimension", "what comes next", "looking ahead",
    "helps to understand", "this guide walks", "clearer picture",
    "practical tips", "valuable insights",
]

# Formulaic closers: tidy-ending and epilogue openers.
CLOSER_PHRASES = [
    "in the end,", "ultimately,", "at the end of the day",
    "all in all", "when all is said and done", "the takeaway is",
    "the lesson here", "what this shows is", "in short,",
]

COPULA_PHRASES = [
    "serves as", "stands as", "boasts", "features a", "offers a",
    "plays a key role", "plays a crucial role", "marks a shift",
    "represents a shift", "is a testament", "align with",
]

SIGNPOST_PHRASES = [
    "in this article", "in this section", "let me walk you through",
    "here's what you need to know", "here is what you need to know",
    "we will explore", "let's explore", "in this guide",
    "this section covers", "as mentioned earlier",
]

CHATBOT_PHRASES = [
    "i hope this helps", "as an ai", "as of my last",
    "let me know if", "would you like me to", "shall i continue",
    "great question", "you're absolutely right", "of course!",
    "certainly!", "happy to help",
]

TREADMILL_PHRASES = [
    "in other words", "put simply", "that is to say", "essentially,",
    "in summary", "to sum up", "overall,", "in conclusion",
]

HEDGED_OPENERS = [
    "there are several ways", "there are a few things",
    "there are many ways", "generally speaking", "in general,",
    "it is generally", "when it comes to deciding",
]

ARTIFACT_PATTERNS = [
    (r"citeturn\d", "chat citation token"),
    (r"oaicite", "chat citation token"),
    (r"oai_citation", "chat citation token"),
    (r"contentReference\[", "chat citation token"),
    (r"\[cite:\s*\d", "chat citation token"),
    (r"grok_card|grok_render", "chat citation token"),
    (r"ppl-ai-file-upload|attached_file", "chat citation token"),
    (r"utm_source=(chatgpt|openai|copilot|perplexity)", "AI tracking param"),
    (r"referrer=(grok|chatgpt)\.com", "AI tracking param"),
    (r"\[(Your|Insert|INSERT|Name|Company|TODO)[^\]]*\]", "unfilled placeholder"),
    (r"\{\{[a-z_]+\}\}", "template placeholder"),
    (r"202\d-XX-XX|XX/XX", "dated blank"),
    (r"\[span_\d+\]", "chat span token"),
]

INVISIBLE_CHARS = {
    "\u200b": "zero-width space", "\u200c": "zero-width non-joiner",
    "\u200d": "zero-width joiner", "\u00ad": "soft hyphen",
    "\ufeff": "byte-order mark", "\u2060": "word joiner",
}


def find_hits(text, items, word_boundary=True, inflect=False):
    hits = []
    low = text.lower()
    for item in items:
        if word_boundary:
            pat = r"\b" + re.escape(item)
            if inflect:
                # catch verb/noun forms: leverages, unlocked, empowering
                pat += r"(?:s|es|d|ed|ing|er|ers)?\b"
            else:
                pat += r"\b"
        else:
            pat = r"\b" + re.escape(item) + r"\b"
        for m in re.finditer(pat, low):
            line = low.count("\n", 0, m.start()) + 1
            hits.append({"item": m.group(0), "line": line})
    return hits


def rhythm(text):
    sentences = [s.strip() for s in re.split(r"[.!?]+\s+", text) if s.strip()]
    lengths = [len(s.split()) for s in sentences]
    if len(lengths) < 3:
        return {"sentences": len(lengths), "note": "too few sentences"}
    mean = sum(lengths) / len(lengths)
    var = sum((x - mean) ** 2 for x in lengths) / len(lengths)
    sd = var ** 0.5
    cov = sd / mean if mean else 0
    return {
        "sentences": len(lengths),
        "mean_words": round(mean, 1),
        "stdev": round(sd, 1),
        "cov": round(cov, 2),
        "metronomic": cov < 0.35,
    }


def trigrams(text):
    words = re.findall(r"[a-z']+", text.lower())
    if len(words) < 30:
        return {"repeated": []}
    seen = {}
    for i in range(len(words) - 2):
        tri = " ".join(words[i:i + 3])
        seen[tri] = seen.get(tri, 0) + 1
    repeated = [t for t, c in seen.items() if c >= 3]
    return {"repeated": repeated[:10]}


def artifacts(text):
    hits = []
    for pat, label in ARTIFACT_PATTERNS:
        for m in re.finditer(pat, text):
            line = text.count("\n", 0, m.start()) + 1
            hits.append({"item": m.group(0)[:40], "kind": label, "line": line})
    for ch, label in INVISIBLE_CHARS.items():
        n = text.count(ch)
        if n:
            hits.append({"item": label, "kind": "invisible char", "line": 0, "count": n})
    nbsp = text.count("\u00a0")
    if nbsp > 3:
        hits.append({"item": f"non-breaking spaces x{nbsp}", "kind": "non-standard space", "line": 0})
    # mixed-script confusables: Cyrillic/Greek letters inside Latin words
    for m in re.finditer(r"[A-Za-z]*[\u0400-\u04FF\u0370-\u03FF][A-Za-z]+", text):
        line = text.count("\n", 0, m.start()) + 1
        hits.append({"item": m.group(0)[:40], "kind": "mixed-script confusable", "line": line})
    return hits


def paragraphs(text):
    paras = [p.strip() for p in re.split(r"\n\s*\n", text) if p.strip()]
    paras = [p for p in paras if not p.startswith("#")]
    if len(paras) < 3:
        return {"paragraphs": len(paras), "note": "too few paragraphs"}
    lengths = [len(p.split()) for p in paras]
    mean = sum(lengths) / len(lengths)
    var = sum((x - mean) ** 2 for x in lengths) / len(lengths)
    cov = (var ** 0.5) / mean if mean else 0
    openers = [re.findall(r"[A-Za-z']+", p.lower())[:1] for p in paras]
    flat = [o[0] for o in openers if o]
    repeats = sum(1 for a, b in zip(flat, flat[1:]) if a == b)
    whether_ends = sum(1 for p in paras if re.search(r"\bwhether\b[^.]*[.!?]\s*$", p.lower()))
    return {
        "paragraphs": len(paras),
        "mean_words": round(mean, 1),
        "length_cov": round(cov, 2),
        "uniform_length": cov < 0.3,
        "consecutive_same_opener": repeats,
        "whether_closers": whether_ends,
    }


def degenerate(text):
    words = re.findall(r"[a-z']+", text.lower())
    if len(words) < 60:
        return {"repeated_sixword_ratio": 0}
    spans = [" ".join(words[i:i + 6]) for i in range(len(words) - 5)]
    repeated = sum(1 for s in spans if spans.count(s) > 1)
    return {"repeated_sixword_ratio": round(repeated / len(spans), 3) if spans else 0}


def fragmented_headers(text):
    hits = []
    lines = text.splitlines()
    for i, ln in enumerate(lines):
        m = re.match(r"^#{2,6}\s+(.+)$", ln)
        if not m:
            continue
        head_words = set(re.findall(r"[a-z']+", m.group(1).lower()))
        for nxt in lines[i + 1:i + 3]:
            if not nxt.strip():
                continue
            if nxt.startswith("#"):
                break
            sent = nxt.strip()
            if len(sent.split()) <= 14:
                shared = head_words & set(re.findall(r"[a-z']+", sent.lower()))
                if len(shared) >= 2:
                    hits.append({"heading": m.group(1)[:50], "line": i + 1})
            break
    return hits


def measured_tells(text):
    """Statistics for tells with matched-human measurements.

    "rather than" contrasts and lists of three measured roughly 4x
    and 3x the matched human rate across seven 2026 models;
    nominalizations measured real but weak (~1.7x). Counts are
    evidence for cluster judgment, never authorship proof.
    """
    low = text.lower()
    words = re.findall(r"[a-z']+", low)
    n = len(words)
    per1000 = lambda c: round(c * 1000 / n, 2) if n else 0
    rather = len(re.findall(r"\brather than\b", low))
    triads = len(re.findall(
        r"(?<!, )\b(?:[a-z']+ ){0,2}[a-z']+, (?:[a-z']+ ){0,2}[a-z']+,? and [a-z']+", low))
    nom = [w for w in words if len(w) > 5 and re.search(
        r"(tion|sion|ment|ness|ity|ance|ence)$", w)]
    light = len(re.findall(
        r"\b(perform|conduct|make|do|undertake|carry out)\w* "
        r"(a |an |the )?[a-z']+(tion|sion|ment|ness|ity|ance|ence)\b", low))
    sentences = [s.strip() for s in re.split(r"(?<=[.!?])\s+", text) if s.strip()]
    self_answered = 0
    for a, b in zip(sentences, sentences[1:]):
        if a.rstrip().endswith("?") and re.match(
                r"(it|that|this|yes|no|the answer)\b", b.lower()):
            self_answered += 1
    lengths = [len(s.split()) for s in sentences]
    long_sents = sum(1 for x in lengths if x > 35)
    return {
        "rather_than": rather,
        "rather_than_per_1000": per1000(rather),
        "lists_of_three": triads,
        "lists_of_three_per_1000": per1000(triads),
        "nominalizations": len(nom),
        "nominalizations_per_1000": per1000(len(nom)),
        "light_verb_constructions": light,
        "self_answered_questions": self_answered,
        "long_sentences_over_35w": long_sents,
        "max_sentence_words": max(lengths) if lengths else 0,
    }


def cross_language(text):
    """Habits measured across seven languages (2026 matched corpus).

    Four habits recur in every language measured: not-only-but-also
    framing, key/crucial/essential rating, especially, and summary
    formulas. Rates are document-level tendencies, never per-text
    proof: 21-40% of pre-ChatGPT human pages already use at least
    one. Counts are cluster evidence.
    """
    low = text.lower()
    words = len(re.findall(r"[a-záéíóúñü']+", low)) or 1
    per1000 = lambda c: round(c * 1000 / words, 2)
    not_only = len(re.findall(r"\bnot only\b[^.!?]{0,120}?\bbut also\b", low))
    not_only += len(re.findall(r"\bno solo\b[^.!?]{0,120}?\bsino (?:también|que)\b", low))
    especially = len(re.findall(r"\bespecially\b|\bespecialmente\b", low))
    key_rating = len(re.findall(
        r"\b(?:key|crucial|essential|clave|fundamental|esencial|cruciales|fundamentales|esenciales)\b", low))
    summary = len(re.findall(r"\bin short\b|\ben resumen\b|\ben síntesis\b|\bto sum up\b", low))
    return {
        "not_only_but_also": not_only,
        "especially_per_1000": per1000(especially),
        "key_rating_per_1000": per1000(key_rating),
        "summary_formulas": summary,
        "habits_present": sum(1 for c in (not_only, especially, key_rating, summary) if c),
    }


def cadence(text):
    """Cadence-band statistics.

    Consecutive sentences landing in one narrow length band is the
    durable 2026 tell; sentence-start monotony and punctuation
    density support it. Counts are cluster evidence, not verdicts.
    """
    sentences = [s.strip() for s in re.split(r"(?<=[.!?])\s+", text) if s.strip()]
    lengths = [len(s.split()) for s in sentences]
    if len(lengths) < 4:
        return {"sentences": len(lengths), "note": "too few sentences"}
    band = [17 <= x <= 24 for x in lengths]
    run = best = 0
    for b in band:
        run = run + 1 if b else 0
        best = max(best, run)
    starts = []
    for s in sentences:
        m = re.findall(r"[A-Za-z']+", s.lower())
        if m:
            starts.append(m[0])
    top_start_share = 0.0
    if starts:
        counts = {}
        for w in starts:
            counts[w] = counts.get(w, 0) + 1
        top_start_share = round(max(counts.values()) / len(starts), 2)
    words = len(re.findall(r"[a-z']+", text.lower()))
    per1000 = lambda c: round(c * 1000 / words, 2) if words else 0
    return {
        "sentences": len(lengths),
        "band_17_24_share": round(sum(band) / len(band), 2),
        "longest_band_run": best,
        "top_sentence_start_share": top_start_share,
        "colon_per_1000": per1000(text.count(":")),
        "semicolon_per_1000": per1000(text.count(";")),
        "comma_per_1000": per1000(text.count(",")),
    }


def distributional(text):
    """Distributional statistics: the common-and-weak layer.

    Span rules catch rare constructions a reader notices once.
    These statistics catch the aggregate shape no single sentence
    shows: commas per sentence (subordination density, the
    strongest 2026 separator in matched-corpus measurement),
    sentence-length variance rather than mean length, short-
    sentence share, a bimodal shape (tiny and long sentences with
    a hollow middle, which fakes a healthy variance), first-
    person and proper-noun density (specifics human writers
    supply and models write around), and type-token ratio.
    Lexical diversity inverted between 2022 and 2026 model
    generations: current models measure more lexically diverse
    and less self-repetitive than matched humans, so a high
    ratio no longer exonerates and a low one no longer convicts.
    All figures are cluster evidence, never authorship proof.
    """
    sentences = [x.strip() for x in re.split(r"(?<=[.!?])\s+", text) if x.strip()]
    lengths = [len(x.split()) for x in sentences]
    words_list = re.findall(r"[A-Za-z']+", text)
    n = len(words_list)
    if len(lengths) < 4 or n < 40:
        return {"sentences": len(lengths), "note": "too few sentences"}
    mean = sum(lengths) / len(lengths)
    var = sum((x - mean) ** 2 for x in lengths) / len(lengths)
    cov = (var ** 0.5) / mean if mean else 0
    short_share = round(sum(1 for x in lengths if x < 8) / len(lengths), 2)
    long_share = round(sum(1 for x in lengths if x > 28) / len(lengths), 2)
    mid_share = round(sum(1 for x in lengths if 10 <= x <= 24) / len(lengths), 2)
    bimodal = short_share >= 0.25 and long_share >= 0.25 and mid_share <= 0.3
    contractions = len(re.findall(r"\b\w+'(?:s|re|ve|ll|d|m|t)\b", text, re.I))
    questions = sum(1 for s in sentences if s.rstrip().endswith("?"))
    long_words = sum(1 for w in words_list if len(w.strip("'")) >= 7)
    passive = len(re.findall(
        r"\b(?:is|are|was|were|be|been|being|gets?|got)\s+(?:\w+ly\s+)?\w+(?:ed|en)\b",
        text, re.I))
    first_person = len(re.findall(r"\b(I|we|my|our|me|us)\b", text))
    proper = 0
    for sent in sentences:
        toks = sent.split()
        proper += sum(1 for t in toks[1:] if re.match(r"[A-Z][a-z]+", t.strip(".,;:!?()\"'")))
    per1000 = lambda c: round(c * 1000 / n, 2) if n else 0
    ttr = round(len({w.lower() for w in words_list}) / n, 3) if n >= 100 else None
    srt = sorted(lengths)
    def _q(frac):
        return srt[min(len(srt) - 1, max(0, int(frac * len(srt))))]
    iqr = _q(0.75) - _q(0.25)
    # Variance gap: means in the human band with collapsed
    # spread. Glass-box forensic benchmarking (2026) finds
    # models match human means while missing human
    # variability; spread, not the average, is the evidence.
    variance_gap = bool(12 <= mean <= 28 and cov < 0.35 and iqr <= 6)
    # Moving-average type-token ratio (window 50): plain TTR
    # falls with length, so cross-length comparisons use the
    # windowed form. Adjacent delta measures local rhythm
    # change sentence to sentence; compression ratio measures
    # redundancy. All three are diagnostics, never targets:
    # manufacturing spread to raise a number is cap-gaming.
    lower = [w.lower() for w in words_list]
    if n >= 50:
        window = 50
        ratios = [len(set(lower[i:i + window])) / window
                  for i in range(n - window + 1)]
        mattr = round(sum(ratios) / len(ratios), 3)
    else:
        mattr = None
    adjacent_delta = (round(sum(abs(lengths[i + 1] - lengths[i])
                                 for i in range(len(lengths) - 1))
                            / (len(lengths) - 1), 2)
                      if len(lengths) > 1 else 0)
    raw = text.encode("utf-8", "ignore")
    compression_ratio = (round(len(zlib.compress(raw)) / len(raw), 3)
                         if raw else None)
    # Lexical layer (GPT-assisted writing study, 2026: hapax
    # ratio carried the most weight in interpretable-feature
    # classification; GPT-assisted text measured more lexically
    # diverse, noun-heavier, with a 22% false-positive rate on
    # independent writing, so these are diagnostics under the
    # base-rate pattern, never a verdict).
    from collections import Counter
    counts = Counter(lower)
    hapax_ratio = round(sum(1 for c in counts.values() if c == 1) / n, 3) if n else 0
    word_entropy = round(-sum((c / n) * math.log2(c / n)
                              for c in counts.values()), 2) if n else 0
    # MTLD: mean length of sequential word strings holding
    # type-token ratio at or above 0.72, forward and backward.
    # Length-stable where plain TTR is not, so it is the
    # lexical figure that compares across document lengths.
    # Diagnostic only, under the same inversion caution.
    def _mtld(seq):
        factors = 0.0
        types, tokens = set(), 0
        for w in seq:
            types.add(w); tokens += 1
            if tokens >= 10 and len(types) / tokens <= 0.72:
                factors += 1; types, tokens = set(), 0
        if tokens:
            ttr_tail = len(types) / tokens
            factors += (1 - ttr_tail) / (1 - 0.72) if ttr_tail < 1 else 0
        return round(len(seq) / factors, 1) if factors else None
    mtld = None
    if n >= 100:
        fwd, bwd = _mtld(lower), _mtld(lower[::-1])
        vals = [v for v in (fwd, bwd) if v]
        mtld = round(sum(vals) / len(vals), 1) if vals else None
    stop = set(FUNCTION_WORDS)
    nonstopword_ratio = round(sum(1 for w in lower if w not in stop) / n, 3) if n else 0
    return {
        "sentences": len(lengths),
        "commas_per_sentence": round(text.count(",") / len(lengths), 2),
        "length_cov": round(cov, 2),
        "length_iqr": iqr,
        "variance_gap": variance_gap,
        "short_sentence_share": short_share,
        "long_sentence_share": long_share,
        "mid_band_share": mid_share,
        "bimodal_shape": bimodal,
        "first_person_per_1000": per1000(first_person),
        "proper_noun_per_1000": per1000(proper),
        "contractions_per_1000": per1000(contractions),
        "question_share": round(questions / len(lengths), 2),
        "long_word_share": round(long_words / n, 3) if n else 0,
        "passive_per_1000": per1000(passive),
        "type_token_ratio": ttr,
        "mattr_50": mattr,
        "mtld": mtld,
        "adjacent_delta_mean": adjacent_delta,
        "compression_ratio": compression_ratio,
        "hapax_ratio": hapax_ratio,
        "word_entropy": word_entropy,
        "nonstopword_ratio": nonstopword_ratio,
    }


def structural_stats(text):
    """Structural shares: labeled bullets, fragments, runs,
    heading rhetoric, opening identity.

    Register-controlled measurement (2026, 10 generated
    landing pages vs 8 pre-LLM human texts): labeled bullets
    53-100% of bullets generated vs 0-11% human; exactly-
    three lists separated with no overlap; longest-run flow
    separated completely. Eighteen documents demonstrate,
    not validate: shares report denominators, small counts
    carry no signal, and nothing here verdicts alone.
    """
    bullets = re.findall(r"^\s*[-*]\s+(.+)$", text, re.M)
    labeled = 0
    for b in bullets:
        m = re.match(r"(?:\*\*)?([A-Za-z][A-Za-z0-9 /&'-]{0,40}?)(?:\*\*)?[.:\u2014-]\s+\S", b)
        if m and len(m.group(1).split()) <= 5 and len(b.split()) >= 6:
            labeled += 1
    sentences = [s.strip() for s in re.split(r"(?<=[.!?])\s+", text) if s.strip()]
    lengths = [len(s.split()) for s in sentences]
    fragments = sum(1 for x in lengths if x <= 4)
    runs = []
    for s in sentences:
        parts = re.split(r"[,;:\u2014\u2013()\[\]]", s)
        runs.append(max((len(p.split()) for p in parts), default=0))
    headings = re.findall(r"^#{1,6}\s+(.+)$", text, re.M)
    couplets = 0
    imperatives = 0
    verb_starts = {"keep", "build", "ship", "get", "make", "turn", "stop",
                   "start", "meet", "see", "try", "join", "discover",
                   "unlock", "introducing", "welcome"}
    for h in headings:
        if "," in h:
            left, right = h.split(",", 1)
            if 1 <= len(left.split()) <= 4 and 1 <= len(right.split()) <= 4:
                couplets += 1
        first = re.findall(r"[A-Za-z']+", h.lower())
        if first and first[0] in verb_starts:
            imperatives += 1
    paras = [p.strip() for p in re.split(r"\n\s*\n", text)
             if p.strip() and not p.strip().startswith("#")]
    opening = paras[0] if paras else ""
    opening_sentences = re.split(r"(?<=[.!?])\s+", opening)[:2]
    identity = any(re.search(r"\b(is|are)\s+(a|an|the)\b", s)
                   for s in opening_sentences)
    return {
        "bullets": len(bullets),
        "labeled_bullets": labeled,
        "labeled_bullet_share": round(labeled / len(bullets), 2) if bullets else 0,
        "fragment_sentence_share": round(fragments / len(lengths), 2) if lengths else 0,
        "mean_longest_run_words": round(sum(runs) / len(runs), 1) if runs else 0,
        "sentences_clearing_10w_run_share": round(
            sum(1 for r in runs if r >= 10) / len(runs), 2) if runs else 0,
        "headings": len(headings),
        "comma_couplet_headings": couplets,
        "imperative_headings": imperatives,
        "opening_identity_stated": identity,
        "note": "shares need denominators; under 4 bullets or 6 sentences, no signal",
    }


FUNCTION_WORDS = ["the", "of", "and", "a", "to", "in", "is", "it", "that",
                  "was", "for", "on", "are", "with", "as", "i", "his",
                  "they", "be", "at", "one", "have", "this", "from",
                  "or", "had", "by", "but", "not", "what", "all",
                  "were", "we", "when", "your", "can", "said", "there",
                  "use", "an", "each", "which", "she", "do", "how",
                  "their", "will", "up", "other", "about", "out"]


def _quartiles(values):
    if not values:
        return (0, 0, 0)
    s = sorted(values)
    def q(p):
        i = min(len(s) - 1, max(0, round(p * (len(s) - 1))))
        return s[i]
    return (q(0.25), q(0.5), q(0.75))


def voice_metrics(text):
    sentences = [x.strip() for x in re.split(r"(?<=[.!?])\s+", text) if x.strip()]
    lengths = [len(x.split()) for x in sentences]
    words = re.findall(r"[A-Za-z']+", text)
    n = len(words)
    per1000 = lambda c: round(c * 1000 / n, 2) if n else 0
    q1, med, q3 = _quartiles(lengths)
    paras = [len(p.split()) for p in re.split(r"\n\s*\n", text) if p.strip()]
    _, pmed, _ = _quartiles(paras)
    low_words = [w.lower() for w in words]
    fw = {w: round(low_words.count(w) * 1000 / n, 2) if n else 0
          for w in FUNCTION_WORDS}
    return {
        "words": n, "sentences": len(lengths),
        "sentence_len_q1": q1, "sentence_len_median": med,
        "sentence_len_q3": q3,
        "commas_per_sentence": round(text.count(",") / len(lengths), 2) if lengths else 0,
        "contractions_per_1000": per1000(len(re.findall(
            r"\b\w+'(?:s|re|ve|ll|d|m|t)\b", text, re.I))),
        "question_share": round(
            sum(1 for s in sentences if s.rstrip().endswith("?")) / len(lengths), 2)
            if lengths else 0,
        "first_person_per_1000": per1000(len(re.findall(
            r"\b(I|we|my|our|me|us)\b", text))),
        "long_word_share": round(
            sum(1 for w in words if len(w.strip("'")) >= 7) / n, 3) if n else 0,
        "passive_per_1000": per1000(len(re.findall(
            r"\b(?:is|are|was|were|be|been|being|gets?|got)\s+(?:\w+ly\s+)?\w+(?:ed|en)\b",
            text, re.I))),
        "nominalizations_per_1000": per1000(sum(
            1 for w in low_words if len(w) > 5 and re.search(
                r"(tion|sion|ment|ness|ity|ance|ence)$", w))),
        "paragraph_words_median": pmed,
        "paragraphs": len(paras),
        "function_word_rates": fw,
    }


def voice_profile(text, sample_text):
    """Draft rates against the author sample's own spread.

    A profile from a small sample supports function-word rates,
    sentence-length spread, punctuation and contraction rates,
    and paragraph length. It supports no claim about how the
    author argues. Deviations are steering evidence; the author
    arbitrates resemblance.
    """
    draft = voice_metrics(text)
    sample = voice_metrics(sample_text)
    deviations = []
    if sample["words"] >= 200 and draft["words"] >= 30:
        if not (sample["sentence_len_q1"] <= draft["sentence_len_median"]
                <= sample["sentence_len_q3"]):
            deviations.append({
                "metric": "sentence_len_median", "draft": draft["sentence_len_median"],
                "sample_iqr": [sample["sentence_len_q1"], sample["sentence_len_q3"]]})
        rate_keys = ["commas_per_sentence", "contractions_per_1000",
                     "question_share", "first_person_per_1000",
                     "long_word_share", "passive_per_1000",
                     "nominalizations_per_1000"]
        # A paragraph median from one or two paragraphs is an
        # artifact of formatting, not a voice feature.
        if sample["paragraphs"] >= 3 and draft["paragraphs"] >= 3:
            rate_keys.append("paragraph_words_median")
        for key in rate_keys:
            sv, dv = sample[key], draft[key]
            if sv > 0 and (dv < sv * 0.5 or dv > sv * 2):
                deviations.append({"metric": key, "draft": dv, "sample": sv})
            elif sv == 0 and dv > 0 and key in (
                    "contractions_per_1000", "question_share",
                    "first_person_per_1000"):
                deviations.append({"metric": key, "draft": dv, "sample": 0})
        fw_dev = []
        # Function-word rates on a short draft swing on single
        # occurrences; they carry signal only at length.
        if draft["words"] >= 120:
            for w, sv in sample["function_word_rates"].items():
                dv = draft["function_word_rates"][w]
                if sv >= 5 and (dv < sv * 0.4 or dv > sv * 2.5):
                    fw_dev.append({"word": w, "draft_per_1000": dv, "sample_per_1000": sv})
        if fw_dev:
            deviations.append({"metric": "function_words", "words": fw_dev[:8]})
    note = None
    if sample["words"] < 200:
        note = "sample under 200 words: profile carries too little signal"
    elif draft["words"] < 30:
        note = "draft under 30 words: too little signal to compare"
    return {"sample_words": sample["words"], "draft": draft,
            "sample": sample, "deviations": deviations, "note": note}


def rewrite_delta(text, source_text):
    """Formalization drift of a rewrite against its source.

    Paired measurement: model rewriting moves every axis one
    way (longer words, nominalizations, passive constructions,
    and commas up; contractions, questions, and first person
    down). Five or more axes moving that way is the finding;
    any single axis can be a legitimate edit.
    """
    d, s = voice_metrics(text), voice_metrics(source_text)
    axes = [
        ("long_word_share", d["long_word_share"] > s["long_word_share"]),
        ("nominalizations_per_1000", d["nominalizations_per_1000"] > s["nominalizations_per_1000"]),
        ("passive_per_1000", d["passive_per_1000"] > s["passive_per_1000"]),
        ("commas_per_sentence", d["commas_per_sentence"] > s["commas_per_sentence"]),
        ("contractions_per_1000", d["contractions_per_1000"] < s["contractions_per_1000"]),
        ("question_share", d["question_share"] < s["question_share"]),
        ("first_person_per_1000", d["first_person_per_1000"] < s["first_person_per_1000"]),
    ]
    moved = [name for name, hit in axes if hit]
    # Fidelity candidates: numbers in the draft with no
    # counterpart in the source are invented specifics
    # until traced. Shared-wording share is the rebuild
    # check: the fraction of the draft's four-word
    # sequences that also occur in the source.
    num_re = re.compile(r"\d+(?:[.,]\d+)?%?")
    source_numbers = set(num_re.findall(source_text))
    new_numbers = sorted(set(num_re.findall(text)) - source_numbers)
    def fourgrams(t):
        toks = re.findall(r"[a-z']+", t.lower())
        return {" ".join(toks[i:i + 4]) for i in range(len(toks) - 3)}
    # Technical spans are exempt from rewriting: fenced and
    # inline code, URLs, headings, and table rows survive a
    # prose edit verbatim or the edit broke the artifact it
    # was cleaning. Instruction and memory files are the
    # sharp case: their prose is editable, their commands,
    # paths, and structure are load-bearing.
    def technical_spans(t):
        spans = []
        spans += [("code_block", m.strip()) for m in
                  re.findall(r"```[^\n]*\n(.*?)```", t, re.S)]
        spans += [("inline_code", m) for m in
                  re.findall(r"(?<!`)`([^`\n]+)`(?!`)", t)]
        spans += [("url", m.rstrip(".,;")) for m in
                  re.findall(r"https?://[^\s)\]]+", t)]
        spans += [("heading", m.strip()) for m in
                  re.findall(r"^#{1,6}\s+(.+)$", t, re.M)]
        spans += [("table_row", m.strip()) for m in
                  re.findall(r"^\|.*\|\s*$", t, re.M)
                  if not re.fullmatch(r"[|:\- ]+", m.strip())]
        seen, out = set(), []
        for kind, span in spans:
            if span and (kind, span) not in seen:
                seen.add((kind, span)); out.append((kind, span))
        return out
    src_spans = technical_spans(source_text)
    def span_present(kind, span):
        if kind == "inline_code":
            return f"`{span}`" in text
        if kind == "heading":
            return re.search(r"^#{1,6}\s+" + re.escape(span) + r"\s*$",
                             text, re.M) is not None
        return span in text
    missing_spans = [{"kind": k, "span": s[:120]}
                     for k, s in src_spans if not span_present(k, s)]
    draft_grams, source_grams = fourgrams(text), fourgrams(source_text)
    shared_share = (round(len(draft_grams & source_grams) / len(draft_grams), 3)
                    if draft_grams else None)
    return {"source_words": s["words"], "draft_words": d["words"],
            "length_ratio": round(d["words"] / s["words"], 2) if s["words"] else None,
            "axes_moved_toward_formal_centroid": moved,
            "formalization_drift": len(moved) >= 5,
            "new_numbers": new_numbers[:20],
            "new_number_count": len(new_numbers),
            "shared_wording_share": shared_share,
            "technical_spans_source": len(src_spans),
            "technical_spans_missing": missing_spans[:20],
            "technical_span_missing_count": len(missing_spans),
            "draft": d, "source": s}


def frontmatter(text):
    if not text.lstrip().startswith("---"):
        return {"present": False}
    m = re.match(r"\s*---\n(.*?)\n---", text, re.S)
    if not m:
        return {"present": True, "valid": False, "error": "unterminated frontmatter"}
    fm = m.group(1)
    issues = []
    if not re.search(r"^name:\s*\S+", fm, re.M):
        issues.append("missing name")
    dm = re.search(r"^description:\s*(.*)$", fm, re.M)
    if not dm:
        issues.append("missing description")
    elif dm.group(1) not in (">-", ">", "|-", "|") and ": " in dm.group(1):
        issues.append("plain description contains ': ' (breaks YAML parsers)")
    return {"present": True, "valid": not issues, "issues": issues}


def slop_density(report, words):
    """Weighted tells per 1,000 words.

    Raw counts punish long texts and flatter short ones. Density
    compares across lengths: high-signal sets (banned words,
    phrases, artifacts) weigh double, cluster-only sets weigh one.
    """
    if not words:
        return {"per_1000": 0, "band": "no words"}
    strong = (len(report["banned_words"]) + len(report["banned_phrases"])
              + len(report["artifacts"]) + len(report["chatbot_phrases"])
              + len(report["copula_phrases"]))
    cluster = (len(report["dialect_words"]) + len(report["abstract_metaphors"])
               + len(report["importance_phrases"])
               + len(report["evaluative_phrases"])
               + len(report["closer_phrases"]))
    short = words < 300
    if not short:
        # Measured-tell rates need length to mean anything; on short
        # samples one list of three swings the density by double
        # digits, so they stay out of the weighted figure.
        cluster += (report["measured_tells"]["rather_than"]
                    + report["measured_tells"]["lists_of_three"])
    density = round((strong * 2 + cluster) * 1000 / words, 2)
    band = ("clean" if density < 2 else "light" if density < 6
            else "heavy" if density < 14 else "saturated")
    # Base-rate evidence: distinct sign classes present. One
    # class sits near the human base rate in matched corpora
    # (13.4% of pre-ChatGPT student essays carry a core sign);
    # two or more distinct classes separate (0.3% vs 2.0%).
    # Count classes, not hits, before judging a cluster.
    classes = []
    for key in ("banned_words", "banned_phrases", "chatbot_phrases",
                "copula_phrases", "evaluative_phrases",
                "importance_phrases", "closer_phrases", "artifacts"):
        if report.get(key):
            classes.append(key)
    if report["em_dash_per_500"] > 1:
        classes.append("em_dash_density")
    if report["measured_tells"]["rather_than"]:
        classes.append("rather_than")
    if report["measured_tells"]["lists_of_three"]:
        classes.append("lists_of_three")
    if report["references"]["malformed_reference_count"]:
        classes.append("malformed_references")
    return {"per_1000": density, "band": band,
            "strong_tells": strong, "cluster_tells": cluster,
            "short_sample": short,
            "distinct_sign_classes": classes,
            "distinct_sign_class_count": len(classes),
            "base_rate_note": ("one sign class is near the matched human "
                               "base rate and never flags alone; two or "
                               "more distinct classes carry the signal")}


STOCK_ACCENTS = [
    "#6366f1", "#818cf8", "#4f46e5", "#8b5cf6", "#a78bfa", "#7c3aed",
    "#a855f7", "#9333ea", "#d946ef", "#ec4899", "#06b6d4",
    "indigo-500", "violet-500", "purple-500", "fuchsia-500",
]

UI_CHECKS = [
    (r"background-clip:\s*text|text-transparent[^}]*bg-gradient",
     "gradient headline text"),
    (r"box-shadow:[^;}]*(#[0-9a-f]{3,8}|rgba?\([^)]*\)|oklch\([^)]*\))",
     "shadow (check: colored or on a resting surface)"),
    (r"backdrop-filter:\s*blur", "glass blur (check: resting surface)"),
    (r"z-index:\s*(999|9999|10000)\b", "layering escalation (z-index 999+)"),
    (r"transition:\s*all\b", "transition: all"),
    (r"transition:[^;}]*(?:[5-9]\d\d|\d{4,})ms", "UI transition over 400ms"),
    (r"border-left:\s*[3-9]px", "colored side-stripe callout"),
    (r"href=\"#\"", "link to # (unfinished navigation)"),
    (r"placeholder=\"[^\"]*\"(?![^>]*<label)", "placeholder (check: used as label)"),
    (r"(?:✨|⚡|🚀|✅|🔥|💡)", "emoji used as iconography"),
    (r"shadow-(?:2xl|indigo|violet|purple|fuchsia)", "heavy or colored utility shadow"),
    (r"bg-gradient-to-[a-z]+\s+from-(?:indigo|violet|purple|fuchsia)",
     "stock purple gradient"),
    (r"animate-(?:bounce|pulse|ping)\b", "idle loop animation (check: real state)"),
    (r"tracking-\[0\.\d+em\]|letter-spacing:\s*0\.[2-9]\d*em",
     "tracked-out micro label"),
    (r"user-scalable\s*=\s*no|maximum-scale\s*=\s*1(?:\.0)?\b",
     "zoom disabled (low-vision blocker)"),
    (r"tabindex\s*=\s*\"[1-9]\d*\"", "positive tabindex (keyboard order)"),
    (r"font-size:\s*(?:[0-9]|1[01])(?:\.\d+)?px", "tiny text under 12px"),
    (r"outline:\s*(?:none|0)\b(?!.*:focus)", "focus outline removed (check: replacement)"),
    (r"(?:height|min-height):\s*100vh\b|\bh-screen\b", "full viewport height 100vh (check: dvh)"),
    (r"<button[^>]*>\s*(?:<svg|✨|⚡|🚀|✅|🔥|💡)[^<]*</button>", "icon-only control (check: accessible name)"),
    (r"transition:[^;}]*\b(?:left|top|width|height|margin|padding)\b|@keyframes[^}]*\b(?:left|top|width|height)\s*:",
     "layout-property animation (check: transform/opacity instead)"),
    (r"(?:no thanks,? i (?:hate|don't want|do not want)|i hate (?:saving|money|discounts)|no,? i (?:prefer to pay|don't like saving))",
     "confirmshaming opt-out (dark pattern)"),
]


def _parse_color(value):
    """Solid CSS color to (r, g, b) 0-255, or None if not solid."""
    v = value.strip().lower().rstrip(";")
    m = re.match(r"#([0-9a-f]{3}|[0-9a-f]{6})$", v)
    if m:
        h = m.group(1)
        if len(h) == 3:
            h = "".join(c * 2 for c in h)
        return tuple(int(h[i:i + 2], 16) for i in (0, 2, 4))
    m = re.match(r"rgba?\(\s*(\d+)[,\s]+(\d+)[,\s]+(\d+)(?:\s*[,/]\s*([\d.]+%?))?\s*\)$", v)
    if m:
        alpha = m.group(4)
        if alpha is not None:
            a = float(alpha.rstrip("%")) / (100 if alpha.endswith("%") else 1)
            if a < 1:
                return None
        return tuple(int(m.group(i)) for i in (1, 2, 3))
    return None


def _contrast_ratio(fg, bg):
    def lum(rgb):
        def chan(c):
            c = c / 255
            return c / 12.92 if c <= 0.03928 else ((c + 0.055) / 1.055) ** 2.4
        r, g, b = (chan(c) for c in rgb)
        return 0.2126 * r + 0.7152 * g + 0.0722 * b
    l1, l2 = sorted((lum(fg), lum(bg)), reverse=True)
    return round((l1 + 0.05) / (l2 + 0.05), 2)


def _nearest_passing(fg, bg, threshold):
    """Nearest darker/lighter variant of fg reaching threshold."""
    best = None
    for step in range(0, 256, 8):
        for cand in (tuple(max(0, c - step) for c in fg),
                     tuple(min(255, c + step) for c in fg)):
            if _contrast_ratio(cand, bg) >= threshold:
                dist = sum(abs(a - b) for a, b in zip(cand, fg))
                if best is None or dist < best[0]:
                    best = (dist, "#%02x%02x%02x" % cand)
        if best:
            return best[1]
    return None


def contrast_pairs(text):
    """Contrast ratios for solid pairs declared in one CSS rule.

    Contrast is computed, never eyeballed: a pair that reads
    crisp in a thumbnail can sit under 4.5:1. Pairs over
    gradients, images, or translucent colors are unmeasured
    by source scanning and counted, never assumed.
    """
    measured, unmeasured = [], 0
    for m in re.finditer(r"([^{}]+)\{([^{}]*)\}", text):
        selector = m.group(1).strip().splitlines()[-1].strip()[-60:]
        body = m.group(2)
        fg_m = re.search(r"(?<![-\w])color\s*:\s*([^;}]+)", body, re.I)
        bg_m = re.search(r"background(?:-color)?\s*:\s*([^;}]+)", body, re.I)
        if not fg_m or not bg_m:
            continue
        fg, bg = _parse_color(fg_m.group(1)), _parse_color(bg_m.group(1))
        if fg is None or bg is None:
            unmeasured += 1
            continue
        size_m = re.search(r"font-size\s*:\s*([\d.]+)px", body, re.I)
        size = float(size_m.group(1)) if size_m else 0
        bold = bool(re.search(r"font-weight\s*:\s*(bold|[6-9]00)", body, re.I))
        threshold = 3.0 if (size >= 24 or (size >= 18.66 and bold)) else 4.5
        ratio = _contrast_ratio(fg, bg)
        line = text.count("\n", 0, m.start()) + 1
        measured.append({"selector": selector, "line": line, "ratio": ratio,
                         "threshold": threshold, "passes": ratio >= threshold,
                         "nearest_passing_fg": None if ratio >= threshold
                         else _nearest_passing(fg, bg, threshold)})
    return measured, unmeasured


def ui_scan(text, design_md_text=None):
    """Deterministic surface checks over HTML/CSS source.

    Counts are cluster evidence: one tell with a product reason
    stands, three or more on one screen read as unreviewed output.
    Waivers use /* anti-slop-disable <rule>: reason */ on the same
    or previous line; stale waivers are reported.
    """
    findings = []
    lines = text.splitlines()
    waivers = []
    for i, ln in enumerate(lines):
        for m in re.finditer(r"anti-slop-disable(?:-file)?\s+([a-z0-9-]+)", ln):
            waivers.append({"rule": m.group(1), "line": i + 1, "used": False})
    file_waived = {w["rule"] for w in waivers
                   if "anti-slop-disable-file" in lines[w["line"] - 1]}

    def waived(rule, line_no):
        if rule in file_waived:
            for w in waivers:
                if w["rule"] == rule:
                    w["used"] = True
            return True
        for w in waivers:
            if w["rule"] == rule and abs(w["line"] - line_no) <= 1:
                w["used"] = True
                return True
        return False

    low = text.lower()
    for accent in STOCK_ACCENTS:
        for m in re.finditer(re.escape(accent), low):
            line = low.count("\n", 0, m.start()) + 1
            if not waived("stock-accent", line):
                findings.append({"rule": "stock-accent", "line": line,
                                 "evidence": accent})
    for pat, label in UI_CHECKS:
        rule = label.split(" (")[0].replace(" ", "-").lower()
        for m in re.finditer(pat, text, re.I):
            line = text.count("\n", 0, m.start()) + 1
            if not waived(rule, line):
                findings.append({"rule": rule, "line": line,
                                 "evidence": m.group(0)[:60], "label": label})
    radii = sorted(set(re.findall(r"border-radius:\s*([0-9.]+(?:px|rem))", text)))
    sizes = sorted(set(re.findall(r"font-size:\s*([0-9.]+(?:px|rem))", text)))
    hexes = sorted(set(re.findall(r"#[0-9a-fA-F]{6}\b", text)))
    families = sorted(set(re.findall(r"font-family:\s*([^;}\n]+)", text)))
    stats = {
        "distinct_radii": len(radii), "radii": radii[:12],
        "distinct_font_sizes": len(sizes), "font_sizes": sizes[:12],
        "raw_hex_values": len(hexes),
        "font_families": len(families),
        "has_reduced_motion": "prefers-reduced-motion" in text,
        "has_focus_visible": ":focus-visible" in text or "focus:" in text,
        "animations": len(re.findall(r"@keyframes|animation:", text)),
    }
    if stats["distinct_radii"] > 4:
        findings.append({"rule": "radius-drift", "line": 0,
                         "evidence": f"{len(radii)} distinct radii"})
    if stats["distinct_font_sizes"] > 7:
        findings.append({"rule": "type-scale-drift", "line": 0,
                         "evidence": f"{len(sizes)} distinct font sizes"})
    if stats["animations"] and not stats["has_reduced_motion"]:
        findings.append({"rule": "no-reduced-motion", "line": 0,
                         "evidence": "animation present, no reduced-motion path"})
    if design_md_text:
        block = re.search(r"design-tokens(.*?)```", design_md_text, re.S)
        if block:
            allowed = set(h.lower() for h in
                          re.findall(r"#[0-9a-fA-F]{6}\b", block.group(1)))
            drift = [h for h in hexes if h.lower() not in allowed]
            stats["token_drift_hexes"] = drift[:20]
            if drift:
                findings.append({"rule": "token-drift", "line": 0,
                                 "evidence": f"{len(drift)} hex values outside the token block"})
    hover_scales = len(re.findall(r"hover:scale-\d+", text))
    stats["hover_scale_uses"] = hover_scales
    if hover_scales >= 4 and not waived("uniform-hover-scale", 0):
        findings.append({"rule": "uniform-hover-scale", "line": 0,
                         "evidence": f"hover:scale on {hover_scales} elements (check: one motion recipe on every card)"})
    for m in re.finditer(r"\b(Sparkles|Wand2|Wand)\b", text):
        line = text.count("\n", 0, m.start()) + 1
        if not waived("stock-ai-icon", line):
            findings.append({"rule": "stock-ai-icon", "line": line,
                             "evidence": m.group(0) + " used as the generic AI icon"})
    for m in re.finditer(r"blur-(?:2xl|3xl)[^\"']*rounded-full|rounded-full[^\"']*blur-(?:2xl|3xl)", text):
        line = text.count("\n", 0, m.start()) + 1
        if not waived("decorative-blob", line):
            findings.append({"rule": "decorative-blob", "line": line,
                             "evidence": "blurred rounded-full background orb"})
    pairs, unmeasured = contrast_pairs(text)
    stats["contrast_pairs_measured"] = len(pairs)
    stats["contrast_pairs_unmeasured"] = unmeasured
    stats["contrast_min_ratio"] = min((p["ratio"] for p in pairs), default=None)
    for p in pairs:
        if not p["passes"] and not waived("contrast-below-threshold", p["line"]):
            findings.append({
                "rule": "contrast-below-threshold", "line": p["line"],
                "evidence": f"{p['selector']}: {p['ratio']}:1 under {p['threshold']}:1"
                            + (f"; nearest passing fg {p['nearest_passing_fg']}"
                               if p.get("nearest_passing_fg") else "")})
    levels = [int(m.group(1)) for m in re.finditer(r"<h([1-6])\b", text, re.I)]
    skips = sum(1 for a, b in zip(levels, levels[1:]) if b > a + 1)
    stats["heading_order_skips"] = skips
    if skips and not waived("heading-order-skip", 0):
        findings.append({"rule": "heading-order-skip", "line": 0,
                         "evidence": f"{skips} heading level skip(s) in document order"})
    for m in re.finditer(r"<div[^>]*(?:class|id)\s*=\s*[\"'][^\"']*\bmodal\b", text, re.I):
        if "role=" not in m.group(0) and "<dialog" not in text:
            line = text.count("\n", 0, m.start()) + 1
            if not waived("div-modal", line):
                findings.append({"rule": "div-modal", "line": line,
                                 "evidence": "div-built modal with no dialog element or role (check: native dialog)"})
    # Directionality: physical left/right properties hardcode
    # one reading direction. Logical properties (margin-inline-
    # start, inset-inline-end, text-align: start) mirror with
    # dir. A cluster of physical properties with no logical
    # property anywhere is a layout that breaks under RTL.
    physical = len(re.findall(
        r"\b(?:margin|padding|border)-(?:left|right)\b|"
        r"(?<![-\w])(?:left|right)\s*:|text-align\s*:\s*(?:left|right)\b|"
        r"float\s*:\s*(?:left|right)\b", text))
    logical = len(re.findall(
        r"inline-(?:start|end)|block-(?:start|end)|"
        r"text-align\s*:\s*(?:start|end)\b", text))
    stats["physical_direction_properties"] = physical
    stats["logical_direction_properties"] = logical
    if physical >= 4 and logical == 0 and not waived("physical-direction", 0):
        findings.append({"rule": "physical-direction", "line": 0,
                         "evidence": f"{physical} physical left/right properties, "
                                     "no logical properties (check: RTL mirroring)"})
    stale = [w for w in waivers if not w["used"]]
    return {"findings": findings, "stats": stats, "stale_waivers": stale,
            "contrast_pairs": pairs,
            "finding_count": len(findings)}


# Spanish tell sets (language gate): convergent reported forms, not
# yet frequency-measured against a human baseline. Cluster evidence.
ES_OPENERS = [
    "en la era digital", "en el mundo actual", "en la actualidad,",
    "es importante destacar", "es importante tener en cuenta",
    "vale la pena señalar", "cabe destacar", "en conclusión",
    "en resumen,", "en definitiva,",
]
ES_RATING = [
    "juega un papel fundamental", "papel fundamental", "papel crucial",
    "no se puede negar que", "es crucial", "resulta fundamental",
    "desbloquea el potencial", "sumergirse en", "a lo largo de los años",
    "en el panorama actual", "transformador",
]
ES_WORDS = ["crucial", "desafíos", "cautivar", "sumergirse", "transformador"]
ES_CONNECTORS = ["además", "sin embargo", "por lo tanto", "por otro lado",
                 "en primer lugar", "en segundo lugar", "por consiguiente"]
ES_FILLER = ["muy", "bastante", "realmente", "simplemente", "básicamente"]
# Frequency-measured in the 2026 seven-language matched corpus:
# clave/fundamental/esencial appear in 71% of Spanish model
# articles against 7% of human pages. Cluster evidence only.
ES_MEASURED_RATING = ["clave", "fundamental", "esencial", "crucial",
                      "fundamentales", "esenciales"]

ASSERTIVE_CLAIMS = [
    "shows that", "demonstrates that", "establishes that",
    "confirms that", "proves that", "reveals that",
    "indicates that", "suggests that", "findings show",
    "results show", "results demonstrate", "we show that",
    "we demonstrate", "evidence shows",
]

SIGNIFICANCE_OPENERS = [
    "attracted increasing attention", "attracted considerable attention",
    "growing body of literature", "remarkable success",
    "significant progress has been made", "widely recognized as",
    "plays an important role", "important area of research",
    "increasingly important", "has gained significant attention",
]

PLURAL_ATTRIBUTIONS = [
    "studies have shown", "studies show", "research has shown",
    "research shows", "evidence suggests", "evidence shows",
    "it is well established", "it is well known",
    "several studies", "multiple studies", "numerous studies",
    "prior studies have", "previous studies have",
    "studies have demonstrated", "research demonstrates",
]

REPORTING_VERBS = [
    "reported", "showed", "found", "observed", "demonstrated",
    "indicated", "suggested", "revealed", "noted", "described",
]


def academic_stats(text):
    """Evidence-binding statistics for scholarly registers.

    Counts citation markers and flags assertive claims whose
    sentence carries no citation marker and no number: the
    claim-evidence pattern's deterministic candidate set. A
    flagged sentence may bind its evidence in a neighbour;
    the report names candidates, the audit decides.

    Also reports flattened-evidence candidates (plural
    attribution on at most one citation marker),
    clause-chaining candidates (independent clauses joined
    by comma-plus-conjunction, stacked conjunctions, loose
    comparison seconds), over-repeated non-term phrases
    (3- to 4-word phrases four or more times across
    paragraphs), and reporting-verb repeats. Candidates
    only: defined terms, parallel evidence, and named
    relations are the audit's call.
    """
    sentences = [x.strip() for x in re.split(r"(?<=[.!?])\s+", text) if x.strip()]
    words = len(re.findall(r"[A-Za-z']+", text))
    cite = re.compile(r"\[\d+(?:\s*[-,]\s*\d+)*\]|\([A-Z][A-Za-z-]+(?: et al\.)?,?\s+\d{4}\)|\\cite\{")
    citations = len(cite.findall(text))
    gaps = []
    flattened = []
    chaining = []
    for s in sentences:
        low = s.lower()
        if any(a in low for a in ASSERTIVE_CLAIMS) and not cite.search(s) \
                and not re.search(r"\d", s):
            gaps.append(s[:100])
        # Count cited works, not marker groups: [4, 9, 17]
        # is three citations behind one bracket.
        cited_works = 0
        for group in re.findall(r"\[([\d\s,\-]+)\]", s):
            cited_works += len([x for x in re.split(r"[,\-]", group)
                                if x.strip().isdigit()])
        cited_works += len(re.findall(
            r"\([A-Z][A-Za-z-]+(?: et al\.)?,?\s+\d{4}\)", s))
        if any(p in low for p in PLURAL_ATTRIBUTIONS) and cited_works <= 1:
            flattened.append(s[:100])
        n_words = len(s.split())
        chained = (
            re.search(r",\s+and\s+(?:this|it|they|he|she|we|the|these|those)\b", low)
            or re.search(r"\]\s*,\s+and\s+(?:with|to|in|among|for)\b", s)
            or re.search(r"\)\s*,\s+and\s+(?:with|to|in|among|for)\b", s)
            or (n_words >= 30 and len(re.findall(r"\band\b", low)) >= 3)
            or re.search(r"\bbetween\s+\w+(?:\s+\w+)?\s+and\s+\w+\s+and\s+\w+", low))
        if chained:
            chaining.append(s[:100])
    # Over-repeated non-term phrases: 3-4 word sequences,
    # four or more occurrences spanning at least two
    # paragraphs, stopword-only spans excluded.
    paras = [p for p in re.split(r"\n\s*\n", text) if p.strip()]
    phrase_paras = {}
    for pi, para in enumerate(paras):
        toks = re.findall(r"[a-z']+", para.lower())
        for size in (3, 4):
            for i in range(len(toks) - size + 1):
                gram = toks[i:i + size]
                if all(w in FUNCTION_WORDS for w in gram):
                    continue
                if gram[0] in FUNCTION_WORDS and gram[-1] in FUNCTION_WORDS:
                    continue
                key = " ".join(gram)
                phrase_paras.setdefault(key, []).append(pi)
    repeated_phrases = sorted(
        ({"phrase": k, "count": len(v), "paragraphs": len(set(v))}
         for k, v in phrase_paras.items()
         if len(v) >= 4 and len(set(v)) >= 2),
        key=lambda d: -d["count"])[:8]
    # Reporting-verb repeats: same verb twice in one
    # sentence, or in three consecutive sentences.
    verb_repeats = []
    sent_verbs = []
    for s in sentences:
        low = s.lower()
        found = [v for v in REPORTING_VERBS
                 if re.search(r"\b" + v + r"\b", low)]
        sent_verbs.append(found)
        for v in found:
            if len(re.findall(r"\b" + v + r"\b", low)) >= 2:
                verb_repeats.append({"verb": v, "form": "twice in one sentence",
                                     "sentence": s[:100]})
    for i in range(len(sent_verbs) - 2):
        common = (set(sent_verbs[i]) & set(sent_verbs[i + 1])
                  & set(sent_verbs[i + 2]))
        for v in sorted(common):
            verb_repeats.append({"verb": v,
                                 "form": "three consecutive sentences",
                                 "sentence": sentences[i][:100]})
    low_all = text.lower()
    openers = [o for o in SIGNIFICANCE_OPENERS if o in low_all]
    return {
        "citations": citations,
        "citations_per_1000": round(citations * 1000 / words, 2) if words else 0,
        "evidence_gap_candidates": gaps[:8],
        "evidence_gap_count": len(gaps),
        "significance_openers": openers,
        "flattened_evidence_candidates": flattened[:8],
        "flattened_evidence_count": len(flattened),
        "clause_chaining_candidates": chaining[:8],
        "clause_chaining_count": len(chaining),
        "repeated_phrases": repeated_phrases,
        "reporting_verb_repeats": verb_repeats[:8],
    }


def _isbn13_valid(digits):
    if len(digits) != 13 or not digits.isdigit():
        return False
    total = sum(int(d) * (1 if i % 2 == 0 else 3)
                for i, d in enumerate(digits[:12]))
    return (10 - total % 10) % 10 == int(digits[12])


def _norm_title(title):
    return re.sub(r"[^a-z0-9 ]+", " ", (title or "").lower()).split()


def title_similarity(cited, resolved):
    """0-1 title match: token overlap blended with sequence ratio.

    A fabricated title reusing real keywords must not match, so
    both the token set and the word sequence count.
    """
    a, b = _norm_title(cited), _norm_title(resolved)
    if not a or not b:
        return 0.0
    sa, sb = set(a), set(b)
    jaccard = len(sa & sb) / max(1, len(sa | sb))
    ratio = difflib.SequenceMatcher(None, " ".join(a), " ".join(b)).ratio()
    return round(max(jaccard, ratio), 3)


def _cited_title_near(text, start, end):
    """Best cited-title candidate beside an identifier, or None.

    Looks at the identifier's line, then the 400 characters
    before it: a BibTeX title field, a quoted string of four or
    more words, or Markdown link text. No candidate means the
    resolution reports the resolved title without a comparison;
    absence of a title to compare is never a mismatch.
    """
    line_start = text.rfind("\n", 0, start) + 1
    line_end = text.find("\n", end)
    line = text[line_start:line_end if line_end >= 0 else len(text)]
    # Bound the search at the previous identifier: a quoted title
    # belonging to an earlier reference must not be compared
    # against this identifier.
    prev_end = 0
    for pm in re.finditer(r"10\.\d{4,9}/[^\s\"'<>)\]]+|arXiv:\s*\d{4}\.\d{4,5}",
                          text[:start]):
        prev_end = pm.end()
    seg_start = max(prev_end, start - 400)
    window = text[seg_start:end]
    bib = re.search(r"title\s*=\s*[{]([^{}]{10,})[}]", window, re.I)
    if bib:
        return bib.group(1).strip()
    link = re.search(r"\[([^\]]{15,})\]\([^)]*$", text[seg_start:start])
    if link:
        return link.group(1).strip()
    for span in (line, window):
        quoted = [q for q in re.findall(r'["\u201c]([^"\u201d]{15,})["\u201d]', span)
                  if len(q.split()) >= 4]
        if quoted:
            return quoted[-1].strip()
    return None


def _fetch_json(url, timeout=10):
    req = urllib.request.Request(
        url, headers={"User-Agent": "anti-ai-slop-checker/1.14.0",
                      "Accept": "application/json"})
    with urllib.request.urlopen(req, timeout=timeout) as resp:
        return json.loads(resp.read().decode("utf-8", "replace"))


def _resolve_doi(doi):
    """Resolve one DOI. Returns a record dict or a status dict.

    Crossref is authoritative for publisher metadata. OpenAlex
    adds coverage and the retraction flag. The DOI handle API
    answers existence for DOIs neither index knows (DataCite and
    other agencies). A network failure names its source and is
    never reported as not found.
    """
    record = {"doi": doi, "sources": []}
    quoted = urllib.parse.quote(doi, safe="")
    try:
        msg = _fetch_json(f"https://api.crossref.org/works/{quoted}").get("message", {})
        record["sources"].append("crossref")
        titles = msg.get("title") or []
        record["resolved_title"] = titles[0] if titles else None
        record["authors"] = [a.get("family") for a in msg.get("author", [])
                             if a.get("family")]
        parts = ((msg.get("issued") or {}).get("date-parts") or [[None]])
        record["year"] = parts[0][0] if parts and parts[0] else None
        containers = msg.get("container-title") or []
        record["venue"] = containers[0] if containers else None
    except urllib.error.HTTPError as e:
        if e.code != 404:
            record["check_failed"] = f"crossref HTTP {e.code}"
    except Exception as e:  # network, timeout, malformed JSON
        record["check_failed"] = f"crossref {type(e).__name__}"
    try:
        oa = _fetch_json(f"https://api.openalex.org/works/doi:{quoted}")
        record["sources"].append("openalex")
        record.setdefault("resolved_title", oa.get("title") or oa.get("display_name"))
        record["retracted"] = bool(oa.get("is_retracted"))
        record.setdefault("year", oa.get("publication_year"))
    except urllib.error.HTTPError as e:
        if e.code != 404 and "check_failed" not in record:
            record["check_failed"] = f"openalex HTTP {e.code}"
    except Exception as e:
        if "check_failed" not in record:
            record["check_failed"] = f"openalex {type(e).__name__}"
    if record["sources"]:
        return record
    if "check_failed" in record:
        return record
    try:
        handle = _fetch_json(f"https://doi.org/api/handles/{quoted}")
        if handle.get("responseCode") == 1:
            record["sources"].append("doi-handle")
            record["exists_unindexed"] = True
            return record
    except urllib.error.HTTPError as e:
        if e.code != 404:
            record["check_failed"] = f"doi-handle HTTP {e.code}"
            return record
        # 404 from the handle API: no agency has registered it.
    except Exception as e:
        record["check_failed"] = f"doi-handle {type(e).__name__}"
        return record
    record["not_found"] = True
    return record


def _resolve_arxiv(arxiv_id):
    record = {"arxiv": arxiv_id, "sources": []}
    try:
        req = urllib.request.Request(
            f"https://export.arxiv.org/api/query?id_list={arxiv_id}",
            headers={"User-Agent": "anti-ai-slop-checker/1.14.0"})
        with urllib.request.urlopen(req, timeout=10) as resp:
            body = resp.read().decode("utf-8", "replace")
    except Exception as e:
        record["check_failed"] = f"arxiv {type(e).__name__}"
        return record
    titles = re.findall(r"<title>(.*?)</title>", body, re.S)
    # First title is the feed title; the entry title follows.
    entry = [re.sub(r"\s+", " ", t).strip() for t in titles[1:]]
    if not entry:
        record["not_found"] = True
        return record
    record["sources"].append("arxiv")
    record["resolved_title"] = entry[0]
    return record


def _online_reference_checks(text):
    """Resolve every DOI and arXiv id; compare cited titles.

    Statuses: verified (resolved title matches the cited title
    at 0.90 or above), possible_match (0.75-0.90; the author
    checks), mismatch (the identifier resolves to a different
    work), needs_correction (the work exists but a field
    conflicts, or it is retracted), resolved (identifier exists,
    no cited title beside it to compare), not_found (no index
    knows it), check_failed (a source errored; named, never
    counted as fabrication). Entries with no identifier get no
    fabrication verdict: blogs, docs, and repos legitimately
    have no DOI.
    """
    checks = []
    for m in re.finditer(r"10\.\d{4,9}/[^\s\"'<>)\]]+", text):
        doi = m.group(0).rstrip(".,;")
        rec = _resolve_doi(doi)
        cited = _cited_title_near(text, m.start(), m.end())
        checks.append(_grade_resolution(rec, cited, m, text))
    for m in re.finditer(r"arXiv:\s*(\d{4}\.\d{4,5})(?:v\d+)?", text):
        rec = _resolve_arxiv(m.group(1))
        cited = _cited_title_near(text, m.start(), m.end())
        checks.append(_grade_resolution(rec, cited, m, text))
    findings = [c for c in checks if c["status"] in
                ("mismatch", "needs_correction", "not_found")]
    return {
        "online_checks": checks,
        "online_finding_count": len(findings),
        "online_incomplete": any(c["status"] == "check_failed" for c in checks),
        "online_note": ("statuses: verified, possible_match, mismatch, "
                        "needs_correction, resolved, not_found, check_failed; "
                        "a check_failed source is named and never counts as "
                        "fabrication; entries without identifiers get no "
                        "fabrication verdict"),
    }


def _grade_resolution(rec, cited, match, text):
    out = dict(rec)
    out["line"] = text.count("\n", 0, match.start()) + 1
    out["cited_title"] = cited
    if rec.get("check_failed"):
        out["status"] = "check_failed"
        return out
    if rec.get("not_found"):
        out["status"] = "not_found"
        return out
    if rec.get("retracted"):
        out["status"] = "needs_correction"
        out["field_conflicts"] = ["retracted"]
        return out
    resolved = rec.get("resolved_title")
    if not cited or not resolved:
        out["status"] = "resolved"
        return out
    sim = title_similarity(cited, resolved)
    out["title_similarity"] = sim
    if sim >= 0.90:
        out["status"] = "verified"
    elif sim >= 0.75:
        out["status"] = "possible_match"
    else:
        out["status"] = "mismatch"
    if out["status"] in ("verified", "possible_match") and rec.get("year"):
        line_start = text.rfind("\n", 0, match.start()) + 1
        line_end = text.find("\n", match.end())
        line = text[line_start:line_end if line_end >= 0 else len(text)]
        years = [int(y) for y in re.findall(r"\b(19\d{2}|20\d{2})\b", line)]
        if years and all(abs(y - rec["year"]) > 1 for y in years):
            out["status"] = "needs_correction"
            out["field_conflicts"] = [f"cited year {years} vs resolved {rec['year']}"]
    return out


def reference_stats(text, online=False):
    """Reference checks: offline shape, plus resolution online.

    Offline validates identifier shape only: DOI form, arXiv
    form, ISBN-13 checksum. Shape decides nothing about
    resolution or existence; the report says so, and an
    offline pass is never a verified reference. Malformed
    candidates are tokens that claim to be identifiers
    (doi:, arXiv:, ISBN) and fail their shape. With online=True
    each identifier is resolved and any cited title beside it
    is compared with the resolved title.
    """
    dois = re.findall(r"10\.\d{4,9}/[^\s\"'<>)\]]+", text)
    arxiv = re.findall(r"arXiv:\s*(\d{4}\.\d{4,5})(?:v\d+)?", text)
    malformed = []
    for m in re.finditer(r"doi:\s*(\S+)", text, re.I):
        token = m.group(1).rstrip(".,;)")
        if not re.fullmatch(r"10\.\d{4,9}/\S+", token):
            malformed.append({"kind": "doi", "token": token[:80]})
    for m in re.finditer(r"arXiv:\s*(\S+)", text):
        token = m.group(1).rstrip(".,;)")
        if not re.fullmatch(r"\d{4}\.\d{4,5}(?:v\d+)?", token):
            malformed.append({"kind": "arxiv", "token": token[:80]})
    isbn_bad = []
    isbn_ok = 0
    for m in re.finditer(r"ISBN(?:-13)?:?\s*([0-9][0-9\- ]{11,}[0-9Xx])", text, re.I):
        digits = re.sub(r"[^0-9]", "", m.group(1))
        if len(digits) == 13:
            if _isbn13_valid(digits):
                isbn_ok += 1
            else:
                isbn_bad.append(m.group(1).strip()[:40])
        elif len(digits) == 10:
            isbn_ok += 1
        else:
            isbn_bad.append(m.group(1).strip()[:40])
    for token in isbn_bad:
        malformed.append({"kind": "isbn", "token": token})
    result = {
        "doi_count": len(dois),
        "arxiv_count": len(arxiv),
        "isbn_valid_count": isbn_ok,
        "malformed_references": malformed[:12],
        "malformed_reference_count": len(malformed),
        "resolution_checked": bool(online),
        "online_finding_count": 0,
        "note": ("online resolution ran; see online_checks"
                 if online else
                 "offline shape only; resolution and title match are a separate online step (--online)"),
    }
    if online:
        result.update(_online_reference_checks(text))
    return result


def _extract_packages(text):
    """Package names from install commands, with ecosystem.

    Install commands name the ecosystem unambiguously; bare
    imports do not (import name is not distribution name, and
    local modules exist), so imports are counted separately
    and never resolved.
    """
    found = []
    seen = set()

    def add(eco, name, line):
        name = name.strip().strip(",;\"'").split("[")[0]
        name = re.split(r"[<>=!~@\s]", name)[0] if eco != "npm" else name
        if eco == "npm" and name.startswith("@"):
            pass
        elif eco == "npm":
            name = name.split("@")[0]
        if not name or name.startswith(("-", ".", "/")) or name in ("install", "add", "i"):
            return
        key = (eco, name.lower())
        if key not in seen:
            seen.add(key)
            found.append({"ecosystem": eco, "name": name, "line": line})

    for i, ln in enumerate(text.splitlines(), 1):
        for m in re.finditer(r"\b(?:pip3?|uv pip|poetry add|pipenv install)\s+install\s+([^\n#]+)", ln):
            for tok in m.group(1).split():
                add("pypi", tok, i)
        m = re.search(r"\bpoetry add\s+([^\n#]+)", ln)
        if m:
            for tok in m.group(1).split():
                add("pypi", tok, i)
        for m in re.finditer(r"\b(?:npm|pnpm|yarn|bun)\s+(?:install|add|i)\s+([^\n#]+)", ln):
            for tok in m.group(1).split():
                if tok.startswith("-"):
                    continue
                add("npm", tok, i)
        for m in re.finditer(r"\bcargo\s+add\s+([^\n#]+)", ln):
            for tok in m.group(1).split():
                add("crates", tok, i)
    return found


def _package_age_days(iso):
    if not iso:
        return None
    try:
        from datetime import datetime, timezone
        dt = datetime.fromisoformat(iso.replace("Z", "+00:00"))
        if dt.tzinfo is None:
            dt = dt.replace(tzinfo=timezone.utc)
        return (datetime.now(timezone.utc) - dt).days
    except Exception:
        return None


def _resolve_package(pkg):
    """Resolve one package against its registry.

    Existence alone proves nothing: a hallucinated name can
    be registered by an attacker (slopsquatting), so the
    verdict weighs age and, where the registry carries it,
    repository and download evidence. Statuses: verified
    (exists, at least a year old), exists (90 days to a
    year, or age unknown), suspicious_new (under 90 days:
    younger than any project it could imitate claims to
    be), not_found (the registry has no such name: the
    model invented it), check_failed (source named, never
    counted as fabrication).
    """
    eco, name = pkg["ecosystem"], pkg["name"]
    rec = {**pkg, "status": "check_failed", "age_days": None,
           "repository": None, "weekly_downloads": None, "source": eco,
           "install_behavior": None}

    def fetch(url):
        try:
            return _fetch_json(url), None
        except urllib.error.HTTPError as e:
            return None, ("not_found" if e.code == 404 else "failed")
        except Exception:
            return None, "failed"

    try:
        if eco == "pypi":
            data, err = fetch(f"https://pypi.org/pypi/{name}/json")
            if err == "not_found":
                rec["status"] = "not_found"
                return rec
            if not data:
                return rec
            times = [f.get("upload_time_iso_8601") or f.get("upload_time")
                     for files in (data.get("releases") or {}).values()
                     for f in files]
            times = [t for t in times if t]
            rec["age_days"] = _package_age_days(min(times)) if times else None
            urls = (data.get("info") or {}).get("project_urls") or {}
            rec["repository"] = next((v for k, v in urls.items()
                                      if "github" in (v or "")), None) or (data.get("info") or {}).get("home_page")
            latest = (data.get("info") or {}).get("version")
            files = (data.get("releases") or {}).get(latest) or []
            kinds = {f.get("packagetype") for f in files}
            if files and "bdist_wheel" not in kinds:
                rec["install_behavior"] = ("sdist only for the latest release: "
                                           "installing runs the package's build code")
        elif eco == "npm":
            from urllib.parse import quote
            data, err = fetch(f"https://registry.npmjs.org/{quote(name, safe='@')}")
            if err == "not_found":
                rec["status"] = "not_found"
                return rec
            if not data:
                return rec
            rec["age_days"] = _package_age_days((data.get("time") or {}).get("created"))
            repo = data.get("repository") or {}
            rec["repository"] = repo.get("url") if isinstance(repo, dict) else repo
            dl, _ = fetch(f"https://api.npmjs.org/downloads/point/last-week/{quote(name, safe='@')}")
            if dl:
                rec["weekly_downloads"] = dl.get("downloads")
            latest = ((data.get("dist-tags") or {}).get("latest"))
            scripts = ((data.get("versions") or {}).get(latest) or {}).get("scripts") or {}
            hooks = [h for h in ("preinstall", "install", "postinstall", "prepare")
                     if scripts.get(h)]
            if hooks:
                rec["install_behavior"] = ("install-time scripts run on install: "
                                           + ", ".join(hooks))
        elif eco == "crates":
            data, err = fetch(f"https://crates.io/api/v1/crates/{name}")
            if err == "not_found":
                rec["status"] = "not_found"
                return rec
            if not data:
                return rec
            crate = data.get("crate") or {}
            rec["age_days"] = _package_age_days(crate.get("created_at"))
            rec["repository"] = crate.get("repository")
            rec["weekly_downloads"] = crate.get("recent_downloads")
    except Exception:
        return rec
    age = rec["age_days"]
    if age is not None and age < 90:
        rec["status"] = "suspicious_new"
    elif age is not None and age >= 365:
        rec["status"] = "verified"
    else:
        rec["status"] = "exists"
    return rec


def package_stats(text, online=False):
    """Package checks: extraction offline, resolution online.

    Hallucinated packages are the code-side twin of
    fabricated citations (USENIX Security 2025: 19.7% of
    2.23M samples; a 2026 five-model replication still
    measures 4.62-6.10%, with 127 names all five models
    invent identically). Most invented names are
    conflations, two real names blended, not misspellings,
    so edit-distance checks miss them. Offline extraction
    decides nothing about existence; --online resolves each
    name against PyPI, npm, or crates.io.
    """
    packages = _extract_packages(text)
    result = {
        "package_count": len(packages),
        "packages": packages[:40],
        "resolution_checked": bool(online),
        "online_finding_count": 0,
        "note": ("online resolution ran; see online_checks"
                 if online else
                 "offline extraction only; registry existence is a separate online step (--online)"),
    }
    if online and packages:
        checks = [_resolve_package(p) for p in packages[:40]]
        result["online_checks"] = checks
        result["online_finding_count"] = sum(
            1 for c in checks if c["status"] in ("not_found", "suspicious_new"))
    return result


def spanish_report(text):
    paras = [p.strip() for p in re.split(r"\n\s*\n", text) if p.strip()]
    openings = []
    for para in paras:
        low = para.lower()
        for c in ES_CONNECTORS:
            if low.startswith(c):
                openings.append(c)
    repeated = sorted({c for c in openings if openings.count(c) > 1})
    return {
        "es_openers": find_hits(text, ES_OPENERS, word_boundary=False),
        "es_rating": find_hits(text, ES_RATING, word_boundary=False),
        "es_words": find_hits(text, ES_WORDS, inflect=True),
        "es_filler": find_hits(text, ES_FILLER),
        "es_connector_openings": openings,
        "es_repeated_connector_openings": repeated,
        "es_measured_rating": find_hits(text, ES_MEASURED_RATING),
        "es_no_solo_sino": len(re.findall(r"\bno solo\b[^.!?]{0,120}?\bsino (?:también|que)\b", text.lower())),
        "es_especialmente": len(re.findall(r"\bespecialmente\b", text.lower())),
    }

# Chinese tell sets (language gate): frequency-measured against
# a human baseline in the 2026 open corpus study (629 articles,
# 2.83M characters, five models against human writers; 11 of 26
# cited features discriminated, several popular tells reversed).
# Cluster evidence; a single connector or construction is
# ordinary Chinese and never flags alone. Per-model rates vary
# by up to 47x, so weights carry model and date (tell expiry).
ZH_TRANSLATIONESE = ["这意味着", "这表明", "这说明", "基于此", "在此基础上"]
ZH_COLON_CUES = ["核心是", "关键是", "本质是", "重点是", "主要有", "包括以下"]
ZH_OPENERS = ["在当今社会", "在当今时代", "在数字化时代", "随着社会的发展",
              "随着科技的发展", "随着时代的发展", "在当今"]
ZH_CONNECTORS = ["综上所述", "值得注意的是", "由此可见", "不难发现",
                 "众所周知", "与此同时", "另一方面", "总而言之",
                 "换言之", "也就是说", "不仅如此", "除此之外"]
ZH_RATING = ["至关重要", "不可或缺", "发挥着重要作用", "扮演着重要角色",
             "具有重要意义", "深远的影响", "不可忽视", "举足轻重"]
ZH_CLOSERS = ["综上所述", "总而言之", "总的来说", "由此可见"]


def zh_hits(text, items):
    hits = []
    for item in items:
        start = 0
        while True:
            i = text.find(item, start)
            if i < 0:
                break
            hits.append({"item": item, "line": text.count("\n", 0, i) + 1})
            start = i + len(item)
    return hits


def chinese_report(text):
    paras = [p.strip() for p in re.split(r"\n\s*\n", text) if p.strip()]
    openings = [c for p in paras for c in ZH_CONNECTORS if p.startswith(c)]
    repeated = sorted({c for c in openings if openings.count(c) > 1})
    chars = max(1, len(re.findall(r"[\u4e00-\u9fff]", text)))
    sents = [x for x in re.split(r"[。！？]", text) if x.strip()]
    de_max = max((x.count("的") for x in sents), default=0)
    seq = sum(text.count(m) for m in ("首先", "其次", "再次", "最后"))
    lines = [ln.strip() for ln in text.splitlines() if ln.strip()]
    colon_lists = sum(1 for ln in lines if ln.endswith(("：", ":")) and len(ln) <= 40)
    colon_cues = sum(text.count(c) for c in ZH_COLON_CUES)
    ordinal_heads = len(re.findall(r"(?m)^#{0,6}\s*第[一二三四五六七八九十]+[章节部分点条]", text)) + len(re.findall(r"(?m)^#{1,6}\s*[一二三四五六七八九十]+[、.．]", text))
    zero_anaphora = sum(1 for pa in paras[1:] if re.match(r"^(这|该|这种|这一|它)(?!\s*[一二三四五六七八九十0-9])", pa))
    numbers = len(re.findall(r"\d+(?:\.\d+)?\s*(?:%|％|倍|万|亿|元|年|月|日|个|次|人|小时|分钟|秒|公里|米|kg|GB|MB)?", text))
    trans = zh_hits(text, ZH_TRANSLATIONESE)
    trans += [{"item": "当…时", "line": text.count("\n", 0, m.start()) + 1} for m in re.finditer(r"当[^。！？]{1,30}时", text)]
    return {
        "zh_openers": zh_hits(text, ZH_OPENERS),
        "zh_connectors": zh_hits(text, ZH_CONNECTORS),
        "zh_rating": zh_hits(text, ZH_RATING),
        "zh_closers": zh_hits(text, ZH_CLOSERS),
        "zh_contrast_bu_shi_er_shi": len(re.findall(r"不是[^。！？]{0,30}而是", text)),
        "zh_jinxing_per_1000_chars": round(text.count("进行") * 1000 / chars, 2),
        "zh_sequence_markers": seq,
        "zh_max_de_per_sentence": de_max,
        "zh_repeated_connector_openings": repeated,
        "zh_colon_list_lines": colon_lists,
        "zh_colon_cue_phrases": colon_cues,
        "zh_ordinal_headings": ordinal_heads,
        "zh_zero_anaphora_openings": zero_anaphora,
        "zh_concrete_numbers_per_1000_chars": round(numbers * 1000 / chars, 2),
        "zh_translationese": trans,
        "zh_em_dash_per_1000_chars": round(text.count("——") * 1000 / chars, 2),
        "zh_measured_note": "zh sets frequency-measured 2026 (629-article corpus); metaphor, rhetorical questions, and sentence-length uniformity measured reversed or null and never flag",
    }


def _function_cc(node):
    """Cyclomatic complexity of one Python function node.

    Counts decision points: branches, loops, boolean
    operators, ternary expressions, comprehension
    conditions, and exception handlers. Nested functions
    are scored on their own; their bodies do not inflate
    the outer function.
    """
    cc = 1
    stack = list(node.body)
    while stack:
        child = stack.pop()
        if isinstance(child, (ast.FunctionDef, ast.AsyncFunctionDef, ast.Lambda)):
            continue
        if isinstance(child, (ast.If, ast.For, ast.AsyncFor, ast.While,
                              ast.ExceptHandler, ast.IfExp)):
            cc += 1
        elif isinstance(child, ast.BoolOp):
            cc += len(child.values) - 1
        elif isinstance(child, ast.comprehension):
            cc += len(child.ifs)
        elif isinstance(child, ast.match_case):
            cc += 1
        stack.extend(ast.iter_child_nodes(child))
    return cc


def code_scan(text):
    """Python complexity scan: absolute peak metrics first.

    Ratio metrics dilute: adding trivial helpers lowers a
    complexity-share ratio while the largest function keeps
    growing, and a thresholded numerator jumps when one
    function crosses the line (SlopCodeBench dissection,
    2026: the erosion ratio fell 0.82 to 0.49 while peak
    complexity climbed 18 to 32, no function split). The
    scan therefore reports absolutes (peak complexity,
    counts at 10 and 20, entrypoint complexity) and carries
    the ratio only beside them. Findings: a peak at 20 or
    more, complexity concentrated in the entrypoint, and
    three or more functions at 20 or more.
    """
    try:
        tree = ast.parse(text)
    except SyntaxError as e:
        return {"mode": "code", "parse_error": f"line {e.lineno}: {e.msg}",
                "findings": [], "finding_count": 0, "stats": {}}
    functions = []
    for node in ast.walk(tree):
        if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)):
            sloc = (node.end_lineno or node.lineno) - node.lineno + 1
            functions.append({"name": node.name, "line": node.lineno,
                              "cc": _function_cc(node), "sloc": sloc})
    functions.sort(key=lambda f: -f["cc"])
    peak = functions[0] if functions else None
    at10 = sum(1 for f in functions if f["cc"] >= 10)
    at20 = sum(1 for f in functions if f["cc"] >= 20)
    entry = next((f for f in functions if f["name"] == "main"), None)
    mass = {f["name"]: f["cc"] * (f["sloc"] ** 0.5) for f in functions}
    total_mass = sum(mass.values())
    erosion = (round(sum(m for f, m in zip(functions, mass.values())
                         if f["cc"] > 10) / total_mass, 3)
               if total_mass else 0.0)
    findings = []
    if peak and peak["cc"] >= 20:
        findings.append({"rule": "code-peak-complexity", "line": peak["line"],
                         "evidence": f"{peak['name']} complexity {peak['cc']} "
                                     f"({peak['sloc']} lines); split by responsibility, "
                                     "not by line count"})
    if entry and peak and entry["name"] == peak["name"] and entry["cc"] >= 20:
        findings.append({"rule": "code-entrypoint-accumulation", "line": entry["line"],
                         "evidence": f"main holds the peak complexity {entry['cc']}; "
                                     "complexity belongs in handlers behind a thin entrypoint"})
    if at20 >= 3:
        findings.append({"rule": "code-complexity-cluster", "line": functions[2]["line"],
                         "evidence": f"{at20} functions at complexity 20 or more; "
                                     "the shape, not one function, is the finding"})
    stats = {"functions": len(functions),
             "peak_cc": peak["cc"] if peak else 0,
             "peak_function": peak["name"] if peak else None,
             "functions_cc_ge_10": at10, "functions_cc_ge_20": at20,
             "entrypoint_cc": entry["cc"] if entry else None,
             "erosion_ratio": erosion,
             "ratio_note": "ratio beside absolutes only: trivial helpers dilute it "
                           "while the peak grows",
             "top_functions": functions[:8]}
    return {"mode": "code", "findings": findings,
            "finding_count": len(findings), "stats": stats}


def sarif_report(path, results):
    """results: list of (rule_id, line, message). SARIF 2.1.0."""
    rules = {}
    out = []
    for rule, line, msg in results:
        rules.setdefault(rule, {"id": rule, "name": rule.replace("-", " ").title().replace(" ", ""),
                                "shortDescription": {"text": rule.replace("-", " ")}})
        out.append({"ruleId": rule, "level": "warning",
                    "message": {"text": msg},
                    "locations": [{"physicalLocation": {
                        "artifactLocation": {"uri": path},
                        "region": {"startLine": max(1, line)}}}]})
    return {"version": "2.1.0",
            "$schema": "https://json.schemastore.org/sarif-2.1.0.json",
            "runs": [{"tool": {"driver": {"name": "check_slop",
                                           "informationUri": "https://github.com/spyboi-dev/anti-ai-slop",
                                           "rules": list(rules.values())}},
                      "results": out}]}

def mask_spans(text, ignore_code, ignore_quotes):
    if ignore_code:
        text = re.sub(r"```.*?```", "", text, flags=re.S)
        text = re.sub(r"`[^`]*`", "", text)
    if ignore_quotes:
        text = "\n".join(ln for ln in text.splitlines() if not ln.lstrip().startswith(">"))
    return text


def export_rules():
    """Machine-readable rule pack for non-Python consumers.

    Generated from the same lists the checker enforces, so the
    pack cannot drift from the checker. Rule-pack parity: any
    consumer reading this file gets the checker's vocabulary,
    phrases, weights, and thresholds with stable ids.
    """
    pack = {
        "schema": "anti-ai-slop-rules/1",
        "version": "1.17.0",
        "code_checks": {"mode": "python files or --code; AST cyclomatic complexity per function, nested functions scored separately", "findings": [{"rule": "code-peak-complexity", "threshold": "peak function complexity 20 or more"}, {"rule": "code-entrypoint-accumulation", "threshold": "main holds the peak at 20 or more"}, {"rule": "code-complexity-cluster", "threshold": "three or more functions at 20 or more"}], "ratio_rule": "complexity-share ratios dilute when trivial helpers are added and jump at the threshold line; absolutes (peak, counts at 10 and 20, entrypoint) decide, the ratio rides beside them", "basis": "SlopCodeBench dissection 2026: erosion ratio fell 0.82 to 0.49 while peak complexity climbed 18 to 32 with no function split; iterative runs write 20-30% more code at 2x cost, concentrating complexity in the entrypoint"},
        "structural_checks": {"basis": "register-controlled measurement 2026, 10 generated landing pages vs 8 pre-LLM human texts: labeled bullets 53-100% of bullets vs 0-11%, exactly-three lists 6.3-15.9 vs 0-2.0 per 1000 words, longest-run flow 0.19-0.41 vs 0.49-0.73 pooled percentile; 18 documents, demonstration not validation", "metrics": ["labeled_bullet_share with denominator", "fragment_sentence_share", "mean_longest_run_words", "sentences_clearing_10w_run_share", "comma_couplet_headings", "imperative_headings", "opening_identity_stated"], "rule": "shares require absolute counts beside density; under 4 bullets or 6 sentences no signal; first-person and lexical-diversity gaps collapsed under a register-matched baseline, so baselines stay adversarial"},
        "technical_span_checks": {"mode": "--source rewrite comparison", "spans": ["fenced code", "inline code", "urls", "headings", "table rows"], "rule": "technical spans survive a prose edit verbatim; a missing span gates the exit code and lands in SARIF as technical-span-missing; edit intensity scales prose only"},
        "directionality_checks": {"rule": "four or more physical left/right properties with no logical properties flags physical-direction; logical properties mirror under RTL", "stats": ["physical_direction_properties", "logical_direction_properties"]},
        "judge_limit": {"basis": "model judges agree with human slop labels at kappa 0.01-0.03, under-flag about fivefold, span extraction precision 0.14 recall 0.11 (Shaib et al., arXiv:2509.19163, rev. 2026-01-24)", "rule": "deterministic exit codes gate; model scores steer; severity and confidence stay separate axes"},
        "base_rate": {"basis": "15,594 pre-ChatGPT student essays vs 600 model essays on matched prompts (2026): at least one core sign in 13.4% of student essays vs 15.0% of model essays; two or more distinct core signs in 0.3% vs 2.0%", "rule": "a tell at the matched population's base rate never flags; count distinct sign classes and require lift over the population baseline"},
        "reference_checks": {"doi_shape": "10.<4-9 digits>/<suffix>", "arxiv_shape": "arXiv:YYMM.NNNNN", "isbn13": "checksum validated", "offline_only": False, "online": {"flag": "--online", "sources": ["crossref (authoritative metadata)", "openalex (coverage, retraction flag)", "doi handle API (existence)", "arxiv API"], "title_match_thresholds": {"verified": 0.90, "possible_match": 0.75}, "statuses": ["verified", "possible_match", "mismatch", "needs_correction", "resolved", "not_found", "check_failed"], "rule": "a failed source is named and never counts as fabrication; entries without identifiers get no fabrication verdict"}, "note": "shape decides nothing about resolution; without --online the report states resolution was not checked"},
        "distributional_diagnostics": {"mattr_window": 50, "metrics": ["mattr_50", "mtld", "adjacent_delta_mean", "compression_ratio", "hapax_ratio", "word_entropy", "nonstopword_ratio"], "rule": "diagnostics, never targets; manufactured spread is cap-gaming; lexical diagnostics carry a measured 22% false-positive rate on independent writing and never verdict alone"},
        "package_checks": {"basis": "USENIX Security 2025 (19.7% of 2.23M samples); 2026 five-model replication 4.62-6.10% with 127 names all five models invent identically; most invented names are conflations of two real names, not misspellings", "online": {"flag": "--online", "sources": ["pypi", "npm registry + downloads API", "crates.io"], "statuses": ["verified (age 365d+)", "exists", "suspicious_new (age under 90d)", "not_found", "check_failed"], "rule": "existence proves nothing once a hallucinated name is registered; age, repository, and downloads carry the verdict; a failed source is named and never counts as fabrication; imports are never resolved because import name is not distribution name", "install_behavior": "npm install-time scripts (preinstall/install/postinstall/prepare) and PyPI sdist-only latest releases are recorded per package; install code on a suspicious_new name is part of the finding, on an established name it is stated, not flagged"}},
        "per_model_weights": {
            "basis": "matched-human measurement 2026; pooled rates name the pool, per-model entries name the family. A pooled average can describe no actual model; weight findings by the family that produced the text where known.",
            "rather_than_contrast": {"pooled_ratio": 4.26, "held_in": "every model measured (seven 2026 models)", "weight": "high"},
            "lists_of_three": {"pooled_ratio": 3.28, "held_in": "every model measured", "weight": "high"},
            "nominalization_density": {"pooled_ratio": 1.72, "weight": "low, cluster only"},
            "evaluative_rating": {"pooled_ratio": "highest current rates in 2026 family profiling (matters-because class 146x, dependable class 23x)", "weight": "high"},
            "em_dash": {"per_model": "collapsed in the newest Claude release (2.92 to 0.015 per 1000 words) while total tells fell about 4%; over-represented only in English in the seven-language corpus", "weight": "model-split, never alone"},
            "lexical_diversity": {"per_model": "inverted between 2022 and 2026 generations; current models measure more diverse than matched humans", "weight": "reversed, never flag"},
            "chinese": {"per_model_spread": "up to 47x across five models; pooled rates are tendencies", "weight": "cluster only"},
            "refresh": "re-profile on each model-family release and at least quarterly",
        },
        "tell_metadata": {"measured": "2026", "refresh": "re-profile on each model-family release and at least quarterly; a tell list older than its models is expired evidence", "chinese": "frequency-measured 2026, 629-article corpus, five models; per-model spread up to 47x", "spanish": "frequency-measured 2026, seven-language matched corpus", "english": "matched-human measurement 2026, per model and era"},
        "weights": {"strong": 2, "cluster": 1},
        "thresholds": {"contrast_body": 4.5, "contrast_large": 3.0,
                       "tiny_text_px": 12, "density_bands_per_1000":
                       {"clean": 2, "light": 6, "heavy": 14}},
        "vocabulary": {"banned_words": BANNED_WORDS,
                       "watch_words": WATCH_WORDS,
                       "dialect_words": DIALECT_WORDS,
                       "filler_adverbs": FILLER_ADVERBS,
                       "abstract_metaphors": ABSTRACT_METAPHORS},
        "phrases": {"banned": BANNED_PHRASES, "openers": BANNED_OPENERS,
                    "copula": COPULA_PHRASES, "signpost": SIGNPOST_PHRASES,
                    "chatbot": CHATBOT_PHRASES, "treadmill": TREADMILL_PHRASES,
                    "hedged_openers": HEDGED_OPENERS,
                    "importance": IMPORTANCE_PHRASES,
                    "evaluative": EVALUATIVE_PHRASES,
                    "closers": CLOSER_PHRASES,
                    "announcements": ANNOUNCEMENT_PHRASES},
        "spanish": {"openers": ES_OPENERS, "rating": ES_RATING,
                    "measured_rating": ES_MEASURED_RATING,
                    "connectors": ES_CONNECTORS, "filler": ES_FILLER},
        "chinese": {"openers": ZH_OPENERS, "connectors": ZH_CONNECTORS,
                    "rating": ZH_RATING, "closers": ZH_CLOSERS,
                    "translationese": ZH_TRANSLATIONESE,
                    "colon_cues": ZH_COLON_CUES,
                    "reversed_never_flag": ["metaphor frequency", "rhetorical questions", "sentence-length uniformity"]},
        "ui": {"stock_accents": STOCK_ACCENTS,
               "checks": [{"pattern": p, "label": l} for p, l in UI_CHECKS]},
        "artifact_patterns": [{"pattern": p, "kind": k} for p, k in ARTIFACT_PATTERNS],
    }
    print(json.dumps(pack, indent=2, ensure_ascii=False))
    return 0


def main():
    if "--export-rules" in sys.argv:
        return export_rules()
    if len(sys.argv) < 2:
        print("usage: check_slop.py <file> [--json]", file=sys.stderr)
        return 2
    path = sys.argv[1]
    as_json = "--json" in sys.argv
    as_sarif = "--sarif" in sys.argv
    lang = sys.argv[sys.argv.index("--lang") + 1] if "--lang" in sys.argv else "en"
    with open(path, encoding="utf-8", errors="replace") as f:
        raw = f.read()
    if "--code" in sys.argv or path.lower().endswith(".py"):
        cs = code_scan(raw)
        report = {"file": path, **cs}
        if as_sarif:
            print(json.dumps(sarif_report(path, [(h["rule"], h["line"], h["evidence"]) for h in cs["findings"]]), indent=2))
        elif as_json:
            print(json.dumps(report, indent=2))
        else:
            print(f"{path}: code scan, {cs['finding_count']} findings")
            for h in cs["findings"]:
                print(f"  line {h['line']}: {h['rule']}: {h['evidence']}")
            print(f"stats: {cs['stats']}")
        return 1 if cs["finding_count"] else 0
    if "--ui" in sys.argv or path.lower().endswith((".html", ".htm", ".css")):
        design_text = None
        if "--design-md" in sys.argv:
            with open(sys.argv[sys.argv.index("--design-md") + 1],
                      encoding="utf-8", errors="replace") as f:
                design_text = f.read()
        ui = ui_scan(raw, design_text)
        report = {"file": path, "mode": "ui", **ui}
        if as_sarif:
            print(json.dumps(sarif_report(path, [(h["rule"], h["line"], h["evidence"]) for h in ui["findings"]]), indent=2))
        elif as_json:
            print(json.dumps(report, indent=2))
        else:
            print(f"{path}: UI scan, {ui['finding_count']} findings")
            for h in ui["findings"]:
                print(f"  line {h['line']}: {h['rule']}: {h['evidence']}")
            print(f"stats: {ui['stats']}")
            if ui["stale_waivers"]:
                print(f"stale waivers: {ui['stale_waivers']}")
            band = ("ship" if ui["finding_count"] <= 1
                    else "deslop" if ui["finding_count"] <= 3 else "reshape")
            print(f"first-viewport band: {band} (0-1 ship, 2-3 deslop, 4+ reshape)")
        return 1 if ui["finding_count"] else 0
    text = mask_spans(raw, "--ignore-code" in sys.argv, "--ignore-quotes" in sys.argv)

    words = len(text.split())
    if lang == "zh":
        words = len(re.findall(r"[\u4e00-\u9fff]|[A-Za-z]+", text))
    em_dashes = text.count("\u2014")
    exclaims = text.count("!")
    report = {
        "file": path,
        "words": words,
        "banned_words": find_hits(text, BANNED_WORDS, inflect=True),
        "watch_words": find_hits(text, WATCH_WORDS, inflect=True),
        "banned_phrases": find_hits(text, BANNED_PHRASES, word_boundary=False),
        "banned_openers": [],
        "filler_adverbs": find_hits(text, FILLER_ADVERBS),
        "em_dashes": em_dashes,
        "em_dash_per_500": round(em_dashes * 500 / words, 2) if words else 0,
        "exclamations": exclaims,
        "rhythm": rhythm(text),
        "trigrams": trigrams(text),
        "dialect_words": find_hits(text, DIALECT_WORDS, inflect=True),
        "copula_phrases": find_hits(text, COPULA_PHRASES, word_boundary=False),
        "signpost_phrases": find_hits(text, SIGNPOST_PHRASES, word_boundary=False),
        "chatbot_phrases": find_hits(text, CHATBOT_PHRASES, word_boundary=False),
        "treadmill_phrases": find_hits(text, TREADMILL_PHRASES, word_boundary=False),
        "hedged_openers": find_hits(text, HEDGED_OPENERS, word_boundary=False),
        "abstract_metaphors": find_hits(text, ABSTRACT_METAPHORS, inflect=True),
        "importance_phrases": find_hits(text, IMPORTANCE_PHRASES, word_boundary=False),
        "evaluative_phrases": find_hits(text, EVALUATIVE_PHRASES, word_boundary=False),
        "announcement_phrases": find_hits(text, ANNOUNCEMENT_PHRASES, word_boundary=False),
        "closer_phrases": find_hits(text, CLOSER_PHRASES, word_boundary=False),
        "cadence": cadence(text),
        "distributional": distributional(text),
        "academic": academic_stats(text),
        "references": reference_stats(text, online="--online" in sys.argv),
        "packages": package_stats(text, online="--online" in sys.argv),
        "measured_tells": measured_tells(text),
        "cross_language": cross_language(text),
        "structural": structural_stats(text),
        "artifacts": artifacts(text),
        "paragraphs": paragraphs(text),
        "degenerate": degenerate(text),
        "fragmented_headers": fragmented_headers(text),
        "decorative_rules": max(0, len(re.findall(r"^\s*---+\s*$", text, re.M))
                                - (2 if text.lstrip().startswith("---") else 0)),
        "short_sample": words < 40,
        "frontmatter": frontmatter(raw),
    }
    first = text.strip().lower()[:120]
    for opener in BANNED_OPENERS:
        if first.startswith(opener):
            report["banned_openers"].append(opener)

    headings = re.findall(r"^#{1,6}\s+(.+)$", text, re.M)
    bullets = len(re.findall(r"^\s*[-*]\s+", text, re.M))
    lines = [ln for ln in text.splitlines() if ln.strip()]
    report["structure"] = {
        "headings": headings,
        "heading_count": len(headings),
        "bullets": bullets,
        "bullet_ratio": round(bullets / len(lines), 2) if lines else 0,
    }

    report["lang"] = lang
    if lang == "zh":
        # Language gate: English vocabulary lists stay off; the
        # Chinese sets below carry the vocabulary evidence.
        for key in ("banned_words", "watch_words", "dialect_words",
                    "banned_phrases", "copula_phrases", "signpost_phrases",
                    "treadmill_phrases", "hedged_openers", "abstract_metaphors",
                    "importance_phrases", "evaluative_phrases", "closer_phrases",
                    "filler_adverbs"):
            report[key] = []
        report["chinese"] = chinese_report(text)
    if lang == "es":
        # Language gate: English vocabulary lists stay off; the
        # Spanish sets below carry the vocabulary evidence.
        for key in ("banned_words", "watch_words", "dialect_words",
                    "banned_phrases", "copula_phrases", "signpost_phrases",
                    "treadmill_phrases", "hedged_openers", "abstract_metaphors",
                    "importance_phrases", "evaluative_phrases", "closer_phrases",
                    "filler_adverbs"):
            report[key] = []
        report["spanish"] = spanish_report(text)
    if "--voice-sample" in sys.argv:
        with open(sys.argv[sys.argv.index("--voice-sample") + 1],
                  encoding="utf-8", errors="replace") as f:
            report["voice_profile"] = voice_profile(text, f.read())
    if "--source" in sys.argv:
        with open(sys.argv[sys.argv.index("--source") + 1],
                  encoding="utf-8", errors="replace") as f:
            report["rewrite_delta"] = rewrite_delta(text, f.read())
    report["slop_density"] = slop_density(report, words)

    if lang == "zh":
        zr = report["chinese"]
        total_hits = (len(zr["zh_openers"]) + len(zr["zh_rating"])
                      + len(zr["zh_repeated_connector_openings"])
                      + len(report["artifacts"]))
    elif lang == "es":
        sp = report["spanish"]
        total_hits = (len(sp["es_openers"]) + len(sp["es_rating"])
                      + len(sp["es_words"]) + len(sp["es_repeated_connector_openings"])
                      + len(report["artifacts"]))
    else:
        total_hits = (
            len(report["banned_words"]) + len(report["banned_phrases"])
            + len(report["banned_openers"]) + len(report["artifacts"])
            + len(report["chatbot_phrases"])
            + report["references"]["malformed_reference_count"]
            + report["references"].get("online_finding_count", 0)
            + report["packages"].get("online_finding_count", 0)
            + report.get("rewrite_delta", {}).get(
                "technical_span_missing_count", 0)
        )

    if as_sarif:
        results = []
        if lang == "zh":
            for key in ("zh_openers", "zh_rating", "zh_connectors"):
                for h in report["chinese"][key]:
                    results.append((key.replace("_", "-"), h["line"], f"{key}: {h['item']}"))
        elif lang == "es":
            for key in ("es_openers", "es_rating", "es_words"):
                for h in report["spanish"][key]:
                    results.append((key.replace("_", "-"), h["line"], f"{key}: {h['item']}"))
            for c in report["spanish"]["es_repeated_connector_openings"]:
                results.append(("es-repeated-connector-opening", 1, f"repeated connector opening: {c}"))
        else:
            for key in ("banned_words", "banned_phrases", "evaluative_phrases",
                        "copula_phrases", "signpost_phrases", "chatbot_phrases",
                        "importance_phrases", "closer_phrases"):
                for h in report[key]:
                    results.append((key.replace("_", "-"), h["line"], f"{key}: {h['item']}"))
        for h in report["artifacts"]:
            results.append(("machine-artifact", h["line"], f"{h['kind']}: {h['item']}"))
        for c in report["references"].get("online_checks", []):
            if c["status"] in ("mismatch", "needs_correction", "not_found"):
                ident = c.get("doi") or c.get("arxiv") or "reference"
                results.append((f"reference-{c['status'].replace('_', '-')}",
                                c["line"],
                                f"{ident}: {c['status']}"
                                + (f"; resolved title: {c['resolved_title']}"
                                   if c.get("resolved_title") else "")))
        for c in report.get("rewrite_delta", {}).get(
                "technical_spans_missing", []):
            results.append(("technical-span-missing", 1,
                            f"{c['kind']} span from source missing in draft: "
                            f"{c['span']}"))
        for c in report["packages"].get("online_checks", []):
            if c["status"] in ("not_found", "suspicious_new"):
                results.append((f"package-{c['status'].replace('_', '-')}",
                                c["line"],
                                f"{c['ecosystem']} package {c['name']}: {c['status']}"
                                + (f"; age {c['age_days']} days"
                                   if c.get("age_days") is not None else "")
                                + (f"; {c['install_behavior']}"
                                   if c.get("install_behavior") else "")))
        print(json.dumps(sarif_report(path, results), indent=2))
    elif as_json:
        print(json.dumps(report, indent=2))
    else:
        print(f"{path}: {words} words")
        for key in ("banned_words", "banned_phrases", "watch_words", "dialect_words",
                    "abstract_metaphors", "importance_phrases",
                    "evaluative_phrases", "closer_phrases",
                    "copula_phrases", "signpost_phrases", "chatbot_phrases",
                    "treadmill_phrases", "hedged_openers", "filler_adverbs"):
            hits = report[key]
            if hits:
                print(f"\n{key} ({len(hits)}):")
                for h in hits:
                    print(f"  line {h['line']}: {h['item']}")
        if report["banned_openers"]:
            print(f"\nbanned_openers: {report['banned_openers']}")
        print(f"\nem_dashes: {em_dashes} ({report['em_dash_per_500']} per 500 words; limit 1)")
        print(f"exclamations: {exclaims}")
        r = report["rhythm"]
        print(f"rhythm: {r}")
        if report["trigrams"]["repeated"]:
            print(f"repeated trigrams: {report['trigrams']['repeated']}")
        s = report["structure"]
        print(f"\nstructure: {s['heading_count']} headings {s['headings']}")
        print(f"bullets: {s['bullets']} (ratio {s['bullet_ratio']} of non-empty lines)")
        if report["artifacts"]:
            print(f"\nartifacts ({len(report['artifacts'])}):")
            for h in report["artifacts"]:
                print(f"  line {h['line']}: {h['kind']}: {h['item']}")
        print(f"\nparagraphs: {report['paragraphs']}")
        print(f"measured tells: {report['measured_tells']}")
        print(f"cross-language habits: {report['cross_language']}")
        print(f"structural: {report['structural']}")
        print(f"cadence: {report['cadence']}")
        print(f"distributional: {report['distributional']}")
        print(f"academic: {report['academic']}")
        print(f"references: {report['references']}")
        print(f"packages: {report['packages']}")
        if "voice_profile" in report:
            vp = report["voice_profile"]
            print(f"voice profile: sample {vp['sample_words']} words, "
                  f"deviations {vp['deviations']}"
                  + (f" ({vp['note']})" if vp["note"] else ""))
        if "rewrite_delta" in report:
            rd = report["rewrite_delta"]
            print(f"rewrite delta: length ratio {rd['length_ratio']}, "
                  f"axes toward formal centroid {rd['axes_moved_toward_formal_centroid']}, "
                  f"formalization drift {rd['formalization_drift']}, "
                  f"new numbers {rd['new_numbers']}, "
                  f"shared wording share {rd['shared_wording_share']}, "
                  f"technical spans {rd['technical_spans_source']} in source, "
                  f"{rd['technical_span_missing_count']} missing")
        print(f"degenerate: {report['degenerate']}")
        if report["fragmented_headers"]:
            print(f"fragmented headers: {report['fragmented_headers']}")
        print(f"decorative rules: {report['decorative_rules']}")
        if report["frontmatter"].get("present"):
            print(f"frontmatter: {report['frontmatter']}")
        if report["short_sample"]:
            print("short sample: under 40 words, too little signal to score")
        d = report["slop_density"]
        print(f"slop density: {d['per_1000']} weighted tells per 1,000 words ({d['band']})")
        if lang == "es":
            print(f"\nspanish: {report['spanish']}")
        if lang == "zh":
            print(f"\nchinese: {report['chinese']}")
        print(f"\ntotal banned hits: {total_hits}")
    return 1 if total_hits else 0


if __name__ == "__main__":
    sys.exit(main())
