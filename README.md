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

Text files get vocabulary, artifact, rhythm, and distributional
checks, in English, Spanish, or Chinese. HTML and CSS files get
the UI scan.

## License

MIT.
