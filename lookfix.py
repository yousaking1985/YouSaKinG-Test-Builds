import io,re,sys,os
root=sys.argv[1] if len(sys.argv)>1 else 'src'
W=root+'/app/src/main/assets/www'
SHARE_APK = """        @JavascriptInterface
        public void shareApk() {
            runOnUiThread(() -> {
                try {
                    java.io.File dir = new java.io.File(getCacheDir(), "updates");
                    dir.mkdirs();
                    java.io.File[] _old = dir.listFiles();
                    if (_old != null) { for (java.io.File _f : _old) { try { if (_f.isFile() && _f.getName().startsWith("YouSaKinG") && _f.getName().endsWith(".apk")) _f.delete(); } catch (Throwable _t) { } } }
                    String vn = "";
                    try { vn = getPackageManager().getPackageInfo(getPackageName(), 0).versionName; } catch (Throwable t) { }
                    if (vn == null) vn = "";
                    vn = vn.replaceAll("[^0-9A-Za-z._-]", "");
                    java.io.File out = new java.io.File(dir, vn.length() > 0 ? ("YouSaKinG-" + vn + ".apk") : "YouSaKinG.apk");
                    java.io.File src = new java.io.File(getApplicationInfo().sourceDir);
                    try (java.io.InputStream in = new java.io.FileInputStream(src);
                         java.io.OutputStream os = new java.io.FileOutputStream(out)) {
                        byte[] buf = new byte[65536];
                        int n;
                        while ((n = in.read(buf)) > 0) os.write(buf, 0, n);
                    }
                    android.net.Uri u = androidx.core.content.FileProvider.getUriForFile(MainActivity.this, getPackageName() + ".updates", out);
                    android.content.Intent i = new android.content.Intent(android.content.Intent.ACTION_SEND);
                    i.setType("application/vnd.android.package-archive");
                    i.putExtra(android.content.Intent.EXTRA_STREAM, u);
                    i.addFlags(android.content.Intent.FLAG_GRANT_READ_URI_PERMISSION);
                    startActivity(android.content.Intent.createChooser(i, "\\u0645\\u0634\\u0627\\u0631\\u0643\\u0629"));
                } catch (Throwable th) { }
            });
        }

"""

# native file share for the «Source» button: hand this app's own installed APK to the
# system chooser as YouSaKinG.apk (a WebView cannot share files from JavaScript).
_J = root + '/app/src/main/java/com/YouSaKinG/app/MainActivity.java'
if os.path.exists(_J):
    _j = io.open(_J, encoding='utf-8').read()
    if 'public void shareApk()' in _j:
        print('lookfix: shareApk already present')
    else:
        _A = '        @JavascriptInterface\n        public void batOpen() {'
        if _A in _j:
            _j = _j.replace(_A, SHARE_APK + _A, 1)
            io.open(_J, 'w', encoding='utf-8').write(_j)
            print('lookfix: native shareApk added')
        else:
            print('lookfix: shareApk anchor not found')

p=W+'/index.html'
s=io.open(p,encoding='utf-8').read()
# The app's own dictionary is Arabic->English and setLang() walks the DOM with it, so any
# Arabic label this redesign adds must be in it too or it stays Arabic in English mode.
EN_ADD = '/*yk-en-add*/Object.assign(EN,' + '{"تخصيص الألوان والأزرار": "Colors and buttons", "تحديث البرنامج": "App update", "شارك البرنامج": "Share the app", "لينك أو ملف البرنامج": "link or the app file", "أدوات": "Tools", "استرجاع النسخة": "Restore backup", "تخصيص": "Customize", "مخصص": "Custom", "اضغط مطوّل على أي لون مخصص عشان تمسحه": "Long-press any custom colour to remove it", "شكل الأزرار": "Button shape", "الرسم البياني": "Chart", "المطربين": "Artists", "المطوّر": "Author", "تصميم وتطوير": "Designed & Developed By", "شكراً لاستخدامك البرنامج": "Thank you for trying my app"}' + ');'
if 'function setLang(l)' in s and 'yk-en-add' not in s:
    s = s.replace('function setLang(l)', EN_ADD + 'function setLang(l)', 1)
    print('lookfix: EN dictionary extended with %d entries' % len({'تخصيص الألوان والأزرار': 'Colors and buttons', 'تحديث البرنامج': 'App update', 'شارك البرنامج': 'Share the app', 'لينك أو ملف البرنامج': 'link or the app file', 'أدوات': 'Tools', 'استرجاع النسخة': 'Restore backup', 'تخصيص': 'Customize', 'مخصص': 'Custom', 'اضغط مطوّل على أي لون مخصص عشان تمسحه': 'Long-press any custom colour to remove it', 'شكل الأزرار': 'Button shape', 'الرسم البياني': 'Chart', 'المطربين': 'Artists'}))
# the footer signature follows the interface language: Arabic source, English through the dict
CREDIT_OLD = re.compile(r'<div class="credit"[^>]*>\s*<small>Author</small>\s*<p>Designed &amp; Developed By <b>YouSa</b></p>\s*<span>Thank you for trying my app</span>')
CREDIT_NEW = ('<div class="credit"><small>\u0627\u0644\u0645\u0637\u0648\u0651\u0631</small>'
              '<p>\u062a\u0635\u0645\u064a\u0645 \u0648\u062a\u0637\u0648\u064a\u0631 <b>YouSa</b></p>'
              '<a class="yk-fb" href="https://www.facebook.com/You5a" aria-label="Facebook" rel="noopener">'
              '<svg viewBox="0 0 24 24" aria-hidden="true"><rect x="0" y="0" width="24" height="24" rx="5.4" fill="#1877F2"/><g transform="translate(7.15,4.2) scale(0.0305)"><path fill="#ffffff" d="M279.14 288l14.22-92.66h-88.91v-60.13c0-25.35 12.42-50.06 52.24-50.06h40.42V6.26S260.43 0 225.36 0c-73.22 0-121.08 44.38-121.08 124.72v70.62H22.89V288h81.39v224h100.17V288z"/></g></svg></a>'
              '<span>\u0634\u0643\u0631\u0627\u064b \u0644\u0627\u0633\u062a\u062e\u062f\u0627\u0645\u0643 \u0627\u0644\u0628\u0631\u0646\u0627\u0645\u062c</span>')
if CREDIT_OLD.search(s):
    s = CREDIT_OLD.sub(CREDIT_NEW, s, count=1)
    print('lookfix: footer signature localised')
if 'yk-look2' in s:
    print('lookfix: already applied'); sys.exit(0)

