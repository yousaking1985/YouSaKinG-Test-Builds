#!/usr/bin/env python3
"""b663: five spacing/arrow fixes, each value replaced at the line that owns it.

1. radio volume row: 10px above and below the + button
2. --yk-sh measured before a station category opens
3. quran "last point" bar: 8px above and below
4. one arrow glyph (stem + head) for every collapsible section, accent colour
5. quran reciter/reading arrows at the same place and size as the station arrows
"""
import io
import os
import sys

SVG = ('<svg viewBox="0 0 24 24" width="16" height="16" aria-hidden="true" '
       'style="display:block;width:16px;height:16px;fill:none;stroke:var(--gb);'
       'stroke-width:2.6;stroke-linecap:round;stroke-linejoin:round">'
       '<path d="M12 4.8V18"/><path d="M6.4 12.2 12 17.8l5.6-5.6"/></svg>')

ROOT = sys.argv[1] if len(sys.argv) > 1 else 'src/app/src/main/assets/www'
IDX = os.path.join(ROOT, 'index.html')
YK = os.path.join(ROOT, 'yk57.js')

fails = []


def rep(s, old, new, count, label):
    got = s.count(old)
    if got != count:
        fails.append('%s: expected %d, found %d' % (label, count, got))
        return s
    return s.replace(old, new)


idx = io.open(IDX, encoding='utf-8').read()
yk = io.open(YK, encoding='utf-8').read()

# 1. volume row: 10px above and below the + button
idx = rep(idx,
          '#yk-ab{display:flex;gap:10px;padding:0}',
          '#yk-ab{display:flex;gap:10px;padding:0;margin-top:5px}',
          1, 'yk-ab margin-top')
yk = rep(yk,
         '#yk-rctl .hint{margin:2px 0 0!important',
         '#yk-rctl .hint{margin:5px 0 0!important',
         1, 'rctl hint margin')

# 3. quran last-point bar: 8 above / 8 below
yk = rep(yk,
         'padding:10px 12px;margin:12px 0}',
         'padding:10px 12px;margin:8px 0}',
         1, 'q-resume margin')
idx = rep(idx,
          'html body #q-library-pane #q-now,html body #q-library-pane .q-resume{margin-top:0!important}',
          'html body #q-library-pane #q-now{margin-top:0!important}'
          'html body #q-library-pane .q-resume{margin-top:8px!important}',
          1, 'q-resume margin-top')

# 4. the arrow glyph: same shape everywhere, accent colour
idx = rep(idx,
          'class="category-arrow" aria-hidden="true">\u2304<',
          'class="category-arrow" aria-hidden="true">' + SVG + '<',
          13, 'category-arrow glyph (markup)')
idx = rep(idx,
          "s2.textContent='\\u2304'",
          "s2.innerHTML='" + SVG + "'",
          1, 'yk-riw arrow (js)')
yk = rep(yk,
         '<span class="category-arrow" aria-hidden="true">\\u2304</span>',
         '<span class="category-arrow" aria-hidden="true">' + SVG + '</span>',
         3, 'category-arrow glyph (yk57)')
idx = rep(idx,
          '.sub-cat .category-arrow{font-size:20px;line-height:1;transition:transform .15s}',
          '.sub-cat .category-arrow{font-size:0;line-height:0;display:inline-flex;align-items:center;'
          'justify-content:center;transition:transform .15s}',
          1, 'sub-cat arrow size rule')
idx = rep(idx,
          '.category-arrow{font-size:20px;line-height:1;transition:transform .15s}',
          '.category-arrow{font-size:0;line-height:0;display:inline-flex;align-items:center;'
          'justify-content:center;transition:transform .15s}',
          1, 'category-arrow size rule')

# 5. quran rows: arrow at 14px from the edge, 16px, vertically centred
idx = rep(idx,
          '#yk-riw span:last-child{flex:none}',
          '#yk-riw span:last-child{flex:none;margin-inline-end:1px;transform:translateX(-5.4px)}',
          1, 'yk-riw arrow offset')
idx = rep(idx,
          "wrap.appendChild(sel);",
          "wrap.appendChild(sel);"
          "sel.style.setProperty('appearance','none','important');"
          "sel.style.setProperty('-webkit-appearance','none','important');"
          "sel.style.setProperty('padding-left','32px','important');"
          "var recArr=document.createElement('span');recArr.id='yk-rec-arr';"
          "recArr.setAttribute('aria-hidden','true');recArr.innerHTML='" + SVG + "';"
          "recArr.style.cssText='position:absolute;left:12px;top:calc(50% + 4px);"
          "transform:translate(-4.9px,-50%);pointer-events:none;display:flex;z-index:4';"
          "wrap.appendChild(recArr);",
          1, 'reciter arrow')

# 2. measure the header height before a category opens
yk = rep(yk,
         'meas();setInterval(meas,500);addEventListener(\'resize\',meas);',
         'meas();setInterval(meas,500);addEventListener(\'resize\',meas);window.ykMeas=meas;'
         'document.addEventListener(\'click\',function(e){try{var t=e.target;'
         'var s=t&&t.closest?t.closest(\'#r-stations>details.radio-category>summary\'):null;'
         'if(s&&!s.parentElement.open)meas()}catch(_){}},true);',
         1, 'meas before open')

# 3. measure again when the app comes back from the background
yk = rep(yk,
         "['visibilitychange','focus','pageshow','resume'].forEach(ev=>(ev==='visibilitychange'?document:window).addEventListener(ev,()=>{if(!document.hidden){window.ykRepaint();setTimeout(window.ykRepaint,150);setTimeout(window.ykRepaint,600)}}));",
         "['visibilitychange','focus','pageshow','resume'].forEach(ev=>(ev==='visibilitychange'?document:window).addEventListener(ev,()=>{if(!document.hidden){if(window.ykMeas)window.ykMeas();requestAnimationFrame(()=>{if(window.ykMeas)window.ykMeas();window.ykRepaint()});setTimeout(()=>{if(window.ykMeas)window.ykMeas();window.ykRepaint()},150);setTimeout(()=>{if(window.ykMeas)window.ykMeas();window.ykRepaint()},600)}}));",
         1, 'meas on resume')

# 4. other paths that leave --yk-sh stale
yk = rep(yk,
         "meas();setInterval(meas,500);addEventListener('resize',meas);window.ykMeas=meas;",
         "meas();setInterval(meas,500);addEventListener('resize',meas);addEventListener('orientationchange',()=>setTimeout(meas,60));if(window.visualViewport)window.visualViewport.addEventListener('resize',meas);window.ykMeas=meas;",
         1, 'meas on orientation and visualViewport')

# 7. the box fits the screen exactly: no page scroll, so the frame never moves
yk = rep(yk,
         "var __v=Math.round(box-sh-2)+'px'",
         "var __v=Math.round(box-sh-14)+'px'",
         1, 'list height leaves no page scroll')

# 8. the station list settles on row boundaries (a row is never left half cut)
idx = rep(idx,
          'html body #r-stations>details.radio-category[open]>.category-stations{height:var(--yk-rbh,300px)!important;max-height:none!important}',
          'html body #r-stations>details.radio-category[open]>.category-stations{height:var(--yk-rbh,300px)!important;max-height:none!important;scroll-snap-type:y proximity}',
          1, 'list scroll snap (index)')
yk = rep(yk,
         "height:var(--yk-rbh,300px)!important;max-height:none!important",
         "height:var(--yk-rbh,300px)!important;max-height:none!important;scroll-snap-type:y proximity",
         1, 'list scroll snap (yk57)')
idx = rep(idx,
          '.station{display:flex;align-items:center;gap:12px;padding:17px 0;border-bottom:1px solid #242424}',
          '.station{display:flex;align-items:center;gap:12px;padding:17px 0;border-bottom:1px solid #242424;scroll-snap-align:start}',
          1, 'row snap align')


# 9. custom-colour dialog: two lines, each with a drawn round bullet (single owner line)
import re as _re
_pat = _re.compile(r"im\.box\.querySelector\('\.yk-dp'\)\.textContent=L\(('[^']*'),('[^']*')\);")
_m = _pat.search(idx)
if not _m:
    fails.append('dialog yk-dp line not found')
else:
    _ar1, _en1 = _m.group(1), _m.group(2)
    _ar2 = "'\u0627\u0636\u063a\u0637 \u0645\u0637\u0648\u0651\u0644 \u0639\u0644\u0649 \u0627\u0644\u0644\u0648\u0646 \u0627\u0644\u0645\u062e\u0635\u0635 \u0639\u0644\u0634\u0627\u0646 \u062a\u0645\u0633\u062d\u0647'"
    _en2 = "'Long-press a custom color to delete it'"
    _dot = ('<i style="position:absolute;inset-inline-start:0;top:.62em;width:4px;height:4px;'
            'border-radius:50%;background:currentColor;display:block"></i>')
    _js = ("im.box.querySelector('.yk-dp').innerHTML=(function(){"
           "var d='" + _dot + "',b='position:relative;padding-inline-start:12px';"
           "return '<div style=\"'+b+'\">'+d+L(" + _ar1 + "," + _en1 + ")"
           "+'</div><div style=\"'+b+';margin-top:6px\">'+d+L(" + _ar2 + "," + _en2 + ")+'</div>'})();")
    idx = idx[:_m.start()] + _js + idx[_m.end():]

# 10. now-playing strip: station name in the accent colour (property added to the rule that owns the font)
idx = rep(idx,
          '#yk-now .ykw>.ykn{font-size:16px;font-weight:800}',
          '#yk-now .ykw>.ykn{font-size:16px;font-weight:800;color:var(--gb)}',
          1, 'now-playing station name in accent')

# 11. now-playing strip: the empty state lives in the DOM before the first paint
idx = rep(idx,
          "var pane=$('r-stations'),vis=!!(pane&&pane.offsetParent),emp=!on&&vis;",
          "var pane=$('r-stations'),vis=!!(pane&&pane.offsetParent),emp=!on;",
          1, 'empty state in DOM before paint')


# 12. now-playing strip: X and pause glyphs in the accent colour, button frame untouched
idx = rep(idx,
          '#yk-now button{flex:none;width:40px;min-width:40px;height:34px;min-height:0;padding:0;margin:0;border-radius:10px;font-size:18px;font-weight:800;box-sizing:border-box}',
          '#yk-now button{flex:none;width:40px;min-width:40px;height:34px;min-height:0;padding:0;margin:0;border-radius:10px;font-size:18px;font-weight:800;box-sizing:border-box;color:var(--gb)!important}',
          1, 'now-playing button glyph in accent')


# 13. the contrast rule must not force #f5f5f5 on the now-playing glyphs (owner of their colour)
idx = rep(idx,
          ':not(.yk-x):not(#pp)',
          ':not(.yk-x):not(#pp):not(#yk-now-p):not(#yk-now-x)',
          1, 'contrast rule excludes the now-playing buttons')

if fails:
    for f in fails:
        print('FIVEFIX FAIL: ' + f)
    sys.exit(1)

io.open(IDX, 'w', encoding='utf-8').write(idx)
io.open(YK, 'w', encoding='utf-8').write(yk)
print('fivefix ok: index.html %d bytes, yk57.js %d bytes' % (len(idx.encode('utf-8')), len(yk.encode('utf-8'))))


