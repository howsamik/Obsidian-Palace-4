#!/usr/bin/env python3
"""Vault check for Claude Prime | Obsidian Palace.

Tests the vault against its own rules and prints one line per problem, or OK.
It only reads. What it tests and when it is run: PROTOCOL Additions, section 2.10.
Run from anywhere:  python3 "Level 0 - Router/vault_check.py"
A rule that changes in PROTOCOL or PROTOCOL Additions changes here in the same turn.
"""
import datetime, glob, os, re, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(ROOT)

CAP = {1: 16000, 2: 32000}   # state files, in characters (2.3)
INBOX_MAX = 15               # entries before a flush is due (2.5)
STALE_DAYS = 21              # an active project's Status older than this is flagged (2.11)
QUIET_DAYS = 30              # an active project with no change for longer than this is to be paused (2.11)
BEHIND_DAYS = 21             # a project that changed this long after its newest decision is flagged (2.11)
FOLDER = {0: "Level 0 - Router", 1: "Level 1 - Topics", 2: "Level 2 - Projects",
          3: "Level 3 - Workbench", 4: "Level 4 - Outcache"}
SUFFIX = " - context"        # a project's folder of parts (2.11)
KINDS = {"state", "log", "index"}
STATUSES = {"active", "paused", "archived", "outcached"}
NO_RELATED = {"ROUTER"}      # the map itself: the whole file is its links
MARK = "**[sensitive]**"
BOARD = "Noteboard.md"       # the user writes in it by hand; what is under its last heading is not checked (2.13)

problems = []
def bad(path, text):
    problems.append(f"{path}: {text}")
def name(path):
    return os.path.basename(path)[:-3]
def files(*pattern):
    return sorted(p.replace(os.sep, "/") for p in glob.glob(os.path.join(*pattern)))

# Which files are read. Level 3 and 4 give only their top-level notes:
# they are link targets, and their two index files are checked like the rest.
core = {}                    # path -> level, checked in full
for p in files("*.md"):      # the vault's root: The Operator and the user's own pages (2.13, 2.14)
    core[p] = 0
for lvl in (0, 1, 2):
    for p in files(FOLDER[lvl], "*.md"):
        core[p] = lvl
projects = {name(p): p for p, lvl in core.items() if lvl == 2}
parts = {}                   # part path -> its project's name
for d in files(FOLDER[2], "*" + SUFFIX):
    owner = os.path.basename(d)[:-len(SUFFIX)]
    if owner not in projects:
        bad(d, "a context folder with no project file of that name beside it")
    for p in files(d, "*.md"):
        core[p] = 2
        parts[p] = owner
for p, lvl in ((FOLDER[3] + "/Workbench.md", 3), (FOLDER[4] + "/Outcached.md", 4)):
    if os.path.exists(p):
        core[p] = lvl
targets = list(core) + [p for lvl in (3, 4) for p in files(FOLDER[lvl], "*.md") if p not in core]

for must in ("The Operator.md", "Level 0 - Router/ROUTER.md", "Level 0 - Router/PROTOCOL.md",
             "Level 0 - Router/PROTOCOL Additions.md", "Level 0 - Router/SECURITY.md",
             "Level 1 - Topics/Inbox.md", "Level 1 - Topics/Changelog.md", "Level 1 - Topics/Decisions.md", BOARD):
    if not os.path.exists(must):
        bad(must, "this file is missing")

# 2.1: filenames are unique across vault files
seen = {}
for p in targets:
    seen.setdefault(name(p).lower(), []).append(p)
for n, ps in seen.items():
    if len(ps) > 1:
        bad(ps[0], "same filename as " + ", ".join(ps[1:]))
known = set(seen)

text, meta, body_links, anchors = {}, {}, {}, []
def strip_code(s):
    s = re.sub(r"(?ms)^```.*?^```[ \t]*$", "", s)
    return re.sub(r"`[^`\n]*`", "", s)

