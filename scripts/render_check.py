#!/usr/bin/env python3
"""Rendered-page verification over a computed-style dump.

Source scanning settles the source layer only. This harness
consumes a JSON dump of what a browser actually painted and
applies the same thresholds the source scan uses, at each
shipped viewport. Produce the dump with any browser tool
(Playwright, Puppeteer, DevTools protocol): one entry per
element with its computed values.

Dump format (JSON):
{
  "url": "https://example.com/",
  "viewports": [{"width": 1440, "height": 900},
                {"width": 768, "height": 1024},
                {"width": 390, "height": 844}],
  "elements": [
    {"selector": ".cta", "viewport": 390, "text": "Start",
     "color": "#9ca3af", "background": "#ffffff",
     "font_size_px": 13, "font_weight": 400,
     "width_px": 120, "height_px": 20,
     "focus_visible": false, "tabbable": true,
     "accessible_name": "Start", "over_image": false}
  ]
}

Checks: contrast under 4.5:1 (3:1 large text), text under
12px, tap targets under 24x24px, tabbable elements with no
visible focus, interactive elements with no accessible name,
elements missing at a shipped viewport, text over images
reported unmeasured unless sampled ratios are supplied
("sampled_ratio" field). Exit code: 0 clean, 1 findings,
2 usage error.
"""

import json
import re
import sys


def parse_color(value):
    if not value:
        return None
    v = str(value).strip().lower()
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


def contrast_ratio(fg, bg):
    def lum(rgb):
        def chan(c):
            c = c / 255
            return c / 12.92 if c <= 0.03928 else ((c + 0.055) / 1.055) ** 2.4
        r, g, b = (chan(c) for c in rgb)
        return 0.2126 * r + 0.7152 * g + 0.0722 * b
    l1, l2 = sorted((lum(fg), lum(bg)), reverse=True)
    return round((l1 + 0.05) / (l2 + 0.05), 2)


def check(dump):
    findings = []
    unmeasured = 0
    viewports = [v["width"] for v in dump.get("viewports", [])]
    seen = {}
    for el in dump.get("elements", []):
        sel = el.get("selector", "?")
        vp = el.get("viewport")
        seen.setdefault(sel, set()).add(vp)
        size = el.get("font_size_px") or 0
        bold = (el.get("font_weight") or 0) >= 600
        threshold = 3.0 if (size >= 24 or (size >= 18.66 and bold)) else 4.5
        if el.get("over_image") and el.get("sampled_ratio") is None:
            unmeasured += 1
            findings.append({"rule": "contrast-unmeasured-over-image",
                             "selector": sel, "viewport": vp,
                             "evidence": "text over image, no sampled ratio supplied"})
        else:
            ratio = el.get("sampled_ratio")
            if ratio is None:
                fg, bg = parse_color(el.get("color")), parse_color(el.get("background"))
                if fg and bg:
                    ratio = contrast_ratio(fg, bg)
            if ratio is not None and el.get("text"):
                if ratio < threshold:
                    findings.append({"rule": "contrast-below-threshold",
                                     "selector": sel, "viewport": vp,
                                     "evidence": f"{ratio}:1 under {threshold}:1"})
        if el.get("text") and 0 < size < 12:
            findings.append({"rule": "tiny-text", "selector": sel,
                             "viewport": vp,
                             "evidence": f"{size}px under 12px"})
        w, h = el.get("width_px"), el.get("height_px")
        if el.get("tabbable") and w and h and (w < 24 or h < 24):
            findings.append({"rule": "tap-target-under-24", "selector": sel,
                             "viewport": vp,
                             "evidence": f"{w}x{h}px under 24x24"})
        if el.get("tabbable") and el.get("focus_visible") is False:
            findings.append({"rule": "focus-not-visible", "selector": sel,
                             "viewport": vp,
                             "evidence": "tabbable with no visible focus state"})
        if el.get("tabbable") and not (el.get("accessible_name") or "").strip():
            findings.append({"rule": "no-accessible-name", "selector": sel,
                             "viewport": vp,
                             "evidence": "interactive element with no accessible name"})
    for sel, present in seen.items():
        missing = [v for v in viewports if v not in present]
        if missing and viewports:
            findings.append({"rule": "missing-at-viewport", "selector": sel,
                             "viewport": missing,
                             "evidence": f"absent at widths {missing} (check: intentional hide)"})
    return {"url": dump.get("url"), "viewports": viewports,
            "elements": len(dump.get("elements", [])),
            "findings": findings, "finding_count": len(findings),
            "contrast_unmeasured": unmeasured}


def main():
    if len(sys.argv) < 2:
        print("usage: render_check.py <dump.json> [--json]", file=sys.stderr)
        return 2
    with open(sys.argv[1], encoding="utf-8") as f:
        dump = json.load(f)
    report = check(dump)
    if "--json" in sys.argv:
        print(json.dumps(report, indent=2))
    else:
        print(f"{report['url']}: {report['elements']} elements, "
              f"{report['finding_count']} findings")
        for h in report["findings"]:
            print(f"  [{h['viewport']}] {h['rule']}: {h['selector']}: {h['evidence']}")
        print(f"contrast unmeasured: {report['contrast_unmeasured']}")
    return 1 if report["finding_count"] else 0


if __name__ == "__main__":
    raise SystemExit(main())
