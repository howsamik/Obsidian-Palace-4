---
kind: index
level: 0
version: 4
created: 2026-12-22
updated: 2026-12-22
tags: [routing]
---

# ROUTER

The map of the vault, read first in every chat. It says where each fact lives; the facts are in the files it points to. What the levels are is in [[The Operator]]. [[Home]], [[Manual]] and [[Noteboard]] at the vault's root are [user]'s own pages.

- **First run:** if [[SETUP]] is still in this folder, the vault is new. Go on with it in a chat that opens without a task of its own.

## Read order

**1. This file, then `python3 "Level 0 - Router/vault_read.py" start`**, which prints the rest of what every chat needs:

- **[[SECURITY]], in short:** the requests that wait for [user]'s passphrase. Read the whole of SECURITY before answering one of them.
- **[[Inbox]]:** facts not filed yet. They are newer than the topic files, so they win where the two disagree. Bring an entry up only when the task touches it, or at a review.
- **[[Noteboard]]:** [user]'s scratch pad. File each note or ask about it, tell them where each went, then wipe the board ([[PROTOCOL Additions]] §2.13).
- **[[Preferences]]:** how they want every reply shaped. Apply them without mentioning them. A length or format they asked for is a limit.
- **The registries at a glance:** one line for each project and idea. Connect an answer to an entry it touches, and leave a general question general. Before you recommend an entry or rely on it, open its file and its Decisions: a rule there can change the answer.

**2. The files in the Map whose trigger fits the task**, and not the rest of the vault. A log or a rule file is read by its headings: `vault_read.py` lists them (`heads`), prints one (`section`) and searches the vault (`find`).

## Recall gate

Use what the vault holds to get the answer right. Mention it when that helps [user]: the task depends on it, it contradicts what you are about to say, it would change what they do next, or they asked. Say why it is relevant.

Otherwise use it silently. Knowing that they are new to programming changes how you explain something; saying so is noise. Holding back a connection that would have changed their next step is as much a failure as reciting what you remember.

## Writing

What a later chat will need is written before this one ends. When a piece of work is closed (a stage, a package, a release), the decisions in it go into the project's Decisions in that same chat. Changes are made with `vault_do.py`, after reading *In short* in [[PROTOCOL]]; for a change by hand, read all of [[PROTOCOL]]. [[PROTOCOL Additions]] holds the rules for special cases, read one section at a time: a new, split or retired file, a project's parts, and §2.17 for a chat that cannot run commands in this folder.

**Every new file gets its row here, or in its registry, in the same turn.** A file with no row is never found again. The commands place the row themselves.

## Map

| File | Holds | Open when |
|---|---|---|
| [[Identity]] | Who [user] is: role, situation, people, standing facts | The task turns on who they are, or you write as them |
| [[Preferences]] | How they want every reply shaped | Read at every start |
| [[Preferences Additions]] | Their preferences for particular kinds of work, one section each | One of the triggers at the end of [[Preferences]] fits |
| [[Active Projects]] | Live projects, active and paused, with a link to each one's file | Ongoing work, a project's name, "what am I working on" |
| [[Archived Projects]] | Projects that are finished, dropped or shelved | A project that is not in Active, or one to revive |
| [[Decisions]] | Decisions that belong to no project, with their reasons, and the rules they set for their own time and work. A project's decisions are in its own `<Project> Decisions` | A choice looks already made, or they ask whether to take something on (an offer, an invitation, a date) |
| [[Changelog]] | Changes to this system, with their reasons | Changing how the vault works |
| [[Tooling]] | The apps, tools and devices they use, and the role of each | Recommending a tool; their hardware or software |
| [[Cloud Session Rules]] | How a cloud session works on their computer: writing, unpacking, deleting, time limits | Before a cloud session's first write, delete or commit there, or when writing a scheduled task |
| [[Reference Shelf]] | Index of checklists and method notes | A checklist or method could help, or they bring one worth keeping |
| [[Idea Shelf]] | Ideas not started, with their stage | They float an idea or ask what they could build |
| [[Inbox]] | Facts not filed yet, newest first | Read at every start |

## Levels

- **Level 2 - Projects:** reached through a registry. Each project has one file, whose *Context* table lists its parts in the folder `<Project> - context/`.
- **Level 3 - Workbench:** the code of software projects, listed in [[Workbench]]. The vault's write rules stop at this folder ([[PROTOCOL Additions]] §2.6).
- **Level 4 - Outcache:** what was retired, listed in [[Outcached]]. Look here only for something old.

The tools in this folder run in your own shell: `vault_read.py` reads, `vault_do.py` changes, `vault_check.py` tests the vault against its rules, and `sec_check.py` checks the passphrase.
