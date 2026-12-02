#!/usr/bin/env python3
"""N-1 (November 22, 2026): News is frozen (directive v2, September 12), so no workflow here can start itself.

Every workflow is disabled at GitHub and none ran in the 30 days to November 22. That holds only while nobody presses
"Enable workflow": four files still declared a schedule (news-brief six crons, watcher every 30 minutes, news-aging
monthly, verify-news-pipeline weekly, on push and on pull requests), so one click would have restarted all of them at once.
Each file now takes workflow_dispatch only (and workflow_call where another workflow calls it).

  python3 tests/test_n1_frozen.py      # exit 1 on any failure; stdlib only
"""
import os
import re
import sys

WF = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), ".github", "workflows")
ALLOWED = {"workflow_dispatch", "workflow_call"}


def triggers(txt):
    m = re.search(r"^on:\s*\n(.*?)(?=^\S)", txt, re.M | re.S)
    block = m.group(1) if m else ""
    return set(re.findall(r"^  ([a-z_]+):", block, re.M))


def main():
    fails = []
    files = sorted(f for f in os.listdir(WF) if f.endswith((".yml", ".yaml")))
    for fn in files:
        txt = open(os.path.join(WF, fn), encoding="utf-8").read()
        got = triggers(txt)
        crons = re.findall(r'^\s*-\s*cron:', txt, re.M)
        ok = got and got <= ALLOWED and not crons
        print(("  ok   " if ok else "  FAIL ") + f"{fn}: triggers {sorted(got)}, active cron lines {len(crons)}")
        if not ok:
            fails.append(fn)
    if not files:
        fails.append("no workflow files found, so nothing was checked")
    print(f"\nN-1 News frozen: {'PASS' if not fails else 'FAIL'} ({len(fails)} failure(s)) {fails}")
    return 1 if fails else 0


if __name__ == "__main__":
    sys.exit(main())
