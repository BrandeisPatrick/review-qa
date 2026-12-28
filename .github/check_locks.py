#!/usr/bin/env python3
"""Flags forbidden edits. Only reads git history and changes nothing.

  python3 .github/check_locks.py              check the whole history since the first lock file
  python3 .github/check_locks.py lock <page>  add the lock line for a page the owner approved

1. log/journal.md, log/runs.md and log/decisions.md may only grow at the end.
2. A page in plan/locks.txt may not change, and its lock may not be removed or altered.
   On a page with a "## Result" heading only the part above that heading is locked.
A flag is cleared by the owner's yes, noted at the end of log/decisions.md:
   ACCEPTED BY OWNER <commit>
The check cannot tell who wrote that line. It makes edits visible, it does not prevent them.
"""
import hashlib, subprocess, sys

LOGS = ["log/journal.md", "log/runs.md", "log/decisions.md"]
LOCKS = "plan/locks.txt"


def git(*args):
    r = subprocess.run(["git", *args], capture_output=True)
    return r.stdout if r.returncode == 0 else None


def show(commit, path):
    return git("show", f"{commit}:{path}")


def digest(text):
    if text is None:
        return None
    return hashlib.sha256(text.split(b"\n## Result")[0].rstrip()).hexdigest()


def locks(commit):
    out = {}
    for line in (show(commit, LOCKS) or b"").decode().splitlines():
        part = line.split(None, 1)
        if len(part) == 2 and not line.startswith("#"):
            out[part[1].strip()] = part[0]
    return out


def check():
    if (git("rev-parse", "--is-shallow-repository") or b"").strip() == b"true":
        return ["the full history is needed: run git fetch --unshallow"]
    added = git("rev-list", "--reverse", "HEAD", "--", LOCKS)
    if not added:
        return [f"{LOCKS} was never committed"]
    first = added.decode().split()[0]
    accepted = [l.split()[-1] for l in (show("HEAD", LOGS[2]) or b"").decode().splitlines()
                if l.startswith("ACCEPTED BY OWNER ")]
    bad = []
    for line in git("rev-list", "--reverse", "--parents", f"{first}..HEAD").decode().splitlines():
        commit, *parents = line.split()
        if any(len(a) >= 7 and commit.startswith(a) for a in accepted):
            continue
        for parent in parents:
            for path in LOGS:
                old, new = show(parent, path), show(commit, path)
                if old is not None and (new is None or not new.startswith(old.rstrip(b"\n"))):
                    bad.append(f"{commit[:9]}: old text changed in {path}")
            now = locks(commit)
            for path, value in locks(parent).items():
                if now.get(path) != value:
                    bad.append(f"{commit[:9]}: the lock on {path} was removed or altered")
                if digest(show(commit, path)) != value:
                    bad.append(f"{commit[:9]}: the locked page {path} was changed or deleted")
    for path, value in locks("HEAD").items():
        if digest(show("HEAD", path)) != value:
            bad.append(f"now: {path} does not match its lock")
    return list(dict.fromkeys(bad))


if __name__ == "__main__":
    if sys.argv[1:2] == ["lock"] and len(sys.argv) == 3:
        with open(sys.argv[2], "rb") as f:
            value = digest(f.read())
        with open(LOCKS, "a") as f:
            f.write(f"{value} {sys.argv[2]}\n")
        print("locked", sys.argv[2])
        sys.exit()
    found = check()
    for problem in found:
        print("FLAG", problem)
    print(f"{len(found)} flag(s). Only the owner can clear one." if found else "OK: no locked page or old log entry was edited.")
    sys.exit(bool(found))