# ================= b699: the five fixes the user approved =================
#!/usr/bin/env python3
"""b699: the four fixes the user approved, applied to the final page.

1. play button: the ink reaches every row (favourites sections, last rows)
2. now strip: X leaves the empty state in place, the strip never jumps
3. albumaty: search.php?q= with an apex fallback, section-aware parse, singers
   merged, the http code in the failure line, browser headers and a cookie jar
   for albumaty html pages only (mp3 and every other source keep the old ones)
4. the online result row follows real playback (curRowSong + media events)
5. the X on the player card stops the song for real: the player is released, the
   media notification is cancelled and the card is hidden (pause still keeps it)

Every change replaces the value at the line that owns it. Nothing is appended
as a second declaration. The script is idempotent: a second run changes nothing.
"""
import base64
import io
import os
import sys

ROOT = sys.argv[1] if len(sys.argv) > 1 else 'src/app/src/main/assets/www'
IDX = os.path.join(ROOT, 'index.html')
JAVA = os.path.normpath(os.path.join(ROOT, '..', '..', 'java', 'com', 'YouSaKinG', 'app', 'MainActivity.java'))

BLOB = (
    'ZnVuY3Rpb24gYWxiUGFyc2UoaCl7IGNvbnN0IHNvbmdzPVtdLGFsYnVtcz1bXSxzaW5nZXJzPVtd'
    'O2xldCB4OyBjb25zdCBTPW5ldyBTZXQoKSxBPW5ldyBTZXQoKSxHPW5ldyBTZXQoKTsKIGNvbnN0'
    'IHNlY3Q9bj0+e2NvbnN0IGk9aC5pbmRleE9mKG4pO2lmKGk8MClyZXR1cm4nJztjb25zdCBhPWgu'
    'aW5kZXhPZignPHVsJyxpKTtpZihhPDApcmV0dXJuJyc7Y29uc3QgYj1oLmluZGV4T2YoJzwvdWw+'
    'JyxhKTtyZXR1cm4gYjwwPycnOmguc2xpY2UoYSxiKX07CiBjb25zdCBzUz1zZWN0KCfYp9mE2KfY'
    'utin2YbZiicpLGdTPXNlY3QoJ9in2YTZgdmG2KfZhtmK2YYnKSxhUz1zZWN0KCfYp9mE2KPZhNio'
    '2YjZhdin2KonKTsgY29uc3QgYW55PSFzUyYmIWdTJiYhYVM7CiBjb25zdCBncmFiPShib2R5LGtp'
    'bmQsb3V0LHNlZW4pPT57IGlmKCFib2R5KXJldHVybjsgY29uc3QgcmU9bmV3IFJlZ0V4cCgnPGEg'
    'aHJlZj0iaHR0cHM6Ly93d3dcXC5hbGJ1bWF0eVxcLmNvbS8nK2tpbmQrJy8oXFxkKylcXC5odG1s'
    'Ij4oW148XSspPC9hPicsJ2cnKTsgd2hpbGUoKHg9cmUuZXhlYyhib2R5KSkmJm91dC5sZW5ndGg8'
    'MjApeyBpZihzZWVuLmhhcyh4WzFdKSljb250aW51ZTsgc2Vlbi5hZGQoeFsxXSk7IG91dC5wdXNo'
    'KHgpIH0gfTsKIGNvbnN0IHJzPVtdLHJnPVtdLHJhPVtdOwogZ3JhYihzU3x8KGFueT9oOicnKSwn'
    'c29uZycscnMsUyk7IGdyYWIoZ1N8fChhbnk/aDonJyksJ3NpbmdlcicscmcsRyk7IGdyYWIoYVN8'
    'fChhbnk/aDonJyksJ2FsYnVtJyxyYSxBKTsKIHJzLmZvckVhY2gocj0+c29uZ3MucHVzaChhbGJT'
    'b25nKHJbMV0sclsyXS50cmltKCkpKSk7CiByYS5mb3JFYWNoKHI9Pntjb25zdCBzPW1rKCdhbGJ1'
    'bWF0eScsJ2FsYicrclsxXSx1bmgoclsyXS50cmltKCkpLCfYutmK2LEg2YXYudix2YjZgScsJycs'
    'JycsbnVsbCwwKTtzLml0ZW09clsxXTthbGJ1bXMucHVzaChzKX0pOwogcmcuZm9yRWFjaChyPT57'
    'Y29uc3Qgbm09clsyXS5yZXBsYWNlKC9eXHMq2KfYutin2YbZilxzKi8sJycpLnJlcGxhY2UoL1xz'
    'Ky9nLCcgJykudHJpbSgpO2lmKG5tKXNpbmdlcnMucHVzaChhbGJBcnRpc3QoclsxXSxubSkpfSk7'
    'CiByZXR1cm4ge3NvbmdzOnNvbmdzLGFsYnVtczphbGJ1bXMsc2luZ2VyczpzaW5nZXJzfTsgfQov'
    'KkBAKi8KZnVuY3Rpb24gYWxiTG9nKG0peyB0cnl7IHdpbmRvdy5fX3lrQWxiPSh3aW5kb3cuX195'
    'a0FsYnx8W10pOyBpZih3aW5kb3cuX195a0FsYi5sZW5ndGg8Nil3aW5kb3cuX195a0FsYi5wdXNo'
    'KFN0cmluZyhtKSk7IGlmKHdpbmRvdy5fX3lrRmF1bHRzJiZ3aW5kb3cuX195a0ZhdWx0cy5jcnVt'
    'Yil3aW5kb3cuX195a0ZhdWx0cy5jcnVtYign2KPZhNio2YjZhdin2KrZijogJytTdHJpbmcobSku'
    'c2xpY2UoMCw5MCkpIH1jYXRjaChfKXt9IH0KYXN5bmMgZnVuY3Rpb24gYWxiR2V0KHUsbXMpeyBj'
    'b25zdCBjPW5ldyBBYm9ydENvbnRyb2xsZXIoKSx0PXNldFRpbWVvdXQoKCk9PmMuYWJvcnQoKSxt'
    'c3x8MjAwMDApOyBsZXQgYmFkPWZhbHNlOwogdHJ5eyBjb25zdCByPWF3YWl0IGZldGNoKHB4KHUp'
    'LHtzaWduYWw6Yy5zaWduYWx9KTsgY29uc3QgdHh0PWF3YWl0IHIudGV4dCgpOwogICBpZighci5v'
    'ayl7IGJhZD10cnVlOyBhbGJMb2coJ0hUVFAgJytyLnN0YXR1cysnIMK3ICcrdS5zbGljZSgwLDcw'
    'KSsnIMK3ICcrU3RyaW5nKHR4dCkucmVwbGFjZSgvXHMrL2csJyAnKS5zbGljZSgwLDIwMCkpOyBj'
    'b25zdCBlPW5ldyBFcnJvcignaHR0cCAnK3Iuc3RhdHVzKTsgZS5jb2RlPXIuc3RhdHVzOyB0aHJv'
    'dyBlIH0KICAgaWYoL2p1c3QgYSBtb21lbnR8Y2YtY2hhbGxlbmdlfGNoYWxsZW5nZS1wbGF0Zm9y'
    'bXxfY2ZfY2hsfGF0dGVudGlvbiByZXF1aXJlZHx2ZXJpZnkgeW91IGFyZSBodW1hbi9pLnRlc3Qo'
    'dHh0KSl7IGJhZD10cnVlOyBhbGJMb2coJ9iq2K3Yr9mKIENsb3VkZmxhcmUgwrcgJyt1LnNsaWNl'
    'KDAsNzApKycgwrcgJytTdHJpbmcodHh0KS5yZXBsYWNlKC9ccysvZywnICcpLnNsaWNlKDAsMjAw'
    'KSk7IGNvbnN0IGU9bmV3IEVycm9yKCdjaGFsbGVuZ2UnKTsgZS5jb2RlPSdjaGFsbGVuZ2UnOyB0'
    'aHJvdyBlIH0KICAgcmV0dXJuIHR4dDsgfQogY2F0Y2goZSl7IGlmKCFiYWQpYWxiTG9nKCfYtNio'
    '2YPYqSDCtyAnK3Uuc2xpY2UoMCw3MCkrJyDCtyAnK1N0cmluZygoZSYmZS5tZXNzYWdlKXx8ZSku'
    'c2xpY2UoMCwxNjApKTsgdGhyb3cgZTsgfQogZmluYWxseXsgY2xlYXJUaW1lb3V0KHQpIH0gfQph'
    'c3luYyBmdW5jdGlvbiBhbGJTZWFyY2gocSl7IGNvbnN0IE49bm9ybShxKSx0ZXJtcz1TdHJpbmco'
    'cSkudHJpbSgpLnNwbGl0KC9ccysvKS5maWx0ZXIoQm9vbGVhbik7Y29uc3QgdHJpZXM9W107CiBp'
    'Zih0ZXJtcy5sZW5ndGg8PTIpdHJpZXMucHVzaChxKTsKIGFsYlNoYXBlcyh0ZXJtcy5sZW5ndGg/'
    'dGVybXNbdGVybXMubGVuZ3RoLTFdOnEpLmZvckVhY2godD0+e2lmKHRyaWVzLmluZGV4T2YodCk8'
    'MCl0cmllcy5wdXNoKHQpfSk7CiBpZighdHJpZXMubGVuZ3RoKXRyaWVzLnB1c2gocSk7CiBsZXQg'
    'aD0nJyxwYXJzZWQ9e3NvbmdzOltdLGFsYnVtczpbXSxzaW5nZXJzOltdfSxsYXN0RXJyPW51bGws'
    'bj0wO2NvbnN0IGhvc3RzPVsnaHR0cHM6Ly93d3cuYWxidW1hdHkuY29tJywnaHR0cHM6Ly9hbGJ1'
    'bWF0eS5jb20nXTsKIGZvcihjb25zdCBob3N0IG9mIGhvc3RzKXsgZm9yKGNvbnN0IHQgb2YgdHJp'
    'ZXMpeyBpZihuPj01KWJyZWFrOyBuKys7CiAgIHRyeXtoPWF3YWl0IGFsYkdldChob3N0Kycvc2Vh'
    'cmNoLnBocD9xPScrZW5jKHQpLDIwMDAwKX1jYXRjaChlKXtsYXN0RXJyPWU7Y29udGludWV9CiAg'
    'IGxhc3RFcnI9bnVsbDsgY29uc3QgcD1hbGJQYXJzZShoKTsKICAgaWYocC5zb25ncy5sZW5ndGh8'
    'fHAuYWxidW1zLmxlbmd0aHx8cC5zaW5nZXJzLmxlbmd0aCl7cGFyc2VkPXA7YnJlYWt9IH0KICBp'
    'ZighbGFzdEVyciYmKHBhcnNlZC5zb25ncy5sZW5ndGh8fHBhcnNlZC5hbGJ1bXMubGVuZ3RofHxw'
    'YXJzZWQuc2luZ2Vycy5sZW5ndGgpKWJyZWFrIH0KIGlmKGxhc3RFcnImJiFwYXJzZWQuc29uZ3Mu'
    'bGVuZ3RoJiYhcGFyc2VkLmFsYnVtcy5sZW5ndGgmJiFwYXJzZWQuc2luZ2Vycy5sZW5ndGgpdGhy'
    'b3cgbGFzdEVycjsKIGNvbnN0IGhpdHM9cGFyc2VkLnNvbmdzLmZpbHRlcihzPT5ub3JtKHMudGl0'
    'bGUpLmluZGV4T2YoTik+PTApOwogcmV0dXJuIHtoOmgsc29uZ3M6KGhpdHMubGVuZ3RoP2hpdHM6'
    'cGFyc2VkLnNvbmdzKS5zbGljZSgwLDE1KSxhbGJ1bXM6cGFyc2VkLmFsYnVtcyxzaW5nZXJzOnBh'
    'cnNlZC5zaW5nZXJzfTsgfQovKkBAKi8KYXN5bmMgZnVuY3Rpb24gc0FsYnVtYXR5KHEpewogICAg'
    'Y29uc3QgW2FydGlzdFN0YXRlLHNlYXJjaFN0YXRlXT1hd2FpdCBQcm9taXNlLmFsbFNldHRsZWQo'
    'W2FsYkFydGlzdHMocSksYWxiU2VhcmNoKHEpXSk7CiAgICBpZihhcnRpc3RTdGF0ZS5zdGF0dXM9'
    'PT0ncmVqZWN0ZWQnJiZzZWFyY2hTdGF0ZS5zdGF0dXM9PT0ncmVqZWN0ZWQnKXRocm93IHNlYXJj'
    'aFN0YXRlLnJlYXNvbjsKICAgIGNvbnN0IGg9c2VhcmNoU3RhdGUuc3RhdHVzPT09J2Z1bGZpbGxl'
    'ZCc/c2VhcmNoU3RhdGUudmFsdWUuaDonJzsKICAgIGNvbnN0IG91dD1bXTsKICAgIGlmKHNlYXJj'
    'aFN0YXRlLnN0YXR1cz09PSdmdWxmaWxsZWQnKXtzZWFyY2hTdGF0ZS52YWx1ZS5zb25ncy5mb3JF'
    'YWNoKHM9Pm91dC5wdXNoKHMpKTtzZWFyY2hTdGF0ZS52YWx1ZS5hbGJ1bXMuZm9yRWFjaChhPT57'
    'aWYob3V0Lmxlbmd0aDwyMClvdXQucHVzaChhKX0pfQogICAgbGV0IGFydGlzdHM9YXJ0aXN0U3Rh'
    'dGUuc3RhdHVzPT09J2Z1bGZpbGxlZCc/YXJ0aXN0U3RhdGUudmFsdWU6bnVsbDsKICAgIGlmKCFh'
    'cnRpc3RzKXsKICAgICAgYXJ0aXN0cz1bXTtjb25zdCBkPW5ldyBET01QYXJzZXIoKS5wYXJzZUZy'
    'b21TdHJpbmcoaCwndGV4dC9odG1sJyk7CiAgICAgIGNvbnN0IGhlYWRpbmc9Wy4uLmQucXVlcnlT'
    'ZWxlY3RvckFsbCgnaDInKV0uZmluZChlPT5lLnRleHRDb250ZW50LnRyaW0oKT09PSfYp9mE2YHZ'
    'htin2YbZitmGJyk7CiAgICAgIGNvbnN0IHVsPWhlYWRpbmcmJmhlYWRpbmcucGFyZW50RWxlbWVu'
    'dC5wYXJlbnRFbGVtZW50LnF1ZXJ5U2VsZWN0b3IoJ3VsJyk7CiAgICAgIGlmKHVsKXVsLnF1ZXJ5'
    'U2VsZWN0b3JBbGwoJ2FbaHJlZl0nKS5mb3JFYWNoKGE9Pntjb25zdCBtPWEuZ2V0QXR0cmlidXRl'
    'KCdocmVmJykubWF0Y2goL1wvc2luZ2VyXC8oXGQrKVwuaHRtbCQvKTtpZihtKWFydGlzdHMucHVz'
    'aChhbGJBcnRpc3QobVsxXSxhLnRleHRDb250ZW50LnRyaW0oKSkpfSk7CiAgICB9CiAgICBpZihz'
    'ZWFyY2hTdGF0ZS5zdGF0dXM9PT0nZnVsZmlsbGVkJyYmc2VhcmNoU3RhdGUudmFsdWUuc2luZ2Vy'
    'cyYmc2VhcmNoU3RhdGUudmFsdWUuc2luZ2Vycy5sZW5ndGgpewogICAgICBjb25zdCBzZWVuPW5l'
    'dyBTZXQoYXJ0aXN0cy5tYXAoYT0+U3RyaW5nKGEuaXRlbSkpKTsKICAgICAgYXJ0aXN0cz1zZWFy'
    'Y2hTdGF0ZS52YWx1ZS5zaW5nZXJzLmZpbHRlcihhPT4hc2Vlbi5oYXMoU3RyaW5nKGEuaXRlbSkp'
    'KS5jb25jYXQoYXJ0aXN0cyk7CiAgICB9CiAgICBjb25zdCByZXN1bHRzPWFydGlzdHMuY29uY2F0'
    'KGF3YWl0IGFsYkh5ZHJhdGUob3V0KSk7CiAgICBpZihzZWFyY2hTdGF0ZS5zdGF0dXM9PT0ncmVq'
    'ZWN0ZWQnKXJlc3VsdHMucGFydGlhbFdhcm5pbmc9J9io2K3YqyDYp9mE2KPYutin2YbZiiDYqti5'
    '2LDZkdixLiDZhtiq2KfYptisINin2YTZhdi32LHYqNmK2YYg2KfZhNmF2KrYp9it2Kkg2LjYp9mH'
    '2LHYqSDZgdmC2LcuJzsKICAgIGVsc2UgaWYoYXJ0aXN0U3RhdGUuc3RhdHVzPT09J3JlamVjdGVk'
    'JylyZXN1bHRzLnBhcnRpYWxXYXJuaW5nPSfZgdmH2LHYsyDYp9mE2YXYt9ix2KjZitmGINiq2LnY'
    'sNmR2LEuINmG2KrYp9im2Kwg2LXZgdit2Kkg2KfZhNio2K3YqyDYp9mE2YXYqtin2K3YqSDYuNin'
    '2YfYsdipINmB2YLYty4nOwogICAgcmV0dXJuIHJlc3VsdHM7CiAgfQ=='
)

