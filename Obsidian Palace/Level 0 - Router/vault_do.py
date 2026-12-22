#!/usr/bin/env python3
"""Change the vault by command. Claude Prime | Obsidian Palace; the rule is PROTOCOL Additions, section 2.16.

Each command does every step its rule asks for in one go, then runs the vault check
and prints the icon the reply ends with (PROTOCOL, section 1.6).

  new-note "<Name>" <state|log|index> <tag> "<holds>" "<open when>" [--shelf "<group heading>"]
                                          a new topic file in Level 1, with its row in ROUTER or on the Reference Shelf
  new-project "<Name>" "<what it is, in one line>"
  new-part "<Project>" "<Part>" ["<holds>" "<open when>"]     Decisions, Notes, History and Sensitive need no texts
  archive-project "<Name>" "<why it is archived>"
  pause "<Name>" ["<why>"]                a project nobody is working on; its place and its files stay
  resume "<Name>"                         a paused project that is worked on again
  entry "<Log note>" "<title>"            the entry's lines on standard input
  replace "<Note>"                        old text, a line of =====, new text, on standard input
  move-entry "Inbox" "<Log note>" <words in the entry's heading>
  drop-entry "Inbox" <words in the entry's heading>       after its content was written into a state file
  retire "<Note>" "<reason>"
  wipe-noteboard

Options: --date YYYY-MM-DD (today, when the shell's clock is a day off; default: the shell's today)
         --entry-date YYYY-MM-DD (entry only: a back-dated entry; it is filed in date order)
         --after-pass (needed to touch SECURITY, after the passphrase check)
A note is named as in a [[link]]: the file's name without its folder and without .md.
"""
import datetime, glob, os, re, subprocess, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(ROOT)
try:
    sys.stdout.reconfigure(encoding="utf-8")
except Exception:
    pass

L0, L1, L2, L4 = "Level 0 - Router", "Level 1 - Topics", "Level 2 - Projects", "Level 4 - Outcache"
SUFFIX = " - context"
CORE = {"ROUTER", "PROTOCOL", "PROTOCOL Additions", "SECURITY", "The Operator", "Inbox", "Changelog", "Decisions",
        "Home", "Manual", "Noteboard", "Active Projects", "Archived Projects", "Outcached", "Workbench"}
FIXED = {   # the four parts with fixed names (2.11): kind, intro, holds, open when
 "Decisions": ("log", "reasoning", "Log of the decisions about [[{p}]] that carry weight, and the reason behind each. Newest first, append-only. A part of that project (`PROTOCOL Additions` §2.11); the entry rules are `PROTOCOL` §1.2's.",
               "Every decision about {p}, with its reason", "A choice about {p} looks already made, or one is about to be reopened; a new decision to record"),
 "Notes": ("log", "build", "What working on [[{p}]] taught: a mistake not to repeat, a check that caught something, a quirk of its tools or its material. Newest first, append-only. A part of that project (`PROTOCOL Additions` §2.11); an [[Inbox]] entry about this project alone is flushed here unchanged.",
           "What working on {p} taught: mistakes not to repeat, checks that caught something, quirks of its tools", "Before a working session on {p}"),
 "History": ("log", "build", "What was built and changed in [[{p}]], and when. Newest first, append-only. The project's own file says only what is true now. A part of that project (`PROTOCOL Additions` §2.11).",
             "What was built and changed in {p}, and when", "Digging for when or why something was done, or recording a finished stage. Starting work does not need it"),
 "Sensitive": ("state", "build", "Every line of [[{p}]] marked `**[sensitive]**`, under the heading of the section it came from; a pointer stands in its place there. Handled under `PROTOCOL` §1.5 and gated by `SECURITY`: read it and reason with it, never let it leave the vault. A part of that project (`PROTOCOL Additions` §2.11).",
               "The lines of {p} marked sensitive", "The task cannot be done without one of those lines"),
}

def stop(msg):
    print("NOT DONE:", msg)
    sys.exit(2)
def paths():
    pats = ["*.md", f"{L0}/*.md", f"{L1}/*.md", f"{L2}/*.md", f"{L2}/*/*.md", "Level 3 - Workbench/Workbench.md", f"{L4}/*.md"]
    return sorted(p.replace(os.sep, "/") for pat in pats for p in glob.glob(pat))
def name(p):
    return os.path.basename(p)[:-3]
def find(note, must=True):
    hit = [p for p in paths() if name(p).lower() == note.lower()]
    if not hit and must:
        stop(f'no note named "{note}"')
    return hit[0] if hit else None
