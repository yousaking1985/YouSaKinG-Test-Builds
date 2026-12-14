#!/usr/bin/env python3
# b723: fit narrow screens with a 360 viewport the WebView scales to the screen, plus a
# text-size-adjust guard and measurement units that stay correct if a zoom factor is set.
# Usage: python3 b723.py <dir containing index.html>
import hashlib
import os
import sys

REPS = [('<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">', '<meta name="viewport" content="width=360, initial-scale=1, viewport-fit=cover">'), ('<head>', '<head><script id="yk-fit-zoom">window.__ykZ=1;</script><style id="yk-fit-css">html,body{-webkit-text-size-adjust:100%;text-size-adjust:100%}</style>'), ('"--yk-hh",Math.round(hd.getBoundingClientRect().height)+"px")', '"--yk-hh",Math.round(hd.getBoundingClientRect().height/(window.__ykZ||1))+"px")'), ('"--yk-nh",Math.round(nv.getBoundingClientRect().height)+"px")', '"--yk-nh",Math.round(nv.getBoundingClientRect().height/(window.__ykZ||1))+"px")'), ("  var cr=c.getBoundingClientRect(),nr=nav.getBoundingClientRect(),lr=l.getBoundingClientRect();\n  var closedT=Math.round(cr.bottom)+8,openT=Math.round(cr.top);\n  var t=l.classList.contains('yk-big')?openT:closedT;\n  r.style.left=Math.round(cr.left)+'px';r.style.width=Math.round(cr.width)+'px';\n  l.style.height=Math.max(200,Math.round(nr.top)-Math.round(lr.top))+'px';\n  r.style.top=t+'px';r.style.height=Math.max(160,Math.round(nr.top)-t-8)+'px';", "  var Z=window.__ykZ||1,V=function(x){return Math.round(x/Z)};\n  var cr=c.getBoundingClientRect(),nr=nav.getBoundingClientRect(),lr=l.getBoundingClientRect();\n  var closedT=V(cr.bottom)+8,openT=V(cr.top);\n  var t=l.classList.contains('yk-big')?openT:closedT;\n  r.style.left=V(cr.left)+'px';r.style.width=V(cr.width)+'px';\n  l.style.height=Math.max(200,V(nr.top)-V(lr.top))+'px';\n  r.style.top=t+'px';r.style.height=Math.max(160,V(nr.top)-t-8)+'px';"), ('var r=pc.getBoundingClientRect();qc.style.left=Math.round(r.left)+"px";qc.style.width=Math.round(r.width)+"px";qc.style.top=Math.round(r.bottom+8)+"px"', 'var Z=window.__ykZ||1,r=pc.getBoundingClientRect();qc.style.left=Math.round(r.left/Z)+"px";qc.style.width=Math.round(r.width/Z)+"px";qc.style.top=Math.round(r.bottom/Z+8)+"px"'), ("  var r=row.getBoundingClientRect();\n  var vw=window.innerWidth, vh=window.innerHeight;\n  var w=vw-24;\n  var left=Math.min(Math.max(12,r.left),vw-12-w);\n  bar.style.width=w+'px';\n  bar.style.left=Math.round(left)+'px';\n  bar.style.display='block';\n  if(r.top>120){ bar.style.bottom=Math.round(vh-r.top+16)+'px'; bar.style.top='auto'; }\n  else { bar.style.top=Math.round(Math.min(r.bottom+16,vh-96))+'px'; bar.style.bottom='auto'; }", "  var Z=window.__ykZ||1;\n  var r=row.getBoundingClientRect();\n  var vw=window.innerWidth/Z, vh=window.innerHeight/Z;\n  var w=vw-24;\n  var left=Math.min(Math.max(12,r.left/Z),vw-12-w);\n  bar.style.width=w+'px';\n  bar.style.left=Math.round(left)+'px';\n  bar.style.display='block';\n  if(r.top/Z>120){ bar.style.bottom=Math.round(vh-r.top/Z+16)+'px'; bar.style.top='auto'; }\n  else { bar.style.top=Math.round(Math.min(r.bottom/Z+16,vh-96))+'px'; bar.style.bottom='auto'; }")]


def main():
    d = sys.argv[1]
    p = os.path.join(d, 'index.html')
    t = open(p, encoding='utf-8').read()
    for i, (old, new) in enumerate(REPS, 1):
        n = t.count(old)
        if n != 1:
            raise SystemExit('b723 part %d: expected 1 match, found %d' % (i, n))
        t = t.replace(old, new)
    open(p, 'w', encoding='utf-8').write(t)
    print('b723 applied: md5 %s, %d bytes' % (hashlib.md5(t.encode()).hexdigest(), len(t.encode())))


main()
