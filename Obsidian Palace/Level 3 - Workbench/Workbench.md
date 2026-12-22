---
kind: index
level: 3
created: 2026-12-22
updated: 2026-12-22
tags: [code]
---

# Workbench

Index for Level 3. This layer holds the live working copy of each code project the Operator is building — one folder per project. Level 2 describes a project; Level 3 is the project.

The copy here is the active one: what Claude Code edits, and what Claude chat reads when supervising a build. Nothing here is retired to Level 4 — recovery for code is the Operator's own backup copy of the project, kept outside the vault, or the project's version history. The one exception is a project scrapped right after creation and never built on, which has no backup: it goes to Outcache. See [[PROTOCOL Additions]] §2.6.

**A folder's name here is a live path.** Renaming a project folder breaks every reference to it until this row and the Level 2 file are updated in the same turn.

**The vault's write rules do not apply to the folders listed below.** No front-matter, no wikilinks, no Title Case, and deleting a file is normal. See [[PROTOCOL Additions]] §2.6. This file is the one vault note in the layer.

## Projects

| Folder | Project | Level 2 detail |
|---|---|---|
| _(empty)_ | | |

A folder gets its row the same turn it arrives. An unlisted folder is an invisible folder — the same failure [[ROUTER]] guards against at Level 0.

## Related

[[PROTOCOL]] · [[ROUTER]] · [[Active Projects]]