def rd(p):
    return open(p, encoding="utf-8", newline="").read().replace("\r\n", "\n")
def wr(p, s):
    os.makedirs(os.path.dirname(p) or ".", exist_ok=True)
    open(p, "w", encoding="utf-8", newline="\n").write(s)
    touched.append(p)
def meta(s):
    m = re.match(r"---\n(.*?)\n---\n", s, re.S)
    return dict(re.findall(r"(?m)^(\w+):[ \t]*(.*?)[ \t]*$", m.group(1))) if m else {}
def bump(s):
    return re.sub(r"(?m)^updated:.*$", "updated: " + DAY, s, count=1)
def front(kind, tags, status="active"):
    return f"---\nkind: {kind}\nlevel: 2\nstatus: {status}\ncreated: {DAY}\nupdated: {DAY}\ntags: [{tags}]\n---\n\n"
def good_name(n):
    if not n.strip() or re.search(r'[\\/:*?"<>|#\[\]^]', n):
        stop(f'"{n}" cannot be a file name or a link')
def add_row(s, section, row):
    """Put a table row at the end of the first table under a heading; an _(empty)_ row gives way."""
    m = re.search(r"(?m)^" + re.escape(section) + r"[ \t]*$", s)
    start = m.end() if m else 0
    lines = s.split("\n")
    pos = s[:start].count("\n")
    rows = []
    for i in range(pos, len(lines)):
        if lines[i].startswith("|"):
            rows.append(i)
        elif rows:
            break
    if not rows:
        stop(f"no table found under {section or 'the top'}")
    if "_(empty)_" in lines[rows[-1]]:
        lines[rows[-1]] = row
    else:
        lines.insert(rows[-1] + 1, row)
    return "\n".join(lines)
def add_related(s, link):
    lines = s.rstrip("\n").split("\n")
    if "## Related" in lines and f"[[{link}]]" not in lines[-1]:
        lines[-1] = lines[-1] + f" · [[{link}]]"
    return "\n".join(lines) + "\n"
def entries(s):
    """Split a log into head, entries and tail (from ## Related on)."""
    tail_at = s.rfind("\n## Related")
    body, tail = (s[:tail_at + 1], s[tail_at + 1:]) if tail_at >= 0 else (s, "")
    first = re.search(r"(?m)^### ", body)
    head = body[:first.start()] if first else body
    es = [e.rstrip("\n") for e in re.split(r"(?m)^(?=### )", body[len(head):]) if e.strip()]
    return head.rstrip("\n") + "\n\n", es, tail
def join(head, es, tail):
    return head + "".join(e + "\n\n" for e in es) + tail

def new_note(n, kind, tag, holds, when):
    good_name(n)
    if kind not in ("state", "log", "index"):
        stop("the kind is state, log or index")
    if find(n, must=False):
        stop(f'a note named "{n}" already exists; filenames are unique across the vault')
    row = f"| [[{n}]] | {holds.rstrip('.')} | {when.rstrip('.')} |"
    if SHELF is not None:
        idx = find("Reference Shelf"); t = rd(idx)
        head = [l for l in t.split("\n") if l.startswith("## ") and SHELF.lower() in l.lower()]
        if len(head) != 1:
            stop(f'{len(head)} headings on the Reference Shelf match "{SHELF}", not one')
        t = add_row(t, head[0], row); up = "Reference Shelf"
    else:
        idx = find("ROUTER"); t = rd(idx); lines = t.split("\n")
        at = [i for i, l in enumerate(lines) if l.startswith("| [[Inbox]] |")]
        if not at:
            stop("ROUTER's Map has no Inbox row to put the new row above")
        lines.insert(at[0], row); t = "\n".join(lines); up = "ROUTER"
    rule = {"state": "`state` file: rewrite lines in place. See `PROTOCOL` §1.2.\n\n", "log": "`log` file: entries are only added, newest first. See `PROTOCOL` §1.2.\n\n---\n\n", "index": "`index` file: a row goes where it belongs in the order. See `PROTOCOL` §1.2.\n\n"}[kind]
    wr(f"{L1}/{n}.md", f"---\nkind: {kind}\nlevel: 1\ncreated: {DAY}\nupdated: {DAY}\ntags: [{tag}]\n---\n\n# {n}\n\n{holds.rstrip('.')}.\n\n{rule}## Related\n\n[[{up}]]\n")
    wr(idx, bump(add_related(t, n) if up == "Reference Shelf" else t))
    print(f'Note "{n}" exists in Level 1 and has its row in {up}' + (", above the Inbox's row: move it if it belongs higher." if up == "ROUTER" else "."))
    print("Still yours to write: its content. Was a new file needed at all? PROTOCOL Additions §2.8 comes before this command.")

