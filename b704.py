#!/usr/bin/env python3
"""b704: the X on the player card must also kill the media notification.

Root cause: after the X the page keeps calling mediaState/mediaMeta (pause
event + info() wrapper). MediaService.state() -> refresh() -> apply()
rebuilds and re-posts the notification, and onDestroy() never cancelled it,
so the notification stayed forever.

Fix: a closed flag in MediaService (set by stop()/cancelNow(), cleared when
playback starts again), a new mediaCancel() bridge, explicit
NotificationManager.cancel in shutdown/onDestroy/apply, and a page-side off
flag so no media call leaves the page after the X.
"""
import io, os, sys

ROOT = sys.argv[1] if len(sys.argv) > 1 else 'src/app/src/main/assets/www'
JAVA = os.path.normpath(os.path.join(ROOT, '..', '..', 'java', 'com', 'YouSaKinG', 'app'))
MS = os.path.join(JAVA, 'MediaService.java')
MA = os.path.join(JAVA, 'MainActivity.java')
HTML = os.path.join(ROOT, 'index.html')

changed = 0


def sub(text, old, new, label, guard=None):
    global changed
    if guard and guard in text:
        print('  = already: ' + label)
        return text
    if old not in text:
        if new in text:
            print('  = already: ' + label)
            return text
        print('  ! MISSING: ' + label)
        raise SystemExit('b704: anchor not found: ' + label)
    text = text.replace(old, new, 1)
    changed += 1
    print('  + ' + label)
    return text


# ---------------- MediaService.java ----------------
s = io.open(MS, encoding='utf-8').read()
s = sub(s, "    private static boolean sPlaying;\n",
        "    private static boolean sPlaying;\n"
        "    /** The page closed the player: late state updates must not rebuild the notification. */\n"
        "    static volatile boolean sClosed;\n", 'MediaService: sClosed flag',
        guard='static volatile boolean sClosed;')

s = sub(s, """            public void run() {
                if (playing || sPlaying) {
                    sLastPlayingAt = SystemClock.elapsedRealtime();
                }
                sPlaying = playing;""",
        """            public void run() {
                if (playing) sClosed = false;
                else if (sClosed) return;
                if (playing || sPlaying) {
                    sLastPlayingAt = SystemClock.elapsedRealtime();
                }
                sPlaying = playing;""", 'MediaService: state() ignores late updates after close')

s = sub(s, """                sAlbum = album == null ? "" : album;
                refresh(app);""",
        """                sAlbum = album == null ? "" : album;
                if (sClosed && !sPlaying) return;
                refresh(app);""", 'MediaService: meta() keeps values but does not re-post')

s = sub(s, """                sArt = result;
                refresh(app);""",
        """                sArt = result;
                if (sClosed && !sPlaying) return;
                refresh(app);""", 'MediaService: art() does not re-post')

s = sub(s, """            public void run() {
                sPlaying = false;
                if (inst != null) {
                    inst.shutdown(false);
                } else {
                    app.stopService(new Intent(app, MediaService.class));
                }
            }""",
        """            public void run() {
                sPlaying = false;
                sClosed = true;
                if (inst != null) {
                    inst.shutdown(false);
                }
                cancelNotif(app);
                app.stopService(new Intent(app, MediaService.class));
            }""", 'MediaService: stop() closes and cancels')

s = sub(s, """    private static void refresh(Context app) {
        if (inst != null) {
            inst.apply();
            return;
        }""",
        """    private static void refresh(Context app) {
        if (sClosed && !sPlaying) {
            cancelNotif(app);
            return;
        }
        if (inst != null) {
            inst.apply();
            return;
        }""", 'MediaService: refresh() refuses to rebuild after close')

s = sub(s, "    private static void refresh(Context app) {",
        """    /** The page closed the player: kill the notification now and refuse late rebuilds. */
    static void cancelNow(Context c) {
        final Context app = c.getApplicationContext();
        MAIN.post(new Runnable() {
            @Override
            public void run() {
                sPlaying = false;
                sClosed = true;
                if (inst != null) {
                    inst.shutdown(false);
                }
                cancelNotif(app);
            }
        });
    }

    /** Removes the media notification for good. */
    static void cancelNotif(Context c) {
        try {
            NotificationManager nm = (NotificationManager) c.getSystemService(Context.NOTIFICATION_SERVICE);
            if (nm != null) nm.cancel(NOTIF_ID);
        } catch (Throwable ignored) {
        }
    }

    private static void refresh(Context app) {""", 'MediaService: cancelNow + cancelNotif helpers',
        guard='static void cancelNotif(Context c)')

s = sub(s, """    private void apply() {
        if (session == null) {
            return;
        }""",
        """    private void apply() {
        if (sClosed && !sPlaying) {
            cancelNotif(this);
            if (fg) {
                try { stopForeground(true); } catch (Throwable ignored) { }
                fg = false;
            }
            stopSelf();
            return;
        }
        if (session == null) {
            return;
        }""", 'MediaService: apply() cannot post after close')