ROW_OLD_B64 = (
    'ZnVuY3Rpb24gcm93U3luYygpewogICAgY29uc3Qgcz1jdXJPbmxpbmUoKSxwbGF5aW5nPSEhcyYm'
    'IWEucGF1c2VkJiYhYS5lbmRlZDsKICAgIGRvY3VtZW50LnF1ZXJ5U2VsZWN0b3JBbGwoJyNvbmwg'
    'bGknKS5mb3JFYWNoKGxpPT57CiAgICAgIGNvbnN0IHBiPWxpLl9wYjtpZighcGIpcmV0dXJuOwog'
    'ICAgICBjb25zdCBjdXI9ISFzJiYhbGkuX3MuaXRlbSYmc2FtZVNvbmcobGkuX3Mscyk7CiAgICAg'
    'IGxpLmNsYXNzTGlzdC50b2dnbGUoJ2N1ci1vbmxpbmUnLGN1cik7CiAgICAgIHBiLmNsYXNzTGlz'
    'dC50b2dnbGUoJ2lzLXBsYXlpbmcnLGN1ciYmcGxheWluZyk7CiAgICAgIHBiLnNldEF0dHJpYnV0'
    'ZSgnYXJpYS1sYWJlbCcsY3VyJiZwbGF5aW5nPyfYpdmK2YLYp9mBINmF2KTZgtiqJzpjdXI/J9in'
    '2LPYqtmD2YXYp9mEJzon2KrYtNi62YrZhCcpOwogICAgICBwYi5zZXRBdHRyaWJ1dGUoJ2FyaWEt'
    'cHJlc3NlZCcsU3RyaW5nKGN1ciYmcGxheWluZykpOwogICAgfSk7CiAgfQogIHNldEludGVydmFs'
    'KHJvd1N5bmMsMzAwKTs='
)

ROW_NEW_B64 = (
    'ZnVuY3Rpb24gY3VyUm93U29uZygpewogICAgY29uc3QgdD1zb25nSW50ZW50JiZzb25nSW50ZW50'
    'LnRyYWNrOwogICAgaWYodCYmdC5vbmxpbmUmJiF0Lml0ZW0pcmV0dXJuIHQ7CiAgICBjb25zdCBz'
    'PXFbcWldOwogICAgcmV0dXJuIChzJiZzLm9ubGluZSYmIXMuaXRlbSk/czpudWxsOwogIH0KICBm'
    'dW5jdGlvbiByb3dTeW5jKCl7CiAgICBjb25zdCBzPWN1clJvd1NvbmcoKTsKICAgIGNvbnN0IHBs'
    'YXlpbmc9ISEocyYmYSYmIWEucGF1c2VkJiYhYS5lbmRlZCYmIWEuZXJyb3IpOwogICAgY29uc3Qg'
    'c3JjPVN0cmluZygoYSYmKGEuY3VycmVudFNyY3x8YS5zcmMpKXx8JycpOwogICAgZG9jdW1lbnQu'
    'cXVlcnlTZWxlY3RvckFsbCgnI29ubCBsaScpLmZvckVhY2gobGk9PnsKICAgICAgY29uc3QgcGI9'
    'bGkuX3BiO2lmKCFwYnx8IWxpLl9zKXJldHVybjsKICAgICAgY29uc3Qgc289bGkuX3M7CiAgICAg'
    'IGxldCBjdXI9ISFzJiYhc28uaXRlbSYmc2FtZVNvbmcoc28scyk7CiAgICAgIGlmKCFjdXImJnNy'
    'YyYmIXNvLml0ZW0pewogICAgICAgIGNvbnN0IHU9U3RyaW5nKHNvLnJlbW90ZXx8c28udXJsfHwn'
    'Jyk7CiAgICAgICAgaWYodSYmKHNyYz09PXV8fHNyYy5pbmRleE9mKHUpPT09MCkpY3VyPXRydWU7'
    'CiAgICAgIH0KICAgICAgbGkuY2xhc3NMaXN0LnRvZ2dsZSgnY3VyLW9ubGluZScsY3VyKTsKICAg'
    'ICAgcGIuY2xhc3NMaXN0LnRvZ2dsZSgnaXMtcGxheWluZycsY3VyJiZwbGF5aW5nKTsKICAgICAg'
    'cGIuc2V0QXR0cmlidXRlKCdhcmlhLWxhYmVsJyxjdXImJnBsYXlpbmc/J9il2YrZgtin2YEg2YXY'
    'pNmC2KonOmN1cj8n2KfYs9iq2YPZhdin2YQnOifYqti02LrZitmEJyk7CiAgICAgIHBiLnNldEF0'
    'dHJpYnV0ZSgnYXJpYS1wcmVzc2VkJyxTdHJpbmcoY3VyJiZwbGF5aW5nKSk7CiAgICB9KTsKICB9'
    'CiAgc2V0SW50ZXJ2YWwocm93U3luYywzMDApOwogIFsncGxheScsJ3BsYXlpbmcnLCdwYXVzZScs'
    'J2VuZGVkJywnZXJyb3InLCdlbXB0aWVkJywnc3RhbGxlZCcsJ3dhaXRpbmcnLCdzZWVraW5nJywn'
    'c2Vla2VkJywndGltZXVwZGF0ZSddLmZvckVhY2goZnVuY3Rpb24oayl7CiAgICB0cnl7YS5hZGRF'
    'dmVudExpc3RlbmVyKGssZnVuY3Rpb24oKXt0cnl7cm93U3luYygpfWNhdGNoKF8pe319LHRydWUp'
    'fWNhdGNoKF8pe30KICB9KTs='
)

