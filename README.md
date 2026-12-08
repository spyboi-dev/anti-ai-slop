# Anti AI Slop

Removes AI-slop patterns from writing, code, UI, and marketing copy.

## Install

```sh
npx skills add spyboi-dev/anti-ai-slop
```

Manual install: clone this repo into your agent's skills directory.

## Use

Ask your agent to check or rewrite a README, a code file, or a UI.
The checker also runs on its own:

```sh
python3 scripts/check_slop.py <file>
```

It reports banned vocabulary, machine artifacts, and rhythm
statistics. The skill scores each artifact out of 50 and revises
anything below 35.

## License

MIT.
