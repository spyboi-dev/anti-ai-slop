# UI

AI-generated interfaces converge on one averaged look. The tells below
mark a surface as generated; each is a blocking finding until removed
or waived with a stated product reason.

## Color and surface tells

- Purple-to-blue or purple-teal-pink gradient heroes.
- Aurora blobs, radial halos, decorative spotlight glows as background.
- Glassmorphism on every surface, including text containers.
- Neon glow shadows as the only depth cue.
- Gradient text fills on headings.
- Pure white or pure black bases with no committed palette decision.
- One accent color sprayed across every element instead of earned by
  one surface.

Replacement: a deliberate palette with one accent, neutral backgrounds,
solid surfaces with real borders, color defined as tokens.

Depth model: resting surfaces are flat. Depth comes from 1px borders
and two or three surface tint steps. One neutral shadow token serves
layers that genuinely float (menus, popovers, dialogs, toasts, drag
previews); resting cards, buttons, inputs, and images cast none. No
shadow is colored: shadows are blocked light, and light is not
purple. Glass blur belongs to modal scrims and native floating
chrome, never to resting content cards, whose contrast would depend
on whatever scrolls behind them. Data encodings (heatmap scales,
chart ramps, map legends) and neutral photo scrims are information,
not decoration, and stand.

## Typography tells

- A single default sans for display and body alike, chosen by inertia.
- All-caps tracked-out labels as section markers everywhere.
- Headings sized by template rather than hierarchy.

Replacement: a deliberate pairing (display face plus body face), a
spacing scale, hierarchy that follows content weight.

## Layout tells

- Three equal feature cards with icons on top.
- Full-viewport centered hero, two buttons, floating mockups.
- Centered everything: no alignment decision anywhere.
- Uniform border radius on every element regardless of role.
- Staggered fade-up animation on every section.
- Particle fields and animated mesh gradients as hero decoration.
- Sections present because templates have them, not because content
  needs them.
- Untouched library defaults: the component library's stock palette,
  shadows, spacing, and radii shipped as the design. Defaults are a
  starting point; a surface still wearing them has made no design
  decision.
- Bounce and elastic easing on every hover and entrance. Motion
  follows the state change it explains; decorative spring physics on
  everything is a template habit.

Replacement: asymmetric or editorial structure where content warrants,
intentional whitespace, sections with a reason to exist, motion tied to
state change rather than entrance decoration. Choose the
macrostructure from the brief first (what the page must let the
reader do, in what order), then dress it; styling a template
structure produces a styled template.

## Iconography and imagery tells

- Generic system emoji as feature icons or heading prefixes.
- Hand-drawn cartoon humans and shape-assembled illustration.
- Stock imagery with no relation to the product's actual subject.

Replacement: custom icons, real product imagery, or typography carrying
the section without icons.

Graphic coherence: every icon, glyph, divider, marker, and spot
illustration on a surface speaks one graphic language: one icon
family at one stroke weight, three icon sizes, colors through
currentColor so icons follow the theme, motifs derived from the
product's own materials. Two icon libraries side by side, drifting
stroke weights, hardcoded hex inside icon SVGs, and stock
illustration packs are assembled-from-sources tells. The belongs
test: name the token, motif, or rule in the project's design record
that licenses each graphic; a graphic the record cannot name does
not ship. Generated imagery with garbled lettering or a style
unlike the rest of the product fails the same test; lettering
belongs in live text, not baked into art.

## Fabrication tells (blocking, no waiver by taste)

- Fake metrics, testimonials, logos, or user counts.
- Unearned trust badges and certification marks.
- Placeholder data presented as real: names, avatars, charts with
  invented series.

Replacement: real data, or honest placeholders labeled as such. A
visible placeholder beats an invented specific. Never replace a
removed fake with a new fake: deleting an invented user count is
the fix; inventing a smaller one is the same defect.