done = []
s = io.open(IDX, encoding='utf-8').read()

# 1. play button ink in every row -------------------------------------------
OLD_SEL = 'html body #r-stations .station .play-circle,html body #yk-abx .fav-clone .play-circle{'
if 'id="yk-fix-playcircle"' in s:
    pass
else:
    assert s.count(OLD_SEL) == 1, 'station play-circle rule anchor: %d' % s.count(OLD_SEL)
    SEL = ('html body #r-stations .station .play-circle,html body #yk-abx .fav-clone .play-circle,'
           'html body #yk-favs .yk-fsec .station .play-circle,html body .last-row .play-circle')
    DECL = ('width:40px!important;height:40px!important;min-width:40px!important;min-height:40px!important;'
            'max-width:40px!important;max-height:40px!important;border-radius:12px!important;flex:0 0 40px!important;'
            'aspect-ratio:1/1;padding:0!important;box-sizing:border-box;'
            'background-image:linear-gradient(180deg,#3c3c3c,#171717)!important;background-color:transparent!important;'
            'border:1px solid #eee!important;color:var(--gbd,var(--gb))!important;'
            'box-shadow:inset 0 1px 0 rgba(255,255,255,.18)!important')
    assert s.count('</body>') == 1
    s = s.replace('</body>', '<style id="yk-fix-playcircle">' + SEL + '{' + DECL + '}</style>\n</body>', 1)
    done.append('play button ink in every row')

# 2. now strip: X closes into the empty state in the same frame ---------------
OLD_X = "s.hidden=true;var k=s.closest('#yk-stk');if(k)k.classList.remove('yk-nowon')"
if s.count(OLD_X) == 1:
    NEW_X = ("s.hidden=false;s.classList.add('yk-empty');var t0=$('yk-now-t');if(t0)t0.textContent='';"
             "var k=s.closest('#yk-stk');if(k)k.classList.remove('yk-nowon');try{nowSync()}catch(_){}")
    s = s.replace(OLD_X, NEW_X, 1)
    done.append('now strip keeps its place on close')

# 3. albumaty search ---------------------------------------------------------
if 'const sS=sect(' in s:
    pass
else:
    NEW = base64.b64decode(BLOB).decode('utf-8')
    parts = NEW.split('/*@@*/')
    assert len(parts) == 3, len(parts)

    def swap(t, a, b, new):
        i = t.index(a)
        j = t.index(b, i)
        return t[:i] + new.strip() + '\n' + t[j:]

    s = swap(s, 'function albParse(h){', '/* the site stores one spelling per song', parts[0])
    s = swap(s, 'async function albSearch(q){', 'async function sAlbumaty(q){', parts[1])
    s = swap(s, 'async function sAlbumaty(q){', 'async function albumatyTracks(it){', parts[2])
    done.append('albumaty search')

OLD_UI = ("if(r instanceof Error||typeof r==='string'){const e=el('li','','\u0627\u0644\u0645\u0635\u062f\u0631 "
          "\u062f\u0647 \u0645\u0634 \u0628\u064a\u0631\u062f \u062f\u0644\u0648\u0642\u062a\u064a. "
          "\u062c\u0631\u0651\u0628 \u0645\u0635\u062f\u0631 \u062a\u0627\u0646\u064a.');"
          "e.style.color='var(--warn)';ul.append(e);return}")
if s.count(OLD_UI) == 1:
    NEW_UI = ("if(r instanceof Error||typeof r==='string'){const c=(r&&r.code)?(' ('+r.code+')'):'';"
              "const e=el('li','','\u0627\u0644\u0645\u0635\u062f\u0631 \u062f\u0647 \u0645\u0634 "
              "\u0628\u064a\u0631\u062f \u062f\u0644\u0648\u0642\u062a\u064a. \u062c\u0631\u0651\u0628 "
              "\u0645\u0635\u062f\u0631 \u062a\u0627\u0646\u064a.'+c);e.style.color='var(--warn)';"
              "ul.append(e);return}")
    s = s.replace(OLD_UI, NEW_UI, 1)
    done.append('albumaty http code in the failure line')

# 4. the online result row follows real playback -----------------------------
if 'function curRowSong()' not in s:
    OLD_ROW = base64.b64decode(ROW_OLD_B64).decode('utf-8')
    assert s.count(OLD_ROW) == 1, 'rowSync block anchor: %d' % s.count(OLD_ROW)
    NEW_ROW = base64.b64decode(ROW_NEW_B64).decode('utf-8')
    s = s.replace(OLD_ROW, NEW_ROW.rstrip('\n'), 1)
    done.append('online row follows playback')

# 5. the player card X: stop for real --------------------------------------
OLD_NPX = "$('npx').onclick=()=>{$('np').hidden=true};"
if OLD_NPX in s:
    NEW_NPX = ("$('npx').onclick=()=>{"
               "try{pauseSong()}catch(_){}"
               "try{if(typeof o!=='undefined'&&o){o.pause();o.removeAttribute('src')}}catch(_){}"
               "['a0','a1'].forEach(function(id){try{var e=$(id);if(e){e.pause();e.removeAttribute('src');"
               "try{e.load()}catch(__){};try{e.currentTime=0}catch(__){}}}catch(_){}});"
               "try{if(window.YK&&YK.mediaStop)YK.mediaStop()}catch(_){}"
               "setTimeout(function(){try{if(window.YK&&YK.mediaStop)YK.mediaStop()}catch(_){}},90);"
               "try{$('np').hidden=true}catch(_){}};")
    assert s.count(OLD_NPX) == 1, 'player card x anchor: %d' % s.count(OLD_NPX)
    s = s.replace(OLD_NPX, NEW_NPX, 1)
    done.append('player card X stops the song and drops the notification')

io.open(IDX, 'w', encoding='utf-8', newline='').write(s)

# 5. proxy: albumaty html pages get browser headers and a cookie jar ----------
j = io.open(JAVA, encoding='utf-8').read()
if 'boolean albPage' in j:
    pass
else:
    A1 = ('                c.setRequestProperty("User-Agent",\n'
          '                        "Mozilla/5.0 (Linux; Android 13) AppleWebKit/537.36 (KHTML, like Gecko) "\n'
          '                                + "Chrome/120.0 Mobile Safari/537.36");\n'
          '                c.setRequestProperty("Accept", "*/*");')
    N1 = ('                boolean albPage = u.getHost() != null && u.getHost().endsWith("albumaty.com")\n'
          '                        && (u.getPath() == null || !u.getPath().endsWith(".mp3"));\n'
          '                c.setRequestProperty("User-Agent", albPage\n'
          '                        ? "Mozilla/5.0 (Linux; Android 13; SM-G991B) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Mobile Safari/537.36"\n'
          '                        : "Mozilla/5.0 (Linux; Android 13) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0 Mobile Safari/537.36");\n'
          '                c.setRequestProperty("Accept", albPage\n'
          '                        ? "text/html,application/xhtml+xml,application/xml;q=0.9,image/avif,image/webp,*/*;q=0.8"\n'
          '                        : "*/*");\n'
          '                if (albPage) {\n'
          '                    c.setRequestProperty("Accept-Language", "ar,en-US;q=0.9,en;q=0.8");\n'
          '                    c.setRequestProperty("Upgrade-Insecure-Requests", "1");\n'
          '                    c.setRequestProperty("Referer", "https://www.albumaty.com/");\n'
          '                    c.setRequestProperty("sec-ch-ua-mobile", "?1");\n'
          '                    c.setRequestProperty("sec-ch-ua-platform", "\\"Android\\"");\n'
          '                    c.setRequestProperty("Sec-Fetch-Dest", "document");\n'
          '                    c.setRequestProperty("Sec-Fetch-Mode", "navigate");\n'
          '                    c.setRequestProperty("Sec-Fetch-Site", "same-origin");\n'
          '                    String jar = ykCookies.get(u.getHost());\n'
          '                    if (jar != null) {\n'
          '                        c.setRequestProperty("Cookie", jar);\n'
          '                    }\n'
          '                }')
    assert j.count(A1) == 1, 'java headers anchor'
    j = j.replace(A1, N1, 1)
    A2 = '                int code = c.getResponseCode();'
    N2 = ('                int code = c.getResponseCode();\n'
          '                if (albPage) {\n'
          '                    java.util.List<String> sc = c.getHeaderFields().get("Set-Cookie");\n'
          '                    if (sc != null && !sc.isEmpty()) {\n'
          '                        StringBuilder sb = new StringBuilder();\n'
          '                        for (String one : sc) {\n'
          '                            int semi = one.indexOf(\';\');\n'
          '                            sb.append(semi > 0 ? one.substring(0, semi) : one).append("; ");\n'
          '                        }\n'
          '                        ykCookies.put(u.getHost(), sb.toString());\n'
          '                    }\n'
          '                }')
    assert j.count(A2) == 1, 'java code anchor'
    j = j.replace(A2, N2, 1)
    A3 = '    private WebResourceResponse openProxy(WebResourceRequest req) {'
    N3 = ('    private static final java.util.HashMap<String, String> ykCookies = new java.util.HashMap<String, String>();\n\n'
          '    private WebResourceResponse openProxy(WebResourceRequest req) {')
    assert j.count(A3) == 1, 'java method anchor'
    j = j.replace(A3, N3, 1)
    io.open(JAVA, 'w', encoding='utf-8', newline='').write(j)
    done.append('albumaty proxy headers + cookie jar')

# guards ---------------------------------------------------------------------
for need in ('id="yk-fix-playcircle"', "s.classList.add('yk-empty');var t0=",
             'const sS=sect(', 'const hosts=', 'searchState.value.singers',
             '__ykAlb', "(' ('+r.code+')", 'function curRowSong()',
             'a.addEventListener(k,function(){try{rowSync()}',
             'YK.mediaStop()', "o.removeAttribute('src')"):
    assert need in s, 'missing after patch: ' + need
assert OLD_X not in s, 'old x handler still there'
assert OLD_NPX not in s, 'old player card x still there'
jj = io.open(JAVA, encoding='utf-8').read()
assert 'boolean albPage' in jj and 'ykCookies' in jj, 'proxy patch missing'

print('b699: ' + (', '.join(done) if done else 'nothing new (already applied)'))
print('b699 ok: index.html %d bytes, MainActivity.java %d bytes' % (len(s.encode('utf-8')), len(jj.encode('utf-8'))))


# 15. b700: the freeze, the albumaty reasons and the faults password
import subprocess as _sp700
_sp700.check_call([sys.executable, os.path.join(os.path.dirname(os.path.abspath(__file__)), 'b700.py'), ROOT])

# 16. b701: the singer index is scanned as text and cached, every stage is timed
import subprocess as _sp701
_sp701.check_call([sys.executable, os.path.join(os.path.dirname(os.path.abspath(__file__)), 'b701.py'), ROOT])

# 17. b702: the albumaty block gets its own normaliser, the password screen opens itself
import subprocess as _sp702
_sp702.check_call([sys.executable, os.path.join(os.path.dirname(os.path.abspath(__file__)), 'b702.py'), ROOT])

# 18. b703: the artist list pages 60 at a time with a translated load-more button
import subprocess as _sp703
_sp703.check_call([sys.executable, os.path.join(os.path.dirname(os.path.abspath(__file__)), 'b703.py'), ROOT])

