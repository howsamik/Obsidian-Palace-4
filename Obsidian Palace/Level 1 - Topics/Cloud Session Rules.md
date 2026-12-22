---
kind: state
level: 1
created: 2026-12-22
updated: 2026-12-22
tags: [reference]
---

# Cloud Session Rules

What a cloud session has to know to work on [user]'s computer. A cloud session is Claude in chat running on Anthropic's machines; the device bridge is the link that gives it a shell and file access in the folders [user] connected through the Claude desktop app. One rule a line. These were learned the hard way in the vault this system grew in; check them against how the tools behave today, and rewrite a line that no longer holds. How [user] wants deletes handled is in [[Preferences Additions]]; which tools they use is in [[Tooling]].

`state` file: a rule that changes is rewritten in place, and a new lesson with a clear rule in it becomes a line here. See [[PROTOCOL]] §1.2.

## Before the first step

- **The vault is reachable only while the desktop app is open** on the computer that holds it, with the folder connected to the chat.
- **A session started by a scheduled task may have no folder connected.** A scheduled prompt that needs the vault names the folder's path and makes the request for access to it its first step.
- **An earlier run of the same request may have left its work on disk.** When [user] edits a message and sends it again, the files the first run wrote stay. Before building something, look whether it exists and when it was written.
- **On Windows a renamed or moved folder has to be connected again.** The session loses the folder until it is connected from its new location, the delete permission is asked for again, and every other chat that uses the folder has to connect it again too.

## Writing files

- **The device shell writes straight to the disk.** Change a file there with a short script that opens it, and read the result back before calling it done.
- **A staged file committed again can arrive as its older copy.** Give every staged version a file name never used before, and check each write by its checksum on the device.
- **An image's checksum can change on the way**, because metadata about where the picture came from is added. Compare the decoded pixels; text files arrive byte for byte.
- **A file many folders deep may not be stageable.** Pack such files with `tar` first.
- **Unpacking over existing files needs `tar xzf … --overwrite`** while the shell may not delete.
- **Nothing temporary goes into the vault.** Keep scratch files and checksum lists outside the connected folder; a stray file in the vault waits for a delete.

## Deleting

- **The delete permission is asked for once per session, and again after the desktop app restarts.** Ask before the first delete or git commit, not after it: a commit made without the permission leaves lock files behind.

## Limits

- **One shell call ends after about two minutes.** A search through all of `Level 3 - Workbench/` may not finish in that time: search Levels 0 to 2, or one project's folder.
- **A long cloud session can lose its scratch folder.** Keep what a long build depends on in the session's output folder, or a script there that recreates it.

## Related

[[ROUTER]] · [[Tooling]] · [[Preferences]] · [[Inbox]] · [[PROTOCOL]]
