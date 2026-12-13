set -e
(
python3 - <<'PY'
import io, os
ROOT = 'src'
J = ROOT + '/app/src/main/java/com/YouSaKinG/app'
m = ROOT + '/app/src/main/AndroidManifest.xml'
s = io.open(m, encoding='utf-8').read()
if 'xmlns:tools' not in s:
    s = s.replace('<manifest xmlns:android="http://schemas.android.com/apk/res/android">',
                  '<manifest xmlns:android="http://schemas.android.com/apk/res/android"\n    xmlns:tools="http://schemas.android.com/tools">', 1)
if 'FirebaseInitProvider' not in s:
    s = s.replace('    </application>',
                  '        <!-- no Google Play Services on this device: Firebase must never initialise itself at process start -->\n'
                  '        <provider android:name="com.google.firebase.provider.FirebaseInitProvider"\n'
                  '            android:authorities="${applicationId}.firebaseinitprovider"\n'
                  '            tools:node="remove" />\n'
                  '    </application>', 1)
io.open(m, 'w', encoding='utf-8', newline='').write(s)
assert 'FirebaseInitProvider' in s and 'xmlns:tools' in s, 'manifest guard not applied'
print('manifest: FirebaseInitProvider removed, tools ns added')
YK = r"""package com.YouSaKinG.app;

import android.app.NotificationChannel;
import android.app.NotificationManager;
import android.content.Context;
import android.os.Build;

/**
 * Subscribes this install to the yk-updates topic once. Never throws.
 * On a device without Google Play Services (Huawei and the like) this does nothing at all:
 * Firebase is never touched, and the periodic UpdateReceiver check still delivers the same
 * update notification (5 minutes after first run, then every 6 hours).
 */
public class YkFcm {
    private static volatile boolean inited = false;

    static boolean hasGms(Context c) {
        if (c == null) return false;
        try {
            c.getPackageManager().getPackageInfo("com.google.android.gms", 0);
            return true;
        } catch (Throwable t) {
            return false;
        }
    }

    static void init(final Context c) {
        if (inited) return;
        inited = true;
        try {
            if (!hasGms(c)) return;
        } catch (Throwable ignored) {
            return;
        }
        try {
            if (Build.VERSION.SDK_INT >= 26) {
                NotificationManager nm = (NotificationManager) c.getSystemService(Context.NOTIFICATION_SERVICE);
                if (nm != null) {
                    boolean ar = java.util.Locale.getDefault().getLanguage().equals("ar");
                    nm.createNotificationChannel(new NotificationChannel("yk_update",
                            ar ? "\u0627\u0644\u062a\u062d\u062f\u064a\u062b\u0627\u062a" : "Updates", NotificationManager.IMPORTANCE_DEFAULT));
                }
            }
        } catch (Throwable ignored) {
        }
        try {
            new Thread(new Runnable() {
                @Override
                public void run() {
                    try { Thread.sleep(5000); } catch (Throwable ignored) {}
                    try {
                        com.google.firebase.messaging.FirebaseMessaging.getInstance()
                                .subscribeToTopic("yk-updates");
                    } catch (Throwable ignored) {
                    }
                }
            }, "yk-fcm-sub").start();
        } catch (Throwable ignored) {
        }
    }
}
"""
p = J + '/YkFcm.java'
io.open(p, 'w', encoding='utf-8', newline='').write(YK)
assert 'hasGms' in io.open(p, encoding='utf-8').read(), 'YkFcm guard not written'
print('YkFcm.java: gms guard + delayed background subscribe')
PY

)