CSS = """
<style id="yk-look2-css">
#t-look:not([hidden]){display:flex!important;flex-direction:column;min-height:calc(100vh - 150px)}
#t-look .credit{margin-top:auto}
html body #t-look #bgst{font-size:12px!important;line-height:1.3!important}
html body #t-online #onnp #yk-onx#yk-onx#yk-onx{inset-inline-end:2px!important}
html body #t-online #onnp#onnp span#onnt#onnt#onnt{padding-inline-end:42px!important;margin-inline-end:38px!important;max-width:calc(100% - 54px)!important}
html body #np #npx#npx,html body #np #lsz#lsz{width:45px!important;min-width:45px!important;height:44px!important;min-height:44px!important;padding:6px!important;box-sizing:border-box!important}
.yk-row{display:flex;align-items:center;gap:8px}
.yk-row .yk-t{flex:1;font-weight:700;font-size:.95rem}
.yk-row .yk-c{color:var(--mute);font-size:.78rem}
.yk-row button{min-height:44px;padding:6px 12px;border-radius:12px;font-size:.85rem;white-space:nowrap}
.yk-chev{color:var(--mute);font-size:.9rem}
.yk-share2{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:8px;margin-top:8px}
.yk-share2 button{min-height:44px;padding:6px 8px;border-radius:12px;font-size:.9rem;font-weight:700;white-space:nowrap}
.credit .yk-fb{display:block;width:28px;height:28px;margin:6px auto 4px;border-radius:7px;text-decoration:none;-webkit-tap-highlight-color:transparent;line-height:0;background:none;border:0}
.credit .yk-fb svg{width:28px;height:28px;display:block;border-radius:7px}
.credit .yk-fb:active{opacity:.85}
.yk-card{background:var(--card);border:1px solid var(--line);border-radius:18px;padding:16px;margin-bottom:12px}
.yk-lbl{font-weight:700;margin:0 0 8px}
.yk-modalwrap{position:fixed;inset:0;z-index:60;display:none;align-items:center;justify-content:center;padding:16px;
 background:rgba(0,0,0,.45);-webkit-backdrop-filter:blur(7px) saturate(.95);backdrop-filter:blur(7px) saturate(.95)}
.yk-modalwrap.on{display:flex}
.yk-modal{position:relative;width:100%;max-width:372px;max-height:86vh;overflow:auto;background:var(--card);
 border:1px solid var(--line);border-radius:18px;padding:16px;box-shadow:0 24px 60px rgba(0,0,0,.45)}
.yk-modal h3{margin:0 0 10px;font-size:1.05rem;padding-inline-end:44px;text-align:start}
#yk-custom .yk-x:not(#zz1):not(#zz2):not(#zz3):not(#zz4):not(#zz5),
#yk-statsm .yk-x:not(#zz1):not(#zz2):not(#zz3):not(#zz4):not(#zz5),
#yk-chartm .yk-x:not(#zz1):not(#zz2):not(#zz3):not(#zz4):not(#zz5),
#yk-songsm .yk-x:not(#zz1):not(#zz2):not(#zz3):not(#zz4):not(#zz5),
#yk-artm .yk-x:not(#zz1):not(#zz2):not(#zz3):not(#zz4):not(#zz5){position:absolute!important;top:10px!important;inset-inline-end:10px!important;inset-inline-start:auto!important;width:34px!important;height:34px!important;min-width:34px!important;min-height:34px!important;max-width:34px!important;padding:0!important;border-radius:50%!important;display:grid!important;place-items:center!important;font-size:1rem!important;line-height:1!important;z-index:2!important;flex:none!important}
#yk-statsm button:not(#zz1):not(#zz2):not(#zz3):not(#zz4):not(#zz5),
#yk-chartm button:not(#zz1):not(#zz2):not(#zz3):not(#zz4):not(#zz5),
#yk-songsm button:not(#zz1):not(#zz2):not(#zz3):not(#zz4):not(#zz5),
#yk-artm button:not(#zz1):not(#zz2):not(#zz3):not(#zz4):not(#zz5){color:var(--ink)!important;background:var(--card)!important;border:1px solid var(--line)!important;box-shadow:none!important}
#yk-custom button:not(#zz1):not(#zz2):not(#zz3):not(#zz4):not(#zz5).on,
#yk-statsm button:not(#zz1):not(#zz2):not(#zz3):not(#zz4):not(#zz5).on,
#yk-chartm button:not(#zz1):not(#zz2):not(#zz3):not(#zz4):not(#zz5).on,
#yk-songsm button:not(#zz1):not(#zz2):not(#zz3):not(#zz4):not(#zz5).on,
#yk-artm button:not(#zz1):not(#zz2):not(#zz3):not(#zz4):not(#zz5).on,
#yk-custom button:not(#zz1):not(#zz2):not(#zz3):not(#zz4):not(#zz5)[aria-pressed="true"],
#yk-statsm button:not(#zz1):not(#zz2):not(#zz3):not(#zz4):not(#zz5)[aria-pressed="true"],
#yk-chartm button:not(#zz1):not(#zz2):not(#zz3):not(#zz4):not(#zz5)[aria-pressed="true"],
#yk-songsm button:not(#zz1):not(#zz2):not(#zz3):not(#zz4):not(#zz5)[aria-pressed="true"],
#yk-artm button:not(#zz1):not(#zz2):not(#zz3):not(#zz4):not(#zz5)[aria-pressed="true"]{background:var(--ykpal,var(--gb))!important;color:var(--ykpink,var(--on))!important;border-color:var(--ykpal,var(--gb))!important}
#yk-custom button:not(#zz1):not(#zz2):not(#zz3):not(#zz4):not(#zz5)[aria-pressed="false"],
#yk-statsm button:not(#zz1):not(#zz2):not(#zz3):not(#zz4):not(#zz5)[aria-pressed="false"],
#yk-chartm button:not(#zz1):not(#zz2):not(#zz3):not(#zz4):not(#zz5)[aria-pressed="false"],
#yk-songsm button:not(#zz1):not(#zz2):not(#zz3):not(#zz4):not(#zz5)[aria-pressed="false"],
#yk-artm button:not(#zz1):not(#zz2):not(#zz3):not(#zz4):not(#zz5)[aria-pressed="false"]{color:var(--ink)!important}
#yk-custom .yk-opt:not(#zz1):not(#zz2):not(#zz3):not(#zz4):not(#zz5),
#yk-statsm .yk-opt:not(#zz1):not(#zz2):not(#zz3):not(#zz4):not(#zz5),
#yk-chartm .yk-opt:not(#zz1):not(#zz2):not(#zz3):not(#zz4):not(#zz5),
#yk-songsm .yk-opt:not(#zz1):not(#zz2):not(#zz3):not(#zz4):not(#zz5),
#yk-artm .yk-opt:not(#zz1):not(#zz2):not(#zz3):not(#zz4):not(#zz5){color:var(--ink)!important;background:var(--bg)!important}
#yk-custom .yk-x:not(#zz1):not(#zz2):not(#zz3):not(#zz4):not(#zz5),
#yk-statsm .yk-x:not(#zz1):not(#zz2):not(#zz3):not(#zz4):not(#zz5),
#yk-chartm .yk-x:not(#zz1):not(#zz2):not(#zz3):not(#zz4):not(#zz5),
#yk-songsm .yk-x:not(#zz1):not(#zz2):not(#zz3):not(#zz4):not(#zz5),
#yk-artm .yk-x:not(#zz1):not(#zz2):not(#zz3):not(#zz4):not(#zz5){color:var(--ink)!important;background:var(--card)!important;border:1px solid var(--line)!important;font-weight:700!important}
#yk-custom .yk-chev:not(#zz1):not(#zz2):not(#zz3):not(#zz4):not(#zz5),
#yk-statsm .yk-chev:not(#zz1):not(#zz2):not(#zz3):not(#zz4):not(#zz5),
#yk-chartm .yk-chev:not(#zz1):not(#zz2):not(#zz3):not(#zz4):not(#zz5),
#yk-songsm .yk-chev:not(#zz1):not(#zz2):not(#zz3):not(#zz4):not(#zz5),
#yk-artm .yk-chev:not(#zz1):not(#zz2):not(#zz3):not(#zz4):not(#zz5){color:var(--mute)!important}
.yk-grp{margin-bottom:12px}
#yk-custom .yk-modal{padding:14px 14px 12px}
#yk-custom .yk-grp{margin-bottom:11px}
#yk-custom .yk-lbl{margin:0 0 6px;font-size:.84rem;line-height:1.2}
#yk-custom .yk-colgrid{display:grid!important;grid-template-columns:repeat(5,minmax(0,1fr))!important;gap:6px!important}
#yk-custom .yk-colgrid>*{min-width:0!important;width:100%!important;box-sizing:border-box!important}
#yk-custom .yk-cust{display:flex!important;flex-direction:column!important;align-items:center!important;justify-content:center!important;gap:4px!important;height:54px!important;min-height:54px!important;max-height:54px!important;width:100%!important;min-width:0!important;box-sizing:border-box!important;padding:3px 2px!important;border-radius:12px!important;background:linear-gradient(180deg,rgba(255,255,255,.18) 0%,rgba(255,255,255,.06) 46%,rgba(255,255,255,0) 50%),linear-gradient(#454545,#151515)!important;border:1px solid #eee!important;box-shadow:inset 0 1px 0 rgba(255,255,255,.26),inset 0 -1px 0 rgba(0,0,0,.5)!important;color:#f5f5f5!important;font-size:10.5px!important;line-height:1.05!important;white-space:normal!important;text-align:center!important}
#yk-custom .yk-cust .sw{width:14px!important;height:14px!important;min-width:14px!important;border-radius:50%!important;flex:none!important;display:inline-block!important;margin:0!important;box-shadow:none!important}
#yk-custom .yk-cust.on{background:var(--ykc)!important;border:2px solid var(--ykc)!important;color:var(--ykink)!important;box-shadow:inset 0 1px 0 rgba(255,255,255,.26)!important}
#yk-custom .yk-cust.on .sw{background:transparent!important;border:2px solid var(--ykink)!important;box-shadow:none!important}
#yk-ccm .yk-modal{padding:18px 16px 16px;text-align:center}
#yk-ccm .yk-x{display:none!important}
#yk-custom .yk-hint{font-size:.72rem;color:var(--mute);margin:7px 0 0;line-height:1.45;text-align:start}
#yk-delm .yk-modal{padding:18px 16px 16px;text-align:center}
#yk-delm .yk-x{display:none!important}
#yk-custom #yk-cc-chip .sw{width:14px!important;height:14px!important;min-width:14px!important;border-radius:50%!important;flex:none!important;display:inline-block!important}
#yk-custom #yk-cc-chip{display:flex!important;flex-direction:column!important;align-items:center!important;justify-content:center!important;gap:4px!important;padding:3px 2px!important;line-height:1.05!important;font-size:10.5px!important}
#yk-custom #yk-cc-chip{height:54px!important;min-height:54px!important;max-height:54px!important;width:100%!important;min-width:0!important}
#yk-custom .yk-colgrid #thm{display:contents!important}
#yk-custom .yk-colgrid .yk-crow{display:contents!important}
#yk-custom #thm button{height:54px!important;min-height:54px!important;max-height:54px!important;font-size:10.5px!important;gap:4px!important;padding:3px 2px!important;border-radius:11px!important;white-space:normal!important;line-height:1.05!important;text-align:center!important}
#yk-custom #thm .sw{width:14px!important;height:14px!important}
#yk-custom #thm button.on{background:var(--ykpal,var(--ykc))!important;border-color:var(--ykpal,var(--ykc))!important;color:var(--ykpink,var(--ykink))!important}
#yk-custom #thm button.on .sw{background:transparent!important;border:2px solid var(--ykpink,var(--ykink))!important;box-shadow:none!important}
#yk-custom #thm button:not(.on):not([aria-pressed="true"]):not(#zz1),
#yk-custom #yk-cc-chip:not(.on):not(#zz1){background:linear-gradient(180deg,rgba(255,255,255,.18) 0%,rgba(255,255,255,.06) 46%,rgba(255,255,255,0) 50%),linear-gradient(#454545,#151515)!important;border:1px solid #eee!important;box-shadow:inset 0 1px 0 rgba(255,255,255,.26),inset 0 -1px 0 rgba(0,0,0,.5)!important;color:#f5f5f5!important;border-radius:12px!important}
html[data-theme="light"] #yk-custom #mode button:not(.on):not([aria-pressed="true"]):not(#zz1),
html[data-theme="light"] #yk-custom .yk-grp-shape button:not(.on):not([aria-pressed="true"]):not(#zz1):not(#zz2):not(#zz3):not(#zz4):not(#zz5),
html[data-theme="light"] #yk-custom .yk-cust:not(.on),
html[data-theme="light"] #yk-custom #thm button:not(.on):not([aria-pressed="true"]):not(#zz1),
html[data-theme="light"] #yk-custom #yk-cc-chip:not(.on){border-color:var(--line)!important},
html:not([data-theme]) #yk-custom #mode button:not(.on):not([aria-pressed="true"]):not(#zz1):not(#zz2):not(#zz3):not(#zz4):not(#zz5),
html:not([data-theme]) #yk-custom .yk-grp-shape button:not(.on):not([aria-pressed="true"]):not(#zz1):not(#zz2):not(#zz3):not(#zz4):not(#zz5),
html:not([data-theme]) #yk-custom .yk-cust:not(.on),
html:not([data-theme]) #yk-custom #thm button:not(.on):not([aria-pressed="true"]):not(#zz1),
html:not([data-theme]) #yk-custom #yk-cc-chip:not(.on){border-color:var(--line)!important}
#yk-custom #yk-cc-chip .sw{border:2px solid rgba(255,255,255,.6)!important}
#yk-custom #mode{grid-template-columns:repeat(5,minmax(0,1fr))!important;gap:6px!important}
#yk-custom #mode button{min-width:0!important;width:100%!important;box-sizing:border-box!important}
#yk-custom .yk-grp-shape>div{grid-template-columns:repeat(2,minmax(0,1fr))!important;gap:6px!important}
#yk-custom .yk-grp-shape button{min-width:0!important;width:100%!important;box-sizing:border-box!important}
#yk-custom #mode button{height:38px!important;min-height:38px!important;max-height:38px!important;font-size:11px!important;padding:0 2px!important;border-radius:11px!important}
#yk-custom #mode button:not(.on):not([aria-pressed="true"]):not(#zz1),
#yk-custom .yk-grp-shape button:not(.on):not([aria-pressed="true"]):not(#zz1):not(#zz2):not(#zz3):not(#zz4):not(#zz5){background:linear-gradient(180deg,rgba(255,255,255,.18) 0%,rgba(255,255,255,.06) 46%,rgba(255,255,255,0) 50%),linear-gradient(#454545,#151515)!important;border:1px solid #eee!important;box-shadow:inset 0 1px 0 rgba(255,255,255,.26),inset 0 -1px 0 rgba(0,0,0,.5)!important;color:#f5f5f5!important}
#yk-shape-row{gap:8px}
#yk-shape-row button{height:42px!important;min-height:42px!important;border-radius:11px!important;font-size:.84rem!important;padding:0 10px!important}
#yk-shape-row{grid-template-columns:repeat(2,1fr)!important}
.yk-grp:last-child{margin-bottom:0}
.yk-opt{display:flex;align-items:center;gap:10px;padding:14px 12px;border:1px solid var(--line);border-radius:14px;
 margin-bottom:8px;background:var(--bg);width:100%;text-align:start;font-size:.95rem;font-weight:700}
.yk-opt .yk-chev{margin-inline-start:auto}
.yk-chart{display:flex;gap:8px;align-items:flex-end;height:180px;margin:8px 0 0;direction:inherit}
.yk-chart>div{flex:1;display:flex;flex-direction:column;justify-content:flex-end;align-items:center;height:100%;gap:6px}
.yk-chart i{display:block;width:100%;background:var(--gb);border-radius:8px 8px 3px 3px;opacity:.92}
.yk-chart span{font-size:.7rem;color:var(--mute)}
.yk-li{display:flex;align-items:center;gap:10px;padding:10px 2px;border-top:1px solid var(--line);font-size:.9rem}
.yk-empty{justify-content:center;opacity:.65;border-top:0;padding:18px 2px}
.yk-li:first-of-type{border-top:0}
.yk-rk{width:22px;height:22px;border-radius:50%;background:var(--bg);border:1px solid var(--line);display:grid;
 place-items:center;font-size:.72rem;color:var(--mute);flex:0 0 auto}
.yk-nm{flex:1;font-weight:700}.yk-pl{color:var(--mute);font-size:.76rem}
#yk-custom .yk-crow{display:flex;gap:6px;margin-top:6px}
#yk-custom .yk-crow button{height:34px!important;min-height:34px!important;font-size:11px!important;padding:0 10px!important;border-radius:10px!important;display:flex!important;align-items:center!important;gap:6px!important}
#yk-custom .yk-crow .sw{width:14px!important;height:14px!important;margin:0!important}
#yk-custom #cc{position:absolute;width:1px;height:1px;opacity:0;pointer-events:none}
/*yk-fit1 no-scroll appearance page*/
#t-look:not([hidden]){min-height:calc(100vh - 141px)!important}
body:has(#t-look:not([hidden])) main{padding-bottom:8px!important}
#t-look .card{padding:11px!important;margin-bottom:6px!important}
#t-look .yk-row button{min-height:42px!important}
#t-look .yk-share2{margin-top:6px!important}
.yk-rowbtn{display:flex!important;align-items:center!important;gap:8px!important;width:100%!important;min-height:40px!important;padding:6px 12px!important;border-radius:12px!important;text-align:start!important;font-size:.9rem!important;box-sizing:border-box!important}
.yk-rowbtn .yk-t{flex:1;font-weight:700;font-size:.95rem;text-align:start;color:inherit}
.yk-rowbtn .yk-c{color:inherit;opacity:.72;font-size:.78rem}
.yk-rowbtn .yk-chev{color:inherit;opacity:.72;font-size:.9rem}
#t-look .credit .yk-fb{width:28px!important;height:28px!important;margin:4px auto 2px!important;border-radius:7px!important}
#t-look .credit .yk-fb svg{width:28px!important;height:28px!important;border-radius:7px!important}
</style>
"""
s=s.replace('</head>', CSS+'</head>',1)

