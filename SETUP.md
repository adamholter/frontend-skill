# Set up the feedback library

You are the user's agent. Run this once to turn their own past chats into the design feedback library that `SKILL.md` reads. Do it all yourself. Run commands from this folder.

## 1. Collect

    python3 scripts/collect.py

This reads Claude Code and Codex history on this machine and keeps messages that could be about design. It sends nothing anywhere.

Add anything else the user points you to: `--chatgpt conversations.json` for a ChatGPT data export, `--text notes.md` for notes, `--jsonl file.jsonl` for `{"date", "text"}` lines. For another tool's history, convert the user's own messages to that JSONL shape and pass it in.

Tell the user how many messages and batches it found.

## 2. Extract

    python3 scripts/extract.py --runner claude --limit 60

Use `--runner codex` if you are Codex. This sends the batches to the model behind the user's own login and counts against their plan. It hides API keys from the runner. Use `--use-api-key` only after the user agrees to pay for it.

Batches run newest first. After the first 60, say how many are left and ask whether to read the rest. Rerunning skips finished batches. Drop `--limit` to read everything.

### By hand

If neither program works, read the rules with `python3 scripts/extract.py --rules`, then for each file in the newest `work/run-*/batches/` write the matching JSON array to `work/run-*/out/` under the same name. Use subagents if you have them.

## 3. Merge

    python3 scripts/add.py

It keeps an entry only if the quote appears word for word in a collected message, and drops repeats and anything holding an email, key or phone number.

## 4. Check

    python3 scripts/find.py --stats
    python3 scripts/find.py --limit 30 --full

Remove entries that are not design feedback or were not written by the user with `python3 scripts/add.py --drop id1,id2`.

## 5. Make the taste theirs

With 30 entries or more, write `TASTE.md` in this folder with two sections, "Fonts" and "Corrections I make most", in the user's voice. Build them only from the library: query `--char typography` for fonts, and `--sentiment dislike,remove --general` for corrections. Keep a correction when it shows up more than once or is stated as a rule. With fewer entries, skip this file and keep the defaults in `SKILL.md`.

## 6. Finish

The `work/` folder holds the user's raw messages. Delete it once every batch is merged.

Report the number of entries, the date range, and the three or four strongest things you learned about their taste.

Running these steps again later reads only new messages.
