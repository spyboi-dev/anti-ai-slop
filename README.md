# Anti AI Slop

The anti-slop skill for writing, code, UI, and copy. One system:
universal patterns, per-field references, a deterministic checker,
a fidelity fact gate, and a scoring gate that blocks shipping below
35 of 50.

Most anti-slop skills cover prose. This one covers all four fields
with the same core, catches machine artifacts other checkers miss
(citation markup, tracking parameters, invisible characters), and
verifies every rewrite preserved the facts it started with.

## Install

```sh
npx skills add spyboi-dev/anti-ai-slop
```

Or clone it into your agent's skills directory:

```sh
git clone https://github.com/spyboi-dev/anti-ai-slop
cp -r anti-ai-slop ~/.claude/skills/
```

Works in any agent that loads skill folders. SKILL.md is the entry
point; references/ holds the per-field rules, scripts/check_slop.py
checks text deterministically, evals/ holds the test cases.

## License

MIT.
