#!/usr/bin/env python3
"""b703: the albumaty artist list pages instead of being cut at 60.

1. albArtists hands every match back again (no slice).
2. the results list shows the first 60 and then a «شوف المزيد» button that adds the
   next 60 each tap, keeping the scroll position.
3. the button is written in Arabic and translated by the app's own walk()/EN mechanism,
   so it reads «شوف المزيد» or "Load more" with the app language.
4. the button never appears when there is nothing more to show.
"""
import io
import os
import sys

ROOT = sys.argv[1] if len(sys.argv) > 1 else 'src/app/src/main/assets/www'
IDX = os.path.join(ROOT, 'index.html')

done = []
s = io.open(IDX, encoding='utf-8').read()

# 1. no more hard cut in albArtists
OLD_CAP = '    }).slice(0,60).map(a=>albArtist(a.id,a.name));'
NEW_CAP = '    }).map(a=>albArtist(a.id,a.name));'
if OLD_CAP in s:
    assert s.count(OLD_CAP) == 1
    s = s.replace(OLD_CAP, NEW_CAP, 1)
    done.append('albArtists hands every match back again')

# 2. the list pages 60 at a time
OLD_LOOP = '      r.forEach(song=>{'
NEW_LOOP = '      r.slice(0,r._shown||60).forEach(song=>{'
if OLD_LOOP in s:
    assert s.count(OLD_LOOP) == 1, 'results loop anchor: %d' % s.count(OLD_LOOP)
    s = s.replace(OLD_LOOP, NEW_LOOP, 1)
    done.append('the results list draws 60 rows at a time')

# 3. the load-more button, in Arabic and translated by walk()/EN
ANCHOR = """        ul.append(li);
      });
    });
  }
  async function pick(song,playable){"""
NEW_ANCHOR = """        ul.append(li);
      });
      if(r.length>(r._shown||60)){
        const mli=el('li');mli.style.cssText='list-style:none;padding:8px 0;text-align:center';
        const mb=el('button','','\u0634\u0648\u0641 \u0627\u0644\u0645\u0632\u064a\u062f');
        mb.setAttribute('aria-label','\u0634\u0648\u0641 \u0627\u0644\u0645\u0632\u064a\u062f');
        mb.style.cssText='font-weight:800;padding:10px 16px';
        mb.onclick=function(){
          r._shown=(r._shown||60)+60;
          const p=$('onl').parentElement;const sc=p?p.scrollTop:0;
          draw();
          try{if(p)p.scrollTop=sc}catch(_){}
        };
        mli.append(mb);ul.append(mli);
        if(document.documentElement.lang==='en'){try{walk(mli)}catch(_){}}
      }
    });
  }
  async function pick(song,playable){"""
if 'r._shown=(r._shown||60)+60;' in s:
    pass
else:
    assert s.count(ANCHOR) == 1, 'draw tail anchor: %d' % s.count(ANCHOR)
    s = s.replace(ANCHOR, NEW_ANCHOR, 1)
    done.append('a load-more button adds the next 60 and keeps the scroll')

# 4. the dictionary entry the walk() mechanism needs
OLD_EN = "  const FN={piped:sPiped,"
NEW_EN = ("  try{Object.assign(EN,{'\u0634\u0648\u0641 \u0627\u0644\u0645\u0632\u064a\u062f':'Load more'})}catch(_){}\n"
          "  const FN={piped:sPiped,")
if "'Load more'" in s:
    pass
else:
    assert s.count(OLD_EN) == 1, 'FN anchor: %d' % s.count(OLD_EN)
    s = s.replace(OLD_EN, NEW_EN, 1)
    done.append('the button has an English entry in the app dictionary')

io.open(IDX, 'w', encoding='utf-8', newline='').write(s)

for need in ('r.slice(0,r._shown||60)', 'r._shown=(r._shown||60)+60', "'\u0634\u0648\u0641 \u0627\u0644\u0645\u0632\u064a\u062f'",
             "'Load more'", 'walk(mli)'):
    assert need in s, 'missing after patch: ' + need

print('b703: ' + (', '.join(done) if done else 'nothing new (already applied)'))
print('b703 ok: index.html %d bytes' % len(s.encode('utf-8')))