# expose stats data
anchor="  try{\n    let h='<p style=\"margin:0 0 8px;font-weight:700\">إحصائيات الاستماع</p>';"
if anchor in s:
    s=s.replace(anchor, "  try{window.__ykStatsData={tot:tot,pl:pl,topA:topA,topS:topS,days:days,nstR:nstR&&nstR.n,nstQ:nstQ&&nstQ.n};}catch(_){}\n"+anchor,1)
    print('lookfix: stats data exposed')
else:
    print('WARN: stats anchor not found')

JS = r"""
<script id="yk-look2-js">
(function(){
var L=function(a,b){try{return (document.documentElement.lang||'').toLowerCase().indexOf('en')===0||window.lang==='en'?b:a}catch(e){return a}};
function el(tag,cls,html){var e=document.createElement(tag);if(cls)e.className=cls;if(html!=null)e.innerHTML=html;return e}
function mk(tag,cls,txt){var e=document.createElement(tag);if(cls)e.className=cls;if(txt!=null)e.textContent=txt;return e}
var look=document.getElementById('t-look');
if(!look)return;
/* ---------- modals ---------- */
function modal(id,title){
  var w=el('div','yk-modalwrap');w.id=id;
  var m=el('div','yk-modal');
  var h=el('h3',null,title);m.appendChild(h);
  var x=mk('button','yk-x','✕');x.type='button';x.onclick=function(){w.classList.remove('on')};m.appendChild(x);
  w.appendChild(m);w.addEventListener('click',function(e){if(e.target===w)w.classList.remove('on')});
  document.body.appendChild(w);return {wrap:w,box:m};
}
var cm=modal('yk-custom',L('تخصيص','Customize'));
var sm=modal('yk-statsm',L('إحصائيات الاستماع','Listening stats'));
var chartM=modal('yk-chartm',L('الرسم البياني','Chart'));
var songsM=modal('yk-songsm',L('الأغاني','Songs'));
var artM=modal('yk-artm',L('المطربين','Artists'));
/* ---------- move existing chip rows into the customize modal ---------- */
var acc=document.getElementById('acc'),mode=document.getElementById('mode'),thm=document.getElementById('thm');
var _cAcc=acc&&acc.closest('.card'),_cMode=mode&&mode.closest('.card'),_cThm=thm&&thm.closest('.card');
var _cGl=document.getElementById('gl')&&document.getElementById('gl').closest('.card');
var shape=document.getElementById('yk-shape-row');
function grp(title,node){
  var g=el('div','yk-grp');g.appendChild(el('p','yk-lbl',title));
  if(node)g.appendChild(node);
  cm.box.appendChild(g);return g;
}
if(mode){mode.style.marginTop='0';grp(L('الخلفية','Background'),mode)}
/* free colour: keep the hidden input, add a «مخصص» chip */
var cc=document.getElementById('cc');
if(thm){
  var gcol=grp(L('اللون','Color'));
  var cgrid=el('div','yk-colgrid');
  cgrid.appendChild(thm);
  if(cc){
    /* keep #thm children exactly the app's theme chips: the app maps them by index */
    /* keep id='cc': the app theme() writes into it and stops if it is missing */
    cm.box.appendChild(cc);
    var cwrap=el('div','yk-crow');
    var cust=mk('button',null,'');cust.id='yk-cc-chip';
    cust.type='button';cust.style.borderStyle='dashed';
    var dot=mk('i','sw');dot.style.background='conic-gradient(#ff5a5a,#ffd45a,#7dff8a,#5ad4ff,#b98aff,#ff5a5a)';cust.appendChild(dot);
    var clab=el('span','yk-clab',L('مخصص','Custom'));cust.appendChild(clab);
    cust.onclick=function(){custIntro()};
    cwrap.appendChild(cust);cgrid.appendChild(cwrap);
  }
  gcol.appendChild(cgrid);
  /* ---------- custom saved colours ---------- */
  var CGRID=cgrid,CUSTK='yk-cust',HINTK='yk-cust-hint2',ARD='٠١٢٣٤٥٦٧٨٩';
  function EN2(){try{return document.documentElement.lang==='en'}catch(e){return false}}
  function custGet(){try{var a=JSON.parse(localStorage.getItem(CUSTK)||'[]');return Array.isArray(a)?a:[]}catch(e){return []}}
  function custSet(a){try{localStorage.setItem(CUSTK,JSON.stringify(a))}catch(e){}}
  function custNum(n){var t=''+n;return EN2()?t:t.split('').map(function(d){return ARD[+d]||d}).join('')}
  function custInk(c){try{var h=c.replace('#','');var r=parseInt(h.substr(0,2),16),g=parseInt(h.substr(2,2),16),b=parseInt(h.substr(4,2),16);return (0.2126*r+0.7152*g+0.0722*b)/255>0.55?'#101010':'#ffffff'}catch(e){return '#ffffff'}}
  function curMode(){try{return (JSON.parse(localStorage.getItem('yk-th')||'{}').m)||''}catch(e){return ''}}
  var dm=null;
  function custConfirm(i,c){
    try{
      if(!dm){
        dm=modal('yk-delm','');
        var h3=dm.box.querySelector('h3');if(h3)h3.style.display='none';
        var dot=el('i','yk-dot');dot.style.cssText='display:inline-block;width:34px;height:34px;border-radius:50%;margin:0 0 10px';
        var ttl=el('div','yk-dt');ttl.style.cssText='font-weight:800;font-size:1rem;margin:0 0 6px;color:var(--ink)';
        var p2=el('p','yk-dp');p2.style.cssText='margin:0 0 14px;font-size:.82rem;line-height:1.5;color:var(--mute)';
        var row=el('div','yk-drow');row.style.cssText='display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:8px';
        var yes=mk('button','yk-dyes','');yes.type='button';yes.style.cssText='height:44px;border-radius:12px;font-weight:800;background:#e5484d;color:#fff;border:0';
        var no=mk('button','yk-dno','');no.type='button';no.style.cssText='height:44px;border-radius:12px;font-weight:700;background:var(--card);color:var(--ink);border:1px solid var(--line)';
        row.appendChild(yes);row.appendChild(no);
        dm.box.appendChild(dot);dm.box.appendChild(ttl);dm.box.appendChild(p2);dm.box.appendChild(row);
        no.onclick=function(){dm.wrap.classList.remove('on')};
        dm.wrap.addEventListener('click',function(e){if(e.target===dm.wrap)dm.wrap.classList.remove('on')});
      }
      dm.box.querySelector('.yk-dot').style.background=c;
      dm.box.querySelector('.yk-dt').textContent=L('مخصص ','Custom ')+custNum(i+1);
      dm.box.querySelector('.yk-dp').textContent=L('تحذف اللون ده من الشبكة؟ تقدر تضيفه تاني في أي وقت.','Remove this colour from the grid? You can add it again anytime.');
      var y=dm.box.querySelector('.yk-dyes'),n2=dm.box.querySelector('.yk-dno');
      y.textContent=L('حذف','Delete');n2.textContent=L('إلغاء','Cancel');
      y.onclick=function(){
        var a=custGet();if(i>=0&&i<a.length)a.splice(i,1);custSet(a);
        dm.wrap.classList.remove('on');paintCust();
      };
      dm.wrap.classList.add('on');
    }catch(_){}
  }
  var im=null;
  function custIntro(){
    try{
      if(!im){
        im=modal('yk-ccm','');
        var h3=im.box.querySelector('h3');if(h3)h3.style.display='none';
        var dot=el('i','yk-dot');
        dot.style.cssText='display:inline-block;width:40px;height:40px;border-radius:50%;margin:0 0 10px;background:conic-gradient(#ff5a5a,#ffd45a,#7dff8a,#5ad4ff,#b98aff,#ff5a5a)';
        var ttl=el('div','yk-dt');ttl.style.cssText='font-weight:800;font-size:1.02rem;margin:0 0 6px;color:var(--ink)';
        var p2=el('p','yk-dp');p2.style.cssText='margin:0 0 14px;font-size:.84rem;line-height:1.55;color:var(--mute)';
        var row=el('div','yk-drow');row.style.cssText='display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:8px';
        var yes=mk('button','yk-cyes','');yes.type='button';yes.style.cssText='height:44px;border-radius:12px;font-weight:800;background:var(--ykc,#e0533d);color:var(--ykink,#fff);border:0';
        var no=mk('button','yk-cno','');no.type='button';no.style.cssText='height:44px;border-radius:12px;font-weight:700;background:var(--card);color:var(--ink);border:1px solid var(--line)';
        row.appendChild(yes);row.appendChild(no);
        im.box.appendChild(dot);im.box.appendChild(ttl);im.box.appendChild(p2);im.box.appendChild(row);
        no.onclick=function(){im.wrap.classList.remove('on')};
      }
      im.box.querySelector('.yk-dt').textContent=L('مخصص','Custom');
      im.box.querySelector('.yk-dp').textContent=L('اللون اللي تختاره بيتحفظ في القائمة على طول باسم «مخصص». مفيش زرار حفظ.','The colour you pick is saved in the list straight away as Custom. No save button.');
      var y=im.box.querySelector('.yk-cyes'),n2=im.box.querySelector('.yk-cno');
      y.textContent=L('تمام، اختار لون','OK, pick a colour');n2.textContent=L('إلغاء','Cancel');
      y.onclick=function(){im.wrap.classList.remove('on');try{cc.click()}catch(e){}};
      im.wrap.classList.add('on');
    }catch(_){try{cc.click()}catch(e){}}
  }
  function custChip(c,i){
    var b=mk('button','yk-cust','');b.type='button';
    b.style.setProperty('--ykc',c);b.style.setProperty('--ykink',custInk(c));
    var d=mk('i','sw');d.style.background=c;b.appendChild(d);
    b.appendChild(el('span','yk-clab',L('مخصص ','Custom ')+custNum(i+1)));
    b.onclick=function(){
      try{theme(c,curMode())}catch(e){}
      [].forEach.call(CGRID.querySelectorAll('button'),function(x){x.classList.remove('on')});
      b.classList.add('on');
    };
    var t=null;
    b.addEventListener('pointerdown',function(){t=setTimeout(function(){custConfirm(i,c)},600)});
    ['pointerup','pointerleave','pointercancel'].forEach(function(ev){b.addEventListener(ev,function(){if(t)clearTimeout(t)})});
    b.addEventListener('contextmenu',function(e){e.preventDefault()});
    return b;
  }
  var _hintShown=false;
  function paintHint(){
    try{
      var h=cm.box.querySelector('#yk-cust-hint');
      if(custGet().length&&(_hintShown||!localStorage.getItem(HINTK))){
        if(!h){h=el('p','yk-hint',L('اضغط مطوّل على أي لون مخصص عشان تمسحه','Long-press any custom colour to remove it'));h.id='yk-cust-hint';gcol.appendChild(h)}
        _hintShown=true;localStorage.setItem(HINTK,'1');
      }else if(h){h.remove()}
    }catch(_){}
  }
  function paintCust(){
    try{
      if(!CGRID)return;
      [].forEach.call(CGRID.querySelectorAll('.yk-cust'),function(e){e.remove()});
      var sel='';try{sel=(JSON.parse(localStorage.getItem('yk-th')||'{}').c)||''}catch(e){}
      custGet().forEach(function(c,i){
        var b=custChip(c,i);CGRID.appendChild(b);
        if(sel&&sel.toLowerCase()===(''+c).toLowerCase())b.classList.add('on');
      });
      paintHint();
    }catch(_){}
  }
  function custAdd(c){
    try{
      if(!c)return;c=(''+c).toLowerCase();
      if(!/^#[0-9a-f]{6}$/.test(c))return;
      var a=custGet(),i=a.indexOf(c);
      if(i<0){a.push(c);custSet(a)}
      paintCust();
    }catch(_){}
  }
  if(cc){
    var _ct=null;
    cc.addEventListener('input',function(){if(_ct)clearTimeout(_ct);_ct=setTimeout(function(){custAdd(cc.value)},900)});
    cc.addEventListener('change',function(){custAdd(cc.value)});
  }
  paintCust();
}
if(shape){shape.style.marginTop='0'}
function paintThemes(){
  try{
    [].forEach.call(document.querySelectorAll('#thm button'),function(b){
      var sw=b.querySelector('.sw');if(!sw)return;
      var c=(sw.style.background||'').trim()||getComputedStyle(sw).backgroundColor;
      var m=c.match(/[0-9]+/g);
      b.style.setProperty('--ykc',c);
      if(m){var r=+m[0],g=+m[1],bl=+m[2];var lum=(0.2126*r+0.7152*g+0.0722*bl)/255;
        b.style.setProperty('--ykink',lum>0.55?'#101010':'#ffffff');}
    });
  }catch(_){}
}
/* ---------- remove the old cards ---------- */
[_cMode,_cThm].forEach(function(c){if(c&&!c.closest('.yk-modal'))c.remove()});
/* #acc and #gl stay in the DOM: the app theme() reads them and stops when they are gone */
[_cAcc,_cGl].forEach(function(c){if(c&&!c.closest('.yk-modal')){cm.box.appendChild(c);c.style.display='none';c.setAttribute('aria-hidden','true')}});
paintThemes();
/* palette accent (exact, never the darkened --gb) + readable ink on it */
(function(){
  var last='';
  function ink(h){ if(!/^#[0-9a-f]{6}$/i.test(h))return '#111111';
    function lin(v){v=v/255;return v<=0.03928?v/12.92:Math.pow((v+0.055)/1.055,2.4)}
    function lum(x){return 0.2126*lin(parseInt(x.substr(1,2),16))+0.7152*lin(parseInt(x.substr(3,2),16))+0.0722*lin(parseInt(x.substr(5,2),16))}
    function cr(a,b){var x=Math.max(a,b),y=Math.min(a,b);return (x+0.05)/(y+0.05)}
    var L=lum(h);return cr(L,1)>=cr(L,lum('#111111'))?'#ffffff':'#111111'; }
  function setPal(){ try{
      var t=JSON.parse(localStorage.getItem('yk-th')||'{}'),c=(t.c||'').trim();
      if(!/^#[0-9a-f]{6}$/i.test(c))return;
      var st=document.documentElement.style;
      st.setProperty('--ykpal',c);
      st.setProperty('--ykpink',ink(c));
      st.setProperty('--gbfill',c);
      st.setProperty('--on',ink(c));
    }catch(_){} }
  setPal();
  try{new MutationObserver(setPal).observe(document.documentElement,{attributes:true,attributeFilter:['style','data-theme']});}catch(_){}
})();
/* ---------- X on the online player row stops the song (like the Quran player's X); the big player's X only closes ---------- */
(function(){
  function stopAll(){
    try{if(typeof a!=='undefined'&&a){a.pause()}}catch(_){}
    try{if(typeof o!=='undefined'&&o){o.pause()}}catch(_){}
    try{if(window.YK&&YK.radioStop)YK.radioStop()}catch(_){}
    try{if(typeof q!=='undefined'&&q&&q.length)q.length=0}catch(_){}
    try{if(typeof qi!=='undefined')qi=-1}catch(_){}
    try{if(typeof info==='function')info()}catch(_){}
    try{if(typeof rq==='function')rq()}catch(_){}
    try{var t=document.getElementById('ttl'),r=document.getElementById('art');
      if(t)t.textContent='';if(r)r.textContent='';}catch(_){}
  }
  document.addEventListener('click',function(e){
    var el=e.target;if(!el||!el.closest)return;if(!el.closest('#yk-onx'))return;
    stopAll();var p=document.getElementById('onnp');if(p)p.hidden=true;
  },true);
})();
/* ---------- new cards in order ---------- */
var first=look.firstElementChild;
var lookCard=el('div','card');
var lrow=el('button','yk-row yk-rowbtn','<span class="yk-t">'+L('المظهر','Appearance')+'</span>'+
  '<span class="yk-c">'+L('تخصيص الألوان والأزرار','Colors and buttons')+'</span><span class="yk-chev">›</span>');
lrow.type='button';lookCard.appendChild(lrow);
lookCard.style.cursor='pointer';
function shapeGrp(){
  var sh=document.getElementById('yk-shape-row');if(!sh)return;
  var par=sh.parentNode;
  if(par&&par.classList&&par.classList.contains('yk-grp-shape'))return;
  var g=el('div','yk-grp yk-grp-shape');g.appendChild(el('p','yk-lbl',L('شكل الأزرار','Button shape')));
  g.appendChild(sh);cm.box.appendChild(g);
  /* drop the empty card/group the app left behind after the row moved out */
  [].slice.call(cm.box.children).forEach(function(c){
    if(c===g)return;
    if(!c.classList)return;
    if(!(c.classList.contains('yk-grp')||c.classList.contains('card')))return;
    if(c.querySelector('button')||c.querySelector('input')||c.querySelector('select'))return;
    if(c.style&&c.style.display==='none')return;
    if(c.textContent.trim().length<=24)c.remove();
  });
}
function relang(){
  try{
    cm.box.querySelector('h3').textContent=L('تخصيص','Customize');
    sm.box.querySelector('h3').textContent=L('إحصائيات الاستماع','Listening stats');
    chartM.box.querySelector('h3').textContent=L('الرسم البياني','Chart');
    songsM.box.querySelector('h3').textContent=L('الأغاني','Songs');
    artM.box.querySelector('h3').textContent=L('المطربين','Artists');
    var c=cm.box.querySelector('#yk-cc-chip .yk-clab');if(c)c.textContent=L('مخصص','Custom');
    var lb=cm.box.querySelector('.yk-grp-shape .yk-lbl');if(lb)lb.textContent=L('شكل الأزرار','Button shape');
    var _bkI=document.getElementById('bkI');if(_bkI)_bkI.textContent=L('استرجاع النسخة','Restore backup');
    var _bkE=document.getElementById('bkE');if(_bkE)_bkE.textContent=L('نسخة احتياطية','Backup');
    var _tt=document.querySelector('#yk-tools .yk-lbl');if(_tt)_tt.textContent=L('أدوات','Tools');
    var _upd2=document.getElementById('updc');if(_upd2){var _up2=_upd2.querySelector('p');if(_up2)_up2.textContent=L('تحديث البرنامج','App update')}
    var _shT=document.querySelector('#yk-share .yk-t');if(_shT)_shT.textContent=L('شارك البرنامج','Share the app');
    var _shC=document.querySelector('#yk-share .yk-c');if(_shC)_shC.textContent=L('لينك أو ملف البرنامج','link or the app file');
    var _ch=cm.box.querySelector('#yk-cust-hint');if(_ch)_ch.textContent=L('اضغط مطوّل على أي لون مخصص عشان تمسحه','Long-press any custom colour to remove it');
    if(typeof paintCust==='function')paintCust();
  }catch(_){}
}
lookCard.onclick=function(){try{relang();paintThemes();shapeGrp()}catch(_){}cm.wrap.classList.add('on')};
/* keep the redesigned labels in step with the language button, not only when the card is opened */
var _lngBtn=document.getElementById('lng');
if(_lngBtn)_lngBtn.addEventListener('click',function(){setTimeout(function(){try{relang()}catch(_){}} ,0)});
setTimeout(function(){try{shapeGrp()}catch(_){}},1500);
look.insertBefore(lookCard,first);
var upd=document.getElementById('updc');
if(upd){
  var p=upd.querySelector('p');if(p)p.textContent=L('تحديث البرنامج','App update');
  var sr=upd.querySelector('.sr');if(sr)sr.style.display='none';
  var row=upd.querySelector('.row');if(row){row.style.marginTop='8px';row.querySelector('button').textContent=L('ابحث عن تحديث','Check for update')}
  look.insertBefore(upd,lookCard.nextSibling);
}
/* share */
var shareCard=el('div','card');shareCard.id='yk-share';
var shareRow=el('div','yk-row');
shareRow.appendChild(mk('span','yk-t',L('شارك البرنامج','Share the app')));
shareRow.appendChild(mk('span','yk-c',L('لينك أو ملف البرنامج','link or the app file')));
shareCard.appendChild(shareRow);
var shUrl='https://github.com/yousaking1985/YouSaKinG-Updates/releases/latest/download/YouSaKinG.apk';
var sh2=el('div','yk-share2');
var shLink=mk('button',null,'Link');shLink.type='button';shLink.id='yk-sh-link';
shLink.onclick=function(){
  var txt=L('YouSaKinG — حمّل آخر إصدار من هنا: ','YouSaKinG — get the latest version here: ')+shUrl;
  try{if(window.YK&&YK.share){YK.share(txt);return}}catch(e){}
  try{if(window.YkNative&&YkNative.share){YkNative.share(txt);return}}catch(e){}
  try{if(navigator.share){navigator.share({text:txt,url:shUrl});return}}catch(e){}
  try{window.open(shUrl,'_blank')}catch(e){}
};
var shSrc=mk('button',null,'Source');shSrc.type='button';shSrc.id='yk-sh-src';
shSrc.onclick=function(){
  try{if(window.YK&&YK.shareApk){YK.shareApk();return}}catch(e){}
  try{if(window.YkNative&&YkNative.shareApk){YkNative.shareApk();return}}catch(e){}
};
sh2.appendChild(shLink);sh2.appendChild(shSrc);shareCard.appendChild(sh2);
/* developer Facebook page: the url is filled in by the owner, so it stays empty until then */
var FB_URL='https://www.facebook.com/You5a';
var _fb=document.querySelector('.credit .yk-fb');
if(_fb){if(FB_URL){_fb.href=FB_URL}else{_fb.removeAttribute('href')}}
if(upd)look.insertBefore(shareCard,upd.nextSibling);else look.insertBefore(shareCard,lookCard.nextSibling);
/* ---------- stats ---------- */
var sc=document.getElementById('statsc');
function statLine(){
  var d=window.__ykStatsData||{};var t=document.querySelector('#statsc .yk-c');
  var v=(d.tot!=null?fmtT(d.tot):'-')+' · '+(d.pl||0)+' '+L('تشغيل','plays');
  if(t)t.textContent=v;
}
function renderStats(){
  var d=window.__ykStatsData||{};
  /* line */
  if(sc){
    sc.innerHTML='';
    var r=el('button','yk-row yk-rowbtn');r.type='button';
    r.appendChild(mk('span','yk-t',L('إحصائيات الاستماع','Listening stats')));
    r.appendChild(mk('span','yk-c',(d.tot!=null?fmtT(d.tot):'-')+' · '+(d.pl||0)+' '+L('تشغيل','plays')));
    r.appendChild(mk('span','yk-chev','▾'));
    sc.appendChild(r);sc.style.cursor='pointer';
    sc.onclick=function(){relang();fillStatsMenu();sm.wrap.classList.add('on')};
  }
  try{buildSubs()}catch(_){}
}
function buildSubs(){
  var d=window.__ykStatsData||{};
  /* chart */
  var cb=chartM.box;cb.querySelectorAll('.yk-body').forEach(function(n){n.remove()});
  var cbody=el('div','yk-body');
  var days=d.days||[];var mx=0;days.forEach(function(x){if(x.v>mx)mx=x.v});
  if(!mx){cbody.appendChild(mk('div','yk-li yk-empty',L('لسه مفيش بيانات استماع','No listening data yet')))}
  else{
  var ch=el('div','yk-chart');
  days.forEach(function(x){var c=el('div');var b=document.createElement('i');
    b.style.height=Math.max(4,Math.round(x.v/mx*100))+'%';c.appendChild(b);
    c.appendChild(mk('span',null,x.l));ch.appendChild(c)});
  cbody.appendChild(ch);}
  cb.appendChild(cbody);
  /* songs */
  var sb=songsM.box;sb.querySelectorAll('.yk-body').forEach(function(n){n.remove()});
  var sbody=el('div','yk-body');var ts=d.topS||[];
  if(!ts.length)sbody.appendChild(mk('div','yk-li yk-empty',L('لسه مفيش بيانات استماع','No listening data yet')));
  ts.forEach(function(x,i){var r=el('div','yk-li');r.appendChild(mk('span','yk-rk',String(i+1)));
    r.appendChild(mk('span','yk-nm',x.t));r.appendChild(mk('span','yk-pl',x.p+' '+L('مرة','plays')));sbody.appendChild(r)});
  sb.appendChild(sbody);
  /* artists */
  var ab=artM.box;ab.querySelectorAll('.yk-body').forEach(function(n){n.remove()});
  var abody=el('div','yk-body');var ta=d.topA||[];
  if(!ta.length)abody.appendChild(mk('div','yk-li yk-empty',L('لسه مفيش بيانات استماع','No listening data yet')));
  ta.forEach(function(x,i){var r=el('div','yk-li');r.appendChild(mk('span','yk-rk',String(i+1)));
    r.appendChild(mk('span','yk-nm',x[0]));r.appendChild(mk('span','yk-pl',x[1]+' '+L('مرة','plays')));abody.appendChild(r)});
  ab.appendChild(abody);

}
function fillStatsMenu(){
  var b=sm.box;b.querySelectorAll('.yk-body').forEach(function(n){n.remove()});
  var body=el('div','yk-body');
  [[L('الرسم البياني','Chart'),chartM],[L('الأغاني','Songs'),songsM],[L('المطربين','Artists'),artM]].forEach(function(it){
    var o=mk('button','yk-opt',it[0]);var _ch=mk('span','yk-chev','›');o.appendChild(_ch);o.type='button';
    o.onclick=function(){relang();try{buildSubs()}catch(_){}it[1].wrap.classList.add('on')};body.appendChild(o)});
  b.appendChild(body);
}
if(sc){
  var row=el('div','yk-row');
  row.appendChild(mk('span','yk-t',L('إحصائيات الاستماع','Listening stats')));
  row.appendChild(mk('span','yk-c','-'));
  row.appendChild(mk('span','yk-chev','▾'));
  sc.innerHTML='';sc.appendChild(row);sc.style.cursor='pointer';
  sc.onclick=function(){relang();renderStats();fillStatsMenu();sm.wrap.classList.add('on')};
  var tools=el('div','card');tools.id='yk-tools';
  tools.appendChild(el('p','yk-lbl',L('أدوات','Tools')));
  var bk=document.getElementById('bkE');
  var bki=document.getElementById('bkI');
  var bcard0=document.getElementById('bgc');
  var bkcard0=bk&&bk.closest('.card');
  var r1=el('div','row');r1.style.marginTop='0';
  if(bk){bk.textContent=L('نسخة احتياطية','Backup');bk.style.cssText='flex:1 1 0;min-width:0;min-height:44px;padding:6px 8px;border-radius:12px;font-size:.85rem';r1.appendChild(bk)}
  if(bki){bki.textContent=L('استرجاع النسخة','Restore backup');bki.className='';bki.style.cssText='flex:1 1 0;min-width:0;min-height:44px;padding:6px 8px;border-radius:12px;font-size:.85rem';r1.appendChild(bki)}
  tools.appendChild(r1);
  var bg=document.getElementById('bgbtn');
  if(bg){bg.textContent=L('التشغيل في الخلفية','Background playback');bg.style.cssText='flex:1 1 100%;min-height:44px;padding:6px 12px;border-radius:12px;font-size:.85rem';var r2=el('div','row');r2.style.marginTop='8px';r2.appendChild(bg);tools.appendChild(r2)}
  var bkt=document.getElementById('bkT');if(bkt){bkt.style.display='none';tools.appendChild(bkt)}
  var bkm=document.getElementById('bkm');if(bkm){bkm.style.display='none';tools.appendChild(bkm)}
  var bgst=document.getElementById('bgst');if(bgst){bgst.style.marginTop='6px';tools.appendChild(bgst)}
  look.insertBefore(tools,sc);
  var _inst=document.getElementById('inst'),_instC=_inst&&_inst.closest('.card'),_cr=look.querySelector('.credit');
  if(_instC){
    _instC.style.display=_inst.hidden?'none':'';
    try{new MutationObserver(function(){_instC.style.display=_inst.hidden?'none':''}).observe(_inst,{attributes:true,attributeFilter:['hidden']})}catch(e){}
    if(_cr)look.insertBefore(_instC,_cr);
  }
  if(bcard0)bcard0.remove();
  if(bkcard0&&bkcard0!==tools)bkcard0.remove();
  look.insertBefore(sc,shareCard.nextSibling);
}
/* keep the line fresh whenever the app refreshes stats */
var _st=window.stats;
if(typeof _st==='function'){
  window.stats=function(){try{_st.apply(this,arguments)}catch(e){};try{renderStats()}catch(e){}};
}
try{renderStats()}catch(e){}
var nav=document.querySelector('nav');
document.querySelectorAll('nav button').forEach(function(b){b.addEventListener('click',function(){
  if(b.dataset&&b.dataset.t==='look'){setTimeout(function(){try{renderStats()}catch(e){}},0)}})});
})();
</script>
"""
SHARE_APK = """        @JavascriptInterface
        public void shareApk() {
            runOnUiThread(() -> {
                try {
                    java.io.File dir = new java.io.File(getCacheDir(), "updates");
                    dir.mkdirs();
                    java.io.File[] _old = dir.listFiles();
                    if (_old != null) { for (java.io.File _f : _old) { try { if (_f.isFile() && _f.getName().startsWith("YouSaKinG") && _f.getName().endsWith(".apk")) _f.delete(); } catch (Throwable _t) { } } }
                    String vn = "";
                    try { vn = getPackageManager().getPackageInfo(getPackageName(), 0).versionName; } catch (Throwable t) { }
                    if (vn == null) vn = "";
                    vn = vn.replaceAll("[^0-9A-Za-z._-]", "");
                    java.io.File out = new java.io.File(dir, vn.length() > 0 ? ("YouSaKinG-" + vn + ".apk") : "YouSaKinG.apk");
                    java.io.File src = new java.io.File(getApplicationInfo().sourceDir);
                    try (java.io.InputStream in = new java.io.FileInputStream(src);
                         java.io.OutputStream os = new java.io.FileOutputStream(out)) {
                        byte[] buf = new byte[65536];
                        int n;
                        while ((n = in.read(buf)) > 0) os.write(buf, 0, n);
                    }
                    android.net.Uri u = androidx.core.content.FileProvider.getUriForFile(MainActivity.this, getPackageName() + ".updates", out);
                    android.content.Intent i = new android.content.Intent(android.content.Intent.ACTION_SEND);
                    i.setType("application/vnd.android.package-archive");
                    i.putExtra(android.content.Intent.EXTRA_STREAM, u);
                    i.addFlags(android.content.Intent.FLAG_GRANT_READ_URI_PERMISSION);
                    startActivity(android.content.Intent.createChooser(i, "\u0645\u0634\u0627\u0631\u0643\u0629"));
                } catch (Throwable th) { }
            });
        }

"""