def new_project(n, line):
    good_name(n)
    if find(n, must=False):
        stop(f'a note named "{n}" already exists; filenames are unique across the vault')
    line = line.rstrip()
    if line and line[-1] not in ".!?":
        line += "."
    wr(f"{L2}/{n}.md", front("state", "build") + f"# {n}\n\n{line} Registered in [[Active Projects]].\n\n`state` file: rewrite lines as the project changes. See `PROTOCOL` §1.2.\n\n"
       f"## Status\n\n**As of {DAY}:** just registered; nothing is recorded yet.\n\n## Open work\n\n1. _(nothing recorded yet)_\n\n"
       f"## Context\n\nThe parts of this project, in `{n}{SUFFIX}/`. Open a part only when its trigger matches.\n\n| File | Holds | Open when |\n|---|---|---|\n\n## Related\n\n[[Active Projects]]\n")
    touched.pop()
    s = rd(f"{L2}/{n}.md").replace("|---|---|---|\n", "|---|---|---|\n| _(empty)_ | | |\n")
    wr(f"{L2}/{n}.md", s)
    new_part(n, "Decisions")
    ap = find("Active Projects"); s = rd(ap)
    s = add_related(add_row(s, "", f"| [[{n}]] | Active | {line.rstrip('.')} | [[{n}]] |"), n)
    wr(ap, bump(s))
    home = find("Home", must=False)
    if home:
        s = rd(home)
        s = re.sub(r"(?m)^_\(No projects yet\..*\n\n", "", s)
        block = f"## [[{n}]]\n\n![[{n}#Status]]\n\n![[{n}#Open work]]\n\n"
        s = s.replace("\n## Related", "\n" + block + "## Related", 1) if "\n## Related" in s else s + "\n" + block
        wr(home, bump(s))
    print(f'Project "{n}" is registered: its file, its folder with a Decisions log, its row in Active Projects, its block on Home.')
    print("Still yours to write: more of what it is, the Status as it stands, and the Open work.")

def new_part(project, part, holds=None, when=None):
    pf = f"{L2}/{project}.md"
    if not os.path.exists(pf):
        stop(f'"{project}" is not a project in Level 2')
    ps = rd(pf); status = meta(ps).get("status", "active")
    if part in FIXED:
        kind, tags, intro, h, w = FIXED[part]
        intro, holds, when = intro.format(p=project), holds or h.format(p=project), when or w.format(p=project)
    else:
        if not (holds and when):
            stop("a part needs two texts: what it holds, and when to open it")
        kind, tags = "state", "build"
        intro = f"{holds.rstrip('.')}. A part of [[{project}]] (`PROTOCOL Additions` §2.11)."
    full = f"{project} {part}"; good_name(full)
    if find(full, must=False):
        stop(f'a note named "{full}" already exists')
    note = "" if kind == "log" else "`state` file: rewrite lines in place. See `PROTOCOL` §1.2.\n\n"
    divider = "---\n\n" if kind == "log" else ""
    wr(f"{L2}/{project}{SUFFIX}/{full}.md", front(kind, tags, status) + f"# {full}\n\n{intro}\n\n{note}{divider}## Related\n\n[[{project}]]\n")
    ps = rd(pf)
    if "## Context" not in ps:
        stop(f'"{project}" has no ## Context table to list the part in')
    wr(pf, bump(add_row(ps, "## Context", f"| [[{full}]] | {holds} | {when} |")))
    print(f'Part "{full}" exists and has its row in the Context table of {project}.')
    if part not in FIXED or part != "Decisions":
        woke(pf)

def owner(path):
    """The project a Level 2 file belongs to, or None."""
    path = path.replace(os.sep, "/")
    if not path.startswith(L2 + "/"):
        return None
    rest = path[len(L2) + 1:]
    return rest.split("/")[0][:-len(SUFFIX)] if "/" in rest else rest[:-3]
