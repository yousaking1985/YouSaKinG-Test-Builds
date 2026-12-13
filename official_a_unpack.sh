set -e
(
cat srcb64/r00.txt srcb64/r01.txt srcb64/r02.txt srcb64/r03.txt srcb64/r04.txt srcb64/t05.txt srcb64/t06.txt srcb64/t07.txt | base64 -d > src.zip
unzip -q src.zip -d src
W=src/app/src/main/assets/www
echo "$(cd $W && md5sum yk57.js index.html)"
test "$(md5sum < $W/yk57.js | cut -d' ' -f1)" = "2c652140d4e32c608ae35b9f949fc4f2"
test "$(md5sum < $W/playback-rows.js | cut -d" " -f1)" = "4c839c461a9b808327cfef9fabca4c69"
base64 -d 1-d397.txt > $W/dots.js
test "$(md5sum < $W/dots.js | cut -d' ' -f1)" = "c5fcab4b9b75ba28a946ec0dac853229"
echo "dots.js $(md5sum < $W/dots.js | cut -d' ' -f1)"
python3 headfix.py $W/index.html
test "$(md5sum < $W/index.html | cut -d' ' -f1)" = "7f72d7058aefa9ea571218a44dbf292b"
echo "index.html after headfix $(md5sum < $W/index.html | cut -d' ' -f1) size $(wc -c < $W/index.html)"
python3 kbfix.py $W/index.html
python3 updfix.py src
grep -q "setAndAllowWhileIdle" src/app/src/main/java/com/YouSaKinG/app/UpdateReceiver.java || { echo "updfix did not apply (UpdateReceiver)"; exit 1; }
grep -q "testNotify" src/app/src/main/java/com/YouSaKinG/app/MainActivity.java || { echo "updfix did not apply (MainActivity)"; exit 1; }
echo "updfix applied: $(grep -c . src/app/src/main/java/com/YouSaKinG/app/UpdateReceiver.java) lines in UpdateReceiver"
python3 fcmfix.py src
grep -q "firebase-messaging" src/app/build.gradle || { echo "fcmfix did not apply (dependency)"; exit 1; }
grep -q "YkFcmService" src/app/src/main/AndroidManifest.xml || { echo "fcmfix did not apply (manifest)"; exit 1; }
grep -q "YkFcm.init" src/app/src/main/java/com/YouSaKinG/app/MainActivity.java || { echo "fcmfix did not apply (MainActivity)"; exit 1; }
echo "fcmfix applied: $(grep -c firebase src/app/build.gradle) firebase lines in app/build.gradle"
python3 locfix.py src
grep -q "yk_upd_title" src/app/src/main/res/values/strings.xml || { echo "locfix did not apply (ar)"; exit 1; }
grep -q "yk_upd_title" src/app/src/main/res/values-en/strings.xml || { echo "locfix did not apply (en)"; exit 1; }
echo "locfix applied: notification text in the app language"
python3 - <<'PY'
import re,glob
for p in glob.glob('src/app/src/main/res/values*/strings.xml'):
    t=open(p,encoding='utf-8').read()
    t=re.sub(r'(<string name="app_name"[^>]*>)[^<]*(</string>)',r'\1YouSaKinG Test\2',t)
    open(p,'w',encoding='utf-8').write(t)
m='src/app/src/main/AndroidManifest.xml'
t=open(m,encoding='utf-8').read()
t=re.sub(r'(android:label=")(?!@)[^"]*(")',r'\1YouSaKinG Test\2',t,count=1)
open(m,'w',encoding='utf-8').write(t)
PY
grep -rIl "YouSaKinG-Updates" src | while read f; do sed -i 's#YouSaKinG-Updates#YouSaKinG-Updates-test-disabled#g' "$f"; echo "update url neutralised in $f"; done
grep -rIn "YouSaKinG-Updates" src | cut -c1-180
python3 lookfix.py src
grep -q 'id="yk-look2-css"' src/app/src/main/assets/www/index.html || { echo "lookfix did not apply (css)"; exit 1; }
grep -q 'id="yk-look2-js"' src/app/src/main/assets/www/index.html || { echo "lookfix did not apply (js)"; exit 1; }
grep -q 'yk-statsm' src/app/src/main/assets/www/index.html || { echo "lookfix did not apply (stats)"; exit 1; }
echo "lookfix applied: index.html $(md5sum < src/app/src/main/assets/www/index.html | cut -d' ' -f1) size $(wc -c < src/app/src/main/assets/www/index.html)"
python3 - <<'PY3'
import io, sys
p = 'src/app/src/main/assets/www/index.html'
t = io.open(p, encoding='utf-8').read()
old = 'if(wasEmpty&&qi<0&&lib.length){q=libOrder();go(0)}'
n = t.count(old)
if n != 1:
    sys.exit('autooff: play-on-import marker found %d times, expected 1' % n)
io.open(p, 'w', encoding='utf-8').write(t.replace(old, ''))
print('autooff: no import path starts playback any more')
PY3
if grep -q 'wasEmpty&&qi<0' src/app/src/main/assets/www/index.html; then echo "autooff did not apply"; exit 1; fi
grep -c 'if(qi<0&&lib.length&&!window.__noAuto)' src/app/src/main/assets/www/index.html | sed 's/^/autooff: manual-import guard still there (lines): /'
python3 - <<'PY4'
import io, sys
p = 'src/app/src/main/assets/www/index.html'
t = io.open(p, encoding='utf-8').read()
old = '#t-look:not([hidden]){min-height:calc(100vh - 141px)!important}'
if t.count(old) != 1:
    sys.exit('padrevert: look-page rule found %d times, expected 1' % t.count(old))
print('padrevert: the look page keeps the 5.3.8 rule (100vh - 141px), no bottom padding')
PY4
grep -qF '#t-look:not([hidden]){min-height:calc(100vh - 141px)!important}' src/app/src/main/assets/www/index.html || { echo "padrevert did not apply"; exit 1; }
if grep -qF 'min-height:calc(100vh - 205px)' src/app/src/main/assets/www/index.html; then echo "padrevert: old padfix min-height still present"; exit 1; fi
if grep -qF 'padding-bottom:calc(64px + env(safe-area-inset-bottom,0px))!important' src/app/src/main/assets/www/index.html; then echo "padrevert: 64px bottom padding still present"; exit 1; fi
echo "padrevert verified: #t-look carries no bottom padding"
python3 - <<'PY5'
import io, sys
p = 'src/app/src/main/assets/www/index.html'
t = io.open(p, encoding='utf-8').read()
old = """  try{const v=window.YK&&typeof YK.appVersion==='function'?YK.appVersion():'';$('ver').textContent=v?('v'+v):''}catch(_){}"""
new = """  try{const v=window.YK&&typeof YK.appVersion==='function'?YK.appVersion():'';const el=$('ver');if(!v){el.textContent=''}else if(/-test$/i.test(v)){el.style.position='relative';el.innerHTML='<i style="position:absolute;bottom:100%;left:0;right:0;text-align:center;font-style:normal;font-size:9px;letter-spacing:.1em;opacity:.75;line-height:1;white-space:nowrap">test</i>';const b=document.createElement('span');b.textContent='v'+v.replace(/-test$/i,'');el.appendChild(b)}else{el.textContent='v'+v}}catch(_){}"""
n = t.count(old)
if n != 1:
    sys.exit('testlabel: header version line found %d times, expected 1' % n)
io.open(p, 'w', encoding='utf-8').write(t.replace(old, new))
print('testlabel: test builds show the word test above the version')
PY5
grep -q 'position:absolute;bottom:100%' src/app/src/main/assets/www/index.html || { echo "testlabel did not apply"; exit 1; }
grep -q "el.textContent='v'+v" src/app/src/main/assets/www/index.html || { echo "testlabel did not apply (plain branch)"; exit 1; }
python3 - <<'PY6'
import io, sys, re
W = 'src/app/src/main/assets/www/index.html'
R = 'src/app/src/main/java/com/YouSaKinG/app/RadioService.java'
M = 'src/app/src/main/java/com/YouSaKinG/app/MasperoMint.java'
NAME = '\u0627\u0644\u0646\u064a\u0644 \u0644\u0644\u062f\u0631\u0627\u0645\u0627'

t = io.open(W, encoding='utf-8').read()
if 'id="r-msnile"' in t:
    sys.exit('nilefix: station already present')
i = t.index('id="r-msmiddle"')
start = t.rindex('<div class="station">', 0, i)
end = t.index('</button></div>', i) + len('</button></div>')
new = t[start:end].replace('id="r-msmiddle"', 'id="r-msnile"')
new = re.sub(r'<b>[^<]*</b>', '<b>' + NAME + '</b>', new, count=1)
new = re.sub(r'<small>[^<]*</small>', '<small>\u0645\u0633\u0644\u0633\u0644\u0627\u062a \u00b7 \u0645\u0627\u0633\u0628\u064a\u0631\u0648</small>', new, count=1)
new = re.sub(r'aria-label="[^"]*"', 'aria-label="\u062a\u0634\u063a\u064a\u0644 ' + NAME + '"', new, count=1)
t = t[:end] + new + t[end:]
if t.count("'msmiddle']") != 1:
    sys.exit('nilefix: station wiring anchor missing')
t = t.replace("'msmiddle']", "'msmiddle','msnile']")
io.open(W, 'w', encoding='utf-8').write(t)

lines = io.open(M, encoding='utf-8').read().split('\n')
k = [n for n, l in enumerate(lines) if l.strip() == 'if ("msmiddle".equals(id)) return 16;']
if len(k) != 1:
    sys.exit('nilefix: mint anchor found %d times' % len(k))
lines.insert(k[0] + 1, '        if ("msnile".equals(id)) return 19;')
io.open(M, 'w', encoding='utf-8').write('\n'.join(lines))

lines = io.open(R, encoding='utf-8').read().split('\n')
k = [n for n, l in enumerate(lines) if l.strip() == 'if ("msmiddle".equals(id)) return "' + '\u0627\u0644\u0634\u0631\u0642 \u0627\u0644\u0623\u0648\u0633\u0637' + '";']
if len(k) != 1:
    sys.exit('nilefix: title anchor found %d times' % len(k))
lines.insert(k[0] + 1, '        if ("msnile".equals(id)) return "' + NAME + '";')
r = '\n'.join(lines)
if r.count('|| "msmiddle".equals(id);') != 1:
    sys.exit('nilefix: isMs anchor missing')
r = r.replace('|| "msmiddle".equals(id);', '|| "msmiddle".equals(id) || "msnile".equals(id);')
if r.count('|| "msmiddle".equals(id) || RCNAMES.containsKey(id)') != 1:
    sys.exit('nilefix: supported anchor missing')
r = r.replace('|| "msmiddle".equals(id) || RCNAMES.containsKey(id)', '|| "msmiddle".equals(id) || "msnile".equals(id) || RCNAMES.containsKey(id)')
io.open(R, 'w', encoding='utf-8').write(r)
print('nilefix: nile drama added inside the maspero block, same capture path')
PY6
grep -q 'id="r-msnile"' src/app/src/main/assets/www/index.html || { echo "nilefix did not apply (station)"; exit 1; }
grep -q "'msmiddle','msnile'" src/app/src/main/assets/www/index.html || { echo "nilefix did not apply (wiring)"; exit 1; }
grep -q 'if ("msnile".equals(id)) return 19;' src/app/src/main/java/com/YouSaKinG/app/MasperoMint.java || { echo "nilefix did not apply (mint 19)"; exit 1; }
grep -q 'if ("msnile".equals(id)) return "' src/app/src/main/java/com/YouSaKinG/app/RadioService.java || { echo "nilefix did not apply (title)"; exit 1; }
grep -q '|| "msnile".equals(id);' src/app/src/main/java/com/YouSaKinG/app/RadioService.java || { echo "nilefix did not apply (isMs)"; exit 1; }
grep -q '|| "msnile".equals(id) || RCNAMES' src/app/src/main/java/com/YouSaKinG/app/RadioService.java || { echo "nilefix did not apply (supported)"; exit 1; }
if grep -q 'r-msdrama' src/app/src/main/assets/www/index.html; then echo "nilefix added a drama-section entry"; exit 1; fi
echo "nilefix verified: one station, no other section touched"
python3 - <<'PY7'
import io, sys, re
W = 'src/app/src/main/assets/www/index.html'
R = 'src/app/src/main/java/com/YouSaKinG/app/RadioService.java'
M = 'src/app/src/main/java/com/YouSaKinG/app/MasperoMint.java'
ZAMAN = '\u0645\u0627\u0633\u0628\u064a\u0631\u0648 \u0632\u0645\u0627\u0646'
CINEMA = '\u0627\u0644\u0646\u064a\u0644 \u0633\u064a\u0646\u0645\u0627'
D_ZAMAN = '\u0623\u0631\u0634\u064a\u0641 \u0645\u0633\u0644\u0633\u0644\u0627\u062a \u0648\u0628\u0631\u0627\u0645\u062c \u00b7 \u0645\u0627\u0633\u0628\u064a\u0631\u0648'
D_CINEMA = '\u0623\u0641\u0644\u0627\u0645 \u00b7 \u0645\u0627\u0633\u0628\u064a\u0631\u0648'
PLAY = '\u062a\u0634\u063a\u064a\u0644'

def clone(t, base_id, new_id, name, desc):
    i = t.index('id="' + base_id + '"')
    start = t.rindex('<div class="station">', 0, i)
    end = t.index('</button></div>', i) + len('</button></div>')
    s = t[start:end].replace('id="' + base_id + '"', 'id="' + new_id + '"')
    s = re.sub(r'<b>[^<]*</b>', '<b>' + name + '</b>', s, count=1)
    s = re.sub(r'<small>[^<]*</small>', '<small>' + desc + '</small>', s, count=1)
    s = re.sub(r'aria-label="[^"]*"', 'aria-label="' + PLAY + ' ' + name + '"', s, count=1)
    return t[:end] + s + t[end:]

t = io.open(W, encoding='utf-8').read()
if 'id="r-mszaman"' in t or 'id="r-mscinema"' in t:
    sys.exit('maspero3: stations already present')
if 'id="r-msnile"' not in t:
    sys.exit('maspero3: nile station missing, run after nilefix')
t = clone(t, 'r-msnile', 'r-mszaman', ZAMAN, D_ZAMAN)
t = clone(t, 'r-mszaman', 'r-mscinema', CINEMA, D_CINEMA)
if t.count("'msnile']") != 1:
    sys.exit('maspero3: station wiring anchor missing')
t = t.replace("'msnile']", "'msnile','mszaman','mscinema']")
io.open(W, 'w', encoding='utf-8').write(t)

lines = io.open(M, encoding='utf-8').read().split('\n')
k = [n for n, l in enumerate(lines) if l.strip() == 'if ("msnile".equals(id)) return 19;']
if len(k) != 1:
    sys.exit('maspero3: mint anchor found %d times' % len(k))
lines.insert(k[0] + 1, '        if ("mscinema".equals(id)) return 20;')
lines.insert(k[0] + 1, '        if ("mszaman".equals(id)) return 6;')
io.open(M, 'w', encoding='utf-8').write('\n'.join(lines))

lines = io.open(R, encoding='utf-8').read().split('\n')
k = [n for n, l in enumerate(lines) if l.strip().startswith('if ("msnile".equals(id)) return "')]
if len(k) != 1:
    sys.exit('maspero3: title anchor found %d times' % len(k))
lines.insert(k[0] + 1, '        if ("mscinema".equals(id)) return "' + CINEMA + '";')
lines.insert(k[0] + 1, '        if ("mszaman".equals(id)) return "' + ZAMAN + '";')
r = '\n'.join(lines)
if r.count('|| "msnile".equals(id);') != 1:
    sys.exit('maspero3: isMs anchor missing')
r = r.replace('|| "msnile".equals(id);', '|| "msnile".equals(id) || "mszaman".equals(id) || "mscinema".equals(id);')
if r.count('|| "msnile".equals(id) || RCNAMES') != 1:
    sys.exit('maspero3: supported anchor missing')
r = r.replace('|| "msnile".equals(id) || RCNAMES', '|| "msnile".equals(id) || "mszaman".equals(id) || "mscinema".equals(id) || RCNAMES')
io.open(R, 'w', encoding='utf-8').write(r)
print('maspero3: maspero zaman + nile cinema added inside the maspero block')
PY7
grep -q 'id="r-mszaman"' src/app/src/main/assets/www/index.html || { echo "maspero3 did not apply (zaman)"; exit 1; }
grep -q 'id="r-mscinema"' src/app/src/main/assets/www/index.html || { echo "maspero3 did not apply (cinema)"; exit 1; }
grep -q "'msnile','mszaman','mscinema'" src/app/src/main/assets/www/index.html || { echo "maspero3 did not apply (wiring)"; exit 1; }
grep -q 'if ("mszaman".equals(id)) return 6;' src/app/src/main/java/com/YouSaKinG/app/MasperoMint.java || { echo "maspero3 did not apply (mint 6)"; exit 1; }
grep -q 'if ("mscinema".equals(id)) return 20;' src/app/src/main/java/com/YouSaKinG/app/MasperoMint.java || { echo "maspero3 did not apply (mint 20)"; exit 1; }
grep -q 'mszaman' src/app/src/main/java/com/YouSaKinG/app/RadioService.java || { echo "maspero3 did not apply (RadioService zaman)"; exit 1; }
grep -q 'mscinema' src/app/src/main/java/com/YouSaKinG/app/RadioService.java || { echo "maspero3 did not apply (RadioService cinema)"; exit 1; }
if grep -q 'r-msdrama' src/app/src/main/assets/www/index.html; then echo "maspero3 touched the drama section"; exit 1; fi
echo "maspero3 verified: nine maspero stations, drama section untouched"
python3 - <<'PY8'
import io, sys
p = 'src/app/src/main/assets/www/index.html'
t = io.open(p, encoding='utf-8').read()
subs = [
    ("if(AUDIO_NAME.test(s.name||'')&&(s.size||0)>0)continue;", "if(AUDIO_NAME.test(s.name||''))continue;"),
    ('const total=fresh.length+lr.length;let done=0;', 'const total=fresh.length+lr.length;let done=0,addedOk=0;'),
    ('lib.push(s);if(it.mt)m[s.id]=it.mt;', 'lib.push(s);if(it.mt)m[s.id]=it.mt;addedOk++;'),
    ("window.ykMsg('added',fresh.length);", "if(addedOk)window.ykMsg('added',addedOk);"),
]
for a, b in subs:
    n = t.count(a)
    if n != 1:
        sys.exit('newmsg: anchor %r found %d times' % (a[:40], n))
    t = t.replace(a, b)
io.open(p, 'w', encoding='utf-8').write(t)
print('newmsg: the new-songs bar counts real adds only, no delete/re-add loop')
PY8
grep -q "if(AUDIO_NAME.test(s.name||''))continue;" src/app/src/main/assets/www/index.html || { echo "newmsg did not apply (cleanLib)"; exit 1; }
grep -q 'let done=0,addedOk=0;' src/app/src/main/assets/www/index.html || { echo "newmsg did not apply (counter)"; exit 1; }
grep -q 'addedOk++;' src/app/src/main/assets/www/index.html || { echo "newmsg did not apply (increment)"; exit 1; }
grep -q "if(addedOk)window.ykMsg('added',addedOk);" src/app/src/main/assets/www/index.html || { echo "newmsg did not apply (message)"; exit 1; }
if grep -q "ykMsg('added',fresh.length)" src/app/src/main/assets/www/index.html; then echo "newmsg left the old message"; exit 1; fi
grep -q 'id="r-mscinema"' src/app/src/main/assets/www/index.html || { echo "newmsg lost the maspero stations"; exit 1; }
echo "newmsg verified"
python3 - <<'PY9'
import io, json, sys
p = 'src/app/src/main/assets/www/index.html'
t = io.open(p, encoding='utf-8').read()
anchor = '"' + '\u0623\u062e\u0628\u0627\u0631 \u0627\u0644\u0634\u0631\u0642 \u0627\u0644\u0623\u0648\u0633\u0637 \u00b7 \u0645\u0627\u0633\u0628\u064a\u0631\u0648' + '": "Middle East news \u00b7 Maspero",'
if t.count(anchor) != 1:
    sys.exit('en3: maspero dictionary anchor found %d times, expected 1' % t.count(anchor))
pairs = [
    ('\u0627\u0644\u0646\u064a\u0644 \u0644\u0644\u062f\u0631\u0627\u0645\u0627', 'Nile Drama'),
    ('\u0645\u0627\u0633\u0628\u064a\u0631\u0648 \u0632\u0645\u0627\u0646', 'Maspero Zaman'),
    ('\u0627\u0644\u0646\u064a\u0644 \u0633\u064a\u0646\u0645\u0627', 'Nile Cinema'),
    ('\u0645\u0633\u0644\u0633\u0644\u0627\u062a \u00b7 \u0645\u0627\u0633\u0628\u064a\u0631\u0648', 'Series \u00b7 Maspero'),
    ('\u0623\u0631\u0634\u064a\u0641 \u0645\u0633\u0644\u0633\u0644\u0627\u062a \u0648\u0628\u0631\u0627\u0645\u062c \u00b7 \u0645\u0627\u0633\u0628\u064a\u0631\u0648', 'Archive of series & shows \u00b7 Maspero'),
    ('\u0623\u0641\u0644\u0627\u0645 \u00b7 \u0645\u0627\u0633\u0628\u064a\u0631\u0648', 'Films \u00b7 Maspero'),
]
add = ''
for k, v in pairs:
    if (json.dumps(k, ensure_ascii=False) + ':') in t:
        sys.exit('en3: dictionary already has an entry for %s' % k)
    add += ' ' + json.dumps(k, ensure_ascii=False) + ': ' + json.dumps(v, ensure_ascii=False) + ','
t = t.replace(anchor, anchor + add)
io.open(p, 'w', encoding='utf-8').write(t)
print('en3: the three new maspero stations and their descriptions have English names')
PY9
for pair in "النيل للدراما:Nile Drama" "ماسبيرو زمان:Maspero Zaman" "النيل سينما:Nile Cinema"; do
  ar="${pair%%:*}"; en="${pair##*:}"
  grep -qF "\"$ar\": \"$en\"" src/app/src/main/assets/www/index.html || { echo "en3 missing $en"; exit 1; }
done
grep -qF '"Films · Maspero"' src/app/src/main/assets/www/index.html || { echo "en3 missing the cinema description"; exit 1; }
grep -qF '"Series · Maspero"' src/app/src/main/assets/www/index.html || { echo "en3 missing the nile drama description"; exit 1; }
grep -qF '"Archive of series & shows · Maspero"' src/app/src/main/assets/www/index.html || { echo "en3 missing the zaman description"; exit 1; }
echo "en3 verified: 3 names + 3 descriptions in the app dictionary"
python3 - <<'PY10'
import io, re, sys
W = 'src/app/src/main/assets/www/index.html'
R = 'src/app/src/main/java/com/YouSaKinG/app/RadioService.java'
M = 'src/app/src/main/java/com/YouSaKinG/app/MasperoMint.java'
w = io.open(W, encoding='utf-8').read()
r = io.open(R, encoding='utf-8').read()
m = io.open(M, encoding='utf-8').read()
newarr = w[w.index('const NEW=[') + len('const NEW=['):]
newarr = newarr[:newarr.index(']')]
wired = set(x.strip().strip("'") for x in newarr.split(','))
ids = []
for mm in re.finditer(r'class="play-circle" id="r-([a-z0-9]+)"', w):
    if mm.group(1) not in ids:
        ids.append(mm.group(1))
ism = r[r.index('static boolean isMs(String id) {'):]
ism = ism[:ism.index('}')]
sup = r[r.index('static boolean supported(String id)'):]
sup = sup[:sup.index('\n')]
KNOWN_UNWIRED = {'skynews'}
bad = []
for i in ids:
    checks = []
    ok_wire = (i in wired) or (("$('r-%s').onclick" % i) in w)
    checks.append(('play-state', ok_wire or (i in KNOWN_UNWIRED)))
    if i.startswith('ms'):
        checks.append(('mint', ('if ("%s".equals(id)) return ' % i) in m))
        checks.append(('card-name', ('if ("%s".equals(id)) return "' % i) in r))
        checks.append(('isMs', ('"%s".equals(id)' % i) in ism))
        checks.append(('supported', ('"%s".equals(id)' % i) in sup))
    miss = [n for n, ok in checks if not ok]
    state = 'OK' if not miss else 'MISSING ' + ','.join(miss)
    if not ok_wire and i in KNOWN_UNWIRED:
        state = 'KNOWN GAP (pre-existing dead card, reported to the owner)'
    print('idcheck: %-12s %s' % (i, state))
    if miss:
        bad.append(i + ':' + ','.join(miss))
if bad:
    sys.exit('idcheck: station ids missing from a map: ' + '; '.join(bad))
print('idcheck: %d station ids, every one wired for play state, every maspero id in mint + card name + isMs + supported' % len(ids))
PY10
echo "idcheck: build-time guard passed"
python3 - <<'PY11'
import io, sys
p = 'src/app/src/main/assets/www/playback-rows.js'
t = io.open(p, encoding='utf-8').read()
old = "'msmisr','mssawt','msgeneral','msyouth','msculture','msmiddle'"
if t.count(old) != 1:
    sys.exit('rowstate: maspero anchor found %d times' % t.count(old))
t = t.replace(old, old + ",'msnile','mszaman','mscinema'", 1)
io.open(p, 'w', encoding='utf-8', newline='').write(t)
print('rowstate: the three new maspero ids are in the row play-state list')
PY11
grep -q "'msmiddle','msnile','mszaman','mscinema'" src/app/src/main/assets/www/playback-rows.js || { echo "rowstate did not apply"; exit 1; }
python3 - <<'PY12'
import io, re, sys
w = io.open('src/app/src/main/assets/www/index.html', encoding='utf-8').read()
p = io.open('src/app/src/main/assets/www/playback-rows.js', encoding='utf-8').read()
arr = p[p.index('const ids=[') + len('const ids=['):]
arr = arr[:arr.index(']')]
ids = set(x.strip().strip("'") for x in arr.split(','))
btns = []
for m in re.finditer(r'class="play-circle" id="r-([a-z0-9]+)"', w):
    if m.group(1) not in btns:
        btns.append(m.group(1))
miss = [b for b in btns if b not in ids]
print('rowstate: %d station buttons, %d of them in the row play-state list' % (len(btns), len(btns) - len(miss)))
if miss:
    sys.exit('rowstate: station ids missing from the row play-state list: ' + ','.join(miss))
print('rowstate: every station id is in the row play-state list')
PY12
echo "rowstate guard passed"
python3 - <<'PY14'
import io, sys
R = 'src/app/src/main/java/com/YouSaKinG/app/RadioService.java'
W = 'src/app/src/main/assets/www/index.html'
r = io.open(R, encoding='utf-8').read()
w = io.open(W, encoding='utf-8').read()
NAME = '\u0633\u0643\u0627\u064a \u0646\u064a\u0648\u0632 \u0639\u0631\u0628\u064a\u0629'
URL = 'https://stream.skynewsarabia.com/hls/index__1.m3u8'

old = 'if ("aljazeera".equals(id)) return "https://live-hls-web-aja-gcp.thehlive.com/VOICE-AJA/index.m3u8";'
if r.count(old) != 1:
    sys.exit('skyfix: url anchor found %d times' % r.count(old))
r = r.replace(old, old + chr(10) + '        if ("skynews".equals(id)) return "' + URL + '";', 1)

told = 'if ("mscinema".equals(id)) return "\u0627\u0644\u0646\u064a\u0644 \u0633\u064a\u0646\u0645\u0627";'
if r.count(told) != 1:
    sys.exit('skyfix: title anchor found %d times' % r.count(told))
r = r.replace(told, told + chr(10) + '        if ("skynews".equals(id)) return "' + NAME + '";', 1)

sold = '|| "nablus".equals(id); }'
if r.count(sold) != 1:
    sys.exit('skyfix: supported anchor found %d times' % r.count(sold))
r = r.replace(sold, '|| "nablus".equals(id) || "skynews".equals(id); }', 1)
io.open(R, 'w', encoding='utf-8').write(r)

wold = "$('r-aljazeera').onclick=()=>nativeRadio('aljazeera');"
if w.count(wold) != 1:
    sys.exit('skyfix: wiring anchor found %d times' % w.count(wold))
w = w.replace(wold, wold + chr(10) + "$('r-skynews').onclick=()=>nativeRadio('skynews');", 1)
io.open(W, 'w', encoding='utf-8', newline='').write(w)
print('skyfix: sky news arabia wired to the broadcaster live audio stream')
PY14
grep -q 'if ("skynews".equals(id)) return "https://stream.skynewsarabia.com/hls/index__1.m3u8";' src/app/src/main/java/com/YouSaKinG/app/RadioService.java || { echo "skyfix did not apply (url)"; exit 1; }
grep -q 'if ("skynews".equals(id)) return "' src/app/src/main/java/com/YouSaKinG/app/RadioService.java || { echo "skyfix did not apply (title)"; exit 1; }
grep -q '|| "nablus".equals(id) || "skynews".equals(id); }' src/app/src/main/java/com/YouSaKinG/app/RadioService.java || { echo "skyfix did not apply (supported)"; exit 1; }
grep -q "\$('r-skynews').onclick=()=>nativeRadio('skynews');" src/app/src/main/assets/www/index.html || { echo "skyfix did not apply (wiring)"; exit 1; }
echo "skyfix verified"
python3 sharefix.py src
grep -q "public void share(final String t)" src/app/src/main/java/com/YouSaKinG/app/MainActivity.java || { echo "sharefix did not apply"; exit 1; }
echo "sharefix applied: native share in the YK bridge"
python3 notiffix.py src
grep -q "Build.VERSION.SDK_INT >= 30" src/app/src/main/java/com/YouSaKinG/app/MediaService.java || { echo "notiffix did not apply (media card)"; exit 1; }
grep -q "SDK_INT < 30" src/app/src/main/java/com/YouSaKinG/app/MediaService.java || { echo "notiffix did not apply (tick)"; exit 1; }
grep -q "setCustomBigContentView" src/app/src/main/java/com/YouSaKinG/app/MediaService.java || { echo "notiffix lost the old card"; exit 1; }
echo "notiffix applied: Android 11+ gets the system media card with a working seek bar"
python3 notiforder.py src
grep -q "CustomAction.Builder(A_BACK10" src/app/src/main/java/com/YouSaKinG/app/MediaService.java || { echo "notiforder did not apply (session order)"; exit 1; }
grep -q "setShowActionsInCompactView(0, 2, 3)" src/app/src/main/java/com/YouSaKinG/app/MediaService.java || { echo "notiforder did not apply (compact row)"; exit 1; }
echo "notiforder applied: previous, -10, play, +10, next on the system media card"
python3 skipfix.py src
grep -q "ACTION_SKIP_TO_PREVIOUS" src/app/src/main/java/com/YouSaKinG/app/MediaService.java || { echo "skipfix did not apply (skip actions)"; exit 1; }
grep -q "ACTION_SKIP_TO_NEXT" src/app/src/main/java/com/YouSaKinG/app/MediaService.java || { echo "skipfix did not apply (skip next)"; exit 1; }
grep -q "CustomAction.Builder(A_FWD10" src/app/src/main/java/com/YouSaKinG/app/MediaService.java || { echo "skipfix did not apply (custom +10)"; exit 1; }
grep -q "setShowActionsInCompactView(1, 2, 3)" src/app/src/main/java/com/YouSaKinG/app/MediaService.java || { echo "skipfix did not apply (compact row)"; exit 1; }
echo "skipfix applied: +10, previous, play, next, -10 on the system media card"
python3 swap10.py src
grep -q "CustomAction.Builder(A_BACK10" src/app/src/main/java/com/YouSaKinG/app/MediaService.java || { echo "swap10 did not apply"; exit 1; }
python3 - <<'PY2'
t = open('src/app/src/main/java/com/YouSaKinG/app/MediaService.java', encoding='utf-8').read()
b = t[t.index('.addCustomAction'):]
b = b[:b.index('.setState(')]
assert b.index('A_BACK10') < b.index('A_FWD10'), 'custom action order not swapped'
assert t.count('CustomAction.Builder(A_') == 2, 'expected two custom actions'
print('swap10 verified: -10 first, +10 last')
PY2
python3 - <<'PY15'
import io, sys
p = 'src/app/src/main/assets/www/index.html'
t = io.open(p, encoding='utf-8').read()
CSS = ("html body #r-stations>details.radio-category[open]>summary{border-radius:12px 12px 0 0!important;background-clip:padding-box!important}"
       "html body #r-stations .sub-cat[open]>summary{border-radius:9px 9px 0 0!important;background-clip:padding-box!important}"
       "html body #r-stations>details.radio-category[open]{overflow:clip!important}")
JS = '(function(){var s=document.getElementById("yk-corners-css");if(!s){s=document.createElement("style");s.id="yk-corners-css"}s.textContent=' + repr(CSS) + ';document.head.appendChild(s)})();'
if 'yk-corners-css' in t:
    sys.exit('corners: already applied')
if t.count('</body>') != 1:
    sys.exit('corners: body anchor count %d' % t.count('</body>'))
t = t.replace('</body>', '<script id="yk-corners-js">' + JS + '</script></body>', 1)
io.open(p, 'w', encoding='utf-8', newline='').write(t)
print('corners: card radius kept on the section header')
PY15
grep -q 'id="yk-corners-js"' src/app/src/main/assets/www/index.html || { echo "corners did not apply"; exit 1; }
if grep -q 'yk-onebox-js' src/app/src/main/assets/www/index.html; then echo "onebox still present"; exit 1; fi
echo "corners verified; onebox removed"
python3 - <<'PY16'
import io, sys
p = 'src/app/src/main/assets/www/index.html'
t = io.open(p, encoding='utf-8').read()
CSS = ("html body #t-snd{height:calc(100vh - var(--yk-hh,64px) - var(--yk-nh,57px) - 8px)!important;overflow-y:auto!important;overscroll-behavior:contain!important}"
       "html body #t-snd>#seg{position:sticky!important;top:0!important;z-index:50!important;background-color:var(--bg)!important;box-shadow:0 -10px 0 var(--bg)!important}")
JS = '(function(){var s=document.getElementById("yk-seg-css");if(!s){s=document.createElement("style");s.id="yk-seg-css"}s.textContent=' + repr(CSS) + ';document.head.appendChild(s)})();'
if 'yk-seg-css' in t:
    sys.exit('seg: already applied')
if t.count('</body>') != 1:
    sys.exit('seg: body anchor count %d' % t.count('</body>'))
t = t.replace('</body>', '<script id="yk-seg-js">' + JS + '</script></body>', 1)
io.open(p, 'w', encoding='utf-8', newline='').write(t)
print('seg: sound page strips pinned')
PY16
grep -q 'id="yk-seg-js"' src/app/src/main/assets/www/index.html || { echo "seg did not apply"; exit 1; }
echo "seg verified: sound page strips pinned under the header"
python3 - <<'PY17'
import io, sys
p = 'src/app/src/main/assets/www/index.html'
t = io.open(p, encoding='utf-8').read()
CSS = ("html body #t-lib #yk-lhandle{position:sticky!important;top:0!important;z-index:40!important;"
       "background-color:var(--card,#201b3f)!important;"
       "box-shadow:0 -24px 0 var(--card,#201b3f),0 var(--yk-lhgap,10px) 0 var(--card,#201b3f)!important}")
JS = ('(function(){var s=document.getElementById("yk-lhpin-css");if(!s){s=document.createElement("style");s.id="yk-lhpin-css"}'
      's.textContent=' + repr(CSS) + ';document.head.appendChild(s);'
      'function gap(){var r=document.getElementById("yk-rescard"),h=document.getElementById("yk-lhandle"),l=document.getElementById("list");'
      'if(!r||!h||!l||!l.firstElementChild)return;'
      'if(Math.round(r.scrollTop)>0)return;'
      'var g=Math.round(l.firstElementChild.getBoundingClientRect().top-h.getBoundingClientRect().bottom);'
      'if(g<0)g=0;if(g>40)g=40;'
      'if(h.style.getPropertyValue("--yk-lhgap")!==g+"px")h.style.setProperty("--yk-lhgap",g+"px")}'
      'if(document.readyState==="loading")document.addEventListener("DOMContentLoaded",gap);else gap();'
      'document.addEventListener("click",gap,true);addEventListener("resize",gap);setInterval(gap,700)})();')
if 'yk-lhpin-css' in t:
    sys.exit('lhpin: already applied')
if t.count('</body>') != 1:
    sys.exit('lhpin: body anchor count %d' % t.count('</body>'))
t = t.replace('</body>', '<script id="yk-lhpin-js">' + JS + '</script></body>', 1)
io.open(p, 'w', encoding='utf-8', newline='').write(t)
print('lhpin: library handle pinned while the list scrolls')
PY17
grep -q 'id="yk-lhpin-js"' src/app/src/main/assets/www/index.html || { echo "lhpin did not apply"; exit 1; }
echo "lhpin verified: library handle pinned in both snap states"
python3 - <<'PY19'
import io, sys
p = 'src/app/src/main/assets/www/index.html'
t = io.open(p, encoding='utf-8').read()
CSS = ('html body #yk-qhandle>#qh{position:absolute!important;top:0!important;bottom:0!important;inset-inline-start:0!important;inset-inline-end:auto!important;margin:0!important;min-height:0!important;display:flex!important;align-items:center!important;font-size:14px!important;transform:translateY(-1px)!important;line-height:1!important;font-weight:700!important;white-space:nowrap!important;max-width:calc(50% - 30px)!important;overflow:hidden!important;text-overflow:ellipsis!important}')
JS = ('(function(){var s=document.getElementById("yk-qline-css");if(!s){s=document.createElement("style");s.id="yk-qline-css"}s.textContent=\'html body #yk-qhandle>#qh{position:absolute!important;top:0!important;bottom:0!important;inset-inline-start:0!important;inset-inline-end:auto!important;margin:0!important;min-height:0!important;display:flex!important;align-items:center!important;font-size:14px!important;transform:translateY(-1px)!important;line-height:1!important;font-weight:700!important;white-space:nowrap!important;max-width:calc(50% - 30px)!important;overflow:hidden!important;text-overflow:ellipsis!important}\';document.head.appendChild(s);function fix(){var h=document.getElementById("yk-qhandle"),qh=document.getElementById("qh");if(!h||!qh)return;if(qh.parentNode!==h)h.appendChild(qh)}if(document.readyState==="loading")document.addEventListener("DOMContentLoaded",fix);else fix();document.addEventListener("click",fix,true);setInterval(fix,500)})();')
if 'yk-qline-css' in t:
    sys.exit('qline: already applied')
if t.count('</body>') != 1:
    sys.exit('qline: body anchor count %d' % t.count('</body>'))
t = t.replace('</body>', '<script id="yk-qline-js">' + JS + '</script></body>', 1)
io.open(p, 'w', encoding='utf-8', newline='').write(t)
print('qline: queue title on the handle line, pill untouched')
PY19
grep -q 'id="yk-qline-js"' src/app/src/main/assets/www/index.html || { echo "qline did not apply"; exit 1; }
echo "qline verified: queue title on the handle line"
python3 - <<'PY20'
import io, sys
p = 'src/app/src/main/assets/www/index.html'
t = io.open(p, encoding='utf-8').read()
JS = ('(function(){var S=[14,13,12,11];function fit(){var qh=document.getElementById("qh");if(!qh)return;var m=(qh.textContent||"").match(/[0-9]+/);var d=m?m[0].length:0;var max=d>=4?13:14;var i;for(i=0;i<S.length;i++){if(S[i]<=max){qh.style.setProperty("font-size",S[i]+"px","important");if(qh.scrollWidth<=qh.clientWidth+1)return;}}}if(document.readyState==="loading")document.addEventListener("DOMContentLoaded",fit);else fit();document.addEventListener("click",fit,true);setInterval(fit,600);try{new MutationObserver(fit).observe(document.body,{subtree:true,childList:true,characterData:true})}catch(e){}})();')
if 'yk-qfit-js' in t:
    sys.exit('qfit: already applied')
if t.count('</body>') != 1:
    sys.exit('qfit: body anchor count %d' % t.count('</body>'))
t = t.replace('</body>', '<script id="yk-qfit-js">' + JS + '</script></body>', 1)
io.open(p, 'w', encoding='utf-8', newline='').write(t)
print('qfit: title steps down when the count reaches 4 digits')
PY20
grep -q 'id="yk-qfit-js"' src/app/src/main/assets/www/index.html || { echo "qfit did not apply"; exit 1; }
echo "qfit verified: 14px up to 3 digits, smaller from 4"
python3 - <<'PY21'
import io, sys
p = 'src/app/src/main/assets/www/index.html'
t = io.open(p, encoding='utf-8').read()
JS = ('(function(){var S=[14,13,12,11],L={"all": "\\u0627\\u0644\\u0643\\u0644", "alb": "\\u0627\\u0644\\u0623\\u0644\\u0628\\u0648\\u0645\\u0627\\u062a", "art": "\\u0627\\u0644\\u0641\\u0646\\u0627\\u0646\\u064a\\u0646", "pl": "\\u0627\\u0644\\u0642\\u0648\\u0627\\u064a\\u0645", "fav": "\\u0627\\u0644\\u0645\\u0641\\u0636\\u0644\\u0629", "top": "\\u0627\\u0644\\u0623\\u0643\\u062b\\u0631", "rec": "\\u0627\\u0644\\u0623\\u062e\\u064a\\u0631\\u0629"},EA={"fav": "\\u0645\\u0641\\u064a\\u0634 \\u0623\\u063a\\u0627\\u0646\\u064a \\u0641\\u064a \\u0627\\u0644\\u0645\\u0641\\u0636\\u0644\\u0629. \\u062f\\u0648\\u0633 \\u0639\\u0644\\u0649 \\u0627\\u0644\\u0642\\u0644\\u0628 \\u062c\\u0646\\u0628 \\u0627\\u0644\\u0623\\u063a\\u0646\\u064a\\u0629.", "top": "\\u0644\\u0633\\u0647 \\u0645\\u0641\\u064a\\u0634 \\u0623\\u063a\\u0627\\u0646\\u064a \\u0627\\u062a\\u0633\\u0645\\u0639\\u062a.", "rec": "\\u0645\\u0641\\u064a\\u0634 \\u0623\\u063a\\u0627\\u0646\\u064a \\u0627\\u062a\\u0636\\u0627\\u0641\\u062a \\u0642\\u0631\\u064a\\u0628.", "alb": "\\u0645\\u0641\\u064a\\u0634 \\u0623\\u0644\\u0628\\u0648\\u0645\\u0627\\u062a \\u0647\\u0646\\u0627.", "art": "\\u0645\\u0641\\u064a\\u0634 \\u0641\\u0646\\u0627\\u0646\\u064a\\u0646 \\u0647\\u0646\\u0627.", "pl": "\\u0645\\u0641\\u064a\\u0634 \\u0642\\u0648\\u0627\\u0626\\u0645 \\u0647\\u0646\\u0627."},EE={"fav": "No favorite songs yet. Tap the heart next to a song.", "top": "No songs played yet.", "rec": "No songs added recently.", "alb": "No albums here.", "art": "No artists here.", "pl": "No playlists here."};var st=document.getElementById("yk-ltitle-css");if(!st){st=document.createElement("style");st.id="yk-ltitle-css";document.head.appendChild(st)}st.textContent="html body #yk-lhandle>#yk-ltitle{position:absolute!important;top:0!important;bottom:0!important;inset-inline-start:0!important;inset-inline-end:auto!important;margin:0!important;min-height:0!important;display:flex!important;align-items:center!important;font-size:14px!important;transform:translateY(-1px)!important;line-height:1!important;font-weight:700!important;white-space:nowrap!important;max-width:calc(50% - 30px)!important;overflow:hidden!important;text-overflow:ellipsis!important;pointer-events:none!important}html body #t-lib #yk-rescard{display:block!important}html body #t-lib #yk-lhandle{display:block!important}html body #yk-lempty{margin:8px 10px 4px!important;text-align:center!important}";function en(){return document.documentElement.lang==="en"}function key(){var b=document.querySelector("#sub button.on");return (b&&b.getAttribute("data-v"))||"all"}function fit(t){var m=(t.textContent||"").match(/[0-9]+/);var d=m?m[0].length:0;var mx=d>=4?13:14;var i;for(i=0;i<S.length;i++){if(S[i]<=mx){t.style.setProperty("font-size",S[i]+"px","important");if(t.scrollWidth<=t.clientWidth+1)return}}}function upd(){var h=document.getElementById("yk-lhandle");if(!h)return;var t=document.getElementById("yk-ltitle");if(!t){t=document.createElement("div");t.id="yk-ltitle";h.appendChild(t)}var l=document.getElementById("list");var n=l?l.children.length:0;var k=key();var txt=(L[k]||L.all)+" ("+n+")";if(t.textContent!==txt)t.textContent=txt;fit(t);var ph=document.getElementById("plhead");var plSel=(k==="pl"&&ph&&!ph.hidden);var r=document.getElementById("yk-rescard");if(!r)return;var e=document.getElementById("yk-lempty");if(!e){e=document.createElement("p");e.id="yk-lempty";e.className="hint"}if(e.previousElementSibling!==h){if(h.parentNode)h.insertAdjacentElement("afterend",e)}var cnt=document.getElementById("cnt");var custom=(n===0&&!plSel&&k!=="all"&&!!(en()?EE[k]:EA[k]));if(custom){var s=(en()?EE:EA)[k];if(e.textContent!==s)e.textContent=s;e.style.setProperty("display","block","important");if(cnt)cnt.style.setProperty("display","none","important")}else{e.style.setProperty("display","none","important");if(cnt)cnt.style.removeProperty("display")}}if(document.readyState==="loading")document.addEventListener("DOMContentLoaded",upd);else upd();document.addEventListener("click",upd,true);setInterval(upd,600);try{new MutationObserver(upd).observe(document.body,{subtree:true,childList:true,characterData:true})}catch(e){}})();')
if 'yk-ltitle-js' in t:
    sys.exit('ltitle: already applied')
if t.count('</body>') != 1:
    sys.exit('ltitle: body anchor count %d' % t.count('</body>'))
t = t.replace('</body>', '<script id="yk-ltitle-js">' + JS + '</script></body>', 1)
io.open(p, 'w', encoding='utf-8', newline='').write(t)
print('ltitle: library handle title follows the filter')
PY21
grep -q 'id="yk-ltitle-js"' src/app/src/main/assets/www/index.html || { echo "ltitle did not apply"; exit 1; }
echo "ltitle verified: filter title on the library handle"
python3 - <<'PY22'
import io, sys
p = 'src/app/src/main/assets/www/index.html'
t = io.open(p, encoding='utf-8').read()
OLD = """const hb=btn(isF(s)?'♥':'♡',()=>favT(s));hb.setAttribute('aria-label','مفضلة');li.append(n);ul.append(li);"""
NEW = """const hb=btn(isF(s)?'♥':'♡',function(e){if(e&&e.stopPropagation)e.stopPropagation();pldClose();favT(s)});hb.setAttribute('aria-label','مفضلة');hb.className='ykib ykib-h'+(isF(s)?' on':'');const ykp=btn('▶',function(e){if(e&&e.stopPropagation)e.stopPropagation();pldClose();q=l.slice();go(i)});ykp.setAttribute('aria-label','تشغيل');ykp.className='ykib ykib-p';li.append(hb,ykp,n);ul.append(li);"""
CSS = """html body #list li{display:flex!important;align-items:center!important;gap:8px!important}html body #list li>.n{flex:1 1 auto!important;min-width:0!important}html body #list .ykib{flex:0 0 auto!important;width:34px!important;height:34px!important;min-width:34px!important;min-height:34px!important;padding:0!important;margin:0!important;display:inline-flex!important;align-items:center!important;justify-content:center!important;font-size:16px!important;line-height:1!important;border-radius:12px!important;transition:transform .08s ease,filter .08s ease!important}html body #list .ykib:active{transform:scale(.92)!important;filter:brightness(.88)!important}html body #list .ykib-h.on{color:var(--gb,#D5FE00)!important}"""
if 'ykib' in t:
    sys.exit('rowbtns: already applied')
if t.count(OLD) != 1:
    sys.exit('rowbtns: anchor count %d' % t.count(OLD))
t = t.replace(OLD, NEW, 1)
JS = '(function(){var s=document.getElementById("yk-rowbtns-css");if(!s){s=document.createElement("style");s.id="yk-rowbtns-css";document.head.appendChild(s)}s.textContent=' + '"' + CSS + '"' + ';})();'
if t.count('</body>') != 1:
    sys.exit('rowbtns: body anchor count %d' % t.count('</body>'))
t = t.replace('</body>', '<script id="yk-rowbtns-js">' + JS + '</script></body>', 1)
io.open(p, 'w', encoding='utf-8', newline='').write(t)
print('rowbtns: play + heart on every song row')
PY22
grep -q 'yk-rowbtns-js' src/app/src/main/assets/www/index.html || { echo "rowbtns did not apply"; exit 1; }
echo "rowbtns verified"
python3 - <<'PY23C'
# -*- coding: utf-8 -*-
import io, sys

OLD = """const hb=btn(isF(s)?'♥':'♡',function(e){if(e&&e.stopPropagation)e.stopPropagation();pldClose();favT(s)});hb.setAttribute('aria-label','مفضلة');hb.className='ykib ykib-h'+(isF(s)?' on':'');const ykp=btn('▶',function(e){if(e&&e.stopPropagation)e.stopPropagation();pldClose();q=l.slice();go(i)});ykp.setAttribute('aria-label','تشغيل');ykp.className='ykib ykib-p';li.append(hb,ykp,n);ul.append(li);"""

NEW = """const ykp=btn('▶',function(e){if(e&&e.stopPropagation)e.stopPropagation();pldClose();q=l.slice();go(i)});ykp.setAttribute('aria-label','تشغيل');ykp.className='ykib ykib-p';ykp.style.setProperty('color','var(--gb)','important');const hb=btn(isF(s)?'♥':'♡',function(e){if(e&&e.stopPropagation)e.stopPropagation();pldClose();favT(s)});hb.setAttribute('aria-label','مفضلة');hb.className='ykib ykib-h';hb.style.setProperty('color',isF(s)?'var(--gb)':'var(--ink)','important');const yka=btn('+',function(e){if(e&&e.stopPropagation)e.stopPropagation();songPl(s)});yka.setAttribute('aria-label','إضافة لقايمة');yka.className='ykib ykib-a';yka.style.setProperty('color','var(--ink)','important');li.append(n,ykp,hb,yka);ul.append(li);"""

CSS = """html body #list li{display:flex!important;align-items:center!important;gap:4px!important;margin-inline-end:-10px!important;padding-inline-end:10px!important}html body #t-lib#t-lib #list#list li>.n{flex:1 1 auto!important;min-width:0!important}html body #t-lib#t-lib #list#list li .n b{text-overflow:clip!important}html body #t-lib#t-lib #list#list li>.ykib{flex:0 0 auto!important;width:28px!important;height:28px!important;min-width:28px!important;min-height:28px!important;padding:0!important;margin:0!important;display:inline-flex!important;align-items:center!important;justify-content:center!important;font-size:16px!important;line-height:1!important;border-radius:10px!important;background:transparent!important;border:0!important;box-shadow:none!important;transition:transform .08s ease,background .08s ease,box-shadow .08s ease!important}html body #t-lib#t-lib #list#list li>.ykib-a{font-size:18px!important;font-weight:700!important}html body #t-lib#t-lib #list#list li>.ykib:last-child{margin-inline-end:-10px!important}html body #t-lib#t-lib #list#list li>.ykib:active{background:rgba(0,0,0,.055)!important;box-shadow:0 0 0 5px rgba(0,0,0,.045)!important;transform:scale(.94)!important}"""

def main():
    p = 'src/app/src/main/assets/www/index.html'
    t = io.open(p, encoding='utf-8').read()
    if t.count(OLD) != 1:
        sys.exit('rowbtns3c: anchor count %d' % t.count(OLD))
    t = t.replace(OLD, NEW, 1)
    JS = '(function(){var s=document.getElementById("yk-rowbtns-css");if(!s){s=document.createElement("style");s.id="yk-rowbtns-css";document.head.appendChild(s)}s.textContent=' + '"' + CSS + '"' + ';})();'
    if t.count('</body>') != 1:
        sys.exit('rowbtns3c: body anchor count %d' % t.count('</body>'))
    t = t.replace('</body>', '<script id="yk-rowbtns4-js">' + JS + '</script></body>', 1)
    io.open(p, 'w', encoding='utf-8', newline='').write(t)
    print('rowbtns3c: applied, %d bytes' % len(t))

if __name__ == '__main__':
    main()
PY23C
grep -q 'yk-rowbtns4-js' src/app/src/main/assets/www/index.html || { echo "missing yk-rowbtns4-js"; exit 1; }
grep -q 'li.append(n,ykp,hb,yka)' src/app/src/main/assets/www/index.html || { echo "missing li.append(n,ykp,hb,yka)"; exit 1; }
grep -q 'text-overflow:ellipsis' src/app/src/main/assets/www/index.html || { echo "missing text-overflow:ellipsis"; exit 1; }
grep -q 'width:28px!important;height:28px!important' src/app/src/main/assets/www/index.html || { echo "missing width:28px!important;height:28px!important"; exit 1; }
grep -q 'margin-inline-end:-10px' src/app/src/main/assets/www/index.html || { echo "missing margin-inline-end:-10px"; exit 1; }
grep -q 'songPl(s)});' src/app/src/main/assets/www/index.html || { echo "missing songPl(s)});"; exit 1; }
echo "rowbtns3c verified: heart, play, add on every row"
python3 - <<'PYSHEETCLIP'
# -*- coding: utf-8 -*-
import io, sys

p = 'src/app/src/main/assets/www/index.html'
t = io.open(p, encoding='utf-8').read()
if 'id="yk-sheetclip"' in t:
    sys.exit('sheetclip: already applied')
CSS = ('html body #t-lib #yk-rescard{overflow-x:hidden!important;background-clip:padding-box!important}'
       'html body #t-lib#t-lib #list#list li{margin-inline-end:0!important;padding-inline-end:0!important}'
       'html body #t-lib #yk-lhandle{z-index:60!important;isolation:isolate!important;background-color:var(--card,#201b3f)!important}'
       'html body .card:has(#ql){overflow:hidden!important}'
       'html body #list .n b,html body #ql .n b{overscroll-behavior:none!important}'
       )
if t.count('</body>') != 1:
    sys.exit('sheetclip: body anchor %d' % t.count('</body>'))
t = t.replace('</body>', '<style id="yk-sheetclip">' + CSS + '</style></body>', 1)
io.open(p, 'w', encoding='utf-8', newline='').write(t)
print('sheetclip: scrolled rows stay inside the sheet box, header paints above them')
PYSHEETCLIP
grep -q 'id="yk-sheetclip"' src/app/src/main/assets/www/index.html || { echo "sheetclip did not apply"; exit 1; }
echo "sheetclip verified"
python3 - <<'PYTHEME'
# -*- coding: utf-8 -*-
import io, sys

p = 'src/app/src/main/assets/www/index.html'
t = io.open(p, encoding='utf-8').read()
OLD = "try{var t=JSON.parse(localStorage.getItem('yk-th')||'{}'),d=document.documentElement;"
NEW = ("try{var d=document.documentElement;"
       "if(!localStorage.getItem('yk-th')){localStorage.setItem('yk-th',JSON.stringify({c:'#D5FE00',m:'black'}));localStorage.setItem('yk-skin','1');}"
       "var t=JSON.parse(localStorage.getItem('yk-th')||'{}');")
if t.count(OLD) != 1:
    sys.exit('theme: head anchor %d' % t.count(OLD))
t = t.replace(OLD, NEW, 1)
io.open(p, 'w', encoding='utf-8', newline='').write(t)
print('theme: a fresh install boots Pro + YouSa lime + square, set before the first paint')
PYTHEME
grep -q "JSON.stringify({c:'#D5FE00',m:'black'})" src/app/src/main/assets/www/index.html || { echo "theme default did not apply"; exit 1; }
echo "theme default verified"
python3 - <<'PYBOOT'
# -*- coding: utf-8 -*-
import io, re, sys
p = 'src/app/src/main/assets/www/index.html'
t = io.open(p, encoding='utf-8').read()
pat = re.compile(r"^  dbop\('getAll'\)\.then\(async r=>.*catch\(_\)\{\}\}\);$", re.M)
hits = pat.findall(t)
if len(hits) != 1:
    sys.exit('boot: anchor %d' % len(hits))
PRE = "  (function(){var g=setTimeout(fin,2000);function fin(){try{renderLib()}catch(_){}try{window.ykReady=true}catch(_){}try{YK.restored()}catch(_){}} Promise.resolve("
POST = ").then(function(){clearTimeout(g)}).catch(function(){});})();"
new = PRE + hits[0].strip()[:-1] + POST
t = pat.sub(lambda _: new, t, count=1)
io.open(p, 'w', encoding='utf-8', newline='').write(t)
print('boot: 2s guard so the app opens even if the library load hangs')
PYBOOT
grep -q 'var g=setTimeout(fin,2000)' src/app/src/main/assets/www/index.html || { echo "boot guard did not apply"; exit 1; }
echo "boot guard verified"
python3 - <<'PY33'
# -*- coding: utf-8 -*-
import io, sys

OLD_A = "n.onclick=()=>songMenu(s,[['▶︎ تشغيل',()=>{pldClose();q=l.slice();go(i)}],[isF(s)?'♥ إزالة من المفضلة':'♡ إضافة للمفضلة',()=>{pldClose();favT(s)}],['إضافة لقايمة',()=>songPl(s)],[lv==='pl'?'إزالة من القايمة':'حذف من المكتبة',()=>{pldClose();d.onclick()},'dgm']]);"

NEW_A = "const ykRowMenuOpen=()=>songMenu(s,[['▶︎ تشغيل',()=>{pldClose();q=l.slice();go(i)}],[isF(s)?'♥ إزالة من المفضلة':'♡ إضافة للمفضلة',()=>{pldClose();favT(s)}],['إضافة لقايمة',()=>songPl(s)],[lv==='pl'?'إزالة من القايمة':'حذف من المكتبة',()=>{pldClose();d.onclick()},'dgm']]);\n     n.onclick=function(e){if(n.__ykLp){n.__ykLp=0;return;}if(q[qi]===s){try{if(a.paused){a.play()}else{a.pause()}}catch(_){q=l.slice();go(i)}}else{q=l.slice();go(i)}};\n     var ykT=null;\n     n.addEventListener('pointerdown',function(e){if(e&&e.pointerType==='mouse'&&e.button!==0)return;ykT=setTimeout(function(){ykT=null;n.__ykLp=1;try{if(navigator.vibrate)navigator.vibrate(12)}catch(_){}ykRowMenuOpen();},480)});\n     ['pointerup','pointercancel','pointerleave'].forEach(function(ev){n.addEventListener(ev,function(){if(ykT){clearTimeout(ykT);ykT=null;}})});"

OLD_B = "const ykp=btn('▶',function(e){if(e&&e.stopPropagation)e.stopPropagation();pldClose();q=l.slice();go(i)});ykp.setAttribute('aria-label','تشغيل');ykp.className='ykib ykib-p';ykp.style.setProperty('color','var(--gb)','important');const hb=btn(isF(s)?'♥':'♡',function(e){if(e&&e.stopPropagation)e.stopPropagation();pldClose();favT(s)});hb.setAttribute('aria-label','مفضلة');hb.className='ykib ykib-h';hb.style.setProperty('color',isF(s)?'var(--gb)':'var(--ink)','important');const yka=btn('+',function(e){if(e&&e.stopPropagation)e.stopPropagation();songPl(s)});yka.setAttribute('aria-label','إضافة لقايمة');yka.className='ykib ykib-a';yka.style.setProperty('color','var(--ink)','important');li.append(n,ykp,hb,yka);ul.append(li);"

NEW_B = 'if(!window.ykRmClose){window.ykRmClose=function(m){if(!m)return;if(m.getAttribute(\'id\')===\'yk-rbmenu\')m.removeAttribute(\'id\');m.classList.remove(\'on\');m.style.pointerEvents=\'none\';window.__ykRmB=null;setTimeout(function(){if(m.parentNode)m.remove()},170)};}\nif(!window.ykRowMenu){window.ykRowMenu=function(b,s2,delFn){var m=document.getElementById(\'yk-rbmenu\');var same=!!(m&&window.__ykRmB===b);if(m)window.ykRmClose(m);if(same)return;window.__ykRmB=b;m=document.createElement(\'div\');m.className=\'yk-rbmenu\';m.id=\'yk-rbmenu\';var ad=document.createElement(\'button\');ad.type=\'button\';ad.className=\'yk-rb-a\';ad.setAttribute(\'aria-label\',\'إضافة لقايمة\');ad.textContent=\'+\';ad.style.setProperty(\'color\',\'var(--ink)\',\'important\');ad.style.setProperty(\'background\',\'transparent\',\'important\');ad.style.setProperty(\'box-shadow\',\'none\',\'important\');ad.style.setProperty(\'border\',\'0\',\'important\');ad.style.setProperty(\'font-size\',\'18px\',\'important\');var dx=document.createElement(\'button\');dx.type=\'button\';dx.className=\'yk-rb-x\';dx.setAttribute(\'aria-label\',\'حذف الأغنية\');dx.textContent=\'×\';dx.style.setProperty(\'color\',\'var(--warn)\',\'important\');dx.style.setProperty(\'background\',\'transparent\',\'important\');dx.style.setProperty(\'box-shadow\',\'none\',\'important\');dx.style.setProperty(\'border\',\'0\',\'important\');dx.style.setProperty(\'font-size\',\'18px\',\'important\');m.append(ad,dx);var bc=document.createElement(\'button\');bc.type=\'button\';bc.className=\'yk-rb-b\';bc.setAttribute(\'aria-label\',\'خيارات الأغنية\');bc.innerHTML=b.innerHTML;bc.style.setProperty(\'color\',\'var(--ink)\',\'important\');bc.onclick=function(e){e.stopPropagation();window.ykRmClose(m)};m.append(bc);document.body.append(m);var r=b.getBoundingClientRect();var W=m.offsetWidth||40,H=m.offsetHeight||104;var vw=(document.documentElement.clientWidth||360),vh=(window.innerHeight||736);var L=r.left+(r.width-W)/2;if(L<6){L=6}if(L+W>vw-6){L=vw-W-6}var lt=(document.getElementById(\'list\')||{getBoundingClientRect:function(){return{top:0}}}).getBoundingClientRect().top;var lim=Math.max(lt,6);var flip=false;var T=r.top-bc.offsetTop;if(T<lim){flip=true;m.textContent=\'\';m.append(bc,dx,ad);H=m.offsetHeight;T=r.top-bc.offsetTop;if(T+H>vh-6){T=Math.max(6,vh-6-H)}}m.style.left=Math.round(L)+\'px\';m.style.top=Math.round(T)+\'px\';m.style.transformOrigin=\'50% \'+(bc.offsetTop+bc.offsetHeight/2)+\'px\';b.style.setProperty(\'position\',\'relative\',\'important\');b.style.setProperty(\'z-index\',\'76\',\'important\');void m.offsetWidth;requestAnimationFrame(function(){m.classList.add(\'on\')});ad.onclick=function(e){e.stopPropagation();window.ykRmClose(m);songPl(s2)};dx.onclick=function(e){e.stopPropagation();window.ykRmClose(m);window.ykAskDel(s2,delFn)};};}\nif(!window.ykAskDel){window.ykAskDel=function(s2,delFn){var w=document.getElementById(\'yk-delm2\');if(w)w.remove();w=document.createElement(\'div\');w.id=\'yk-delm2\';w.className=\'yk-modalwrap on\';var bx=document.createElement(\'div\');bx.className=\'yk-modal\';var h3=document.createElement(\'h3\');h3.style.display=\'none\';var tt=document.createElement(\'div\');tt.className=\'yk-dt\';tt.textContent=\'حذف الأغنية؟\';var pp=document.createElement(\'p\');pp.className=\'yk-dp\';var bb=document.createElement(\'b\');bb.textContent=String(s2.title||\'\');pp.append(bb,document.createTextNode(\' هتتشال من المكتبة ومن كل القوايم.\'));var rw=document.createElement(\'div\');rw.className=\'yk-drow\';var yy=document.createElement(\'button\');yy.type=\'button\';yy.className=\'yk-dyes\';yy.textContent=\'حذف\';yy.style.setProperty(\'background\',\'#e5484d\',\'important\');yy.style.setProperty(\'color\',\'#fff\',\'important\');yy.style.setProperty(\'border\',\'0\',\'important\');var nn=document.createElement(\'button\');nn.type=\'button\';nn.className=\'yk-dno\';nn.textContent=\'إلغاء\';nn.style.setProperty(\'background\',\'var(--card)\',\'important\');nn.style.setProperty(\'color\',\'var(--ink)\',\'important\');nn.style.setProperty(\'border\',\'1px solid var(--line)\',\'important\');rw.append(yy,nn);bx.append(h3,tt,pp,rw);w.append(bx);document.body.append(w);nn.onclick=function(){w.remove()};w.addEventListener(\'click\',function(e){if(e.target===w)w.remove()});yy.onclick=function(){w.remove();try{delFn()}catch(_){}};};}\nif(!window.__ykRmOff){window.__ykRmOff=1;document.addEventListener(\'click\',function(e){var m=document.getElementById(\'yk-rbmenu\');if(!m)return;if(m.contains(e.target))return;if(e.target&&e.target.closest&&e.target.closest(\'.ykib-m\'))return;window.ykRmClose(m)},true);}\nconst hb=btn(isF(s)?\'♥\':\'♡\',function(e){if(e&&e.stopPropagation)e.stopPropagation();pldClose();favT(s)});hb.setAttribute(\'aria-label\',\'مفضلة\');hb.className=\'ykib ykib-h\';hb.style.setProperty(\'color\',isF(s)?\'var(--gb)\':\'var(--ink)\',\'important\');const ykm=btn(\'\',function(e){if(e&&e.stopPropagation)e.stopPropagation();window.ykRowMenu(ykm,s,function(){d.click()})});ykm.setAttribute(\'aria-label\',\'خيارات الأغنية\');ykm.className=\'ykib ykib-m\';ykm.style.setProperty(\'color\',\'var(--ink)\',\'important\');ykm.innerHTML=\'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round"><path d="M4 7h10M18 7h2M4 17h2M10 17h10"/><circle cx="16" cy="7" r="2.2"/><circle cx="8" cy="17" r="2.2"/></svg>\';li.append(n,ykm,hb);ul.append(li);'

CSS = 'html body #t-lib#t-lib #list#list li>.ykib-m{font-size:0!important}html body #t-lib#t-lib #list#list li>.ykib-m svg{width:18px!important;height:18px!important;display:block!important}html body #t-lib#t-lib #list#list li>.ykib-h{font-size:16px!important}.yk-rbmenu{position:fixed;z-index:75;width:40px;box-sizing:border-box;padding:4px;display:flex;flex-direction:column;gap:2px;background:var(--card);border:1px solid var(--line);border-radius:12px;box-shadow:0 6px 18px rgba(0,0,0,.20);opacity:0;transform:scale(.82);transform-origin:50% 100%;transition:opacity .14s ease-out,transform .14s ease-out;will-change:opacity,transform;pointer-events:none}.yk-rbmenu.on{opacity:1;transform:scale(1);pointer-events:auto}.yk-rbmenu button.yk-rb-b{width:28px!important;height:28px!important;min-width:28px!important;min-height:28px!important;flex:0 0 28px!important;margin:0 auto!important;padding:0!important;border:0!important;background:transparent!important;box-shadow:none!important;font-size:0!important;display:flex!important;align-items:center!important;justify-content:center!important}.yk-rbmenu button.yk-rb-b svg{width:18px!important;height:18px!important;display:block!important}.yk-rbmenu button{width:32px!important;height:32px!important;min-width:32px!important;min-height:32px!important;padding:0!important;margin:0!important;border:0!important;border-radius:9px!important;background:transparent!important;box-shadow:none!important;font-size:18px!important;font-weight:800!important;line-height:1!important;display:flex!important;align-items:center!important;justify-content:center!important}#yk-delm2 .yk-modal{text-align:center;padding:18px 16px 16px}#yk-delm2 .yk-dt{font-weight:800;font-size:1rem;margin:0 0 6px;color:var(--ink)!important}#yk-delm2 .yk-dp{margin:0 0 14px;font-size:.82rem;line-height:1.5;color:var(--mute)!important;font-weight:400!important}#yk-delm2 .yk-drow{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:8px}#yk-delm2 .yk-dyes{height:44px;border-radius:12px;font-weight:800;background:#e5484d!important;color:#fff!important;border:0!important}#yk-delm2 .yk-dno{height:44px;border-radius:12px;font-weight:700;background:var(--card)!important;color:var(--ink)!important;border:1px solid var(--line)!important}'

def main():
    p = 'src/app/src/main/assets/www/index.html'
    t = io.open(p, encoding='utf-8').read()
    if t.count(OLD_A) != 1:
        sys.exit('rowmenu: A anchor count %d' % t.count(OLD_A))
    if t.count(OLD_B) != 1:
        sys.exit('rowmenu: B anchor count %d' % t.count(OLD_B))
    t = t.replace(OLD_A, NEW_A, 1)
    t = t.replace(OLD_B, NEW_B, 1)
    if t.count('</body>') != 1:
        sys.exit('rowmenu: body anchor count %d' % t.count('</body>'))
    JS = '(function(){var s=document.getElementById("yk-rowmenu-css");if(!s){s=document.createElement("style");s.id="yk-rowmenu-css";document.head.appendChild(s)}s.textContent=' + '"' + CSS + '";})();'
    t = t.replace('</body>', '<script id="yk-rowmenu-js">' + JS + '</script></body>', 1)
    io.open(p, 'w', encoding='utf-8', newline='').write(t)
    print('rowmenu10: popup column with the button cell, mirrored flip, applied %d bytes' % len(t))

if __name__ == '__main__':
    main()
PY33
W2=src/app/src/main/assets/www/index.html
grep -q 'yk-rowmenu-js' $W2 || { echo "rowmenu did not apply"; exit 1; }
grep -q 'li.append(n,ykm,hb)' $W2 || { echo "rowmenu: row order missing"; exit 1; }
grep -q 'ykRowMenuOpen' $W2 || { echo "rowmenu: tap handler missing"; exit 1; }
grep -q 'yk-rbmenu' $W2 || { echo "rowmenu: popup missing"; exit 1; }
grep -q 'yk-delm2' $W2 || { echo "rowmenu: confirm dialog missing"; exit 1; }
grep -q 'a.paused' $W2 || { echo "rowmenu: play/pause toggle missing"; exit 1; }
grep -q 'transform:scale(.82)' $W2 || { echo "rowmenu: popup animation missing"; exit 1; }
grep -q 'm.offsetHeight' $W2 || { echo "rowmenu: measured height missing"; exit 1; }
grep -q 'yk-rb-b' $W2 || { echo "rowmenu: button cell missing"; exit 1; }
grep -q 'bc.offsetTop' $W2 || { echo "rowmenu: button-cell anchoring missing"; exit 1; }
grep -q 'Math.max(lt,6)' $W2 || { echo "rowmenu: dynamic flip missing"; exit 1; }
echo "rowmenu10 verified: popup column with the button cell, mirrored flip"
python3 - <<'PY39'
# -*- coding: utf-8 -*-
# preview patch: (1) library open animation 350ms ease, (2) queue rows: tap plays,
# x removes from the queue only after a confirm dialog that says it stays in the library
import io, sys

P = 'src/app/src/main/assets/www/index.html'
t = io.open(P, encoding='utf-8').read()
orig = len(t)

def once(s):
    n = t.count(s)
    if n != 1:
        sys.exit('anchor count %d for: %s' % (n, s[:70]))

# ---- 1. library: collapse the top card instead of display:none -----------------
old_css = "#t-lib.yk-big>.card:not(#yk-rescard){display:none}"
once(old_css)
new_css = ("#t-lib>.card:not(#yk-rescard){overflow:hidden;transition:max-height .35s ease,opacity .35s ease,margin .35s ease,padding .35s ease,border-width .35s ease}"
           "#t-lib.yk-big>.card:not(#yk-rescard){max-height:0!important;opacity:0;margin-top:0!important;margin-bottom:0!important;padding-top:0!important;padding-bottom:0!important;border-width:0!important}")
t = t.replace(old_css, new_css, 1)

# ---- 2. set(): pin the natural height so the transition has a start value ------
old_set = "  shieldUntil=Date.now()+450;\n  var l=lib(),h=document.getElementById('yk-lhandle');if(!l)return;\n  big=v;l.classList.toggle('yk-big',v);"
once(old_set)
new_set = ("  shieldUntil=Date.now()+450;window.__ykLibAnimUntil=Date.now()+400;\n"
           "  var l=lib(),h=document.getElementById('yk-lhandle');if(!l)return;\n"
           "  var rc=document.getElementById('yk-rescard'),nav=document.querySelector('nav'),H=window.__ykLibH||0;\n"
           "  [].forEach.call(l.children,function(c){if(c.classList&&c.classList.contains('card')&&c.id!=='yk-rescard'){var nh=c.scrollHeight+'px';if(c.style.maxHeight!==nh)c.style.maxHeight=nh}});\n"
           "  if(rc&&nav){var ft=rc.getBoundingClientRect().top+(v?-H:H);var lim=Math.max(220,Math.round(nav.getBoundingClientRect().top)-10-ft);if(rc.scrollHeight>lim+2){rc.style.setProperty('max-height',lim+'px','important');rc.style.setProperty('overflow-y','auto','important');rc.style.setProperty('transition','max-height .35s ease','important')}}\n"
           "  big=v;l.classList.toggle('yk-big',v);")
t = t.replace(old_set, new_set, 1)

# ---- 3. ensure(): keep that height fresh when the top card reflows --------------
old_ens = "  h.style.display=hid?'none':'';"
once(old_ens)
new_ens = ("  h.style.display=hid?'none':'';\n"
           "  if(!big){var tot=0;[].forEach.call(l.children,function(c){if(c.classList&&c.classList.contains('card')&&c.id!=='yk-rescard'){var s3=getComputedStyle(c);tot+=c.getBoundingClientRect().height+(parseFloat(s3.marginTop)||0)+(parseFloat(s3.marginBottom)||0);var nh=c.scrollHeight+'px';if(c.style.maxHeight!==nh)c.style.maxHeight=nh}});window.__ykLibH=tot}")
t = t.replace(old_ens, new_ens, 1)

# ---- 4. libfit: no measuring mid-animation, same 350ms ease on the results card -
old_fit = "  if(lib.hidden){clear(card);return}"
once(old_fit)
new_fit = ("  if(lib.hidden){clear(card);return}\n"
           "  if(window.__ykLibAnimUntil&&Date.now()<window.__ykLibAnimUntil)return;\n"
           "  if(card.style.getPropertyValue('transition')!=='max-height .35s ease'){card.style.setProperty('transition','max-height .35s ease','important')}")
t = t.replace(old_fit, new_fit, 1)

# ---- 5. libfit: run once when the collapse/expand finishes ----------------------
old_hook = " var t=null;function later(){clearTimeout(t);t=setTimeout(fit,120)}"
once(old_hook)
new_hook = (" var t=null;function later(){clearTimeout(t);t=setTimeout(fit,120)}\n"
            " var lb=document.getElementById('t-lib');if(lb)lb.addEventListener('transitionend',function(e){if(e.propertyName==='max-height')later()},true);")
t = t.replace(old_hook, new_hook, 1)

# ---- 6. queue row: tap plays, no menu, x asks first then removes from the queue -
i0 = t.index("n.onclick=()=>{const playing=i===qi&&!a.paused,del=()=>{")
end_mark = "],['حذف',del,'dgm']])};"
i1 = t.index(end_mark, i0) + len(end_mark)
new_row = ("n.onclick=()=>{pldClose();if(i===qi){if(ctx)ctx.resume();a.play().catch(()=>{})}else go(i)};"
           "const x=document.createElement('button');x.type='button';x.className='yk-qx';x.textContent='×';"
           "x.setAttribute('aria-label','إزالة من قائمة الانتظار');"
           "x.style.setProperty('color','var(--warn)','important');x.style.setProperty('background','transparent','important');"
           "x.style.setProperty('border','0','important');x.style.setProperty('box-shadow','none','important');"
           "x.style.setProperty('font-size','18px','important');x.style.setProperty('font-weight','800','important');"
           "x.style.setProperty('width','30px','important');x.style.setProperty('height','30px','important');"
           "x.style.setProperty('min-width','30px','important');x.style.setProperty('padding','0','important');"
           "x.style.setProperty('flex','0 0 30px','important');x.style.setProperty('display','flex','important');"
           "x.style.setProperty('align-items','center','important');x.style.setProperty('justify-content','center','important');"
           "x.style.setProperty('line-height','1','important');"
           "x.onclick=e=>{e.stopPropagation();pldClose();window.ykAskQDel(s.title||'',()=>{"
           "const cur=i===qi;if(cur){a.pause();a.currentTime=0}"
           "const c=q[qi],k=q.indexOf(s);if(k>=0){q.splice(k,1);qi=cur?-1:q.indexOf(c)}rq()})};")
t = t[:i0] + new_row + t[i1:]

old_append = "    li.append(g,n);\n"
once(old_append)
t = t.replace(old_append, "    li.append(g,n,x);\n", 1)

# ---- 7. the confirm dialog for a queue removal --------------------------------
QDEL = (
 "(function(){\n"
 " if(window.ykAskQDel)return;\n"
 " var CSS='#yk-qdel .yk-modal{text-align:center;padding:18px 16px 16px}'+\n"
 "  '#yk-qdel .yk-dt{font-weight:800;font-size:1rem;margin:0 0 6px;color:var(--ink)!important}'+\n"
 "  '#yk-qdel .yk-dp{margin:0 0 14px;font-size:.82rem;line-height:1.5;color:var(--mute)!important;font-weight:400!important}'+\n"
 "  '#yk-qdel .yk-dp b{display:block;margin:0 0 4px;color:var(--ink)!important;font-weight:700;overflow-wrap:anywhere;word-break:break-word;max-height:5.1em;overflow:auto}'+\n"
 "  '#yk-qdel .yk-drow{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:8px}'+\n"
 "  '#yk-qdel .yk-dyes{height:44px;border-radius:12px;font-weight:800;background:#e5484d!important;color:#fff!important;border:0!important}'+\n"
 "  '#yk-qdel .yk-dno{height:44px;border-radius:12px;font-weight:700;background:var(--card)!important;color:var(--ink)!important;border:1px solid var(--line)!important}';\n"
 " var st=document.createElement('style');st.id='yk-qdel-css';st.textContent=CSS;document.head.appendChild(st);\n"
 " window.ykAskQDel=function(title,fn){\n"
 "  var w=document.getElementById('yk-qdel');if(w)w.remove();\n"
 "  w=document.createElement('div');w.id='yk-qdel';w.className='yk-modalwrap on';\n"
 "  var bx=document.createElement('div');bx.className='yk-modal';\n"
 "  var h3=document.createElement('h3');h3.style.display='none';\n"
 "  var tt=document.createElement('div');tt.className='yk-dt';tt.textContent='إزالة من قائمة الانتظار؟';\n"
 "  var pp=document.createElement('p');pp.className='yk-dp';\n"
 "  var bb=document.createElement('b');bb.textContent=String(title||'');\n"
 "  pp.append(bb,document.createTextNode('هتتشال من قائمة الانتظار بس، وهتفضل في المكتبة.'));\n"
 "  var rw=document.createElement('div');rw.className='yk-drow';\n"
 "  var yy=document.createElement('button');yy.type='button';yy.className='yk-dyes';yy.textContent='إزالة';\n"
 "  yy.style.setProperty('background','#e5484d','important');yy.style.setProperty('color','#fff','important');yy.style.setProperty('border','0','important');\n"
 "  var nn=document.createElement('button');nn.type='button';nn.className='yk-dno';nn.textContent='إلغاء';\n"
 "  nn.style.setProperty('background','var(--card)','important');nn.style.setProperty('color','var(--ink)','important');nn.style.setProperty('border','1px solid var(--line)','important');\n"
 "  rw.append(yy,nn);bx.append(h3,tt,pp,rw);w.append(bx);document.body.append(w);\n"
 "  nn.onclick=function(){w.remove()};\n"
 "  w.addEventListener('click',function(e){if(e.target===w)w.remove()});\n"
 "  yy.onclick=function(){w.remove();try{fn()}catch(_){}};\n"
 " };\n"
 "})();")
if t.count('</body>') != 1:
    sys.exit('body anchor count %d' % t.count('</body>'))
t = t.replace('</body>', '<script id="yk-qdel-js">' + QDEL + '</script></body>', 1)

io.open(P, 'w', encoding='utf-8', newline='').write(t)
print('preview5: library animation (one motion both ways) + queue row with confirm, %d -> %d chars' % (orig, len(t)))
PY39
grep -q 'yk-qx' $W2 || { echo "queue: row x missing"; exit 1; }
grep -q 'ykAskQDel' $W2 || { echo "queue: confirm dialog missing"; exit 1; }
grep -q 'li.append(g,n,x)' $W2 || { echo "queue: x not in the row"; exit 1; }
grep -q '__ykLibAnimUntil' $W2 || { echo "libhandle: animation window missing"; exit 1; }
grep -q 'transition:max-height .35s ease' $W2 || { echo "libhandle: 350ms transition missing"; exit 1; }
grep -q 'yk-big>.card:not(#yk-rescard){max-height:0' $W2 || { echo "libhandle: collapse rule missing"; exit 1; }
echo "queue+library verified: row x with confirm, library 350ms animation"
python3 - <<'PY39L'
# -*- coding: utf-8 -*-
# المكتبة as a fixed sheet: same shape as the queue sheet (top/height written from live rects,
# 350ms ease on top+height, no max-height collapse of the top card).
import io, sys

P = 'src/app/src/main/assets/www/index.html'
t = io.open(P, encoding='utf-8').read()
orig = len(t)

if 'yk-libsheet-js' in t:
    sys.exit('libsheet: already applied')

def once(s):
    n = t.count(s)
    if n != 1:
        sys.exit('libsheet anchor count ' + str(n) + ' for: ' + s[:70])

# 1. drop the collapse rules so the top card stays in the flow under the sheet
OLD_CSS = '#t-lib>.card:not(#yk-rescard){overflow:hidden;transition:max-height .35s ease,opacity .35s ease,margin .35s ease,padding .35s ease,border-width .35s ease}#t-lib.yk-big>.card:not(#yk-rescard){max-height:0!important;opacity:0;margin-top:0!important;margin-bottom:0!important;padding-top:0!important;padding-bottom:0!important;border-width:0!important}#t-lib.yk-big #yk-lhandle{margin-top:0}'
once(OLD_CSS)
t = t.replace(OLD_CSS, '', 1)

# 2. set(): the handle only flips the class and asks the sheet to re-place itself
OLD_SET = "  shieldUntil=Date.now()+450;window.__ykLibAnimUntil=Date.now()+400;\n  var l=lib(),h=document.getElementById('yk-lhandle');if(!l)return;"
once(OLD_SET)
t = t.replace(OLD_SET, "  shieldUntil=Date.now()+450;window.__ykLibAnimUntil=Date.now()+400;\n  if(document.documentElement.dataset.yklibsheet==='1'){var l2=lib();big=v;if(l2)l2.classList.toggle('yk-big',v);var h2=document.getElementById('yk-lhandle');if(h2)h2.setAttribute('aria-expanded',v?'true':'false');if(window.ykLibSheet)window.ykLibSheet();return}\n  var l=lib(),h=document.getElementById('yk-lhandle');if(!l)return;", 1)

# 3. ensure(): no max-height bookkeeping in sheet mode
OLD_ENS = '  if(!big){var tot=0;'
once(OLD_ENS)
t = t.replace(OLD_ENS, "  if(!big&&document.documentElement.dataset.yklibsheet!=='1'){var tot=0;", 1)

# 4. libfit: inert in sheet mode (the sheet writes its own height)
OLD_FIT = "  var lib=document.getElementById('t-lib');if(!lib)return;"
once(OLD_FIT)
t = t.replace(OLD_FIT, "  var lib=document.getElementById('t-lib');if(!lib)return;\n  if(document.documentElement.dataset.yklibsheet==='1')return;", 1)

# 5. the sheet itself
BLOCK = '<style id="yk-libsheet-css">\nhtml[data-yklibsheet="1"] #t-lib{position:relative!important;overflow:hidden!important}\nhtml[data-yklibsheet="1"] #yk-rescard{position:fixed!important;z-index:40!important;transition:top .35s ease,height .35s ease;box-shadow:0 -8px 24px rgba(0,0,0,.35)!important;max-height:none!important;overflow-y:auto!important;overscroll-behavior:contain!important;-webkit-overflow-scrolling:touch!important}\n</style>\n<script id="yk-libsheet-js">(function(){\n document.documentElement.dataset.yklibsheet=\'1\';\n function pane(){return document.getElementById(\'t-lib\')}\n function sheet(){return document.getElementById(\'yk-rescard\')}\n function topCard(){var l=pane();if(!l)return null;var cs=l.children;for(var i=0;i<cs.length;i++){if(cs[i].classList&&cs[i].classList.contains(\'card\')&&cs[i].id!==\'yk-rescard\')return cs[i]}return null}\n function lf(){\n  var l=pane(),r=sheet(),c=topCard(),nav=document.querySelector(\'nav\');\n  if(!l||!r||!c||!nav||l.hidden)return;\n  var cr=c.getBoundingClientRect(),nr=nav.getBoundingClientRect(),lr=l.getBoundingClientRect();\n  var closedT=Math.round(cr.bottom)+8,openT=Math.round(lr.top);\n  var t=l.classList.contains(\'yk-big\')?openT:closedT;\n  r.style.left=Math.round(cr.left)+\'px\';r.style.width=Math.round(cr.width)+\'px\';\n  l.style.height=Math.max(200,Math.round(nr.top)-Math.round(lr.top))+\'px\';\n  r.style.top=t+\'px\';r.style.height=Math.max(160,Math.round(nr.top)-t-8)+\'px\';\n }\n window.ykLibSheet=lf;\n var l=pane();\n if(l)new MutationObserver(function(){if(l.hidden)return;var r=sheet();if(!r)return;r.style.transition=\'none\';lf();r.offsetHeight;r.style.transition=\'\'}).observe(l,{attributes:true,attributeFilter:[\'hidden\']});\n addEventListener(\'resize\',lf);\n document.addEventListener(\'click\',function(){setTimeout(lf,60)},true);\n setInterval(lf,300);lf();\n})();</script>\n'
if t.count('</body>') != 1:
    sys.exit('libsheet: body anchor count ' + str(t.count('</body>')))
t = t.replace('</body>', BLOCK + '</body>', 1)

io.open(P, 'w', encoding='utf-8', newline='').write(t)
print('libsheet: fixed library sheet over the filters, ' + str(orig) + ' -> ' + str(len(t)) + ' chars')
PY39L
W2=src/app/src/main/assets/www/index.html
grep -q 'yk-libsheet-js' $W2 || { echo "libsheet did not apply"; exit 1; }
grep -q 'ykLibSheet' $W2 || { echo "libsheet: sheet function missing"; exit 1; }
grep -q 'position:fixed!important' $W2 || { echo "libsheet: fixed sheet css missing"; exit 1; }
grep -q "if(document.documentElement.dataset.yklibsheet==='1')return;" $W2 || { echo "libsheet: libfit guard missing"; exit 1; }
grep -q 'yk-big>.card:not(#yk-rescard){max-height:0' $W2 && { echo "libsheet: old collapse css still there"; exit 1; }
echo "libsheet verified: library sheet over the filters, 350ms top+height ease"
python3 - <<'PY40'
# -*- coding: utf-8 -*-
# keyboard: the search box is the only way to open the keyboard, opening the sheet always
# releases it, and the sheet is never placed over a focused search box.
import io, sys

P = 'src/app/src/main/assets/www/index.html'
t = io.open(P, encoding='utf-8').read()
orig = len(t)

if 'ykLibRelease' in t:
    sys.exit('libkbd: already applied')

def once(s):
    n = t.count(s)
    if n != 1:
        sys.exit('libkbd anchor count ' + str(n) + ' for: ' + s[:70])

# 1. the search input + the focus helpers
OLD_TOP = " function pane(){return document.getElementById('t-lib')}"
once(OLD_TOP)
NEW_TOP = (" var srch=document.getElementById('q');\n"
           " function typing(){return !!srch&&document.activeElement===srch}\n"
           " function release(){if(!typing())return;try{srch.blur()}catch(_){}\n"
           "  if(document.activeElement===srch){try{document.body.setAttribute('tabindex','-1');"
           "document.body.focus();document.body.removeAttribute('tabindex')}catch(_){}}}\n"
           " function shut(){var l=pane(),r=sheet();if(!l||!r)return;l.classList.remove('yk-big');"
           "r.style.transition='none';lf();r.offsetHeight;r.style.transition=''}\n"
           " function pane(){return document.getElementById('t-lib')}")
t = t.replace(OLD_TOP, NEW_TOP, 1)

# 2. never place the sheet over a focused search box; drop focus when the tab is left
OLD_LF = ("  var l=pane(),r=sheet(),c=topCard(),nav=document.querySelector('nav');\n"
          "  if(!l||!r||!c||!nav||l.hidden)return;")
once(OLD_LF)
NEW_LF = ("  var l=pane(),r=sheet(),c=topCard(),nav=document.querySelector('nav');\n"
          "  if(l&&l.hidden){if(typing())release();return}\n"
          "  if(!l||!r||!c||!nav)return;\n"
          "  if(typing())l.classList.remove('yk-big');")
t = t.replace(OLD_LF, NEW_LF, 1)

# 3. opening the sheet always releases the search box first
OLD_GUARD = "big=v;if(l2)l2.classList.toggle('yk-big',v);"
once(OLD_GUARD)
t = t.replace(OLD_GUARD, "if(v&&window.ykLibRelease)window.ykLibRelease();big=v;if(l2)l2.classList.toggle('yk-big',v);", 1)

# 4. listeners: focus on the box shuts the sheet, a row/nav/handle tap releases the box,
#    and a viewport resize (the keyboard) re-places the sheet
OLD_TAIL = (" addEventListener('resize',lf);\n"
            " document.addEventListener('click',function(){setTimeout(lf,60)},true);\n"
            " setInterval(lf,300);lf();\n"
            "})();</script>")
once(OLD_TAIL)
NEW_TAIL = (" addEventListener('resize',lf);\n"
            " document.addEventListener('click',function(){setTimeout(lf,60)},true);\n"
            " document.addEventListener('focusin',function(e){if(e.target&&e.target.id==='q')shut()},true);\n"
            " document.addEventListener('click',function(e){if(!typing())return;var n=e.target;\n"
            "  if(n&&n.closest&&(n.closest('#list li')||n.closest('nav')||n.closest('#yk-lhandle')))release()},true);\n"
            " window.ykLibRelease=release;\n"
            " if(window.visualViewport){visualViewport.addEventListener('resize',lf);"
            "visualViewport.addEventListener('scroll',lf)}\n"
            " addEventListener('orientationchange',lf);\n"
            " setInterval(lf,300);lf();\n"
            "})();</script>")
t = t.replace(OLD_TAIL, NEW_TAIL, 1)

# 5. a tap on the handle toggles from the real state of the sheet (the local flag can lag
#    when the sheet was closed because the search box took focus)
OLD_TAP = "if(moved<8)set(!big);"
once(OLD_TAP)
t = t.replace(OLD_TAP, "if(moved<8)set(!(lib()&&lib().classList.contains('yk-big')));", 1)

io.open(P, 'w', encoding='utf-8', newline='').write(t)
print('libkbd: keyboard only from the search box, ' + str(orig) + ' -> ' + str(len(t)) + ' chars')
PY40
W3=src/app/src/main/assets/www/index.html
grep -q 'ykLibRelease' $W3 || { echo "libkbd did not apply"; exit 1; }
grep -q "closest('#list li')" $W3 || { echo "libkbd: row tap release missing"; exit 1; }
grep -q 'visualViewport.addEventListener' $W3 || { echo "libkbd: viewport hook missing"; exit 1; }
grep -q 'if(typing())l.classList.remove' $W3 || { echo "libkbd: focused-search guard missing"; exit 1; }
echo "libkbd verified: keyboard only from the search box, opening the sheet releases it"  
sed -i -E "s/versionName +[\"'][^\"']*[\"']/versionName \"5.3.9-test\"/" src/app/build.gradle
sed -i -E "s/versionCode +[0-9]+/versionCode $((100025 + GITHUB_RUN_NUMBER))/" src/app/build.gradle
grep -c 'versionName "5.3.9-test"' src/app/build.gradle | sed 's/^/versionName set to 5.3.9-test (lines): /'
grep -n "versionCode" src/app/build.gradle | head -2
grep -n "applicationId\|versionCode" src/app/build.gradle | cut -c1-80
grep -n "android:label" src/app/src/main/AndroidManifest.xml

)