# --- accent split: pure palette colour for fills, the readable one stays for text ---
_pats=[('background:var(--gb)','background:var(--gbfill,var(--gb))'),
       ('border-color:var(--gb)','border-color:var(--gbfill,var(--gb))'),
       ('border-inline-start-color:var(--gb)','border-inline-start-color:var(--gbfill,var(--gb))'),
       ('border:2px solid var(--gb)','border:2px solid var(--gbfill,var(--gb))'),
       ('border:1px solid var(--gb)','border:1px solid var(--gbfill,var(--gb))'),
       ('outline:2px solid var(--gb)','outline:2px solid var(--gbfill,var(--gb))'),
       ('accent-color:var(--gb)','accent-color:var(--gbfill,var(--gb))')]
for _a,_b in _pats:
    _n=s.count(_a)
    if _n: s=s.replace(_a,_b)
    print('accent fill %s -> %d'%(_a,_n))
# Pro keeps the user's colour instead of forcing the YouSa lime
_n=s.count("theme('#D5FE00','black')")
s=s.replace("theme('#D5FE00','black')","theme(curC(),'black')")
print('pro keeps current accent -> %d'%_n)
# one-time migration must not overwrite the accent colour any more
_n2=s.count("ls('yk-skin',1);ls('yk-th',{c:'#D5FE00',m:'black',g:0})")
s=s.replace("ls('yk-skin',1);ls('yk-th',{c:'#D5FE00',m:'black',g:0})","ls('yk-skin',1)")
print('migration colour override removed -> %d'%_n2)
s=s.replace('</body>', JS+'</body>',1)
# --- selected accent chip: same 1px border as its unselected siblings ---
_FLAT=('<style id="yk-flat-on">'
 'html body #mode>button.on.on:not(#zz1):not(#zz2):not(#zz3):not(#zz4):not(#zz5),'
 'html body #thm>button.on.on:not(#zz1):not(#zz2):not(#zz3):not(#zz4):not(#zz5){'
 'border:1px solid #eee!important;box-shadow:inset 0 1px 0 rgba(255,255,255,.26)!important}'
 'html[data-theme="light"] body #mode>button.on.on:not(#zz1):not(#zz2):not(#zz3):not(#zz4):not(#zz5),'
 'html[data-theme="light"] body #thm>button.on.on:not(#zz1):not(#zz2):not(#zz3):not(#zz4):not(#zz5){'
 'border:1px solid var(--line)!important}'
 '</style>')
s=re.sub(r'<style id="yk-flat-on">.*?</style>','',s,flags=re.S)
s=s.replace('</body>', _FLAT+'</body>', 1)
print('flat accent chip border -> %d'%s.count('id="yk-flat-on"'))
io.open(p,'w',encoding='utf-8').write(s)
print('lookfix applied: %d bytes'%len(s))
