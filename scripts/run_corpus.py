#!/usr/bin/env python3
"""Labeled-corpus gate for the deterministic checker.

Runs check_slop.py over evals/corpus and scores it the way a
detector is scored: recall on labeled slop, false positives on
labeled clean text, and precision across both. Gates live in
labels.json. A checker change that drops recall or starts flagging
clean fixtures fails here before it ships.

Usage: run_corpus.py [--json]
Exit code: 0 gates pass, 1 a gate failed, 2 usage error.
"""

import json
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CORPUS = ROOT / "evals" / "corpus"


def check(path, lang=None):
    cmd = [sys.executable, str(ROOT / "scripts" / "check_slop.py"),
           str(path), "--json"]
    if lang:
        cmd += ["--lang", lang]
    out = subprocess.run(cmd, capture_output=True, text=True)
    return json.loads(out.stdout)


def flagged(report):
    if report.get("mode") in ("ui", "code"):
        return report["finding_count"] > 0
    strong = (len(report["banned_words"]) + len(report["banned_phrases"])
              + len(report["artifacts"]) + len(report["chatbot_phrases"]))
    if report.get("lang") == "es":
        sp = report["spanish"]
        strong = len(sp["es_openers"]) + len(sp["es_rating"]) + len(sp["es_words"])
    if report.get("lang") == "zh":
        zr = report["chinese"]
        strong = (len(zr["zh_openers"]) + len(zr["zh_rating"])
                  + len(zr["zh_repeated_connector_openings"])
                  + zr.get("zh_colon_list_lines", 0)
                  + zr.get("zh_colon_cue_phrases", 0)
                  + zr.get("zh_ordinal_headings", 0)
                  + zr.get("zh_zero_anaphora_openings", 0))
    # Distributional detection: clean vocabulary can still carry
    # the aggregate machine shape. Thresholds sit far from the
    # clean fixtures (band share <= 0.2, commas per sentence 0.4)
    # and flag only the full cluster: narrow length band, high
    # subordination density, low length variance.
    dist = report.get("distributional", {})
    cad = report.get("cadence", {})
    distributional_hit = (
        dist.get("sentences", 0) >= 6
        and cad.get("band_17_24_share", 0) >= 0.55
        and dist.get("commas_per_sentence", 0) >= 1.8
        and dist.get("length_cov", 1) < 0.35)
    acad = report.get("academic", {})
    academic_hit = (acad.get("evidence_gap_count", 0) >= 2
                    and len(acad.get("significance_openers", [])) >= 1)
    # Reference-shape detection: malformed identifiers are
    # decidable offline, and flattened evidence (plural
    # attribution on one citation) is the evidence-status
    # tell. Two of either flags the fixture.
    refs = report.get("references", {})
    refs_hit = (refs.get("malformed_reference_count", 0) >= 2
                or acad.get("flattened_evidence_count", 0) >= 2)
    st = report.get("structural", {})
    structural_hit = (st.get("bullets", 0) >= 4
                      and st.get("labeled_bullets", 0) >= 3
                      and st.get("labeled_bullet_share", 0) >= 0.3)
    return (strong > 0 or distributional_hit or academic_hit or refs_hit
            or structural_hit
            or report["slop_density"]["band"] in ("heavy", "saturated"))


def main():
    labels = json.loads((CORPUS / "labels.json").read_text())
    rows = []
    tp = fp = fn = tn = 0
    max_clean_density = 0.0
    for case in labels["cases"]:
        report = check(CORPUS / case["file"], case.get("lang"))
        hit = flagged(report)
        density = (report.get("slop_density", {}).get("per_1000")
                   if case["mode"] == "text" else None)
        if case["label"] == "slop" and hit:
            tp += 1
        elif case["label"] == "slop":
            fn += 1
        elif hit:
            fp += 1
        else:
            tn += 1
        if case["label"] == "clean" and density is not None:
            max_clean_density = max(max_clean_density, density)
        rows.append({"file": case["file"], "label": case["label"],
                     "flagged": hit, "density": density})
    recall = tp / (tp + fn) if tp + fn else 1.0
    precision = tp / (tp + fp) if tp + fp else 1.0
    gates = labels["gates"]
    passed = (recall >= gates["min_recall"]
              and fp <= gates["max_false_positives"]
              and max_clean_density <= gates["max_clean_density_per_1000"])
    result = {"rows": rows, "recall": round(recall, 3),
              "precision": round(precision, 3),
              "false_positives": fp, "true_negatives": tn,
              "max_clean_density_per_1000": max_clean_density,
              "gates": gates, "passed": passed}
    if "--json" in sys.argv:
        print(json.dumps(result, indent=2))
    else:
        for r in rows:
            print(f"{r['file']}: label={r['label']} flagged={r['flagged']}"
                  + (f" density={r['density']}" if r["density"] is not None else ""))
        print(f"recall {result['recall']}  precision {result['precision']}  "
              f"false positives {fp}  max clean density {max_clean_density}")
        print("gates: PASS" if passed else "gates: FAIL")
    return 0 if passed else 1


if __name__ == "__main__":
    sys.exit(main())