def set_state(n, state, line):
    pf = f"{L2}/{n}.md"
    if not os.path.exists(pf):
        stop(f'"{n}" is not a project in Level 2')
    was = meta(rd(pf)).get("status")
    if was == state:
        stop(f'"{n}" is already {state}')
    if was not in ("active", "paused"):
        stop(f'"{n}" is {was}; only an active or a paused project changes this way')
    for p in [pf] + sorted(glob.glob(f"{L2}/{n}{SUFFIX}/*.md")):
        p = p.replace(os.sep, "/")
        t = bump(re.sub(r"(?m)^status:.*$", "status: " + state, rd(p), count=1))
        if p == pf:
            m = re.search(r"(?m)^\*\*As of \d{4}-\d\d-\d\d:\*\* *(.*)$", t)
            if m:
                before = re.sub(r"^(paused[^.]*\.|active again[^.]*\.) *(The last state on record: *)?", "", m.group(1))
                t = t.replace(m.group(0), f"**As of {DAY}:** {line} The last state on record: {before}", 1)
            elif "## Status" in t:
                t = t.replace("## Status\n\n", f"## Status\n\n**As of {DAY}:** {line}\n\n", 1)
        wr(p, t)
    ap = find("Active Projects"); t = rd(ap)
    a, b = (f"| [[{n}]] | Active |", f"| [[{n}]] | Paused |") if state == "paused" else (f"| [[{n}]] | Paused |", f"| [[{n}]] | Active |")
    if a in t:
        wr(ap, bump(t.replace(a, b, 1)))
def pause(n, why=None):
    set_state(n, "paused", f"paused ({why.rstrip('.')})." if why else "paused.")
    print(f'Project "{n}" is paused: status set in its file and parts and marked in its registry row. Its files and its place stay. Tell the Operator in one line.')
def resume(n):
    set_state(n, "active", "active again.")
    print(f'Project "{n}" is active again. Its Status still tells the last state on record: rewrite it once the new state is known.')
def woke(path):
    """An entry or a new part in a paused project means it is being worked on again."""
    n = owner(path)
    global WOKE
    if n and os.path.exists(f"{L2}/{n}.md") and meta(rd(f"{L2}/{n}.md")).get("status") == "paused":
        resume(n); WOKE = True

def archive_project(n, why):
    pf = f"{L2}/{n}.md"
    if not os.path.exists(pf):
        stop(f'"{n}" is not a project in Level 2')
    for p in [pf] + sorted(glob.glob(f"{L2}/{n}{SUFFIX}/*.md")):
        p = p.replace(os.sep, "/")
        wr(p, bump(re.sub(r"(?m)^status:.*$", "status: archived", rd(p), count=1)))
    ap = find("Active Projects"); s = rd(ap); row = [l for l in s.split("\n") if l.startswith(f"| [[{n}]] |")]
    what = row[0].split("|")[3].strip() if row else ""
    if row:
        s = s.replace(row[0] + "\n", "")
        wr(ap, bump(s))
    ar = find("Archived Projects"); s = rd(ar)
    cols = [l for l in s.split("\n") if l.startswith("| Project")][0].count("|") - 1
    cells = [f"[[{n}]]", what, why, DAY, f"[[{n}]]"][:cols]
    wr(ar, bump(add_related(add_row(s, "", "| " + " | ".join(cells) + " |"), n)))
    home = find("Home", must=False)
    if home:
        s = rd(home)
        s2 = re.sub(r"(?ms)^## \[\[" + re.escape(n) + r"\]\].*?(?=^## )", "", s, count=1)
        if s2 != s:
            wr(home, bump(s2))
    print(f'Project "{n}" is archived: status set in its file and parts, row moved to Archived Projects, block taken off Home. Its files stay where they are.')

def entry(log, title):
    p = find(log); s = rd(p)
    if meta(s).get("kind") != "log":
        stop(f'"{name(p)}" is not a log; an entry goes only into a log')
    body = sys.stdin.read().strip("\n")
    if not body.strip():
        stop("the entry has no text (give it on standard input)")
    if (name(p).endswith("Decisions") or name(p) == "Changelog") and not re.search(r"(?m)^Why:", body):
        stop("an entry in this log needs a line that starts with Why:")
    head, es, tail = entries(s)
    lines, most = len([l for l in body.split("\n") if l.strip()]), (5, 900) if name(p) == "Changelog" else (9, 1500)
    if lines > most[0] or len(body) > most[1]:
        print(f"Over the entry budget of PROTOCOL §1.2 ({lines} lines, {len(body)} characters). It is written; if it holds two changes or an argument, split it or cut it.")
    es = sorted([f"### {ENTRY_DAY} — {title}\n{body}"] + es, key=lambda e: e[4:14], reverse=True)   # newest first; a back-dated entry finds its place
    wr(p, bump(join(head, es, tail)))
    print(f'Entry "{ENTRY_DAY} — {title}" is in {name(p)}, in date order.')
    if ENTRY_DAY == DAY:
        woke(p)

