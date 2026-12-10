#!/usr/bin/env node
// Computed-style dump producer for scripts/render_check.py.
//
// Usage: node scripts/dump_styles.mjs <url> [widths=1440,768,390] > dump.json
// Requires Playwright: npm i -D playwright && npx playwright install chromium
// Any browser tool emitting the same JSON shape works; this
// producer exists so the harness runs without hand-rolled dumps.
//
// Per element it records computed color/background (effective
// background resolved up the ancestor chain), font size and
// weight, box size, tabbability, focus visibility (probed by
// focusing and comparing outline/box-shadow), accessible name,
// and whether text sits over an image. Over-image text is
// reported unmeasured by the checker until a sampled_ratio is
// supplied; this producer does not sample pixels.

import { chromium } from "playwright";

const url = process.argv[2];
if (!url) {
  console.error("usage: dump_styles.mjs <url> [widths=1440,768,390]");
  process.exit(2);
}
const widths = (process.argv[3] || "1440,768,390").split(",").map(Number);
const heights = { 1440: 900, 768: 1024, 390: 844 };

const browser = await chromium.launch();
const elements = [];
for (const width of widths) {
  const page = await browser.newPage({
    viewport: { width, height: heights[width] || 900 },
  });
  await page.goto(url, { waitUntil: "networkidle" });
  const rows = await page.evaluate((vp) => {
    const out = [];
    const seen = new Set();
    const els = document.querySelectorAll("body *");
    for (const el of els) {
      const cs = getComputedStyle(el);
      if (cs.display === "none" || cs.visibility === "hidden") continue;
      const rect = el.getBoundingClientRect();
      if (rect.width === 0 || rect.height === 0) continue;
      const text = (el.childNodes.length && [...el.childNodes].some(n => n.nodeType === 3 && n.textContent.trim()))
        ? el.textContent.trim().slice(0, 80) : "";
      const tabbable = el.tabIndex >= 0 && ["A", "BUTTON", "INPUT", "SELECT", "TEXTAREA"].includes(el.tagName) || el.tabIndex > 0;
      if (!text && !tabbable) continue;
      let sel = el.tagName.toLowerCase();
      if (el.id) sel += `#${el.id}`;
      else if (el.className && typeof el.className === "string" && el.className.trim())
        sel += "." + el.className.trim().split(/\s+/)[0];
      const key = sel + "|" + text.slice(0, 30);
      if (seen.has(key)) continue;
      seen.add(key);
      // Effective background: walk up until a non-transparent color.
      let bg = cs.backgroundColor, node = el;
      while ((bg === "rgba(0, 0, 0, 0)" || bg === "transparent") && node.parentElement) {
        node = node.parentElement;
        bg = getComputedStyle(node).backgroundColor;
      }
      const overImage = cs.backgroundImage !== "none" ||
        (node !== el && getComputedStyle(node).backgroundImage !== "none");
      out.push({
        selector: sel, viewport: vp, text,
        color: cs.color, background: bg,
        font_size_px: parseFloat(cs.fontSize),
        font_weight: parseInt(cs.fontWeight) || 400,
        width_px: Math.round(rect.width), height_px: Math.round(rect.height),
        tabbable: !!tabbable, focus_visible: null,
        accessible_name: el.getAttribute("aria-label") || text || el.getAttribute("title") || "",
        over_image: !!overImage,
      });
    }
    return out;
  }, width);
  // Probe focus visibility for tabbable elements. A real
  // Tab press first puts the page in keyboard modality, so
  // :focus-visible styles apply the way a keyboard user's
  // focus would paint them; script focus alone does not.
  await page.keyboard.press("Tab").catch(() => {});
  for (const row of rows) {
    if (!row.tabbable) { row.focus_visible = false; continue; }
    row.focus_visible = await page.evaluate((sel) => {
      const el = document.querySelector(sel);
      if (!el) return false;
      const before = getComputedStyle(el);
      const b = before.outlineStyle + before.outlineWidth + before.boxShadow + before.borderColor;
      el.focus({ focusVisible: true });
      const after = getComputedStyle(el);
      const a = after.outlineStyle + after.outlineWidth + after.boxShadow + after.borderColor;
      el.blur();
      return a !== b && after.outlineStyle !== "none" || after.boxShadow !== before.boxShadow;
    }, row.selector).catch(() => false);
  }
  elements.push(...rows);
  await page.close();
}
await browser.close();
console.log(JSON.stringify({
  url,
  viewports: widths.map(w => ({ width: w, height: heights[w] || 900 })),
  elements,
}, null, 2));
