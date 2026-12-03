# Set up the feedback library

You are the user's agent. Run this once to turn their own past chats into the design feedback library that `SKILL.md` reads. Do it all yourself. Run commands from this folder.

## 1. Collect

    python3 scripts/collect.py

This reads Claude Code and Codex history on this machine and keeps messages that could be about design. It sends nothing anywhere. A word filter does the keeping. If the history is small, or something the user clearly said is missing later, rerun with `--all`.

Add anything else the user points you to: `--chatgpt conversations.json` for a ChatGPT data export, `--text notes.md` for notes, `--jsonl file.jsonl` for `{"date", "text"}` lines. For another tool's history, convert the user's own messages to that JSONL shape and pass it in.

Tell the user how many messages and batches it found. If it says there is nothing new, stop here.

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
    python3 scripts/find.py --limit 100 --full

Read them all when there are under 100, otherwise spot check. Remove entries that are not design feedback or were not written by the user with `python3 scripts/add.py --drop id1,id2`.

## 5. Make the taste theirs

With 30 entries or more, write `TASTE.md` in this folder in the user's voice. It records what the user's library adds to or contradicts in `SKILL.md`; the defaults stay in force wherever it is silent. Use two sections:

- "Fonts": run `python3 scripts/find.py --grep "font|typeface|serif|sans|geist|inter|arial|helvetica" --limit 100`. Name a typeface only if the library does. Keep every "never use" as written.
- "Corrections I make most": run `python3 scripts/find.py --sentiment dislike,remove --limit 200`. Include a complaint that shows up more than once, or one said as a standing rule ("never", "always", "stop").

Where the library likes something `SKILL.md` bans, say so plainly in `TASTE.md`. With fewer than 30 entries, skip this file.

## 6. Finish

The `work/` folder holds the user's raw messages. Delete it once every batch is merged.

Report the number of entries, the date range, and the three or four strongest things you learned about their taste.

Running these steps again later reads only new messages.
