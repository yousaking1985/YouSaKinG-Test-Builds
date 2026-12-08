#!/usr/bin/env python3
"""Put the -10 s button back before play on Android's own media card.

Android builds the media card's buttons from the session, not from the order in
which the notification actions are added, and it drops the second action into the
far-left slot and the first into the slot next to it. Swapping -10 s and previous
in both lists therefore lands as previous, -10, play, +10, next - the order our
own card used to show.
"""
import os
import sys

BASE = sys.argv[1]
SRC = os.path.join(BASE, "app/src/main/java/com/YouSaKinG/app/MediaService.java")

STATE_OLD = """                .addCustomAction(new PlaybackState.CustomAction.Builder(A_PREV, getString(R.string.yk_prev), android.R.drawable.ic_media_previous).build())
                .addCustomAction(new PlaybackState.CustomAction.Builder(A_BACK10, getString(R.string.yk_back10), R.drawable.ic_back10).build())
"""
STATE_NEW = """                .addCustomAction(new PlaybackState.CustomAction.Builder(A_BACK10, getString(R.string.yk_back10), R.drawable.ic_back10).build())
                .addCustomAction(new PlaybackState.CustomAction.Builder(A_PREV, getString(R.string.yk_prev), android.R.drawable.ic_media_previous).build())
"""

NOTIF_OLD = """            b.addAction(buildAction(android.R.drawable.ic_media_previous, R.string.yk_prev, A_PREV, 1));
            b.addAction(buildAction(R.drawable.ic_back10, R.string.yk_back10, A_BACK10, 6));
"""
NOTIF_NEW = """            b.addAction(buildAction(R.drawable.ic_back10, R.string.yk_back10, A_BACK10, 6));
            b.addAction(buildAction(android.R.drawable.ic_media_previous, R.string.yk_prev, A_PREV, 1));
"""

COMPACT_OLD = ".setShowActionsInCompactView(1, 2, 3)"
COMPACT_NEW = ".setShowActionsInCompactView(0, 2, 3)"


def swap(path, old, new, what):
    with open(path, encoding="utf-8") as f:
        t = f.read()
    n = t.count(old)
    if n != 1:
        raise SystemExit("notiforder: %s marker found %d times, expected 1" % (what, n))
    with open(path, "w", encoding="utf-8") as f:
        f.write(t.replace(old, new))
    print("notiforder: " + what + " patched")


swap(SRC, STATE_OLD, STATE_NEW, "session action order")
swap(SRC, NOTIF_OLD, NOTIF_NEW, "notification action order")

# The compact row keeps the same three buttons it had before: -10, play, +10.
with open(SRC, encoding="utf-8") as f:
    t = f.read()
n = t.count(COMPACT_OLD)
if n != 2:
    raise SystemExit("notiforder: compact marker found %d times, expected 2" % n)
t = t.replace(COMPACT_OLD, COMPACT_NEW, 1)
with open(SRC, "w", encoding="utf-8") as f:
    f.write(t)
print("notiforder: compact row patched")

with open(SRC, encoding="utf-8") as f:
    out = f.read()
for need in ("CustomAction.Builder(A_BACK10", "CustomAction.Builder(A_PREV",
             "addAction(buildAction(R.drawable.ic_back10, R.string.yk_back10, A_BACK10, 6));\n            b.addAction(buildAction(android.R.drawable.ic_media_previous",
             "setShowActionsInCompactView(0, 2, 3)", "setShowActionsInCompactView(1, 2, 3)"):
    if need not in out:
        raise SystemExit("notiforder: self-check failed, missing " + need)
print("notiforder: ok")
