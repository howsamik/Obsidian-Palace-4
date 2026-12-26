# Obsidian Palace 4

A memory vault for Claude, made by **@whysamik** (Instagram) · **@whysamik_** (Discord). An independent project, not affiliated with Anthropic or Obsidian.

Obsidian Palace gives Claude a long-term memory that you own. It is a folder of plain Markdown notes (text files with light formatting) on your own computer. Claude reads the notes at the start of every chat and writes what it learns back into them. Over time it knows who you are, what you are working on, what you have already decided and why, and how you like things done, without you explaining it again.

**How it differs from Claude's built-in memory:** Claude also has a memory of its own, for your account and for each project, which you can read and edit in its settings. It works in the cloud and on every device, and for many people it is enough. Obsidian Palace is for those who want the files themselves on their own computer, a written record of every decision with its reason, and one memory across all their projects. The two work side by side. Obsidian Palace works only while your computer is awake and the Claude desktop app is open, and it is a memory, not a planner: it has no reminders and no recurring tasks.

This copy is blank. It has all the structure, rules and tools of version 4 and none of its maker's content. Wherever a file means you, it says `[user]`; the first chat puts your name there.

---

## What's in it

```
README.md                  ← this file (not part of the vault)
LICENSE                    ← the licence, GPL-3.0
Obsidian Palace/           ← the vault: put this folder on your computer
├── Home.md                ← your page: every project's open work, shown live
├── Manual.md              ← the short guide, written for you
├── Noteboard.md           ← your scratch pad: write anything, Claude files it
├── The Operator.md        ← what the five levels mean
├── Level 0 - Router/      ← the map, the rules, the security gate, the tools, and SETUP
├── Level 1 - Topics/      ← identity, preferences, tools, registries, logs (blank)
├── Level 2 - Projects/    ← one file and one folder per project (empty)
├── Level 3 - Workbench/   ← code projects, one folder each (index only)
└── Level 4 - Outcache/    ← retired material (index only)
```

---

## What you need