s = sub(s, """        public void run() {
            if (!fg) {
                return;
            }""",
        """        public void run() {
            if (!fg || sClosed) {
                return;
            }""", 'MediaService: progressTick stops after close')

s = sub(s, """        if (fg) {
            stopForeground(true);
            fg = false;
        }
        stopSelf();""",
        """        if (fg) {
            stopForeground(true);
            fg = false;
        }
        cancelNotif(this);
        stopSelf();""", 'MediaService: shutdown() cancels the notification')

s = sub(s, """        inst = null;
        super.onDestroy();""",
        """        MAIN.removeCallbacks(progressTick);
        cancelNotif(this);
        inst = null;
        super.onDestroy();""", 'MediaService: onDestroy() cancels leftovers',
        guard='MAIN.removeCallbacks(progressTick);\n        cancelNotif(this);')
io.open(MS, 'w', encoding='utf-8').write(s)

# ---------------- MainActivity.java ----------------
m = io.open(MA, encoding='utf-8').read()
"""b704: the X on the player card must also kill the media notification.

Root cause: after the X the page keeps calling mediaState/mediaMeta (pause
event + info() wrapper). MediaService.state() -> refresh() -> apply()
rebuilds and re-posts the notification, and onDestroy() never cancelled it,
so the notification stayed forever.

Fix: a closed flag in MediaService (set by stop()/cancelNow(), cleared when
playback starts again), a new mediaCancel() bridge, explicit
NotificationManager.cancel in shutdown/onDestroy/apply, and a page-side off
flag so no media call leaves the page after the X.
"""
import io, os, sys

ROOT = sys.argv[1] if len(sys.argv) > 1 else 'src/app/src/main/assets/www'
JAVA = os.path.normpath(os.path.join(ROOT, '..', '..', 'java', 'com', 'YouSaKinG', 'app'))
MS = os.path.join(JAVA, 'MediaService.java')
MA = os.path.join(JAVA, 'MainActivity.java')
HTML = os.path.join(ROOT, 'index.html')

changed = 0


def sub(text, old, new, label, guard=None):
    global changed
    if guard and guard in text:
        print('  = already: ' + label)
        return text
    if old not in text:
        if new in text:
            print('  = already: ' + label)
            return text
        print('  ! MISSING: ' + label)
        raise SystemExit('b704: anchor not found: ' + label)
    text = text.replace(old, new, 1)
    changed += 1
    print('  + ' + label)
    return text


# ---------------- MediaService.java ----------------
s = io.open(MS, encoding='utf-8').read()
s = sub(s, "    private static boolean sPlaying;\n",
        "    private static boolean sPlaying;\n"
        "    /** The page closed the player: late state updates must not rebuild the notification. */\n"
        "    static volatile boolean sClosed;\n", 'MediaService: sClosed flag',
        guard='static volatile boolean sClosed;')

s = sub(s, """            public void run() {
                if (playing || sPlaying) {
                    sLastPlayingAt = SystemClock.elapsedRealtime();
                }
                sPlaying = playing;""",
        """            public void run() {
                if (playing) sClosed = false;
                else if (sClosed) return;
                if (playing || sPlaying) {
                    sLastPlayingAt = SystemClock.elapsedRealtime();
                }
                sPlaying = playing;""", 'MediaService: state() ignores late updates after close')

s = sub(s, """                sAlbum = album == null ? "" : album;
                refresh(app);""",
        """                sAlbum = album == null ? "" : album;
                if (sClosed && !sPlaying) return;
                refresh(app);""", 'MediaService: meta() keeps values but does not re-post')

s = sub(s, """                sArt = result;
                refresh(app);""",
        """                sArt = result;
                if (sClosed && !sPlaying) return;
                refresh(app);""", 'MediaService: art() does not re-post')

s = sub(s, """            public void run() {
                sPlaying = false;
                if (inst != null) {
                    inst.shutdown(false);
                } else {
                    app.stopService(new Intent(app, MediaService.class));
                }
            }""",
        """            public void run() {
                sPlaying = false;
                sClosed = true;
                if (inst != null) {
                    inst.shutdown(false);
                }
                cancelNotif(app);
                app.stopService(new Intent(app, MediaService.class));
            }""", 'MediaService: stop() closes and cancels')

s = sub(s, """    private static void refresh(Context app) {
        if (inst != null) {
            inst.apply();
            return;
        }""",
        """    private static void refresh(Context app) {
        if (sClosed && !sPlaying) {
            cancelNotif(app);
            return;
        }
        if (inst != null) {
            inst.apply();
            return;
        }""", 'MediaService: refresh() refuses to rebuild after close')

