# Anti AI Slop

Removes AI-slop patterns from writing, code, UI, and marketing copy.

## Install

```sh
npx skills add spyboi-dev/anti-ai-slop
```

Manual install: clone this repo into your agent's skills directory.

Claude Code plugin:

```sh
/plugin marketplace add spyboi-dev/anti-ai-slop
/plugin install anti-ai-slop@anti-ai-slop
```

## Use

In an agent session:

> Check this file for AI slop and rewrite what fails.

The skill audits the file and scores the result out of 50. Below
35, it revises and rescores.

Without an agent, run the checker directly:

```sh
uvx --from git+https://github.com/spyboi-dev/anti-ai-slop anti-ai-slop-check <file>
```

From a clone, `python3 scripts/check_slop.py <file>` does the same.

Text files get pattern and measurement checks in English,
Spanish, or Chinese, reference checks for citations and
identifiers and package checks for install commands (shape
offline; resolution, cited-title matching, and registry
age and download evidence with `--online`), plus voice-profile and
rewrite-delta reports when a sample or source is supplied. Python files
get a complexity scan: peak function complexity, entrypoint load, and
counts at each threshold. HTML and CSS files get the UI scan. Text also gets structural shares: labeled-bullet share, fragment share, longest-run and heading statistics, and an opening-identity check. `check_slop.py --export-rules` emits
the rule pack as JSON for other tools, and
`scripts/render_check.py` checks a browser's computed styles at
each shipped width.

## License

MIT.