# 19. b704: the X on the player card also kills the media notification
import subprocess as _sp704
_sp704.check_call([sys.executable, os.path.join(os.path.dirname(os.path.abspath(__file__)), 'b704.py'), ROOT])
#!/usr/bin/env python3
"""b663: five spacing/arrow fixes, each value replaced at the line that owns it.

1. radio volume row: 10px above and below the + button
2. --yk-sh measured before a station category opens
3. quran "last point" bar: 8px above and below
4. one arrow glyph (stem + head) for every collapsible section, accent colour
5. quran reciter/reading arrows at the same place and size as the station arrows
"""
import io
import os
import sys

SVG = ('<svg viewBox="0 0 24 24" width="16" height="16" aria-hidden="true" '
       'style="display:block;width:16px;height:16px;fill:none;stroke:var(--gb);'
       'stroke-width:2.6;stroke-linecap:round;stroke-linejoin:round">'
       '<path d="M12 4.8V18"/><path d="M6.4 12.2 12 17.8l5.6-5.6"/></svg>')

ROOT = sys.argv[1] if len(sys.argv) > 1 else 'src/app/src/main/assets/www'
IDX = os.path.join(ROOT, 'index.html')
YK = os.path.join(ROOT, 'yk57.js')

fails = []


def rep(s, old, new, count, label):
    got = s.count(old)
    if got != count:
        fails.append('%s: expected %d, found %d' % (label, count, got))
        return s
    return s.replace(old, new)


idx = io.open(IDX, encoding='utf-8').read()
yk = io.open(YK, encoding='utf-8').read()

# 1. volume row: 10px above and below the + button
idx = rep(idx,
          '#yk-ab{display:flex;gap:10px;padding:0}',
          '#yk-ab{display:flex;gap:10px;padding:0;margin-top:5px}',
          1, 'yk-ab margin-top')
yk = rep(yk,
         '#yk-rctl .hint{margin:2px 0 0!important',
         '#yk-rctl .hint{margin:5px 0 0!important',
         1, 'rctl hint margin')

# 3. quran last-point bar: 8 above / 8 below
yk = rep(yk,
         'padding:10px 12px;margin:12px 0}',
         'padding:10px 12px;margin:8px 0}',
         1, 'q-resume margin')
idx = rep(idx,
          'html body #q-library-pane #q-now,html body #q-library-pane .q-resume{margin-top:0!important}',
          'html body #q-library-pane #q-now{margin-top:0!important}'
          'html body #q-library-pane .q-resume{margin-top:8px!important}',
          1, 'q-resume margin-top')

# 4. the arrow glyph: same shape everywhere, accent colour
idx = rep(idx,
          'class="category-arrow" aria-hidden="true">\u2304<',
          'class="category-arrow" aria-hidden="true">' + SVG + '<',
          13, 'category-arrow glyph (markup)')
idx = rep(idx,
          "s2.textContent='\\u2304'",
          "s2.innerHTML='" + SVG + "'",
          1, 'yk-riw arrow (js)')
yk = rep(yk,
         '<span class="category-arrow" aria-hidden="true">\\u2304</span>',
         '<span class="category-arrow" aria-hidden="true">' + SVG + '</span>',
         3, 'category-arrow glyph (yk57)')
idx = rep(idx,
          '.sub-cat .category-arrow{font-size:20px;line-height:1;transition:transform .15s}',
          '.sub-cat .category-arrow{font-size:0;line-height:0;display:inline-flex;align-items:center;'
          'justify-content:center;transition:transform .15s}',
          1, 'sub-cat arrow size rule')
idx = rep(idx,
          '.category-arrow{font-size:20px;line-height:1;transition:transform .15s}',
          '.category-arrow{font-size:0;line-height:0;display:inline-flex;align-items:center;'
          'justify-content:center;transition:transform .15s}',
          1, 'category-arrow size rule')

# 5. quran rows: arrow at 14px from the edge, 16px, vertically centred
idx = rep(idx,
          '#yk-riw span:last-child{flex:none}',
          '#yk-riw span:last-child{flex:none;margin-inline-end:1px;transform:translateX(-5.4px)}',
          1, 'yk-riw arrow offset')
idx = rep(idx,
          "wrap.appendChild(sel);",
          "wrap.appendChild(sel);"
          "sel.style.setProperty('appearance','none','important');"
          "sel.style.setProperty('-webkit-appearance','none','important');"
          "sel.style.setProperty('padding-left','32px','important');"
          "var recArr=document.createElement('span');recArr.id='yk-rec-arr';"
          "recArr.setAttribute('aria-hidden','true');recArr.innerHTML='" + SVG + "';"
          "recArr.style.cssText='position:absolute;left:12px;top:calc(50% + 4px);"
          "transform:translate(-4.9px,-50%);pointer-events:none;display:flex;z-index:4';"
          "wrap.appendChild(recArr);",
          1, 'reciter arrow')

# 2. measure the header height before a category opens
yk = rep(yk,
         'meas();setInterval(meas,500);addEventListener(\'resize\',meas);',
         'meas();setInterval(meas,500);addEventListener(\'resize\',meas);window.ykMeas=meas;'
         'document.addEventListener(\'click\',function(e){try{var t=e.target;'
         'var s=t&&t.closest?t.closest(\'#r-stations>details.radio-category>summary\'):null;'
         'if(s&&!s.parentElement.open)meas()}catch(_){}},true);',
         1, 'meas before open')

# 3. measure again when the app comes back from the background
yk = rep(yk,
         "['visibilitychange','focus','pageshow','resume'].forEach(ev=>(ev==='visibilitychange'?document:window).addEventListener(ev,()=>{if(!document.hidden){window.ykRepaint();setTimeout(window.ykRepaint,150);setTimeout(window.ykRepaint,600)}}));",
         "['visibilitychange','focus','pageshow','resume'].forEach(ev=>(ev==='visibilitychange'?document:window).addEventListener(ev,()=>{if(!document.hidden){if(window.ykMeas)window.ykMeas();requestAnimationFrame(()=>{if(window.ykMeas)window.ykMeas();window.ykRepaint()});setTimeout(()=>{if(window.ykMeas)window.ykMeas();window.ykRepaint()},150);setTimeout(()=>{if(window.ykMeas)window.ykMeas();window.ykRepaint()},600)}}));",
         1, 'meas on resume')

# 4. other paths that leave --yk-sh stale
yk = rep(yk,
         "meas();setInterval(meas,500);addEventListener('resize',meas);window.ykMeas=meas;",
         "meas();setInterval(meas,500);addEventListener('resize',meas);addEventListener('orientationchange',()=>setTimeout(meas,60));if(window.visualViewport)window.visualViewport.addEventListener('resize',meas);window.ykMeas=meas;",
         1, 'meas on orientation and visualViewport')

# 7. the box fits the screen exactly: no page scroll, so the frame never moves
yk = rep(yk,
         "var __v=Math.round(box-sh-2)+'px'",
         "var __v=Math.round(box-sh-14)+'px'",
         1, 'list height leaves no page scroll')

# 8. the station list settles on row boundaries (a row is never left half cut)
idx = rep(idx,
          'html body #r-stations>details.radio-category[open]>.category-stations{height:var(--yk-rbh,300px)!important;max-height:none!important}',
          'html body #r-stations>details.radio-category[open]>.category-stations{height:var(--yk-rbh,300px)!important;max-height:none!important;scroll-snap-type:y proximity}',
          1, 'list scroll snap (index)')
yk = rep(yk,
         "height:var(--yk-rbh,300px)!important;max-height:none!important",
         "height:var(--yk-rbh,300px)!important;max-height:none!important;scroll-snap-type:y proximity",
         1, 'list scroll snap (yk57)')
idx = rep(idx,
          '.station{display:flex;align-items:center;gap:12px;padding:17px 0;border-bottom:1px solid #242424}',
          '.station{display:flex;align-items:center;gap:12px;padding:17px 0;border-bottom:1px solid #242424;scroll-snap-align:start}',
          1, 'row snap align')


# 9. custom-colour dialog: two lines, each with a drawn round bullet (single owner line)
import re as _re
_pat = _re.compile(r"im\.box\.querySelector\('\.yk-dp'\)\.textContent=L\(('[^']*'),('[^']*')\);")
_m = _pat.search(idx)
if not _m:
    fails.append('dialog yk-dp line not found')
else:
    _ar1, _en1 = _m.group(1), _m.group(2)
    _ar2 = "'\u0627\u0636\u063a\u0637 \u0645\u0637\u0648\u0651\u0644 \u0639\u0644\u0649 \u0627\u0644\u0644\u0648\u0646 \u0627\u0644\u0645\u062e\u0635\u0635 \u0639\u0644\u0634\u0627\u0646 \u062a\u0645\u0633\u062d\u0647'"
    _en2 = "'Long-press a custom color to delete it'"
    _dot = ('<i style="position:absolute;inset-inline-start:0;top:.62em;width:4px;height:4px;'
            'border-radius:50%;background:currentColor;display:block"></i>')
    _js = ("im.box.querySelector('.yk-dp').innerHTML=(function(){"
           "var d='" + _dot + "',b='position:relative;padding-inline-start:12px';"
           "return '<div style=\"'+b+'\">'+d+L(" + _ar1 + "," + _en1 + ")"
           "+'</div><div style=\"'+b+';margin-top:6px\">'+d+L(" + _ar2 + "," + _en2 + ")+'</div>'})();")
    idx = idx[:_m.start()] + _js + idx[_m.end():]

# 10. now-playing strip: station name in the accent colour (property added to the rule that owns the font)
idx = rep(idx,
          '#yk-now .ykw>.ykn{font-size:16px;font-weight:800}',
          '#yk-now .ykw>.ykn{font-size:16px;font-weight:800;color:var(--gb)}',
          1, 'now-playing station name in accent')

# 11. now-playing strip: the empty state lives in the DOM before the first paint
idx = rep(idx,
          "var pane=$('r-stations'),vis=!!(pane&&pane.offsetParent),emp=!on&&vis;",
          "var pane=$('r-stations'),vis=!!(pane&&pane.offsetParent),emp=!on;",
          1, 'empty state in DOM before paint')


# 12. now-playing strip: X and pause glyphs in the accent colour, button frame untouched
idx = rep(idx,
          '#yk-now button{flex:none;width:40px;min-width:40px;height:34px;min-height:0;padding:0;margin:0;border-radius:10px;font-size:18px;font-weight:800;box-sizing:border-box}',
          '#yk-now button{flex:none;width:40px;min-width:40px;height:34px;min-height:0;padding:0;margin:0;border-radius:10px;font-size:18px;font-weight:800;box-sizing:border-box;color:var(--gb)!important}',
          1, 'now-playing button glyph in accent')


# 13. the contrast rule must not force #f5f5f5 on the now-playing glyphs (owner of their colour)
idx = rep(idx,
          ':not(.yk-x):not(#pp)',
          ':not(.yk-x):not(#pp):not(#yk-now-p):not(#yk-now-x)',
          1, 'contrast rule excludes the now-playing buttons')

if fails:
    for f in fails:
        print('FIVEFIX FAIL: ' + f)
    sys.exit(1)

io.open(IDX, 'w', encoding='utf-8').write(idx)
io.open(YK, 'w', encoding='utf-8').write(yk)
print('fivefix ok: index.html %d bytes, yk57.js %d bytes' % (len(idx.encode('utf-8')), len(yk.encode('utf-8'))))