def replace(note):
    p = find(note)
    if name(p) == "SECURITY" and not AFTER_PASS:
        stop("SECURITY changes only after the passphrase check (then add --after-pass)")
    parts = re.split(r"(?m)^=====[ \t]*\n", sys.stdin.read())
    if len(parts) != 2:
        stop("give the old text, a line of =====, then the new text")
    old, new = parts[0].rstrip("\n"), parts[1].rstrip("\n")
    s = rd(p); n = s.count(old)
    if not old or n != 1:
        stop(f"the old text is in {name(p)} {n} times, not once. Read the note again: it may have changed under another chat.")
    wr(p, bump(s.replace(old, new)))
    print(f"{name(p)}: replaced.")

def move_entry(src, dst, words):
    if src.lower() != "inbox":
        stop("entries leave only the Inbox; in every other log they stay")
    a, b = find(src), find(dst)
    if meta(rd(b)).get("kind") != "log":
        stop(f'"{name(b)}" is not a log. Write the entry into that file as lines of its own (replace), then remove it from the Inbox with drop-entry')
    ha, ea, ta = entries(rd(a))
    hit = [e for e in ea if all(w.lower() in e.split("\n", 1)[0].lower() for w in words)]
    if len(hit) != 1:
        stop(f"{len(hit)} Inbox entries match those words, not one")
    hb, eb, tb = entries(rd(b))
    eb = sorted(eb + hit, key=lambda e: e[4:14], reverse=True)
    wr(b, bump(join(hb, eb, tb)))
    wr(a, bump(join(ha, [e for e in ea if e is not hit[0]], ta)))
    print(f'Moved "{hit[0].split(chr(10), 1)[0][4:]}" from Inbox to {name(b)}, unchanged.')

def drop_entry(src, words):
    if src.lower() != "inbox":
        stop("entries leave only the Inbox; in every other log they stay")
    a = find(src); ha, ea, ta = entries(rd(a))
    hit = [e for e in ea if all(w.lower() in e.split("\n", 1)[0].lower() for w in words)]
    if len(hit) != 1:
        stop(f"{len(hit)} Inbox entries match those words, not one")
    wr(a, bump(join(ha, [e for e in ea if e is not hit[0]], ta)))
    print("Removed from the Inbox:\n" + hit[0])

def retire(note, reason):
    p = find(note); n = name(p)
    if n in CORE:
        stop(f'"{n}" is part of the system and is not retired')
    if p.startswith(L4):
        stop(f'"{n}" is already in Outcache')
    if n == "SECURITY" and not AFTER_PASS:
        stop("SECURITY changes only after the passphrase check")
    if p.startswith(L2 + "/") and p.count("/") == 1:
        stop(f'"{n}" is a project: a project is archived (archive-project), not retired')
    dest = f"{L4}/{n}.md"
    if os.path.exists(dest):
        stop(f"{dest} already exists")
    s = rd(p)
    m = re.match(r"---\n(.*?)\n---\n", s, re.S)
    if not m:
        stop(f"{n} has no front-matter")
    fmx = re.sub(r"(?m)^level:.*$", "level: 4", m.group(1))
    fmx = re.sub(r"(?m)^status:.*$", "status: outcached", fmx) if re.search(r"(?m)^status:", fmx) else fmx.replace("level: 4", "level: 4\nstatus: outcached", 1)
    fmx = re.sub(r"(?m)^updated:.*$", "updated: " + DAY, fmx)
    s = f"---\n{fmx}\n---\n\n> **Outcached {DAY}** — from `{p}`. Reason: {reason.rstrip('.')}.\n" + s[m.end():]
    os.rename(p, dest); wr(dest, s)
    for q in paths():       # take its rows out of the indexes
        if q == dest or q.startswith(L4):
            continue
        t = rd(q); rows = [l for l in t.split("\n") if l.startswith(f"| [[{n}]] |")]
        if rows:
            for r in rows:
                t = t.replace(r + "\n", "")
            wr(q, bump(t)); print(f"  row removed from {name(q)}")
    oc = find("Outcached"); t = rd(oc); lines = t.split("\n")
    at = [i for i, l in enumerate(lines) if l.startswith("- ")]
    line = f"- [[{n}]] — {reason.rstrip('.')}, {DAY}"
    if at and "_(empty)_" in lines[at[-1]]:
        lines[at[-1]] = line
    elif at:
        lines.insert(at[-1] + 1, line)
    else:
        i = lines.index("## Contents") if "## Contents" in lines else len(lines) - 1
        lines.insert(i + 1, "\n" + line)
    wr(oc, bump("\n".join(lines)))
    print(f'"{n}" is in Outcache with its tombstone and its line in Outcached.')
    left = [(name(q), i + 1) for q in paths() if not q.startswith(L4) for i, l in enumerate(rd(q).split("\n")) if f"[[{n}]]" in l or f"[[{n}#" in l or f"[[{n}|" in l]
    if left:
        print("Links to it that are still in live files (they resolve; reword the ones that should not point there):")
        for q, i in left[:20]:
            print(f"  {q}, line {i}")

