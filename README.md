# Anti AI Slop

Removes AI-slop patterns from writing, code, UI, and marketing copy.

## Install

```sh
npx skills add spyboi-dev/anti-ai-slop
```

Manual install: clone this repo into your agent's skills directory.

## Use

In an agent session:

> Check this file for AI slop and rewrite what fails.

The skill audits the file and scores the result out of 50. Below
35, it revises and rescores.

Without an agent, run the checker directly:

```sh
python3 scripts/check_slop.py <file>
```

Text files get vocabulary, artifact, rhythm, distributional,
variance-gap, academic evidence-binding, and cross-language
habit checks, in English, Spanish, or Chinese,
plus voice-profile and rewrite-delta reports when a sample or
source is supplied. HTML and CSS files get the UI scan, with
computed contrast ratios, layout-animation, heading-order,
and dark-pattern checks. `check_slop.py --export-rules` emits
the rule pack as JSON for other tools, and
`scripts/render_check.py` checks a browser's computed styles at
each shipped width.

## License

MIT.