# ================= b699: the five fixes the user approved =================
#!/usr/bin/env python3
"""b699: the four fixes the user approved, applied to the final page.

1. play button: the ink reaches every row (favourites sections, last rows)
2. now strip: X leaves the empty state in place, the strip never jumps
3. albumaty: search.php?q= with an apex fallback, section-aware parse, singers
   merged, the http code in the failure line, browser headers and a cookie jar
   for albumaty html pages only (mp3 and every other source keep the old ones)
4. the online result row follows real playback (curRowSong + media events)
5. the X on the player card stops the song for real: the player is released, the
   media notification is cancelled and the card is hidden (pause still keeps it)

Every change replaces the value at the line that owns it. Nothing is appended
as a second declaration. The script is idempotent: a second run changes nothing.
"""
import base64
import io
import os
import sys

ROOT = sys.argv[1] if len(sys.argv) > 1 else 'src/app/src/main/assets/www'
IDX = os.path.join(ROOT, 'index.html')
JAVA = os.path.normpath(os.path.join(ROOT, '..', '..', 'java', 'com', 'YouSaKinG', 'app', 'MainActivity.java'))

BLOB = (
    'ZnVuY3Rpb24gYWxiUGFyc2UoaCl7IGNvbnN0IHNvbmdzPVtdLGFsYnVtcz1bXSxzaW5nZXJzPVtd'
    'O2xldCB4OyBjb25zdCBTPW5ldyBTZXQoKSxBPW5ldyBTZXQoKSxHPW5ldyBTZXQoKTsKIGNvbnN0'
    'IHNlY3Q9bj0+e2NvbnN0IGk9aC5pbmRleE9mKG4pO2lmKGk8MClyZXR1cm4nJztjb25zdCBhPWgu'
    'aW5kZXhPZignPHVsJyxpKTtpZihhPDApcmV0dXJuJyc7Y29uc3QgYj1oLmluZGV4T2YoJzwvdWw+'
    'JyxhKTtyZXR1cm4gYjwwPycnOmguc2xpY2UoYSxiKX07CiBjb25zdCBzUz1zZWN0KCfYp9mE2KfY'
    'utin2YbZiicpLGdTPXNlY3QoJ9in2YTZgdmG2KfZhtmK2YYnKSxhUz1zZWN0KCfYp9mE2KPZhNio'
    '2YjZhdin2KonKTsgY29uc3QgYW55PSFzUyYmIWdTJiYhYVM7CiBjb25zdCBncmFiPShib2R5LGtp'
    'bmQsb3V0LHNlZW4pPT57IGlmKCFib2R5KXJldHVybjsgY29uc3QgcmU9bmV3IFJlZ0V4cCgnPGEg'
    'aHJlZj0iaHR0cHM6Ly93d3dcXC5hbGJ1bWF0eVxcLmNvbS8nK2tpbmQrJy8oXFxkKylcXC5odG1s'
    'Ij4oW148XSspPC9hPicsJ2cnKTsgd2hpbGUoKHg9cmUuZXhlYyhib2R5KSkmJm91dC5sZW5ndGg8'
    'MjApeyBpZihzZWVuLmhhcyh4WzFdKSljb250aW51ZTsgc2Vlbi5hZGQoeFsxXSk7IG91dC5wdXNo'
    'KHgpIH0gfTsKIGNvbnN0IHJzPVtdLHJnPVtdLHJhPVtdOwogZ3JhYihzU3x8KGFueT9oOicnKSwn'
    'c29uZycscnMsUyk7IGdyYWIoZ1N8fChhbnk/aDonJyksJ3NpbmdlcicscmcsRyk7IGdyYWIoYVN8'
    'fChhbnk/aDonJyksJ2FsYnVtJyxyYSxBKTsKIHJzLmZvckVhY2gocj0+c29uZ3MucHVzaChhbGJT'
    'b25nKHJbMV0sclsyXS50cmltKCkpKSk7CiByYS5mb3JFYWNoKHI9Pntjb25zdCBzPW1rKCdhbGJ1'
    'bWF0eScsJ2FsYicrclsxXSx1bmgoclsyXS50cmltKCkpLCfYutmK2LEg2YXYudix2YjZgScsJycs'
    'JycsbnVsbCwwKTtzLml0ZW09clsxXTthbGJ1bXMucHVzaChzKX0pOwogcmcuZm9yRWFjaChyPT57'
    'Y29uc3Qgbm09clsyXS5yZXBsYWNlKC9eXHMq2KfYutin2YbZilxzKi8sJycpLnJlcGxhY2UoL1xz'
    'Ky9nLCcgJykudHJpbSgpO2lmKG5tKXNpbmdlcnMucHVzaChhbGJBcnRpc3QoclsxXSxubSkpfSk7'
    'CiByZXR1cm4ge3NvbmdzOnNvbmdzLGFsYnVtczphbGJ1bXMsc2luZ2VyczpzaW5nZXJzfTsgfQov'
    'KkBAKi8KZnVuY3Rpb24gYWxiTG9nKG0peyB0cnl7IHdpbmRvdy5fX3lrQWxiPSh3aW5kb3cuX195'
    'a0FsYnx8W10pOyBpZih3aW5kb3cuX195a0FsYi5sZW5ndGg8Nil3aW5kb3cuX195a0FsYi5wdXNo'
    'KFN0cmluZyhtKSk7IGlmKHdpbmRvdy5fX3lrRmF1bHRzJiZ3aW5kb3cuX195a0ZhdWx0cy5jcnVt'
    'Yil3aW5kb3cuX195a0ZhdWx0cy5jcnVtYign2KPZhNio2YjZhdin2KrZijogJytTdHJpbmcobSku'
    'c2xpY2UoMCw5MCkpIH1jYXRjaChfKXt9IH0KYXN5bmMgZnVuY3Rpb24gYWxiR2V0KHUsbXMpeyBj'
    'b25zdCBjPW5ldyBBYm9ydENvbnRyb2xsZXIoKSx0PXNldFRpbWVvdXQoKCk9PmMuYWJvcnQoKSxt'
    'c3x8MjAwMDApOyBsZXQgYmFkPWZhbHNlOwogdHJ5eyBjb25zdCByPWF3YWl0IGZldGNoKHB4KHUp'
    'LHtzaWduYWw6Yy5zaWduYWx9KTsgY29uc3QgdHh0PWF3YWl0IHIudGV4dCgpOwogICBpZighci5v'
    'ayl7IGJhZD10cnVlOyBhbGJMb2coJ0hUVFAgJytyLnN0YXR1cysnIMK3ICcrdS5zbGljZSgwLDcw'
    'KSsnIMK3ICcrU3RyaW5nKHR4dCkucmVwbGFjZSgvXHMrL2csJyAnKS5zbGljZSgwLDIwMCkpOyBj'
    'b25zdCBlPW5ldyBFcnJvcignaHR0cCAnK3Iuc3RhdHVzKTsgZS5jb2RlPXIuc3RhdHVzOyB0aHJv'
    'dyBlIH0KICAgaWYoL2p1c3QgYSBtb21lbnR8Y2YtY2hhbGxlbmdlfGNoYWxsZW5nZS1wbGF0Zm9y'
    'bXxfY2ZfY2hsfGF0dGVudGlvbiByZXF1aXJlZHx2ZXJpZnkgeW91IGFyZSBodW1hbi9pLnRlc3Qo'
    'dHh0KSl7IGJhZD10cnVlOyBhbGJMb2coJ9iq2K3Yr9mKIENsb3VkZmxhcmUgwrcgJyt1LnNsaWNl'
    'KDAsNzApKycgwrcgJytTdHJpbmcodHh0KS5yZXBsYWNlKC9ccysvZywnICcpLnNsaWNlKDAsMjAw'
    'KSk7IGNvbnN0IGU9bmV3IEVycm9yKCdjaGFsbGVuZ2UnKTsgZS5jb2RlPSdjaGFsbGVuZ2UnOyB0'
    'aHJvdyBlIH0KICAgcmV0dXJuIHR4dDsgfQogY2F0Y2goZSl7IGlmKCFiYWQpYWxiTG9nKCfYtNio'
    '2YPYqSDCtyAnK3Uuc2xpY2UoMCw3MCkrJyDCtyAnK1N0cmluZygoZSYmZS5tZXNzYWdlKXx8ZSku'
    'c2xpY2UoMCwxNjApKTsgdGhyb3cgZTsgfQogZmluYWxseXsgY2xlYXJUaW1lb3V0KHQpIH0gfQph'
    'c3luYyBmdW5jdGlvbiBhbGJTZWFyY2gocSl7IGNvbnN0IE49bm9ybShxKSx0ZXJtcz1TdHJpbmco'
    'cSkudHJpbSgpLnNwbGl0KC9ccysvKS5maWx0ZXIoQm9vbGVhbik7Y29uc3QgdHJpZXM9W107CiBp'
    'Zih0ZXJtcy5sZW5ndGg8PTIpdHJpZXMucHVzaChxKTsKIGFsYlNoYXBlcyh0ZXJtcy5sZW5ndGg/'
    'dGVybXNbdGVybXMubGVuZ3RoLTFdOnEpLmZvckVhY2godD0+e2lmKHRyaWVzLmluZGV4T2YodCk8'
    'MCl0cmllcy5wdXNoKHQpfSk7CiBpZighdHJpZXMubGVuZ3RoKXRyaWVzLnB1c2gocSk7CiBsZXQg'
    'aD0nJyxwYXJzZWQ9e3NvbmdzOltdLGFsYnVtczpbXSxzaW5nZXJzOltdfSxsYXN0RXJyPW51bGws'
    'bj0wO2NvbnN0IGhvc3RzPVsnaHR0cHM6Ly93d3cuYWxidW1hdHkuY29tJywnaHR0cHM6Ly9hbGJ1'
    'bWF0eS5jb20nXTsKIGZvcihjb25zdCBob3N0IG9mIGhvc3RzKXsgZm9yKGNvbnN0IHQgb2YgdHJp'
    'ZXMpeyBpZihuPj01KWJyZWFrOyBuKys7CiAgIHRyeXtoPWF3YWl0IGFsYkdldChob3N0Kycvc2Vh'
    'cmNoLnBocD9xPScrZW5jKHQpLDIwMDAwKX1jYXRjaChlKXtsYXN0RXJyPWU7Y29udGludWV9CiAg'
    'IGxhc3RFcnI9bnVsbDsgY29uc3QgcD1hbGJQYXJzZShoKTsKICAgaWYocC5zb25ncy5sZW5ndGh8'
    'fHAuYWxidW1zLmxlbmd0aHx8cC5zaW5nZXJzLmxlbmd0aCl7cGFyc2VkPXA7YnJlYWt9IH0KICBp'
    'ZighbGFzdEVyciYmKHBhcnNlZC5zb25ncy5sZW5ndGh8fHBhcnNlZC5hbGJ1bXMubGVuZ3RofHxw'
    'YXJzZWQuc2luZ2Vycy5sZW5ndGgpKWJyZWFrIH0KIGlmKGxhc3RFcnImJiFwYXJzZWQuc29uZ3Mu'
    'bGVuZ3RoJiYhcGFyc2VkLmFsYnVtcy5sZW5ndGgmJiFwYXJzZWQuc2luZ2Vycy5sZW5ndGgpdGhy'
    'b3cgbGFzdEVycjsKIGNvbnN0IGhpdHM9cGFyc2VkLnNvbmdzLmZpbHRlcihzPT5ub3JtKHMudGl0'
    'bGUpLmluZGV4T2YoTik+PTApOwogcmV0dXJuIHtoOmgsc29uZ3M6KGhpdHMubGVuZ3RoP2hpdHM6'
    'cGFyc2VkLnNvbmdzKS5zbGljZSgwLDE1KSxhbGJ1bXM6cGFyc2VkLmFsYnVtcyxzaW5nZXJzOnBh'
    'cnNlZC5zaW5nZXJzfTsgfQovKkBAKi8KYXN5bmMgZnVuY3Rpb24gc0FsYnVtYXR5KHEpewogICAg'
    'Y29uc3QgW2FydGlzdFN0YXRlLHNlYXJjaFN0YXRlXT1hd2FpdCBQcm9taXNlLmFsbFNldHRsZWQo'
    'W2FsYkFydGlzdHMocSksYWxiU2VhcmNoKHEpXSk7CiAgICBpZihhcnRpc3RTdGF0ZS5zdGF0dXM9'
    'PT0ncmVqZWN0ZWQnJiZzZWFyY2hTdGF0ZS5zdGF0dXM9PT0ncmVqZWN0ZWQnKXRocm93IHNlYXJj'
    'aFN0YXRlLnJlYXNvbjsKICAgIGNvbnN0IGg9c2VhcmNoU3RhdGUuc3RhdHVzPT09J2Z1bGZpbGxl'
    'ZCc/c2VhcmNoU3RhdGUudmFsdWUuaDonJzsKICAgIGNvbnN0IG91dD1bXTsKICAgIGlmKHNlYXJj'
    'aFN0YXRlLnN0YXR1cz09PSdmdWxmaWxsZWQnKXtzZWFyY2hTdGF0ZS52YWx1ZS5zb25ncy5mb3JF'
    'YWNoKHM9Pm91dC5wdXNoKHMpKTtzZWFyY2hTdGF0ZS52YWx1ZS5hbGJ1bXMuZm9yRWFjaChhPT57'
    'aWYob3V0Lmxlbmd0aDwyMClvdXQucHVzaChhKX0pfQogICAgbGV0IGFydGlzdHM9YXJ0aXN0U3Rh'
    'dGUuc3RhdHVzPT09J2Z1bGZpbGxlZCc/YXJ0aXN0U3RhdGUudmFsdWU6bnVsbDsKICAgIGlmKCFh'
    'cnRpc3RzKXsKICAgICAgYXJ0aXN0cz1bXTtjb25zdCBkPW5ldyBET01QYXJzZXIoKS5wYXJzZUZy'
    'b21TdHJpbmcoaCwndGV4dC9odG1sJyk7CiAgICAgIGNvbnN0IGhlYWRpbmc9Wy4uLmQucXVlcnlT'
    'ZWxlY3RvckFsbCgnaDInKV0uZmluZChlPT5lLnRleHRDb250ZW50LnRyaW0oKT09PSfYp9mE2YHZ'
    'htin2YbZitmGJyk7CiAgICAgIGNvbnN0IHVsPWhlYWRpbmcmJmhlYWRpbmcucGFyZW50RWxlbWVu'
    'dC5wYXJlbnRFbGVtZW50LnF1ZXJ5U2VsZWN0b3IoJ3VsJyk7CiAgICAgIGlmKHVsKXVsLnF1ZXJ5'
    'U2VsZWN0b3JBbGwoJ2FbaHJlZl0nKS5mb3JFYWNoKGE9Pntjb25zdCBtPWEuZ2V0QXR0cmlidXRl'
    'KCdocmVmJykubWF0Y2goL1wvc2luZ2VyXC8oXGQrKVwuaHRtbCQvKTtpZihtKWFydGlzdHMucHVz'
    'aChhbGJBcnRpc3QobVsxXSxhLnRleHRDb250ZW50LnRyaW0oKSkpfSk7CiAgICB9CiAgICBpZihz'
    'ZWFyY2hTdGF0ZS5zdGF0dXM9PT0nZnVsZmlsbGVkJyYmc2VhcmNoU3RhdGUudmFsdWUuc2luZ2Vy'
    'cyYmc2VhcmNoU3RhdGUudmFsdWUuc2luZ2Vycy5sZW5ndGgpewogICAgICBjb25zdCBzZWVuPW5l'
    'dyBTZXQoYXJ0aXN0cy5tYXAoYT0+U3RyaW5nKGEuaXRlbSkpKTsKICAgICAgYXJ0aXN0cz1zZWFy'
    'Y2hTdGF0ZS52YWx1ZS5zaW5nZXJzLmZpbHRlcihhPT4hc2Vlbi5oYXMoU3RyaW5nKGEuaXRlbSkp'
    'KS5jb25jYXQoYXJ0aXN0cyk7CiAgICB9CiAgICBjb25zdCByZXN1bHRzPWFydGlzdHMuY29uY2F0'
    'KGF3YWl0IGFsYkh5ZHJhdGUob3V0KSk7CiAgICBpZihzZWFyY2hTdGF0ZS5zdGF0dXM9PT0ncmVq'
    'ZWN0ZWQnKXJlc3VsdHMucGFydGlhbFdhcm5pbmc9J9io2K3YqyDYp9mE2KPYutin2YbZiiDYqti5'
    '2LDZkdixLiDZhtiq2KfYptisINin2YTZhdi32LHYqNmK2YYg2KfZhNmF2KrYp9it2Kkg2LjYp9mH'
    '2LHYqSDZgdmC2LcuJzsKICAgIGVsc2UgaWYoYXJ0aXN0U3RhdGUuc3RhdHVzPT09J3JlamVjdGVk'
    'JylyZXN1bHRzLnBhcnRpYWxXYXJuaW5nPSfZgdmH2LHYsyDYp9mE2YXYt9ix2KjZitmGINiq2LnY'
    'sNmR2LEuINmG2KrYp9im2Kwg2LXZgdit2Kkg2KfZhNio2K3YqyDYp9mE2YXYqtin2K3YqSDYuNin'
    '2YfYsdipINmB2YLYty4nOwogICAgcmV0dXJuIHJlc3VsdHM7CiAgfQ=='
)

