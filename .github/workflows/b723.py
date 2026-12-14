#!/usr/bin/env python3
# b723: fit narrow screens by scaling the 360 layout, and stop feeding visual px back into CSS.
# Usage: python3 b723.py <dir containing index.html>
import hashlib
import os
import sys

ZOOM = ('<script id="yk-fit-zoom">(function(){window.__ykZ=1;function ap(){try{var d=document.documentElement;d.style.zoom="";var w=d.clientWidth||360;var Z=Math.min(1,w/360);window.__ykZ=Z;d.style.zoom=(Math.abs(Z-1)>0.0005?Z:"");}catch(e){}}ap();function again(){requestAnimationFrame(function(){requestAnimationFrame(function(){ap();try{if(window.ykLibSheet)window.ykLibSheet()}catch(e){}try{dispatchEvent(new Event("resize"))}catch(e){}})})}if(document.readyState==="loading")document.addEventListener("DOMContentLoaded",again);else again();addEventListener("resize",function(){requestAnimationFrame(ap)});addEventListener("orientationchange",function(){requestAnimationFrame(ap)});})();</script><style id="yk-fit-css">html,body{-webkit-text-size-adjust:100%;text-size-adjust:100%}</style>')

REPS = [
    # 1) the zoom script, once, right after <head>
    ('<head>', '<head>' + ZOOM),
    # 2) header and nav height vars: measured visual px -> layout px
    ('"--yk-hh",Math.round(hd.getBoundingClientRect().height)+"px")',
     '"--yk-hh",Math.round(hd.getBoundingClientRect().height/(window.__ykZ||1))+"px")'),
    ('"--yk-nh",Math.round(nv.getBoundingClientRect().height)+"px")',
     '"--yk-nh",Math.round(nv.getBoundingClientRect().height/(window.__ykZ||1))+"px")'),
    # 3) the library sheet layout (lf)
    ('''  var cr=c.getBoundingClientRect(),nr=nav.getBoundingClientRect(),lr=l.getBoundingClientRect();
  var closedT=Math.round(cr.bottom)+8,openT=Math.round(cr.top);
  var t=l.classList.contains('yk-big')?openT:closedT;
  r.style.left=Math.round(cr.left)+'px';r.style.width=Math.round(cr.width)+'px';
  l.style.height=Math.max(200,Math.round(nr.top)-Math.round(lr.top))+'px';
  r.style.top=t+'px';r.style.height=Math.max(160,Math.round(nr.top)-t-8)+'px';''',
     '''  var Z=window.__ykZ||1,V=function(x){return Math.round(x/Z)};
  var cr=c.getBoundingClientRect(),nr=nav.getBoundingClientRect(),lr=l.getBoundingClientRect();
  var closedT=V(cr.bottom)+8,openT=V(cr.top);
  var t=l.classList.contains('yk-big')?openT:closedT;
  r.style.left=V(cr.left)+'px';r.style.width=V(cr.width)+'px';
  l.style.height=Math.max(200,V(nr.top)-V(lr.top))+'px';
  r.style.top=t+'px';r.style.height=Math.max(160,V(nr.top)-t-8)+'px';'''),
    # 4) the queue card follows the player card (yk-qtop-js)
    ('var r=pc.getBoundingClientRect();qc.style.left=Math.round(r.left)+"px";'
     'qc.style.width=Math.round(r.width)+"px";qc.style.top=Math.round(r.bottom+8)+"px"',
     'var Z=window.__ykZ||1,r=pc.getBoundingClientRect();qc.style.left=Math.round(r.left/Z)+"px";'
     'qc.style.width=Math.round(r.width/Z)+"px";qc.style.top=Math.round(r.bottom/Z+8)+"px"'),
    # 5) the long-press bar (yk-lpbar place)
    ('''  var r=row.getBoundingClientRect();
  var vw=window.innerWidth, vh=window.innerHeight;
  var w=vw-24;
  var left=Math.min(Math.max(12,r.left),vw-12-w);
  bar.style.width=w+'px';
  bar.style.left=Math.round(left)+'px';
  bar.style.display='block';
  if(r.top>120){ bar.style.bottom=Math.round(vh-r.top+16)+'px'; bar.style.top='auto'; }
  else { bar.style.top=Math.round(Math.min(r.bottom+16,vh-96))+'px'; bar.style.bottom='auto'; }''',
     '''  var Z=window.__ykZ||1;
  var r=row.getBoundingClientRect();
  var vw=window.innerWidth/Z, vh=window.innerHeight/Z;
  var w=vw-24;
  var left=Math.min(Math.max(12,r.left/Z),vw-12-w);
  bar.style.width=w+'px';
  bar.style.left=Math.round(left)+'px';
  bar.style.display='block';
  if(r.top/Z>120){ bar.style.bottom=Math.round(vh-r.top/Z+16)+'px'; bar.style.top='auto'; }
  else { bar.style.top=Math.round(Math.min(r.bottom/Z+16,vh-96))+'px'; bar.style.bottom='auto'; }'''),
]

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
