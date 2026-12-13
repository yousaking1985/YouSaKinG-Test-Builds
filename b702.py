#!/usr/bin/env python3
"""b702: the albumaty block gets its own normaliser, and the password screen opens itself.

1. norm() lives inside two other IIFEs, so the albumaty block could never see it: the
   search threw ReferenceError before it made a single request. The block now carries
   its own albFold/albNorm with the same rules, and every call inside the block uses it.
2. a wide query hands at most 60 artists to the page instead of thousands.
3. typing the right password opens the faults screen without pressing the button.
"""
import io
import os
import re
import sys

ROOT = sys.argv[1] if len(sys.argv) > 1 else 'src/app/src/main/assets/www'
IDX = os.path.join(ROOT, 'index.html')

done = []
s = io.open(IDX, encoding='utf-8').read()

A0 = s.index('const px=u=>')
A1 = s.index('async function albumatyTracks(', A0)
block = s[A0:A1]

# 1. the block's own normaliser ------------------------------------------------
OLD_NORM = 'const albNorm=s=>norm(s).toLowerCase();'
NEW_NORM = ('const albFold=s=>String(s==null?\'\':s).normalize(\'NFD\')'
            '.replace(/[\\u064B-\\u065F\\u0670]/g,\'\')'
            '.replace(/[\\u0623\\u0625\\u0622\\u0671]/g,\'\\u0627\')'
            '.replace(/[\\u0649\\u0626]/g,\'\\u064A\')'
            '.replace(/[\\u0624]/g,\'\\u0648\')'
            '.replace(/[\\u0621]/g,\'\')'
            '.replace(/[\\u0629]/g,\'\\u0647\')'
            '.replace(/[\\u0640]/g,\'\')'
            '.trim().replace(/\\s+/g,\'\');\n'
            '  const albNorm=s=>albFold(s).toLowerCase();')
if 'const albFold=s=>' in block:
    pass
else:
    assert block.count(OLD_NORM) == 1, 'albNorm anchor: %d' % block.count(OLD_NORM)
    block = block.replace(OLD_NORM, NEW_NORM, 1)
    done.append('the albumaty block carries its own normaliser')

n_norm = len(re.findall(r'(?<!alb)(?<!yk)norm\(', block))
if n_norm:
    block = re.sub(r'(?<!alb)(?<!yk)norm\(', 'albNorm(', block)
    done.append('%d calls to the missing norm() now use albNorm()' % n_norm)

# 2. a wide query cannot hand thousands of artists to the page -----------------
OLD_MAP = '    }).map(a=>albArtist(a.id,a.name));'
NEW_MAP = '    }).slice(0,60).map(a=>albArtist(a.id,a.name));'
if OLD_MAP in block and '.slice(0,60).map(a=>albArtist' not in block:
    assert block.count(OLD_MAP) == 1, 'artist map anchor: %d' % block.count(OLD_MAP)
    block = block.replace(OLD_MAP, NEW_MAP, 1)
    done.append('a wide query hands at most 60 artists to the page')

s = s[:A0] + block + s[A1:]

# 3. the password screen opens as soon as the right code is typed --------------
OLD_INP = " inp.addEventListener('input',function(){msg.textContent='';});"
NEW_INP = (" var _pt=0;\n"
           " inp.addEventListener('input',function(){msg.textContent='';clearTimeout(_pt);\n"
           "  if(norm(inp.value).length>=1)_pt=setTimeout(function(){check()},280);});")
if OLD_INP in s:
    assert s.count(OLD_INP) == 1
    s = s.replace(OLD_INP, NEW_INP, 1)
    done.append('typing the right password opens the screen without the button')

io.open(IDX, 'w', encoding='utf-8', newline='').write(s)

block2 = s[A0:s.index('async function albumatyTracks(', A0)]
own = set(re.findall(r'function\s+([A-Za-z_$][\w$]*)\s*\(', block2))
own |= set(re.findall(r'(?:const|let|var)\s+([A-Za-z_$][\w$]*)\s*=', block2))
called = set(re.findall(r'(?<![\w$.])([A-Za-z_$][\w$]*)\s*\(', block2))
allow = {'if', 'for', 'while', 'switch', 'catch', 'return', 'typeof', 'function', 'new',
         'await', 'then', 'filter', 'map', 'forEach', 'slice', 'push', 'trim', 'replace',
         'indexOf', 'split', 'test', 'exec', 'match', 'concat', 'sort', 'find', 'some',
         'every', 'includes', 'toLowerCase', 'toUpperCase', 'join', 'parse', 'stringify',
         'round', 'min', 'max', 'now', 'setTimeout', 'clearTimeout', 'fetch', 'Number',
         'String', 'Boolean', 'Array', 'Object', 'JSON', 'Math', 'Promise', 'Set', 'Map',
         'RegExp', 'Error', 'Date', 'encodeURIComponent', 'decodeURIComponent', 'parseInt',
         'parseFloat', 'isFinite', 'require', 'console', 'log', 'async', 'await'}
outside = sorted(c for c in called if c not in own and c not in allow)
print('b702 names the block takes from outside:', ', '.join(outside) if outside else 'none')

for need in ('const albFold=s=>', 'const albNorm=s=>albFold(s).toLowerCase()'):
    assert need in s, 'missing after patch: ' + need
assert OLD_NORM not in s, 'the old normaliser is still there'

print('b702: ' + (', '.join(done) if done else 'nothing new (already applied)'))
print('b702 ok: index.html %d bytes' % len(s.encode('utf-8')))
