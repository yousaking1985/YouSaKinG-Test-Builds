#!/usr/bin/env python3
"""kbfix.py: the bottom bar must never be parked off the screen by a height change.

The 5.0 keyboard script (yk-kb) remembers the tallest viewport height it has ever
seen (base) and, whenever the current height is more than 120 px shorter, treats
the difference as an on-screen keyboard and moves the bar down by that much so the
keyboard covers it.  On a tablet - or any large screen - the same shrink happens
with no keyboard involved: rotating portrait -> landscape, split screen, a taskbar
or system-bar change.  The bar is then parked hundreds of pixels below the bottom
edge, so the five tabs stop responding while the rest of the app still works, and
it stays there until the height comes back within 120 px of the old maximum (or an
orientationchange event fires).

Fix: only treat the shrink as a keyboard while a text field is focused; otherwise
adopt the new height as the base so the bar sits on the screen edge again.
Nothing else changes.
"""
import hashlib, io, os, sys
"""kbfix.py: the bottom bar must never be parked off the screen by a height change.

The 5.0 keyboard script (yk-kb) remembers the tallest viewport height it has ever
seen (base) and, whenever the current height is more than 120 px shorter, treats
the difference as an on-screen keyboard and moves the bar down by that much so the
keyboard covers it.  On a tablet - or any large screen - the same shrink happens
with no keyboard involved: rotating portrait -> landscape, split screen, a taskbar
or system-bar change.  The bar is then parked hundreds of pixels below the bottom
edge, so the five tabs stop responding while the rest of the app still works, and
it stays there until the height comes back within 120 px of the old maximum (or an
orientationchange event fires).

Fix: only treat the shrink as a keyboard while a text field is focused; otherwise
adopt the new height as the base so the bar sits on the screen edge again.
Nothing else changes.
"""
import hashlib, io, os, sys

p = sys.argv[1]
if os.path.isdir(p):
    p = os.path.join(p, 'app/src/main/assets/www/index.html')
s = io.open(p, encoding='utf-8').read()

OLD1 = """  var h=window.innerHeight,vv=window.visualViewport;
  if(vv&&vv.height&&vv.height<h)h=vv.height;
  if(h>base+8)base=h;
  if(!base)return;
  var kb=Math.round(base-h);
  if(kb>120){"""
NEW1 = """  var h=window.innerHeight,vv=window.visualViewport;
  if(vv&&vv.height&&vv.height<h)h=vv.height;
  var ae=document.activeElement;
  var typing=!!(ae&&(ae.isContentEditable||ae.tagName==='TEXTAREA'||(ae.tagName==='INPUT'&&/^(text|search|url|email|number|tel|password)$/i.test(ae.type||'text'))));
  if(h>base+8)base=h;
  if(!base)return;
  var kb=Math.round(base-h);
  if(kb>120&&typing){"""

OLD2 = """  }else{
   nav.style.removeProperty('transform');
  }
 }
 var t=null;"""
NEW2 = """  }else{
   if(kb>120)base=h;
   nav.style.removeProperty('transform');
  }
 }
 var t=null;"""

for old, new, what in ((OLD1, NEW1, 'apply() head'), (OLD2, NEW2, 'apply() tail')):
    n = s.count(old)
    if n != 1:
        sys.exit('kbfix: %s anchor found %d times (expected 1)' % (what, n))
    s = s.replace(old, new, 1)

io.open(p, 'w', encoding='utf-8', newline='').write(s)
b = io.open(p, 'rb').read()
print('kbfix applied: %s %d bytes md5 %s' % (p, len(b), hashlib.md5(b).hexdigest()))

# faults screen and the two library-sheet fixes (appended; the patch is idempotent)
import subprocess as _sub
_here = os.path.dirname(os.path.abspath(__file__))
_patch = None
for _n in ('faults_apply.py', '3-faults_apply.py'):
    _c = os.path.join(_here, _n)
    if os.path.exists(_c):
        _patch = _c
        break
if _patch is None:
    sys.exit('kbfix: faults_apply.py is missing from the repo')
print('kbfix: running ' + os.path.basename(_patch))
_sub.run([sys.executable, _patch, p], check=True)
