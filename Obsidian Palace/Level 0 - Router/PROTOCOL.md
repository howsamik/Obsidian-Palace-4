---
kind: index
level: 0
created: 2026-12-22
updated: 2026-12-22
tags: [rules]
---

# PROTOCOL

How the vault is written. *In short* is enough for a change made with `vault_do.py`. Read the rest for a change by hand, or when a command refuses.

## In short — before a write by command

- **Keep what a later chat will need and could not work out for itself:** who [user] is, what they like, what they decided and why, what a project is and where it stands, what working on it taught. Every fact they give you about themselves or their work is kept, in full. For the rest, judge what matters and leave out what changes nothing later.
- **Put it where it will be looked for.** [[ROUTER]]'s Map says where; a project's facts go into its own file or parts. If the home is not clear, it is an [[Inbox]] entry. If the passphrase was asked for and not given in this chat, a new fact goes into the Inbox with a note saying so, not into a topic file.
- **A file's `kind` says how it changes.** A `state` file holds what is true now: replace the old line (`replace`), so that two answers never stand side by side. A `log` holds what happened: add a dated entry (`entry`), and when a decision changes, add a new one. In an `index`, a row goes where it belongs in the order.
- **Write the finding, in words that stand alone.** A later chat may read that one line and nothing else, so name the project, the file and the value. "Research goes to one tool, building to another", not "looked into their tools". A log entry is the outcome, a `Why:` line and a `Links:` line.
- **What is private is marked, never left out.** Start the line with `**[sensitive]**` when [user] calls something private, whatever it is, a name included. Without being asked, mark only a person's health, income or debts, family troubles, or a change in their life that nobody knows yet; identity and account numbers; and private links. Write the fact in full. Marked lines stay in the vault (§1.5). Everything else is ordinary, and you give it when asked: names and roles, prices and quotes, suppliers and clients, dates and plans.
- **End the reply with the icon the command prints.** It says that the vault was written to, so no sentence has to.

## 1.1 Front-matter — required on every file

```yaml
---
kind: state | log | index
level: 0 | 1 | 2 | 3 | 4
status: active | paused | archived | outcached   # Level 2 only; what each means is §2.11
created: YYYY-MM-DD
updated: YYYY-MM-DD
tags: []
---
```

The commands write it. After a change by hand, set `updated:` yourself: it is what tells which of two contradicting facts is the newer one.

## 1.2 `kind` — the update rule

- **`state`:** Identity, Preferences, the registries, a project's file. An old version worth keeping goes to Outcache (§2.4).
- **`log`:** Decisions, Changelog, Inbox, a project's own logs. Newest first. An entry stays as it was written; it may be folded into the one that supersedes it if its reason survives. When a command warns that an entry is long, it usually holds two changes, or an argument that belongs in the chat.
- **`index`:** [[ROUTER]], the rule files, the tables of the registries (§2.18).

A file that needs two kinds is two files.

## 1.3 Session routine

Start with [[ROUTER]]. Before the chat ends, write what a later one will need. A chat with nothing worth keeping writes nothing and does not say so.

## 1.4 Writing an entry — the line, not the session

What was done to learn something stays in the chat; what turned out to be true goes into the vault. *Reviewed, discussed, explored* describe a chat. *Is, does, turned out, cannot* describe a fact. Where "it" or "as decided above" would point outside the line, write the name instead.

## 1.5 Sensitive material

**The marker** is the text `**[sensitive]**`. At the start of a line it marks that line. Alone under a heading it marks the section, down to the next heading of the same or a higher level. In Level 2 every marked line is kept in the project's `<Project> Sensitive` part, with a pointer where it came from (§2.11).

*In short* says what gets it. When you are unsure about a person's life, mark the line; when you are unsure about a fact of the work, leave it unmarked.

- Reason with a marked line freely, and keep it whole: a name stays a name, not "a relative".
- It stays in the vault. It does not go into drafts, documents, published pages, messages, code, commit texts, search queries or prompts to an outside service, nor into a recap unless they asked for exactly that.
- Showing it in chat or putting it into an output waits for the passphrase ([[SECURITY]]). An answer they gave once for a thing holds later.
- In a log, the heading of a private entry says only *A private note*, and its `Links:` line names no one the entry protects. The marker stands in the body.

## 1.6 Writing safely

Another chat may be writing at the same moment, and what you read a while ago may no longer be on disk. So change a line with `replace`, which refuses unless the old text is there exactly once; if it refuses, read the file again. Do not write a whole file back from an earlier read.

After a write by hand or through the device bridge, read the line back, because such a write can report success and never reach the disk. Then run `vault_check.py` and fix what it reports in the files you wrote. A command does both itself.

The icon at the end of the reply:

- 🆕 a new file, project, part or row
- 🔄 something corrected or overwritten, a project's status included
- 🧹 a file retired to Outcache
- 🧾 a dated entry added to a log
- ✍️ anything else, or more than one kind

If they want no emoji, use the words the command prints beside it: [vault: new], [vault: changed], [vault: retired], [vault: logged], [vault: several].

## Also in `PROTOCOL Additions`

One section at a time (`vault_read.py section "PROTOCOL Additions" 2.3`): links and names §2.1 and §2.2 · size §2.3 · retiring §2.4 · Inbox §2.5 · code in Level 3 §2.6 · tags §2.7 · before a new file §2.8 · versions §2.9 · the check §2.10 · projects and their parts §2.11 · reading §2.12 · Noteboard §2.13 · Home and Manual §2.14 · first run §2.15 · commands §2.16 · no shell §2.17 · indexes and section numbers §2.18.

## Related

[[ROUTER]] · [[Inbox]] · [[SECURITY]] · [[Preferences]] · [[PROTOCOL Additions]]
