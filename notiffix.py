#!/usr/bin/env python3
"""Android 11+: let the system draw the media notification, so its seek bar works.

A progress bar inside a RemoteViews notification never receives touch events, so
dragging it scrolled the notification shade instead of seeking the song. On Android
11+ SystemUI draws the media card itself from the MediaSession, and the seek bar in
that card seeks through MediaSession.Callback.onSeekTo, which this app already
handles. Android 10 and older keep our custom card, unchanged.
"""
import os
import sys

SRC = os.path.join(sys.argv[1], "app/src/main/java/com/YouSaKinG/app/MediaService.java")

OLD_HEAD = """        if (Build.VERSION.SDK_INT >= 24) {
            // Fully custom card: tight buttons in our own order, our own
            // progress bar, and an output-switcher chip.
"""

NEW_HEAD = """        if (Build.VERSION.SDK_INT >= 30) {
            // Android 11 and newer draw the media card themselves from the
            // MediaSession, and the seek bar in that card really seeks: a drag on it
            // arrives at MediaSession.Callback.onSeekTo. A progress bar inside our own
            // RemoteViews could never be dragged - views in a RemoteViews get no touch
            // events - so a drag on it only scrolled the shade.
            b.setLargeIcon(art);
            b.addAction(buildAction(android.R.drawable.ic_media_previous, R.string.yk_prev, A_PREV, 1));
            b.addAction(buildAction(R.drawable.ic_back10, R.string.yk_back10, A_BACK10, 6));
            if (sPlaying) {
                b.addAction(buildAction(android.R.drawable.ic_media_pause, R.string.yk_pause, A_PAUSE, 2));
            } else {
                b.addAction(buildAction(android.R.drawable.ic_media_play, R.string.yk_play, A_PLAY, 3));
            }
            b.addAction(buildAction(R.drawable.ic_fwd10, R.string.yk_fwd10, A_FWD10, 7));
            b.addAction(buildAction(android.R.drawable.ic_media_next, R.string.yk_next, A_NEXT, 4));
            b.setStyle(new Notification.MediaStyle()
                    .setMediaSession(session.getSessionToken())
                    .setShowActionsInCompactView(1, 2, 3));
        } else if (Build.VERSION.SDK_INT >= 24) {
            // Android 10 and older have no media card of their own to hand the bar to:
            // keep our custom card (tight buttons in our own order, our own progress
            // bar, and an output-switcher chip).
"""

OLD_TICK = """        MAIN.removeCallbacks(progressTick);
        if (fg && sPlaying) {
            MAIN.postDelayed(progressTick, 1000);
        }
"""

NEW_TICK = """        MAIN.removeCallbacks(progressTick);
        if (fg && sPlaying && Build.VERSION.SDK_INT < 30) {
            // Only our own card needs redrawing: on Android 11+ the system moves the
            // bar itself from the PlaybackState position and speed.
            MAIN.postDelayed(progressTick, 1000);
        }
"""


def swap(path, old, new, what):
    with open(path, encoding="utf-8") as f:
        t = f.read()
    n = t.count(old)
    if n != 1:
        raise SystemExit("notiffix: %s marker found %d times, expected 1" % (what, n))
    t = t.replace(old, new)
    with open(path, "w", encoding="utf-8") as f:
        f.write(t)
    print("notiffix: " + what + " patched")


swap(SRC, OLD_HEAD, NEW_HEAD, "media card")
swap(SRC, OLD_TICK, NEW_TICK, "progress tick")

with open(SRC, encoding="utf-8") as f:
    out = f.read()
for need in ("SDK_INT >= 30", "SDK_INT < 30", "setCustomBigContentView", "onSeekTo"):
    if need not in out:
        raise SystemExit("notiffix: self-check failed, missing " + need)
print("notiffix: ok")