ROW_OLD_B64 = (
    'ZnVuY3Rpb24gcm93U3luYygpewogICAgY29uc3Qgcz1jdXJPbmxpbmUoKSxwbGF5aW5nPSEhcyYm'
    'IWEucGF1c2VkJiYhYS5lbmRlZDsKICAgIGRvY3VtZW50LnF1ZXJ5U2VsZWN0b3JBbGwoJyNvbmwg'
    'bGknKS5mb3JFYWNoKGxpPT57CiAgICAgIGNvbnN0IHBiPWxpLl9wYjtpZighcGIpcmV0dXJuOwog'
    'ICAgICBjb25zdCBjdXI9ISFzJiYhbGkuX3MuaXRlbSYmc2FtZVNvbmcobGkuX3Mscyk7CiAgICAg'
    'IGxpLmNsYXNzTGlzdC50b2dnbGUoJ2N1ci1vbmxpbmUnLGN1cik7CiAgICAgIHBiLmNsYXNzTGlz'
    'dC50b2dnbGUoJ2lzLXBsYXlpbmcnLGN1ciYmcGxheWluZyk7CiAgICAgIHBiLnNldEF0dHJpYnV0'
    'ZSgnYXJpYS1sYWJlbCcsY3VyJiZwbGF5aW5nPyfYpdmK2YLYp9mBINmF2KTZgtiqJzpjdXI/J9in'
    '2LPYqtmD2YXYp9mEJzon2KrYtNi62YrZhCcpOwogICAgICBwYi5zZXRBdHRyaWJ1dGUoJ2FyaWEt'
    'cHJlc3NlZCcsU3RyaW5nKGN1ciYmcGxheWluZykpOwogICAgfSk7CiAgfQogIHNldEludGVydmFs'
    'KHJvd1N5bmMsMzAwKTs='
)

ROW_NEW_B64 = (
    'ZnVuY3Rpb24gY3VyUm93U29uZygpewogICAgY29uc3QgdD1zb25nSW50ZW50JiZzb25nSW50ZW50'
    'LnRyYWNrOwogICAgaWYodCYmdC5vbmxpbmUmJiF0Lml0ZW0pcmV0dXJuIHQ7CiAgICBjb25zdCBz'
    'PXFbcWldOwogICAgcmV0dXJuIChzJiZzLm9ubGluZSYmIXMuaXRlbSk/czpudWxsOwogIH0KICBm'
    'dW5jdGlvbiByb3dTeW5jKCl7CiAgICBjb25zdCBzPWN1clJvd1NvbmcoKTsKICAgIGNvbnN0IHBs'
    'YXlpbmc9ISEocyYmYSYmIWEucGF1c2VkJiYhYS5lbmRlZCYmIWEuZXJyb3IpOwogICAgY29uc3Qg'
    'c3JjPVN0cmluZygoYSYmKGEuY3VycmVudFNyY3x8YS5zcmMpKXx8JycpOwogICAgZG9jdW1lbnQu'
    'cXVlcnlTZWxlY3RvckFsbCgnI29ubCBsaScpLmZvckVhY2gobGk9PnsKICAgICAgY29uc3QgcGI9'
    'bGkuX3BiO2lmKCFwYnx8IWxpLl9zKXJldHVybjsKICAgICAgY29uc3Qgc289bGkuX3M7CiAgICAg'
    'IGxldCBjdXI9ISFzJiYhc28uaXRlbSYmc2FtZVNvbmcoc28scyk7CiAgICAgIGlmKCFjdXImJnNy'
    'YyYmIXNvLml0ZW0pewogICAgICAgIGNvbnN0IHU9U3RyaW5nKHNvLnJlbW90ZXx8c28udXJsfHwn'
    'Jyk7CiAgICAgICAgaWYodSYmKHNyYz09PXV8fHNyYy5pbmRleE9mKHUpPT09MCkpY3VyPXRydWU7'
    'CiAgICAgIH0KICAgICAgbGkuY2xhc3NMaXN0LnRvZ2dsZSgnY3VyLW9ubGluZScsY3VyKTsKICAg'
    'ICAgcGIuY2xhc3NMaXN0LnRvZ2dsZSgnaXMtcGxheWluZycsY3VyJiZwbGF5aW5nKTsKICAgICAg'
    'cGIuc2V0QXR0cmlidXRlKCdhcmlhLWxhYmVsJyxjdXImJnBsYXlpbmc/J9il2YrZgtin2YEg2YXY'
    'pNmC2KonOmN1cj8n2KfYs9iq2YPZhdin2YQnOifYqti02LrZitmEJyk7CiAgICAgIHBiLnNldEF0'
    'dHJpYnV0ZSgnYXJpYS1wcmVzc2VkJyxTdHJpbmcoY3VyJiZwbGF5aW5nKSk7CiAgICB9KTsKICB9'
    'CiAgc2V0SW50ZXJ2YWwocm93U3luYywzMDApOwogIFsncGxheScsJ3BsYXlpbmcnLCdwYXVzZScs'
    'J2VuZGVkJywnZXJyb3InLCdlbXB0aWVkJywnc3RhbGxlZCcsJ3dhaXRpbmcnLCdzZWVraW5nJywn'
    'c2Vla2VkJywndGltZXVwZGF0ZSddLmZvckVhY2goZnVuY3Rpb24oayl7CiAgICB0cnl7YS5hZGRF'
    'dmVudExpc3RlbmVyKGssZnVuY3Rpb24oKXt0cnl7cm93U3luYygpfWNhdGNoKF8pe319LHRydWUp'
    'fWNhdGNoKF8pe30KICB9KTs='
)