today = datetime.date.today()
touched = []                 # changed on disk later than updated: says
for p, lvl in core.items():
    s = open(p, encoding="utf-8").read()
    if p == BOARD:
        cut = re.split(r"(?m)^## Write here[ \t]*$", s)
        if len(cut) != 2:
            bad(p, "its Write here heading is missing or doubled: restore the head (2.13)")
        s = cut[0]
    text[p] = s
    # 1.1: front-matter
    m = re.match(r"---\r?\n(.*?)\r?\n---\r?\n", s, re.S)
    fm = dict(re.findall(r"(?m)^(\w+):[ \t]*(.*?)[ \t]*$", m.group(1))) if m else {}
    meta[p] = fm
    if not m:
        bad(p, "no front-matter")
    else:
        for key in ("kind", "level", "created", "updated", "tags"):
            if key not in fm:
                bad(p, f"front-matter has no {key}:")
        if "kind" in fm and fm["kind"] not in KINDS:
            bad(p, f"kind: {fm['kind']} is not state, log or index")
        if "level" in fm and fm["level"] != str(lvl):
            bad(p, f"level: {fm['level']} but the file is in Level {lvl}")
        if lvl == 2 and fm.get("status") not in STATUSES:
            bad(p, "a Level 2 file needs status: active, paused, archived or outcached")
        dates = {}
        for key in ("created", "updated"):
            if key in fm:
                try:
                    dates[key] = datetime.date.fromisoformat(fm[key])
                except ValueError:
                    bad(p, f"{key}: {fm[key]} is not a YYYY-MM-DD date")
        if len(dates) == 2 and dates["updated"] < dates["created"]:
            bad(p, "updated: is earlier than created:")
        if "updated" in dates:
            if dates["updated"] > today + datetime.timedelta(days=1):
                bad(p, f"updated: {fm['updated']} is in the future")
            changed = datetime.date.fromtimestamp(os.path.getmtime(p))
            if p != BOARD and changed > dates["updated"] + datetime.timedelta(days=1):
                touched.append((p, f"changed on {changed} but updated: says {fm['updated']}"))
    # 2.1: links
    plain = strip_code(s)
    found = []
    for raw in re.findall(r"\[\[([^\]]+)\]\]", plain):
        t = raw.split("|")[0].split("#")[0].strip()
        if "#" in raw.split("|")[0]:
            anchors.append((p, t, raw.split("|")[0].split("#", 1)[1].strip()))
        if t and t not in found:
            found.append(t)
    body_links[p] = found
    for t in found:
        if t.lower() not in known:
            bad(p, f"link to [[{t}]], which is not a vault file")
    if not found:
        bad(p, "no [[wikilink]] in the file")
    if name(p) not in NO_RELATED and not re.search(r"(?m)^## Related[ \t]*$", s):
        bad(p, "no ## Related section")
    # 2.3: size of state files
    if fm.get("kind") == "state" and lvl in CAP and len(s) > CAP[lvl]:
        bad(p, f"{len(s):,} characters, over the cap of {CAP[lvl]:,} for a Level {lvl} state file: split it (2.3)")
    # 2.11: in Level 2 a marked line lives in the project's Sensitive part
    if lvl == 2 and MARK in plain and not (p in parts and name(p) == parts[p] + " Sensitive"):
        bad(p, "a line marked sensitive outside the project's Sensitive part (2.11)")

# When a third of the vault looks changed at once, it was copied, unzipped or cloned: the dates on disk are the copy's, and say nothing.
if len(touched) * 3 <= len(core):
    for p, said in touched:
        bad(p, said)

# a heading named by a link or an embed must exist (2.14)
by_name = {name(q).lower(): q for q in core}
for p, t, h in anchors:
    q = by_name.get(t.lower())
    if q and h and not re.search(r"(?mi)^#{1,6} +" + re.escape(h) + r"[ \t]*$", text[q]):
        bad(p, f"points at the heading '{h}' in [[{t}]], which is not there")

def last_change(project, files):
    """The newest day on which a project's notes were updated or its workbench folder changed (2.11)."""
    days = []
    for q in files:
        m = re.search(r"(?m)^updated:[ \t]*(\d{4}-\d\d-\d\d)", open(q, encoding="utf-8").read())
        if m:
            days.append(datetime.date.fromisoformat(m.group(1)))
    wb = "Level 3 - Workbench"
    index = os.path.join(wb, "Workbench.md")
    if os.path.exists(index):
        for folder in re.findall(r"(?m)^\| `([^`]+)` \|.*\[\[" + re.escape(project) + r"\]\]", open(index, encoding="utf-8").read()):
            base = os.path.join(wb, folder)
            if not os.path.isdir(base):
                continue
            marks = [base] + [os.path.join(base, ".git", x) for x in ("HEAD", "index", os.path.join("logs", "HEAD"))]
            marks += [os.path.join(base, x) for x in os.listdir(base)]
            for mk in marks:
                if os.path.exists(mk):
                    days.append(datetime.date.fromtimestamp(os.path.getmtime(mk)))
    return max(days) if days else None

def decisions_behind(project, files):
    """The newest day in a project's Decisions, when the project went on changing long after it; else None (2.11).
    The log's updated: counts too: it is set to today when someone looked and nothing was missing."""
    p = f"Level 2 - Projects/{project} - context/{project} Decisions.md"
    if not os.path.exists(p):
        return None
    s = open(p, encoding="utf-8").read()
    days = re.findall(r"(?m)^### (\d{4}-\d\d-\d\d)", s) + re.findall(r"(?m)^updated:[ \t]*(\d{4}-\d\d-\d\d)", s)[:1]
    newest, seen = max(map(datetime.date.fromisoformat, days), default=None), last_change(project, files)
    return newest if newest and seen and (seen - newest).days > BEHIND_DAYS else None

def linked_from(paths):
    return {t.lower() for p in paths for t in body_links.get(p, [])}

