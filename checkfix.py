#!/usr/bin/env python3
"""Tapping the update notification opens the app and runs an immediate update
check (and reports 'you are on the latest version' when nothing is newer).
Also shortens the resume check window from 5 minutes to 60 seconds.
Purely additive: nothing else changes."""
import os, sys

ROOT = sys.argv[1] if len(sys.argv) > 1 else 'src'
J = os.path.join(ROOT, 'app/src/main/java/com/YouSaKinG/app')


def read(p):
    return open(p, encoding='utf-8').read()


def write(p, t):
    open(p, 'w', encoding='utf-8').write(t)


# 1) the notification carries a "check now" hint
p = os.path.join(J, 'YkFcmService.java')
t = read(p)
if 'yk_check' not in t:
    old = "        if (open == null) return;\n"
    if old not in t:
        sys.exit('checkfix: YkFcmService anchor not found')
    t = t.replace(old, old + '        open.putExtra("yk_check", true);\n', 1)
    write(p, t)

# 2) MainActivity honours it on resume, and checks more often
p = os.path.join(J, 'MainActivity.java')
t = read(p)
if 'yk_check' not in t:
    old = """            long now = System.currentTimeMillis();
            if (now - lastFgCheck > 5L * 60 * 1000) {
                lastFgCheck = now;
                updater().check(false);
            }"""
    if old not in t:
        sys.exit('checkfix: MainActivity anchor not found')
    new = """            boolean forced = getIntent() != null && getIntent().getBooleanExtra("yk_check", false);
            if (forced) {
                // opened from the update notification: always check, and report when nothing is new
                getIntent().removeExtra("yk_check");
                lastFgCheck = 0;
            }
            long now = System.currentTimeMillis();
            if (now - lastFgCheck > 60L * 1000) {
                lastFgCheck = now;
                updater().check(forced);
            }"""
    t = t.replace(old, new, 1)
    write(p, t)

print('checkfix applied')