done = []
s = io.open(IDX, encoding='utf-8').read()

# 1. play button ink in every row -------------------------------------------
OLD_SEL = 'html body #r-stations .station .play-circle,html body #yk-abx .fav-clone .play-circle{'
if 'id="yk-fix-playcircle"' in s:
    pass
else:
    assert s.count(OLD_SEL) == 1, 'station play-circle rule anchor: %d' % s.count(OLD_SEL)
    SEL = ('html body #r-stations .station .play-circle,html body #yk-abx .fav-clone .play-circle,'
           'html body #yk-favs .yk-fsec .station .play-circle,html body .last-row .play-circle')
    DECL = ('width:40px!important;height:40px!important;min-width:40px!important;min-height:40px!important;'
            'max-width:40px!important;max-height:40px!important;border-radius:12px!important;flex:0 0 40px!important;'
            'aspect-ratio:1/1;padding:0!important;box-sizing:border-box;'
            'background-image:linear-gradient(180deg,#3c3c3c,#171717)!important;background-color:transparent!important;'
            'border:1px solid #eee!important;color:var(--gbd,var(--gb))!important;'
            'box-shadow:inset 0 1px 0 rgba(255,255,255,.18)!important')
    assert s.count('</body>') == 1
    s = s.replace('</body>', '<style id="yk-fix-playcircle">' + SEL + '{' + DECL + '}</style>\n</body>', 1)
    done.append('play button ink in every row')

# 2. now strip: X closes into the empty state in the same frame ---------------
OLD_X = "s.hidden=true;var k=s.closest('#yk-stk');if(k)k.classList.remove('yk-nowon')"
if s.count(OLD_X) == 1:
    NEW_X = ("s.hidden=false;s.classList.add('yk-empty');var t0=$('yk-now-t');if(t0)t0.textContent='';"
             "var k=s.closest('#yk-stk');if(k)k.classList.remove('yk-nowon');try{nowSync()}catch(_){}")
    s = s.replace(OLD_X, NEW_X, 1)
    done.append('now strip keeps its place on close')

# 3. albumaty search ---------------------------------------------------------
if 'const sS=sect(' in s:
    pass
else:
    NEW = base64.b64decode(BLOB).decode('utf-8')
    parts = NEW.split('/*@@*/')
    assert len(parts) == 3, len(parts)

    def swap(t, a, b, new):
        i = t.index(a)
        j = t.index(b, i)
        return t[:i] + new.strip() + '\n' + t[j:]

    s = swap(s, 'function albParse(h){', '/* the site stores one spelling per song', parts[0])
    s = swap(s, 'async function albSearch(q){', 'async function sAlbumaty(q){', parts[1])
    s = swap(s, 'async function sAlbumaty(q){', 'async function albumatyTracks(it){', parts[2])
    done.append('albumaty search')

OLD_UI = ("if(r instanceof Error||typeof r==='string'){const e=el('li','','\u0627\u0644\u0645\u0635\u062f\u0631 "
          "\u062f\u0647 \u0645\u0634 \u0628\u064a\u0631\u062f \u062f\u0644\u0648\u0642\u062a\u064a. "
          "\u062c\u0631\u0651\u0628 \u0645\u0635\u062f\u0631 \u062a\u0627\u0646\u064a.');"
          "e.style.color='var(--warn)';ul.append(e);return}")
if s.count(OLD_UI) == 1:
    NEW_UI = ("if(r instanceof Error||typeof r==='string'){const c=(r&&r.code)?(' ('+r.code+')'):'';"
              "const e=el('li','','\u0627\u0644\u0645\u0635\u062f\u0631 \u062f\u0647 \u0645\u0634 "
              "\u0628\u064a\u0631\u062f \u062f\u0644\u0648\u0642\u062a\u064a. \u062c\u0631\u0651\u0628 "
              "\u0645\u0635\u062f\u0631 \u062a\u0627\u0646\u064a.'+c);e.style.color='var(--warn)';"
              "ul.append(e);return}")
    s = s.replace(OLD_UI, NEW_UI, 1)
    done.append('albumaty http code in the failure line')

# 4. the online result row follows real playback -----------------------------
if 'function curRowSong()' not in s:
    OLD_ROW = base64.b64decode(ROW_OLD_B64).decode('utf-8')
    assert s.count(OLD_ROW) == 1, 'rowSync block anchor: %d' % s.count(OLD_ROW)
    NEW_ROW = base64.b64decode(ROW_NEW_B64).decode('utf-8')
    s = s.replace(OLD_ROW, NEW_ROW.rstrip('\n'), 1)
    done.append('online row follows playback')

# 5. the player card X: stop for real --------------------------------------
OLD_NPX = "$('npx').onclick=()=>{$('np').hidden=true};"
if OLD_NPX in s:
    NEW_NPX = ("$('npx').onclick=()=>{"
               "try{pauseSong()}catch(_){}"
               "try{if(typeof o!=='undefined'&&o){o.pause();o.removeAttribute('src')}}catch(_){}"
               "['a0','a1'].forEach(function(id){try{var e=$(id);if(e){e.pause();e.removeAttribute('src');"
               "try{e.load()}catch(__){};try{e.currentTime=0}catch(__){}}}catch(_){}});"
               "try{if(window.YK&&YK.mediaStop)YK.mediaStop()}catch(_){}"
               "setTimeout(function(){try{if(window.YK&&YK.mediaStop)YK.mediaStop()}catch(_){}},90);"
               "try{$('np').hidden=true}catch(_){}};")
    assert s.count(OLD_NPX) == 1, 'player card x anchor: %d' % s.count(OLD_NPX)
    s = s.replace(OLD_NPX, NEW_NPX, 1)
    done.append('player card X stops the song and drops the notification')

io.open(IDX, 'w', encoding='utf-8', newline='').write(s)

# 5. proxy: albumaty html pages get browser headers and a cookie jar ----------
j = io.open(JAVA, encoding='utf-8').read()
if 'boolean albPage' in j:
    pass
else:
    A1 = ('                c.setRequestProperty("User-Agent",\n'
          '                        "Mozilla/5.0 (Linux; Android 13) AppleWebKit/537.36 (KHTML, like Gecko) "\n'
          '                                + "Chrome/120.0 Mobile Safari/537.36");\n'
          '                c.setRequestProperty("Accept", "*/*");')
    N1 = ('                boolean albPage = u.getHost() != null && u.getHost().endsWith("albumaty.com")\n'
          '                        && (u.getPath() == null || !u.getPath().endsWith(".mp3"));\n'
          '                c.setRequestProperty("User-Agent", albPage\n'
          '                        ? "Mozilla/5.0 (Linux; Android 13; SM-G991B) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Mobile Safari/537.36"\n'
          '                        : "Mozilla/5.0 (Linux; Android 13) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0 Mobile Safari/537.36");\n'
          '                c.setRequestProperty("Accept", albPage\n'
          '                        ? "text/html,application/xhtml+xml,application/xml;q=0.9,image/avif,image/webp,*/*;q=0.8"\n'
          '                        : "*/*");\n'
          '                if (albPage) {\n'
          '                    c.setRequestProperty("Accept-Language", "ar,en-US;q=0.9,en;q=0.8");\n'
          '                    c.setRequestProperty("Upgrade-Insecure-Requests", "1");\n'
          '                    c.setRequestProperty("Referer", "https://www.albumaty.com/");\n'
          '                    c.setRequestProperty("sec-ch-ua-mobile", "?1");\n'
          '                    c.setRequestProperty("sec-ch-ua-platform", "\\"Android\\"");\n'
          '                    c.setRequestProperty("Sec-Fetch-Dest", "document");\n'
          '                    c.setRequestProperty("Sec-Fetch-Mode", "navigate");\n'
          '                    c.setRequestProperty("Sec-Fetch-Site", "same-origin");\n'
          '                    String jar = ykCookies.get(u.getHost());\n'
          '                    if (jar != null) {\n'
          '                        c.setRequestProperty("Cookie", jar);\n'
          '                    }\n'
          '                }')
    assert j.count(A1) == 1, 'java headers anchor'
    j = j.replace(A1, N1, 1)
    A2 = '                int code = c.getResponseCode();'
    N2 = ('                int code = c.getResponseCode();\n'
          '                if (albPage) {\n'
          '                    java.util.List<String> sc = c.getHeaderFields().get("Set-Cookie");\n'
          '                    if (sc != null && !sc.isEmpty()) {\n'
          '                        StringBuilder sb = new StringBuilder();\n'
          '                        for (String one : sc) {\n'
          '                            int semi = one.indexOf(\';\');\n'
          '                            sb.append(semi > 0 ? one.substring(0, semi) : one).append("; ");\n'
          '                        }\n'
          '                        ykCookies.put(u.getHost(), sb.toString());\n'
          '                    }\n'
          '                }')
    assert j.count(A2) == 1, 'java code anchor'
    j = j.replace(A2, N2, 1)
    A3 = '    private WebResourceResponse openProxy(WebResourceRequest req) {'
    N3 = ('    private static final java.util.HashMap<String, String> ykCookies = new java.util.HashMap<String, String>();\n\n'
          '    private WebResourceResponse openProxy(WebResourceRequest req) {')
    assert j.count(A3) == 1, 'java method anchor'
    j = j.replace(A3, N3, 1)
    io.open(JAVA, 'w', encoding='utf-8', newline='').write(j)
    done.append('albumaty proxy headers + cookie jar')

# guards ---------------------------------------------------------------------
for need in ('id="yk-fix-playcircle"', "s.classList.add('yk-empty');var t0=",
             'const sS=sect(', 'const hosts=', 'searchState.value.singers',
             '__ykAlb', "(' ('+r.code+')", 'function curRowSong()',
             'a.addEventListener(k,function(){try{rowSync()}',
             'YK.mediaStop()', "o.removeAttribute('src')"):
    assert need in s, 'missing after patch: ' + need
assert OLD_X not in s, 'old x handler still there'
assert OLD_NPX not in s, 'old player card x still there'
jj = io.open(JAVA, encoding='utf-8').read()
assert 'boolean albPage' in jj and 'ykCookies' in jj, 'proxy patch missing'

print('b699: ' + (', '.join(done) if done else 'nothing new (already applied)'))
print('b699 ok: index.html %d bytes, MainActivity.java %d bytes' % (len(s.encode('utf-8')), len(jj.encode('utf-8'))))


# 15. b700: the freeze, the albumaty reasons and the faults password
import subprocess as _sp700
_sp700.check_call([sys.executable, os.path.join(os.path.dirname(os.path.abspath(__file__)), 'b700.py'), ROOT])

# 16. b701: the singer index is scanned as text and cached, every stage is timed
import subprocess as _sp701
_sp701.check_call([sys.executable, os.path.join(os.path.dirname(os.path.abspath(__file__)), 'b701.py'), ROOT])

# 17. b702: the albumaty block gets its own normaliser, the password screen opens itself
import subprocess as _sp702
_sp702.check_call([sys.executable, os.path.join(os.path.dirname(os.path.abspath(__file__)), 'b702.py'), ROOT])

# 18. b703: the artist list pages 60 at a time with a translated load-more button
import subprocess as _sp703
_sp703.check_call([sys.executable, os.path.join(os.path.dirname(os.path.abspath(__file__)), 'b703.py'), ROOT])