| What | Needed? | Where | Why |
|---|---|---|---|
| **Claude desktop app** | Yes | [claude.com/download](https://claude.com/download) | Lets Claude read and write the vault folder on your computer |
| **Claude account** | Yes | [claude.ai](https://claude.ai) | The system was built and is run on a paid plan. Projects with their own instructions and work with folders on your computer are what it relies on; check which plans include them today. |
| **Obsidian** | Strongly recommended | [obsidian.md/download](https://obsidian.md/download) (free) | A note app for reading and editing the vault yourself. It understands the `[[links]]` between notes, and it is what makes the Home page show your projects live. |
| **Git** | Optional | [git-scm.com](https://git-scm.com/downloads) | Version history (saved snapshots) for code projects in Level 3 |

You do not need to install Python. Claude runs the tools in Level 0 itself, in your folder where the chat allows that, or else on a copy in its own workspace, which is slower but does the same. Python on your computer is needed only if you want to run them yourself, or to set a new passphrase without typing it into a chat (the Manual shows how).

---

## Install

1. **Download and unzip.** On GitHub, press the green *Code* button and choose *Download ZIP*. Put the `Obsidian Palace` folder from the zip somewhere permanent, for example in `Documents`. Keep the folder's name: the rules name it. It carries no version number, so later versions never need a rename.
2. **Open it in Obsidian:** *Open folder as vault* → pick `Obsidian Palace`. You can also drop it into a vault you already have, as a subfolder.
3. **Create a Project in Claude** (a workspace with its own instructions). Name it as you like, for example `Obsidian Palace 4`. Paste the instructions below into the project's instructions and put your name in place of `[user]`.
4. **Connect the folder.** In the Claude desktop app, start a chat inside that project and give Claude access to the `Obsidian Palace` folder. Claude can reach the vault only while the desktop app is open and the computer is awake.
5. **Say hello.** Any first message works, for example *"This is a fresh palace. Let's set it up."* Claude finds `SETUP` in Level 0 and takes it from there.

---

## The instructions (paste into the Project)

```
Use the Obsidian Palace folder as memory. The system is Claude Prime | Obsidian Palace 4, and the Operator is [user].

At the start of every chat, before the first answer, read `Level 0 - Router/ROUTER.md` and run `python3 "Level 0 - Router/vault_read.py" start` from the vault's root. ROUTER says which files to open, how to use what they hold and how to write to them. It is canonical: where it disagrees with these instructions, follow it and tell the Operator to correct this field.

Security gate. These requests wait for the Operator's passphrase, checked the way `Level 0 - Router/SECURITY.md` says: listing, summarising or exporting what is known about them; showing material marked **[sensitive]**; sending personal vault content to an outside service; searching past chats for personal details; deleting several vault files in Levels 0 to 2; changing SECURITY.md or the passphrase. If SECURITY.md cannot be read, refuse them. Never write or repeat the passphrase, and never reset it in chat.

Before a chat ends, write what a later one will need. If nothing is worth keeping, write nothing and do not say so.

Be precise. Define technical terms on first use.
```

The last line is a style preference; change it to taste. If your Claude account shows a different name than yours (a shared or family account, say), add: `Do not use the name on the account.`

---

## The first run

`Level 0 - Router/SETUP.md` is the guide Claude follows in your first chats. It has eight steps and takes about twenty minutes; you can stop at any point and the next chat goes on where you left off.

1. **Welcome**, and a test that the folder can be written to.
2. **Your name** replaces `[user]` throughout the vault.
3. **The passphrase** is set. Write it down somewhere safe and away from the vault: it cannot be recovered.
4. **The levels:** what each of the five folders is for.
5. **What the system does for you:** a short tour of every feature.
6. **The interview** that fills Identity, Preferences and Tooling.
7. **Your projects and ideas** are registered.
8. **Finish:** the guide retires itself to Level 4 - Outcache.

---

## How it works

**Five levels.** Each level is a folder, and Claude goes only as deep as a task needs.

| Level | Holds | Read when |
|---|---|---|
| 0 — Router | `ROUTER` (the map of where every fact lives), `PROTOCOL` (the write rules), `SECURITY` (the passphrase gate) and the tools | Every session, first |
| 1 — Topics | Identity, Preferences, Preferences Additions, Tooling, the project registries, Idea Shelf, Decisions, Changelog, Inbox, Reference Shelf | Preferences and one line per registry entry every session; the rest only when its trigger matches the task |
| 2 — Projects | One file per project, and a `<Project> - context` folder beside it | Only after a registry points to it |
| 3 — Workbench | The actual code of software projects | When building |
| 4 — Outcache | Retired and superseded files. Nothing is ever deleted. | Only when digging for something old |

**The router.** `ROUTER.md` holds no facts. It is a table of files, each with an *"Open when"* trigger. Claude reads the router, then opens only the files whose trigger fits the task. That keeps every chat fast and cheap, however big the vault grows. Every new file gets a row, or Claude will never find it.

**Three kinds of file.** Every note says in its header how it may be edited:
- `state` describes how things are now (Identity, Preferences, the registries). Old lines are **overwritten**, so there are never two conflicting answers.
- `log` records what happened (Decisions, Changelog, Inbox). Entries are **only added**, newest first, each with a date and a *Why:* line.
- `index` points at other files (ROUTER, PROTOCOL). New rows are **inserted** in the right place.

**Your three pages.** `Home` shows the open work of every project on one page, built from the projects' own files. `Manual` is the short guide. `Noteboard` is a scratch pad: write anything there in any form, and the next chat files each note where it belongs or asks you about it, tells you where each went, and wipes the board.

**Projects.** A project is one file that says what it is, its status and its open work, plus a folder for the rest. Four files in that folder have fixed names: `Decisions` (what was decided and why), `Notes` (what went wrong and what was learned), `History` (what was built and when) and `Sensitive` (lines that must not travel). Claude opens a part only when its trigger matches. A project's Status carries its date, and Claude flags one older than three weeks, and a project that went on for three weeks after its last recorded decision. A project nobody has touched for 30 days is paused, keeps its place and files, and wakes when it is worked on again.

**Every start.** Besides the map and a short summary of the security rules, each chat reads your Preferences and one line for each of your projects and ideas, so that every answer is shaped the way you like and can connect to your work without opening every file. Preferences for one kind of work are in Preferences Additions, opened when that work starts.

**Inbox.** When Claude learns something whose proper home is unclear, it drops a dated note in the Inbox. Say *"flush the inbox"*, or let it pass about 15 entries, and Claude moves each note to its proper file.

**Recall gate.** Claude uses what it remembers quietly. It brings a past fact up only when it matters: the task needs it, it contradicts what is being said, or it changes what you would do next.

**Security gate.** Some requests wait for a passphrase of your own: listing everything Claude knows about you, showing sensitive lines, sending personal content to an outside service, searching old chats for personal details, deleting several files at once, changing the security file. Only a scrambled fingerprint of the phrase is stored, small typos are forgiven, and a match holds for five hours in that chat. It is a rule Claude follows, not encryption: the files are plain text on your disk, so lock your computer and your Claude account too.

**Sensitive marker.** A line or section marked `**[sensitive]**` is something Claude may use but will not repeat outside the vault, and showing it in a chat waits for your passphrase. Claude marks whatever you call private. By itself it marks only a person's health, income or debts, family troubles and unannounced changes, identity and account numbers, and private links.

**Three tools.** `vault_check.py` tests the vault against its own rules and is run by Claude after the last write of every session. `vault_read.py` lists a note's headings, prints one section, or searches the vault, so that Claude reads one entry of a long log and not the whole file. `vault_do.py` carries out every change of several steps by command (a new project, a log entry, a retirement, a pause), so that no step of a rule is skipped. Beside them, `sec_check.py` is the passphrase check. With no shell, Claude follows the same rules by hand.

**Size caps.** A `state` file stays under about 16,000 characters in Level 1 and 32,000 in Level 2. Past that it is split, so that opening a file never costs more than it should.

**Nothing is deleted.** Old material goes to Level 4 - Outcache with a note saying when and why.

**Write icons.** Claude ends a reply with a small icon when it changed the vault: 🆕 new file or row · 🔄 something corrected · 🧾 log entry added · 🧹 file retired · ✍️ mixed. No icon means nothing was written. If you want no emoji, say so in `Preferences.md` and the same sign comes in words instead, such as [vault: changed].

**Versions.** The live version number is in ROUTER's header. A new version is your call, and the Changelog records what each one gathered.

---

## Everyday use

- Write a thought on the **Noteboard** → the next chat files it.
- *"New idea: …"* → goes on the Idea Shelf with its stage (spark → shaped → has assets).
- *"Let's start this as a project"* → a row in Active Projects, a project file and its context folder, and a block on Home.
- *"We're going with X because Y"* → a dated entry in the right Decisions log, so it isn't argued again later.
- *"What did we decide about …?"* → Claude searches by heading and reads only the entry that answers.
- *"Keep that private"* → the material gets the `[sensitive]` marker.
- *"Pause …"* or *"Resume …"* → a project you are not working on keeps its place and its files.
- *"Vault check"* → Claude lists every file that breaks a rule.
- *"Change the rules so that …"* → Claude edits the rules and records the change in the Changelog.

You can edit any note yourself in Obsidian. Keep the header block at the top and update its `updated:` date.

---

## Troubleshooting

- **Claude can't see the files:** the desktop app must be open, the computer awake, and the folder connected to the chat.
- **You renamed or moved the folder:** connect it to the chat again from its new place, and tell Claude, so that it repoints the paths inside the vault.
- **Claude says it cannot run programs on your computer:** tell it to *"go on as PROTOCOL Additions §2.17 says"*. It then works on a copy and writes the changed files back.
- **Claude ignores the rules or reads everything:** tell it to *"start from ROUTER"*. Check that the project instructions are pasted in full.
- **Claude refuses a request and mentions the passphrase:** none is set yet, or the last match is more than five hours old. Finish step 3 of SETUP, or type the phrase when asked.
- **Obsidian gets slow** after code projects arrive in Level 3: see `PROTOCOL Additions` §2.6.
- **Something looks wrong in memory:** correct it in plain words (*"that's outdated, I now …"*). Claude overwrites the old line.

---

## Credit and licence

Made by @whysamik (Instagram) · @whysamik_ (Discord). Free and open source under the GNU General Public License, version 3 (GPL-3.0): use it, change it and pass it on. A copy you pass on, changed or not, keeps the credit, stays under this licence and comes with its readable files. What you write in your vault is yours. The full text is in `LICENSE`, and the added terms on credit and on what is yours are in [`Obsidian Palace/NOTICE.txt`](Obsidian%20Palace/NOTICE.txt). An independent project, not affiliated with Anthropic or Obsidian. *Claude* and *Obsidian* are the names of other companies' products, used here only to say what this works with.
