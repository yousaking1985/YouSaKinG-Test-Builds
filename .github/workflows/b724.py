#!/usr/bin/env python3
# b724: let the WebView scale the 360 layout to the screen width (native shrink-to-fit).
# Usage: python3 b724.py <dir containing app/src/main/java/.../MainActivity.java>
import hashlib
import os
import sys

ANCHOR = '        s.setAllowContentAccess(true);\n'
ADD = ('        s.setAllowContentAccess(true);\n'
       '        // b724: lay the page out at the 360 viewport the design is built for and let\n'
       '        // the WebView scale the whole page to the screen width (shrink to fit).\n'
       '        s.setUseWideViewPort(true);\n'
       '        s.setLoadWithOverviewMode(true);\n')

def main():
    root = sys.argv[1]
    p = os.path.join(root, 'app', 'src', 'main', 'java', 'com', 'YouSaKinG', 'app', 'MainActivity.java')
    t = open(p, encoding='utf-8').read()
    if 'setUseWideViewPort(true)' in t:
        print('b724: already present')
        return
    n = t.count(ANCHOR)
    if n != 1:
        raise SystemExit('b724: anchor found %d times, expected 1' % n)
    t = t.replace(ANCHOR, ADD)
    open(p, 'w', encoding='utf-8').write(t)
    print('b724 applied to MainActivity.java: md5 %s, %d bytes' % (hashlib.md5(t.encode()).hexdigest(), len(t.encode())))

main()
