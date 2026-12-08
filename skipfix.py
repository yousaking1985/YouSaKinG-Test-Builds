#!/usr/bin/env python3
"""Android 13 media card: standard previous/next slots, +10 and -10 on the outside.

The system card keeps previous and next right beside play/pause and only gives the
outer slots to custom actions. Declaring the two standard skip actions therefore
yields +10, previous, play/pause, next, -10 - the arrangement he picked.

Only the two seek actions stay as custom actions (no more previous/next/close
custom actions), and the notification's own action list is reordered to the same
shape for Android 11 and 12, where the card is still built from the notification.
"""
import os
import sys

SRC = os.path.join(sys.argv[1], "app/src/main/java/com/YouSaKinG/app/MediaService.java")

ACTIONS_OLD = """        long actions = PlaybackState.ACTION_PLAY | PlaybackState.ACTION_PAUSE
                | PlaybackState.ACTION_PLAY_PAUSE | PlaybackState.ACTION_SEEK_TO
                | PlaybackState.ACTION_STOP | PlaybackState.ACTION_REWIND | PlaybackState.ACTION_FAST_FORWARD;"""
ACTIONS_NEW = """        long actions = PlaybackState.ACTION_PLAY | PlaybackState.ACTION_PAUSE
                | PlaybackState.ACTION_PLAY_PAUSE | PlaybackState.ACTION_SEEK_TO
                | PlaybackState.ACTION_STOP | PlaybackState.ACTION_REWIND | PlaybackState.ACTION_FAST_FORWARD
                | PlaybackState.ACTION_SKIP_TO_PREVIOUS | PlaybackState.ACTION_SKIP_TO_NEXT;"""

CUSTOM_OLD = """                .addCustomAction(new PlaybackState.CustomAction.Builder(A_BACK10, getString(R.string.yk_back10), R.drawable.ic_back10).build())
                .addCustomAction(new PlaybackState.CustomAction.Builder(A_PREV, getString(R.string.yk_prev), android.R.drawable.ic_media_previous).build())
                .addCustomAction(new PlaybackState.CustomAction.Builder(A_FWD10, getString(R.string.yk_fwd10), R.drawable.ic_fwd10).build())
                .addCustomAction(new PlaybackState.CustomAction.Builder(A_NEXT, getString(R.string.yk_next), android.R.drawable.ic_media_next).build())
                .addCustomAction(new PlaybackState.CustomAction.Builder(A_STOP, getString(R.string.yk_close), android.R.drawable.ic_menu_close_clear_cancel).build())
"""
CUSTOM_NEW = """                .addCustomAction(new PlaybackState.CustomAction.Builder(A_FWD10, getString(R.string.yk_fwd10), R.drawable.ic_fwd10).build())
                .addCustomAction(new PlaybackState.CustomAction.Builder(A_BACK10, getString(R.string.yk_back10), R.drawable.ic_back10).build())
"""

NOTIF_HEAD_OLD = """            // events - so a drag on it only scrolled the shade.
            b.setLargeIcon(art);
            b.addAction(buildAction(R.drawable.ic_back10, R.string.yk_back10, A_BACK10, 6));
            b.addAction(buildAction(android.R.drawable.ic_media_previous, R.string.yk_prev, A_PREV, 1));
"""
NOTIF_HEAD_NEW = """            // events - so a drag on it only scrolled the shade.
            b.setLargeIcon(art);
            b.addAction(buildAction(R.drawable.ic_fwd10, R.string.yk_fwd10, A_FWD10, 7));
            b.addAction(buildAction(android.R.drawable.ic_media_previous, R.string.yk_prev, A_PREV, 1));
"""

NOTIF_TAIL_OLD = """            b.addAction(buildAction(R.drawable.ic_fwd10, R.string.yk_fwd10, A_FWD10, 7));
            b.addAction(buildAction(android.R.drawable.ic_media_next, R.string.yk_next, A_NEXT, 4));
"""
NOTIF_TAIL_NEW = """            b.addAction(buildAction(android.R.drawable.ic_media_next, R.string.yk_next, A_NEXT, 4));
            b.addAction(buildAction(R.drawable.ic_back10, R.string.yk_back10, A_BACK10, 6));
"""

COMPACT_OLD = ".setShowActionsInCompactView(0, 2, 3)"
COMPACT_NEW = ".setShowActionsInCompactView(1, 2, 3)"


def swap(path, old, new, what, times=1):
    with open(path, encoding="utf-8") as f:
        t = f.read()
    n = t.count(old)
    if n != times:
        raise SystemExit("skipfix: %s marker found %d times, expected %d" % (what, n, times))
    with open(path, "w", encoding="utf-8") as f:
        f.write(t.replace(old, new, 1))
    print("skipfix: " + what + " patched")


swap(SRC, ACTIONS_OLD, ACTIONS_NEW, "standard skip actions")
swap(SRC, CUSTOM_OLD, CUSTOM_NEW, "session custom actions")
swap(SRC, NOTIF_HEAD_OLD, NOTIF_HEAD_NEW, "notification left pair")
swap(SRC, NOTIF_TAIL_OLD, NOTIF_TAIL_NEW, "notification right pair")
swap(SRC, COMPACT_OLD, COMPACT_NEW, "compact row")

with open(SRC, encoding="utf-8") as f:
    out = f.read()
for need in ("ACTION_SKIP_TO_PREVIOUS", "ACTION_SKIP_TO_NEXT",
             "CustomAction.Builder(A_FWD10", "CustomAction.Builder(A_BACK10",
             "setShowActionsInCompactView(1, 2, 3)"):
    if need not in out:
        raise SystemExit("skipfix: self-check failed, missing " + need)
for gone in ("CustomAction.Builder(A_PREV", "CustomAction.Builder(A_NEXT",
             "CustomAction.Builder(A_STOP"):
    if gone in out:
        raise SystemExit("skipfix: self-check failed, still present " + gone)
print("skipfix: ok")
