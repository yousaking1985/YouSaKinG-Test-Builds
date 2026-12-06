#!/usr/bin/env python3
"""Give the push notification its text from the app's own resources, so every
device shows it in its own language (Arabic by default, English on English
devices). Purely additive: only two new strings per language file. Idempotent."""
import io, os, sys

ROOT = sys.argv[1] if len(sys.argv) > 1 else 'src'
RES = os.path.join(ROOT, 'app/src/main/res')

STRINGS = {
    'values': [
        ('yk_upd_title', 'تحديث جديد متاح: الإصدار %1$s'),
        ('yk_upd_body', 'اضغط لفتح البرنامج وتنزيل التحديث'),
    ],
    'values-en': [
        ('yk_upd_title', 'New update available: version %1$s'),
        ('yk_upd_body', 'Tap to open the app and download the update'),
    ],
}

for folder, items in STRINGS.items():
    path = os.path.join(RES, folder, 'strings.xml')
    if not os.path.exists(path):
        os.makedirs(os.path.dirname(path), exist_ok=True)
        io.open(path, 'w', encoding='utf-8').write(
            '<?xml version="1.0" encoding="utf-8"?>\n<resources>\n</resources>\n')
        print('created:', path)
    s = io.open(path, encoding='utf-8').read()
    add = ''
    for name, value in items:
        if 'name="%s"' % name in s:
            continue
        v = value.replace('&', '&amp;').replace('<', '&lt;').replace('>', '&gt;')
        add += '    <string name="%s">%s</string>\n' % (name, v)
    if not add:
        print('already present:', path)
        continue
    if '</resources>' not in s:
        raise SystemExit('no </resources> in ' + path)
    s = s.replace('</resources>', add + '</resources>', 1)
    io.open(path, 'w', encoding='utf-8', newline='').write(s)
    print('patched:', path)
print('locfix done')
