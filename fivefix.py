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