Repair before removal: a proof element (badge, avatar row, logo
strip, testimonial, metric) is not slop by nature. It reads as slop
when it is untrue, meaningless, or badly made. Recommend the repair
that makes it true (sourced figure with a date, named customer with
permission, quote saying something specific), meaningful (it answers
a question the reader has at that spot), and crafted (built from the
page's own type and color system). Recommend removal only when no
real data stands behind it, name the real thing to supply, and
leave a visible content placeholder in the slot. Deleting real
proof to silence a finding destroys information the page needs.

## Microcopy tells

- Buzzword headlines, aphoristic cadence, theater framing ("the
  platform for teams that ship").
- Headlines that could headline any product in the category.

Replacement: copy naming the actual product, user, and mechanism; the
writing reference governs the rest.

## Structure and state tells

- Container inflation: cards inside cards, every control a pill,
  oversized radii, floating glass panels, bento grids as decoration
  rather than hierarchy.
- Template density: the fixed sequence of eyebrow label, giant
  headline, gradient word, three cards, logo wall, testimonials,
  final CTA, regardless of content.
- Fake specificity: arbitrary charts, percentages, activity feeds,
  avatars, or terminal output making a mockup look real while
  misrepresenting the product.
- Ornamental tech: glowing grids, circuit traces, robot imagery,
  floating code, and faux command lines that explain nothing.
- Redrawn platform chrome: fake browser tabs, window controls,
  status bars, or editor shells that look interactive and are
  decoration.
- Brand flattening: supplied colors, typography, imagery, density,
  or voice replaced by a generic design-system default.
- State blindness: missing loading, empty, error, offline, disabled,
  success, permission, overflow, long-text, hover, focus, and
  reduced-motion states. Every interactive surface ships its full
  state inventory or names the omission.

## Access and honesty blockers

- Keyboard traps, unusable focus order, unlabeled controls, body
  contrast below 4.5:1 (3:1 for large text and UI components),
  meaning carried by color alone, motion with no reduced-motion
  path.
- Dark patterns: disguised ads, forced continuity, obstructed
  cancellation, hidden costs, scarcity without a real limit, consent
  harder to refuse than accept, and confirmshaming: opt-out
  copy that guilts the refusal instead of naming it. The
  decline control states the decline plainly.
- Layout-property animation: transitions or keyframes on
  left, top, width, height, margin, or padding animate layout
  every frame and read as generated motion. Animate transform
  and opacity; a layout property moves only when the layout
  itself is the state change, stated in the finding.
- Heading-order skips: heading levels that jump (h1 to h3)
  break the document outline screen readers navigate.
  Hierarchy follows content weight at every level, and the
  checker flags the skip in source.
- Div-built modals: a modal assembled from generic elements
  where the native dialog element or a headless primitive
  fits skips focus trapping, Escape handling, and the
  accessibility tree. Use the native element or the
  primitive; a hand-rolled modal carries the burden of
  proving each behaviour the platform gives free.
- Deceptive controls: destructive actions without confirmation or
  recovery, ambiguous permission requests, controls implying
  functionality that does not exist.

Report blockers before aesthetic findings. Recommend deletions
before additions. Verify keyboard and focus behavior, error
recovery, content authenticity, and brand fit on the built surface,
not the mockup. Verification runs on the rendered page at the
widths the product ships to (narrow phone, tablet, desktop at
minimum), because template convergence hides at the width the
template was designed for and breaks at the others.

- Measured contrast: contrast is computed, never eyeballed. A
  muted pair that reads crisp in a thumbnail can sit at 3.9:1.
  The checker computes ratios for solid color pairs declared
  in one rule and flags pairs under 4.5:1 (3:1 for large text
  and UI components). Pairs split across rules, inherited, or
  set over images and gradients are unmeasured by source
  scanning: the rendered pass reads computed styles and
  reports the ratio, or the audit states the pair went
  unmeasured. Opacity-reduced text over an unknown background
  is unmeasured by construction and gets a solid token.
- Rendered-state evidence: a static screenshot settles the
  static layer only. Hover, focus, loading, empty, and error
  states, motion timing, and scroll behavior do not appear in
  it, and a surface assembled entirely in its first frame with
  no state decisions behind it has skipped the inventory
  above, however polished the frame. The audit exercises the
  states or names them unexercised; absence of animation is
  not a finding, absence of a state decision is.

## Convergence test

The swap test for surfaces: cover the logo and the product name. If
the page could belong to any product in the category unchanged, the
design has converged on the category average and fails, however
polished. At least one structural, typographic, or color decision
must be traceable to this product's content or audience, stated in
one line. Polish on an average structure is still slop.

## Direction before passes

Audit first, direction second, edits third. Before any pass
changes pixels, state the direction in three lines: the
product's character in one phrase, the one or two places that
carry the color, and one signature detail taken from the
product's own materials (its content, data, or domain objects),
not from a template library. A surface with no stated direction
gets averaged by every pass that touches it. Then fix in a
fixed order, one concern per pass: spacing, color, icons, copy,
type, layout, details, visuals, motion. Order matters because
later passes inherit earlier decisions; motion tuned before
spacing settles gets tuned twice. Each pass reports what it
changed against the direction; a change the direction cannot
explain is taste drift.

- **Uniform hover motion:** the same scale or lift recipe on
  every card and tile, motion as wallpaper. Motion marks state
  or hierarchy; one recipe everywhere marks neither. The UI scan
  counts repeated hover-scale utilities as evidence.
- **Stock AI iconography:** sparkle and wand glyphs standing in
  for "AI" on every generated feature. Name the function with
  the product's own icon set or none; a glyph that means
  "magic happens" hides what the control does.

## Token-layer discipline

Fix at the token or component layer, not per instance: delete the
glow token instead of editing every shadow line. Drift is the tell
that components were styled in isolation: more than four corner
radii, more than seven font sizes, raw hex values scattered through
components, off-scale spacing values, layering escalation instead
of a named z-scale, buttons of different heights in one row. Three
radius tokens plus none and full, one control height, semantic
color tokens, and a spacing scale cover a surface; anything outside
the token set is a finding. Where the project keeps a design record
with a machine-readable token block, values outside the block are
token drift; where code tokens and the record disagree, report the
disagreement and which side should change instead of silently
restyling. Existing tokens and the project record outrank this
reference on conflict; a catalog match never authorizes replacing
confirmed brand tokens.

## Surface types and dials

Name what the visitor is on this page to do, then set three dials
with observable levels and state them: variance (how far the
composition departs from the template), motion (how much moves),
density (content per screen). Persuade surfaces (landing, pricing)
state the offer and show the primary action in working form in the
first viewport, proof real. Operate surfaces (dashboards, settings,
editors) open directly into the work; familiar patterns win and
personality lives in empty states and microcopy. Read surfaces
(docs, changelogs) put measure, hierarchy, and navigation first and
carry no full-viewport hero. Showcase surfaces let the work lead.
A marketing hero on an operate or read surface is the wrong type
wearing the wrong dials. Change one dial at a time when iterating
and say which and why; a reviewer checks the output against the
stated dials, so a dial with no observable effect is decoration.

## First-viewport count

Before calling a surface done, count on the first viewport: a
gradient, glow, glass panel, or blurred blob; a stock purple accent
with no brand reason; a pill or eyebrow above the main heading; a
split hero with a stat strip; any unsourced number, rating, logo,
or testimonial; shadows on resting cards; a graphic the design
record cannot name; filler copy; motion the user did not trigger;
more than three radii or five font sizes. Zero or one: ship. Two or
three: deslop pass. Four or more: the structure itself is the
template; reshape before styling. Then run the deterministic UI
scan (`check_slop.py` on the HTML/CSS) for the mechanical pass.

## Gate

Run this list after any generated surface. Each tell found is reported
with its visible symptom and the corrective replacement. Purpose beats
taste: a tell with a product reason (a status dot, a three-column
comparison the content genuinely has) stands when the reason is stated.
Fabrication tells never stand. A pinned brand decision (a violet
primary, a committed hard-shadow style) stands through a waiver
naming the rule and the reason at the line or file it covers;
waivers are checked for staleness, and a waiver whose tell is gone
is removed, because a stale waiver hides the next real finding.


## Rendered harness

Source scanning settles the source layer. The rendered
pass decides, and it runs as a harness:

1. Load the page in a real browser at each shipped width
   (desktop, tablet, mobile at minimum).
2. Dump computed styles per element: color, background,
   font size and weight, box size, tabbability, focus
   visibility, accessible name.
3. Run `python3 scripts/render_check.py <dump.json>`.
   It applies the source thresholds to painted values:
   contrast 4.5:1 body and 3:1 large text, text at 12px
   or above, tap targets at 24x24px or above, visible
   focus on every tabbable element, an accessible name
   on every interactive element.
4. Text over images or gradients needs a sampled ratio
   from the painted pixels; without one it reports
   unmeasured, never passing.
5. An element absent at one shipped width is a finding
   until the hide is shown intentional (a nav collapsing
   into a menu is a state, a CTA vanishing is a defect).

Source-level blockers the harness complements: zoom
disabled by viewport meta, positive tabindex scrambling
keyboard order, focus outlines removed without a
replacement, icon-only controls with no accessible name,
text under 12px, and 100vh layouts that overflow behind
mobile browser toolbars (use dvh/svh units). The checker
flags each in source; the harness proves the painted
result. A contrast failure reports the nearest passing
foreground so the fix lands at the token layer in one
step.

## Anti-convergence and calibration

Direction excludes the category default and its
predictable opposite; the mirror of a template is still a
template. Record both exclusions and the choice neither
predicts. Detector calibration runs against frozen
snapshots of strong shipped sites beside slop fixtures:
copy rules fire on visible copy only, counting rules need
count and density together, and decorative images,
internal inputs, attributed quotes, and statistics
eyebrows are not flagged as the things they are not.
Baseline entries and suppression comments record accepted
findings for legacy surfaces outside the current slice;
they never count as fixes, and new findings outside the
baseline still block.

## Directionality

Physical left/right properties hardcode one reading
direction. Layout spacing, positioning, and alignment use
logical properties (margin-inline-start, inset-inline-end,
text-align: start) so the surface mirrors under `dir=rtl`
without a second stylesheet. Directional icons (arrows,
chevrons, progress) flip; media controls, clocks, and
charts do not. A cluster of physical properties with no
logical property anywhere is the finding; the checker
counts both. One physical property with a stated reason
(a chart axis, a media timeline) stands.
