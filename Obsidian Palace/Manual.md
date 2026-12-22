---
kind: state
level: 0
created: 2026-12-22
updated: 2026-12-22
tags: [reference]
---

# Manual

How to use Claude Prime | Obsidian Palace, written for [user]. It was made by @whysamik. The rules Claude follows are in `Level 0 - Router/`; this page is the short version of what they mean for you. It is version 4 of the system.

## What happens when a chat starts

Claude reads [[ROUTER]] (the map of where every fact lives), then in one go: the short summary at the top of [[SECURITY]] (which requests wait for your passphrase), the [[Inbox]] (facts not filed yet), your [[Noteboard]], your [[Preferences]], and one line for each of your projects and ideas. After that it opens only the files the task needs. That is why a chat in this project knows your work without being told, and stays cheap.

## Your three pages

- [[Home]] shows the open work of every project on one page. It is built from the projects' own files, so it is always current. You never edit it.
- [[Noteboard]] is your scratch pad. Write anything there, in any form. The next chat files each note where it belongs or asks you about it, tells you where each went, and wipes the board. A note is never carried out silently: if it asks for something to be done, Claude raises it in chat first.
- This page.

## Where things are

Each project is one file in `Level 2 - Projects/` and a folder beside it named `<Project> - context`. The file says what the project is, its status and its open work. The folder holds the rest: its decisions, its notes (what went wrong and what was learned), its history, and anything marked sensitive. General topics such as your preferences and tools are in `Level 1 - Topics/`. What the five levels mean is in [[The Operator]].

## Things you can ask for

- **"New project: …"** or **"Archive …"**: Claude registers or archives a project with one command, so its file, folder, registry row and block on Home always arrive together.
- **"Pause …"** or **"Resume …"**: a project you are not working on is paused; it keeps its place and its files. Claude also pauses a project by itself when nothing about it has changed for over 30 days, tells you in one line, and wakes it when you work on it again.
- **"Vault check"**: Claude runs the check script and lists every file that breaks a rule.
- **"What did we decide about …?"** or **"Where is …?"**: Claude searches the vault by heading and reads only the entry that answers.
- **"Flush the inbox"**: the entries in the Inbox are filed into their proper files.
- **"Outcache …"**: a file you no longer want is moved to `Level 4 - Outcache/`. Nothing is deleted.
- **"Bump the version"**: a new version is your call. Claude says when a round of changes looks like one.

## The passphrase

Claude asks for it before it lists or summarises what it knows about you, shows anything marked sensitive, sends your personal content to an outside service, searches old chats for personal details, deletes several vault files at once, or changes the security file. Capitals, spaces and punctuation do not matter, and up to two typos pass. Once it matches, Claude does not ask again in that chat for five hours; a different chat asks afresh. After two misses in one chat, those requests stay locked for that chat, and the attempt is logged.

There is no reset in chat. To set a new passphrase yourself, open a terminal in the vault's `Level 0 - Router` folder and run (on macOS or Linux, type `python3` for `python`):

```bash
python sec_check.py set
```

Type the new phrase, at least 20 letters and digits long (spaces and punctuation are not counted), and press Enter. Then press Ctrl+Z and Enter on Windows, or Ctrl+D on macOS and Linux. Paste the two lines it prints over the old `salt=` and `hash=` lines in [[SECURITY]].

## The icon at the end of a reply

It means Claude wrote to the vault in that reply. No icon means nothing was written.

- 🆕 a new file, project or registry row
- 🔄 existing content corrected or overwritten
- 🧹 a file retired to Outcache
- 🧾 a dated entry added to a log
- ✍️ anything else, or several of these at once

If your [[Preferences]] ask for no emoji, the same sign comes in words instead: [vault: new], [vault: changed], [vault: retired], [vault: logged], [vault: several].

## What only you can do

- Paste the project instructions into the project's settings in Claude. Claude cannot edit that field.
- Approve the prompts for folder access and for deleting files.
- Reset the passphrase, at your own keyboard.
- Rename the project in Claude when the version changes, and change the number in the first line of its instructions. The folder `Obsidian Palace` carries no number, so it keeps its name. If you ever do rename it, it has to be connected again in every chat that uses it (Claude asks and you approve, or you choose *Add folder* in the chat), and Claude repoints the paths inside the vault that name it, so say when you do.

## Running the check yourself

In a terminal opened in the vault's folder (`python3` on macOS or Linux):

```bash
python "Level 0 - Router/vault_check.py"
```

It prints one line per problem, or `OK`.

## Related

[[ROUTER]] · [[Home]] · [[Noteboard]] · [[The Operator]] · [[Preferences]]