s = sub(s, "    private static void refresh(Context app) {",
        """    /** The page closed the player: kill the notification now and refuse late rebuilds. */
    static void cancelNow(Context c) {
        final Context app = c.getApplicationContext();
        MAIN.post(new Runnable() {
            @Override
            public void run() {
                sPlaying = false;
                sClosed = true;
                if (inst != null) {
                    inst.shutdown(false);
                }
                cancelNotif(app);
            }
        });
    }

    /** Removes the media notification for good. */
    static void cancelNotif(Context c) {
        try {
            NotificationManager nm = (NotificationManager) c.getSystemService(Context.NOTIFICATION_SERVICE);
            if (nm != null) nm.cancel(NOTIF_ID);
        } catch (Throwable ignored) {
        }
    }

    private static void refresh(Context app) {""", 'MediaService: cancelNow + cancelNotif helpers',
        guard='static void cancelNotif(Context c)')

s = sub(s, """    private void apply() {
        if (session == null) {
            return;
        }""",
        """    private void apply() {
        if (sClosed && !sPlaying) {
            cancelNotif(this);
            if (fg) {
                try { stopForeground(true); } catch (Throwable ignored) { }
                fg = false;
            }
            stopSelf();
            return;
        }
        if (session == null) {
            return;
        }""", 'MediaService: apply() cannot post after close')

s = sub(s, """        public void run() {
            if (!fg) {
                return;
            }""",
        """        public void run() {
            if (!fg || sClosed) {
                return;
            }""", 'MediaService: progressTick stops after close')

s = sub(s, """        if (fg) {
            stopForeground(true);
            fg = false;
        }
        stopSelf();""",
        """        if (fg) {
            stopForeground(true);
            fg = false;
        }
        cancelNotif(this);
        stopSelf();""", 'MediaService: shutdown() cancels the notification')

s = sub(s, """        inst = null;
        super.onDestroy();""",
        """        MAIN.removeCallbacks(progressTick);
        cancelNotif(this);
        inst = null;
        super.onDestroy();""", 'MediaService: onDestroy() cancels leftovers',
        guard='MAIN.removeCallbacks(progressTick);\n        cancelNotif(this);')
io.open(MS, 'w', encoding='utf-8').write(s)

# ---------------- MainActivity.java ----------------
m = io.open(MA, encoding='utf-8').read()
m = sub(m, """        @JavascriptInterface
        public void mediaStop() {
            MediaService.stop(MainActivity.this);
        }""",
        """        @JavascriptInterface
        public void mediaStop() {
            MediaService.stop(MainActivity.this);
        }

        /** The X was pressed: kill the notification now and block late rebuilds. */
        @JavascriptInterface
        public void mediaCancel() {
            MediaService.cancelNow(MainActivity.this);
        }""", 'MainActivity: mediaCancel() bridge',
        guard='public void mediaCancel()')
io.open(MA, 'w', encoding='utf-8').write(m)

# ---------------- index.html ----------------
h = io.open(HTML, encoding='utf-8').read()
old_npx = ("$('npx').onclick=()=>{try{pauseSong()}catch(_){}try{if(typeof o!=='undefined'&&o){o.pause();o.removeAttribute('src')}}catch(_){}"
           "['a0','a1'].forEach(function(id){try{var e=$(id);if(e){e.pause();e.removeAttribute('src');try{e.load()}catch(__){};"
           "try{e.currentTime=0}catch(__){}}}catch(_){}});try{if(window.YK&&YK.mediaStop)YK.mediaStop()}catch(_){}"
           "setTimeout(function(){try{if(window.YK&&YK.mediaStop)YK.mediaStop()}catch(_){}},90);try{$('np').hidden=true}catch(_){}};")
new_npx = ("$('npx').onclick=()=>{try{if(window.ykMediaOff)window.ykMediaOff(true)}catch(_){}try{pauseSong()}catch(_){}"
           "try{if(typeof o!=='undefined'&&o){o.pause();o.removeAttribute('src')}}catch(_){}"
           "['a0','a1'].forEach(function(id){try{var e=$(id);if(e){e.pause();e.removeAttribute('src');try{e.load()}catch(__){};"
           "try{e.currentTime=0}catch(__){}}}catch(_){}});"
           "var ykKill=function(){try{if(window.YK&&YK.mediaCancel)YK.mediaCancel();if(window.YK&&YK.mediaStop)YK.mediaStop()}catch(_){}};"
           "ykKill();[90,400,900].forEach(function(t){setTimeout(ykKill,t)});try{$('np').hidden=true}catch(_){}};")
h = sub(h, old_npx, new_npx, 'index.html: X on the player card closes media for good')

h = sub(h, """  const send=()=>{try{
    if(!q[qi])return;""",
        """  let off=false;
  window.ykMediaOff=function(v){try{off=!!v}catch(_){}};
  const send=()=>{try{
    if(off)return;
    if(!q[qi])return;""", 'index.html: page stops sending media state after X')

h = sub(h, "    e.addEventListener(ev,()=>{if(e===a)send()})));",
        "    e.addEventListener(ev,()=>{if(ev==='play')off=false;if(e===a)send()})));",
        'index.html: playing again re-arms media state')
io.open(HTML, 'w', encoding='utf-8').write(h)

print('b704: %d changes' % changed)
if changed == 0:
    print('b704: nothing new')
