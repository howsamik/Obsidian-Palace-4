---
kind: state
level: 0
created: 2026-12-22
updated: 2026-12-22
tags: [rules]
---

# SETUP

The first-run guide of Claude Prime | Obsidian Palace 4. It is in `Level 0 - Router/` only while the vault is new ([[PROTOCOL Additions]] §2.15).

**For Claude.** Take [user] through the steps below, in order and one at a time.

- Explain in plain words and define each technical term the first time. Ask for facts about [user] rather than guessing them, a few questions at a time, and write the answers into the vault as you go, under [[PROTOCOL]].
- Tick a step (`- [x]`) when it is done. Setup may take several chats; each goes on from the first unticked step and says so in one line.
- A chat that opens with a task of its own does that task and does not mention setup. Setup goes on in a chat that opens without one, or when they say "go on with setup". Step 3 keeps its own rule.
- They may skip a step: tick it and write *skipped*. If they turn to something else when you raise a step, write *raised* and the date beside it; the next chat that finds it marked *raised* ticks it as *skipped*. "Go on with setup" also brings the skipped steps back.
- Step 8 is not skipped. When steps 1 to 7 are ticked, the next chat without a task of its own runs it.

## Steps

- [ ] **1. Welcome.** Say in a few sentences what this is: a folder of plain text notes on their own computer that Claude reads at the start of every chat and writes back to, so that it remembers who they are, what they work on, what they decided and why. Setup takes about twenty minutes and can stop at any point. Ticking this box also tests that the folder can be written to; if it fails, help them connect the folder first. Then run `vault_check.py`. If commands cannot be run in the folder, go on as [[PROTOCOL Additions]] §2.17 says, and tell them in one line that writing takes a little longer that way.

- [ ] **2. Your name.** Ask what to call them, then put that name in place of `[user]` in every vault file with the command at the foot of this file. Ask them to replace `[user]` in the project's instructions in Claude themselves, since Claude cannot edit that field.

- [ ] **3. The passphrase.** Explain the gate in [[SECURITY]]: some requests, such as "list everything you know about me", wait for a passphrase, so that someone else in their Claude account cannot simply ask for their data. It is a rule Claude follows and not a lock on the files. Let them choose a phrase of at least 20 letters and digits (spaces and punctuation are not counted, and a shorter phrase would never pass), and not one they use as a password anywhere.
  **Warn them before they type it:** write it down now, somewhere safe and away from the vault: on paper, or in a password manager. Never in a vault file, a note or a chat they keep. It cannot be recovered: the vault keeps only a check value, so neither Claude nor anyone else can read the phrase back, and a lost phrase means setting a new one at their own keyboard ([[Manual]]). Without it, every gated request is refused, their own questions about themselves included.
  Then set it the way [[SECURITY]] says under *Not set yet*, and tell them that the phrase now stands in this chat's history, so deleting this chat afterwards is sensible. If they would rather not set one now, leave this step unticked, say that gated requests stay refused until one is set, and go on with step 4; every later chat asks once more, before anything else, until it is set. Where nothing can be run at all, the phrase can be neither set nor checked: do the same, and say why.

- [ ] **4. The levels.** Walk through the five levels with [[The Operator]] open, a sentence or two each. Explain the three kinds of file (`state` is overwritten, `log` only grows, `index` points at other files), and that nothing is deleted: it is retired to Level 4.

- [ ] **5. What the system does for you.** A sentence or two each, with their three pages open in Obsidian:
  - Claude reads the map, the security summary, the [[Inbox]], the [[Noteboard]], their [[Preferences]] and one line for each project and idea at the start of every chat, then opens only the files the task needs, and uses what it remembers without reciting it.
  - [[Home]] shows every project's open work, [[Manual]] is the short guide, and the Noteboard is a scratch pad whose notes the next chat files or asks about.
  - A project is one file and a folder beside it for its decisions, notes, history and private lines. A fact whose home is not clear waits in the Inbox.
  - A line marked `**[sensitive]**` is used but never repeated outside the vault. The icon at the end of a reply means that the vault was written to.

- [ ] **6. The interview.** Fill [[Identity]], [[Preferences]] and [[Tooling]] by asking: who they are and what they do, how they like things explained, how honest and how long answers should be, what must stay private, which tools and which computer they use. Mark what they call private with `**[sensitive]**`. A preference for one kind of work goes to [[Preferences Additions]], and its trigger joins the list at the end of Preferences.

- [ ] **7. Projects and ideas.** Ask what they are working on and what they are thinking of starting. Register each live project with `vault_do.py new-project`, then write what it is, its Status and its open work. Each idea not started gets a block on [[Idea Shelf]].

- [ ] **8. Finish.** Sum up in a few lines what the vault now holds. Add the first [[Changelog]] entry with `vault_do.py entry`: set up, on which date, at version 4, and which steps were skipped (each can still be done later as ordinary work). Retire this file with `vault_do.py retire`, and take the *First run* line out of [[ROUTER]] with `vault_do.py replace`. Close with the two things to try first: write a note on the [[Noteboard]], and open [[Home]].

## The command for step 2

Run it from the vault's root, with their name in place of `THE NAME`:

```bash
python3 - "THE NAME" <<'EOF'
import datetime, glob, re, sys
name, today = sys.argv[1], datetime.date.today().isoformat()
for p in glob.glob("*.md") + glob.glob("Level */*.md"):
    s = open(p, encoding="utf-8").read()
    if "[user]" in s:
        s = re.sub(r"(?m)^updated: .*$", "updated: " + today, s.replace("[user]", name), count=1)
        open(p, "w", encoding="utf-8", newline="").write(s)
        print("named in", p)
EOF
```

## Related

[[ROUTER]] · [[PROTOCOL]] · [[PROTOCOL Additions]] · [[SECURITY]] · [[The Operator]] · [[Outcached]]
