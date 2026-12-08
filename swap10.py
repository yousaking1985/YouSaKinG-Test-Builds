#!/usr/bin/env python3
"""Swap the two seek buttons: -10 on the far left, +10 on the far right.

Everything else stays as b455 had it: previous and next still come from the
standard skip actions and sit beside play/pause, and the two seek actions are
still the only custom actions. This only reverses their order, in the session
custom actions and in the notification's own action list (which is what
Android 11 and 12 read).
"""
import os
import sys

SRC = os.path.join(sys.argv[1], "app/src/main/java/com/YouSaKinG/app/MediaService.java")

CUSTOM_OLD = """                .addCustomAction(new PlaybackState.CustomAction.Builder(A_FWD10, getString(R.string.yk_fwd10), R.drawable.ic_fwd10).build())
                .addCustomAction(new PlaybackState.CustomAction.Builder(A_BACK10, getString(R.string.yk_back10), R.drawable.ic_back10).build())
"""
CUSTOM_NEW = """                .addCustomAction(new PlaybackState.CustomAction.Builder(A_BACK10, getString(R.string.yk_back10), R.drawable.ic_back10).build())
                .addCustomAction(new PlaybackState.CustomAction.Builder(A_FWD10, getString(R.string.yk_fwd10), R.drawable.ic_fwd10).build())
"""

NOTIF_HEAD_OLD = """            b.setLargeIcon(art);
            b.addAction(buildAction(R.drawable.ic_fwd10, R.string.yk_fwd10, A_FWD10, 7));
            b.addAction(buildAction(android.R.drawable.ic_media_previous, R.string.yk_prev, A_PREV, 1));
"""
NOTIF_HEAD_NEW = """            b.setLargeIcon(art);
            b.addAction(buildAction(R.drawable.ic_back10, R.string.yk_back10, A_BACK10, 6));
            b.addAction(buildAction(android.R.drawable.ic_media_previous, R.string.yk_prev, A_PREV, 1));
"""

NOTIF_TAIL_OLD = """            b.addAction(buildAction(android.R.drawable.ic_media_next, R.string.yk_next, A_NEXT, 4));
            b.addAction(buildAction(R.drawable.ic_back10, R.string.yk_back10, A_BACK10, 6));
"""
NOTIF_TAIL_NEW = """            b.addAction(buildAction(android.R.drawable.ic_media_next, R.string.yk_next, A_NEXT, 4));
            b.addAction(buildAction(R.drawable.ic_fwd10, R.string.yk_fwd10, A_FWD10, 7));
"""


def swap(path, old, new, what):
    with open(path, encoding="utf-8") as f:
        t = f.read()
    n = t.count(old)
    if n != 1:
        raise SystemExit("swap10: %s marker found %d times, expected 1" % (what, n))
    with open(path, "w", encoding="utf-8") as f:
        f.write(t.replace(old, new))
    print("swap10: " + what + " swapped")


swap(SRC, CUSTOM_OLD, CUSTOM_NEW, "session custom actions")
swap(SRC, NOTIF_HEAD_OLD, NOTIF_HEAD_NEW, "notification left button")
swap(SRC, NOTIF_TAIL_OLD, NOTIF_TAIL_NEW, "notification right button")

with open(SRC, encoding="utf-8") as f:
    out = f.read()
block = out[out.index(".addCustomAction"):]
block = block[:block.index(".setState(")]
if block.index("A_BACK10") > block.index("A_FWD10"):
    raise SystemExit("swap10: self-check failed, -10 is not first")
if out.count("CustomAction.Builder(A_") != 2:
    raise SystemExit("swap10: self-check failed, expected exactly two custom actions")
print("swap10: ok")
