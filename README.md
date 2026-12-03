# Frontend skill

An agent skill for building UI that reads your past design feedback first, so you never give the same note twice.

![Pages for a boxing gym, a funeral home and an island ferry](demo/examples.jpg)

Each page came from a short brief with a few facts, built by Claude Sonnet 5.5 on medium using this skill and its author's own feedback library.

## Set it up

Paste this into an agent that can run commands, like Claude Code or Codex.

```
Install the frontend skill from https://github.com/adamholter/frontend-skill and set it up for me. Clone it into your skills folder as "frontend" (~/.claude/skills/frontend for Claude Code, ~/.codex/skills/frontend for Codex). If that folder already exists, move it out of the skills folder to ~/frontend-skill.backup first. Then follow SETUP.md inside it to build my design feedback library from my own past chats, and tell me what you learned about my taste.
```

## What it does

- It picks a theme and a motif from the subject and builds reusable brand elements from them. Plain black and white is only for when you ask or the product already looks that way.
- It aims to give each new project its own first screen. A small design log lets your agent see how recent builds opened, so it can avoid repeating them.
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

Collection runs on your machine and sends nothing. Extraction sends the filtered messages to the model behind your own Claude Code or Codex login and counts against that plan. That model gets no tools, and API keys are hidden from it unless you pass `--use-api-key`. Git ignores `feedback/`, `TASTE.md` and `work/`, so pulling updates leaves your notes alone. The design log stays on your machine in `~/.design-log`: a short description and a screenshot of each new design. Delete that folder to start over.

## Search your notes

```sh
python3 scripts/find.py --surface web-app --sentiment dislike,remove
python3 scripts/find.py --about "settings page save button"
```

## Install by hand

```sh
git clone https://github.com/adamholter/frontend-skill.git ~/.claude/skills/frontend
```

Use `~/.codex/skills/frontend` for Codex. Then ask your agent to follow `SETUP.md`. You need Python 3.9 or newer, and `zstd` if your Codex history is compressed. With Pillow installed, the design log puts screenshots side by side.

## Image credits

In the example pages, the river photo is [Alders along the River Meig](https://commons.wikimedia.org/wiki/File:Alders_along_the_River_Meig_-_geograph.org.uk_-_5299982.jpg) by Greg Fitchett, [CC BY-SA 2.0](https://creativecommons.org/licenses/by-sa/2.0/), cropped. The alder engraving by Edward Step is public domain, and the boxing gloves photo is CC0.

## License

MIT
