# Frontend skill

An agent skill for building UI that reads your past design feedback first, so you never give the same note twice.

[![The same first draft turning into a bakery, a zoo and a hot sauce brand](demo/demo.gif)](https://github.com/adamholter/frontend-skill/releases/latest/download/frontend-skill-demo.mp4)

[Watch the full 39 second demo](https://github.com/adamholter/frontend-skill/releases/latest/download/frontend-skill-demo.mp4)

## Set it up

Paste this into an agent that can run commands, like Claude Code or Codex.

```
Install the frontend skill from https://github.com/adamholter/frontend-skill and set it up for me. Clone it into your skills folder as "frontend" (~/.claude/skills/frontend for Claude Code, ~/.codex/skills/frontend for Codex). If that folder already exists, move it out of the skills folder to ~/frontend-skill.backup first. Then follow SETUP.md inside it to build my design feedback library from my own past chats, and tell me what you learned about my taste.
```

## What it does

- It picks a theme and a motif from the subject and builds reusable brand elements from them, so two projects don't come out looking alike. Plain black and white is only for when you ask or the product already looks that way.
- Before designing, your agent searches your own design notes by screen, topic and verdict. Anything you disliked or asked to remove becomes a requirement.
- It checks the mistakes I correct most, like cut-off text, scroll boxes, sideways scroll on phones, overlapping buttons and extra Save buttons.
- It keeps copy short, uses real images and keeps motion small.
- It isn't done until screenshots at 1440, 1024, 768 and 390 wide pass.

The defaults are my taste. Once your library has 30 notes, setup writes a `TASTE.md` with yours, and yours wins wherever the two disagree.

## How setup works

1. `scripts/collect.py` reads your Claude Code and Codex history on your machine and keeps messages that could be about design. You can add a ChatGPT export or your own notes.
2. `scripts/extract.py` has Claude Code or Codex pull out each piece of feedback, using your own login.
3. `scripts/add.py` keeps an entry only if the quote appears word for word in one of your messages.
4. Your library is saved to `feedback/entries.jsonl`. Run setup again whenever you want to add newer chats.

## Privacy and cost

Collection runs on your machine and sends nothing. Extraction sends the filtered messages to the model behind your own Claude Code or Codex login and counts against that plan. That model gets no tools, and API keys are hidden from it unless you pass `--use-api-key`. Git ignores `feedback/`, `TASTE.md` and `work/`, so pulling updates leaves your notes alone.

## Search your notes

```sh
python3 scripts/find.py --surface web-app --sentiment dislike,remove
python3 scripts/find.py --about "settings page save button"
```

## Install by hand

```sh
git clone https://github.com/adamholter/frontend-skill.git ~/.claude/skills/frontend
```

Use `~/.codex/skills/frontend` for Codex. Then ask your agent to follow `SETUP.md`. You need Python 3.9 or newer, and `zstd` if your Codex history is compressed.

## License

MIT
