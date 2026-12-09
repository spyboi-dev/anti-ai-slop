# Public surfaces

Every surface that carries a product's name is an artifact under
this skill: repo description, topics, README first screen, package
or skill description, release notes, install command. A surface
that describes the repository instead of the product fails the
specificity pattern in public, where it costs the most.

## Surfaces


1. Repo description (GitHub About)
   - States what the product does for its user in one line.
   - No repo layout, file tour, install command, or internals list.
   - No figure that changes per release (version, coverage, asset size).
2. Topics
   - Each topic names a field, platform, or mechanism the product
     implements.
   - No topic kept for search volume alone.
3. README heading and first screen
   - Title names the product. First lines state what it does and how
     to install or run it.
   - Upstream or inherited features listed separately from additions.
   - No limitation narrated beyond one factual line under Limitations.
4. SKILL.md / package description (frontmatter)
   - Valid YAML: parses, and the install route finds the skill.
   - Trigger conditions name real tasks, not generic quality words.
5. Release notes and release title
   - Title carries the version name the project ships under.
   - Notes state what changed, with numbers measured in this release.
   - No claim at a proof level the evidence does not reach: CI and
     local checks are labeled as such, never as device results.
6. Install command
   - The documented command runs end to end from a clean state and
     installs the current version.
   - Verified by running it, not by reading it.

## Pass rules

- Run the pattern pass and the 35/50 score gate per surface. A surface
  ships only at 35 or above with the fact gate green.
- Verify every name, number, and claim on the surface against the
  repo itself: release assets, audit docs, and code.
- Volatile figures live in the document that updates with them. Stable
  specs (ports, platform floors, size options) may stay.
- One fact, one place: a figure stated on two surfaces is stated once
  and linked from the other.
- Read back each surface after publishing (repo page, release page,
  package listing) and confirm the published text matches the checked
  text.

## Evidence

Record per release: surface, final text or URL, score, fact-gate
result, install-route result. A surface with no record was not checked.