# every file is listed where it is found from (ROUTER's first maintenance rule; 2.11)
router = "Level 0 - Router/ROUTER.md"
shelf = "Level 1 - Topics/Reference Shelf.md"
listed_01 = linked_from([router, shelf])
registries = [p for p, lvl in core.items() if lvl == 1 and "registry" in meta[p].get("tags", "")]
listed_2 = linked_from(registries)
for p, lvl in core.items():
    n = name(p)
    if lvl in (0, 1) and n != "ROUTER" and n.lower() not in listed_01:
        bad(p, "not listed in ROUTER or Reference Shelf")
    if lvl == 2 and p in parts:
        owner = projects.get(parts[p])
        if owner:
            if n not in body_links[owner]:
                bad(p, f"no row in the Context table of {parts[p]}")
            if parts[p] not in body_links[p]:
                bad(p, f"no link up to [[{parts[p]}]]")
    elif lvl == 2:
        if n.lower() not in listed_2:
            bad(p, "not listed in a registry")
        if not os.path.isdir(os.path.join(FOLDER[2], n + SUFFIX)):
            bad(p, f"no folder '{n}{SUFFIX}' beside it (2.11)")
        elif f"{FOLDER[2]}/{n}{SUFFIX}/{n} Decisions.md" not in core:
            bad(p, f"no '{n} Decisions' in its context folder (2.11)")
        if not re.search(r"(?m)^## Context[ \t]*$", text[p]):
            bad(p, "no ## Context table (2.11)")
        if meta[p].get("status") == "active":
            st = re.search(r"(?ms)^## Status[ \t]*\n(.*?)(?=^## |\Z)", text[p])
            day = re.search(r"As of (\d{4}-\d\d-\d\d)", st.group(1)) if st else None
            if not st:
                bad(p, "an active project with no ## Status section (2.11)")
            elif not day:
                bad(p, "its Status carries no 'As of YYYY-MM-DD' date (2.11)")
            else:
                age = (today - datetime.date.fromisoformat(day.group(1))).days
                if age > STALE_DAYS:
                    bad(p, f"its Status is {age} days old (as of {day.group(1)}): refresh it, or ask (2.11)")
            own = [p] + [q for q in parts if parts[q] == n]
            newest = decisions_behind(n, own)
            if newest:
                bad(p, f"it changed on {last_change(n, own)}, but its Decisions stop at {newest}: add what was decided since, or ask (2.11)")
            seen_last = last_change(n, own)
            if seen_last and (today - seen_last).days > QUIET_DAYS:
                bad(p, f'quiet for {(today - seen_last).days} days (last change {seen_last}): pause it with vault_do.py pause "{n}" and say so (2.11)')

# 2.5: the Inbox
inbox = "Level 1 - Topics/Inbox.md"
if inbox in text:
    n = len(re.findall(r"(?m)^### ", text[inbox]))
    if n > INBOX_MAX:
        bad(inbox, f"{n} entries, a flush is due at about {INBOX_MAX} (2.5)")

# section numbers that are cited must exist
sections = set()
for p in ("Level 0 - Router/PROTOCOL.md", "Level 0 - Router/PROTOCOL Additions.md"):
    sections |= set(re.findall(r"(?m)^## (\d\.\d+)\b", text.get(p, "")))
for p, s in text.items():
    for i, line in enumerate(s.split("\n"), 1):
        for num in re.findall(r"PROTOCOL(?: Additions)?(?:\]\])?`?\s+§\s?(\d+(?:\.\d+)?)(?!\.?\d)", line):
            if num not in sections:
                bad(p, f"line {i} cites PROTOCOL §{num}, which does not exist")

# SECURITY's check value and the version field (2.9)
sec = text.get("Level 0 - Router/SECURITY.md", "")
if sec and (len(re.findall(r"(?m)^salt=[0-9a-f]{16,}\s*$", sec)) != 1 or len(re.findall(r"(?m)^hash=[0-9a-f]{64}\s*$", sec)) != 1):
    bad("Level 0 - Router/SECURITY.md", "the check value is not one salt= line and one hash= line")
script, named = "Level 0 - Router/sec_check.py", re.findall(r"(?m)^script=([0-9a-f]{64})\s*$", sec)
if sec and not os.path.exists(script):
    bad(script, "the passphrase script is missing")
elif sec:
    import hashlib
    body = open(script, encoding="utf-8").read().replace("\r\n", "\n")
    if len(named) != 1 or hashlib.sha256(body.encode("utf-8")).hexdigest() != named[0]:
        bad(script, "it is not the script that SECURITY's script= line names: it was changed, or the line is missing")
if router in meta and not re.fullmatch(r"\d+", meta[router].get("version", "")):
    bad(router, "front-matter has no version: number (2.9)")

for line in sorted(problems):
    print(line)
print(f"{len(problems)} problem(s) in {len(core)} files" if problems else f"OK: {len(core)} files checked")
sys.exit(1 if problems else 0)