def wipe_noteboard():
    p = find("Noteboard"); s = rd(p)
    cut = re.split(r"(?m)^(## Write here[ \t]*)$", s)
    if len(cut) != 3:
        stop("the Noteboard's Write here heading is missing or doubled; restore its head first (2.13)")
    gone = cut[2].strip()
    if not gone:
        print("Noteboard was already empty; nothing written.")
        return
    wr(p, bump(cut[0] + cut[1] + "\n\n"))
    print(f"Noteboard wiped ({len(gone)} characters of notes removed).")

args = sys.argv[1:]
DAY = datetime.date.today().isoformat()
if "--date" in args:
    i = args.index("--date"); DAY = args[i + 1]; del args[i:i + 2]
    datetime.date.fromisoformat(DAY)
ENTRY_DAY = DAY
if "--entry-date" in args:
    i = args.index("--entry-date"); ENTRY_DAY = args[i + 1]; del args[i:i + 2]
    datetime.date.fromisoformat(ENTRY_DAY)
SHELF = None
if "--shelf" in args:
    i = args.index("--shelf"); SHELF = args[i + 1]; del args[i:i + 2]
AFTER_PASS = "--after-pass" in args
args = [a for a in args if a != "--after-pass"]
touched = []
WOKE = False   # set when an entry or a new part woke a paused project: a second kind of write
cmd, rest = (args[0], args[1:]) if args else ("", [])
table = {"new-note": (new_note, 5, 5), "new-project": (new_project, 2, 2), "new-part": (new_part, 2, 4), "archive-project": (archive_project, 2, 2), "entry": (entry, 2, 2),
         "replace": (replace, 1, 1), "pause": (pause, 1, 2), "resume": (resume, 1, 1), "retire": (retire, 2, 2), "wipe-noteboard": (wipe_noteboard, 0, 0)}
if cmd == "move-entry" and len(rest) >= 3:
    move_entry(rest[0], rest[1], rest[2:])
elif cmd == "drop-entry" and len(rest) >= 2:
    drop_entry(rest[0], rest[1:])
elif cmd in table and table[cmd][1] <= len(rest) <= table[cmd][2]:
    table[cmd][0](*rest)
else:
    print(__doc__); sys.exit(2)
out = subprocess.run([sys.executable, os.path.join(ROOT, L0, "vault_check.py")], capture_output=True, text=True, encoding="utf-8").stdout.strip().split("\n")
mine = [l for l in out[:-1] if any(l.startswith(t + ":") for t in set(touched))]
print("Check:", out[-1] if out else "did not run")
for l in mine:
    print("  in a file this command wrote →", l)
ICON = {"new-note": "🆕", "new-project": "🆕", "new-part": "🆕", "replace": "🔄", "pause": "🔄", "resume": "🔄",
        "archive-project": "🔄", "retire": "🧹", "entry": "🧾", "move-entry": "🧾", "drop-entry": "✍️", "wipe-noteboard": "✍️"}
WORDS = {"🆕": "[vault: new]", "🔄": "[vault: changed]", "🧹": "[vault: retired]", "🧾": "[vault: logged]", "✍️": "[vault: several]"}
if touched:   # PROTOCOL 1.6: the reply that made this write ends with its icon, or its words for a user who wants no emoji
    i = '✍️' if WOKE else ICON[cmd]
    print(f"Icon for the reply: {i} (PROTOCOL §1.6), or {WORDS[i]} for a user who wants no emoji."
          " A reply with writes of more than one kind ends with ✍️ ([vault: several]).")
