#!/usr/bin/env python3
"""The passphrase check of Claude Prime | Obsidian Palace. Its rule is SECURITY.md, beside this file.

  python3 sec_check.py SECURITY.md      the typed text on standard input; answers PASS or FAIL
  python3 sec_check.py set              a new phrase on standard input; prints its salt= and hash= lines
                                        (it refuses a phrase of fewer than 20 or more than 120 letters and digits)

Changing this file is gated like changing SECURITY.md itself.
"""
import sys, re, hashlib, unicodedata, secrets
A = "abcdefghijklmnopqrstuvwxyz0123456789"
def norm(s):
    return re.sub("[^a-z0-9]", "", unicodedata.normalize("NFKD", s).lower())
def near(s):  # every text one slip away: an extra, missing, wrong or swapped character
    for i in range(len(s) + 1):
        for c in A:
            yield s[:i] + c + s[i:]
            if i < len(s): yield s[:i] + c + s[i+1:]
        if i < len(s): yield s[:i] + s[i+1:]
        if i < len(s) - 1: yield s[:i] + s[i+1] + s[i] + s[i+2:]
text = norm(sys.stdin.read())
if sys.argv[1] == "set":
    if not 20 <= len(text) <= 120:  # the same bounds as check() below: a phrase outside them could never pass
        sys.exit("NOT SET: the phrase has %d letters and digits; it needs 20 to 120 (spaces and punctuation are not counted)." % len(text))
    salt = secrets.token_hex(16)
    print("salt=" + salt)
    print("hash=" + hashlib.sha256((salt + text).encode()).hexdigest())
    sys.exit()
doc = open(sys.argv[1], encoding="utf-8").read()
salt = re.search(r"^salt=([0-9a-f]+)\s*$", doc, re.M).group(1)
want = bytes.fromhex(re.search(r"^hash=([0-9a-f]+)\s*$", doc, re.M).group(1))
base = hashlib.sha256(salt.encode())
def ok(s):
    h = base.copy(); h.update(s.encode()); return h.digest() == want
def check(t):
    if not 20 <= len(t) <= 120: return False
    if ok(t): return True
    one = list(near(t))
    if any(ok(v) for v in one): return True
    return any(ok(w) for v in one for w in near(v))
print("PASS" if check(text) else "FAIL")
