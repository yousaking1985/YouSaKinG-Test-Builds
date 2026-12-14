#!/usr/bin/env python3
# b722 part 2 of 4: four core fixes on top of 5.4.7 (index.html)
import io, sys
ROOT = sys.argv[1] if len(sys.argv) > 1 else 'src/app/src/main/assets/www'
IDX = ROOT + '/index.html'
log = []
def rep(s, old, new, tag, count=1):
    n = s.count(old)
    if n != count:
        raise SystemExit('FAIL %s: expected %d occurrence(s), found %d' % (tag, count, n))
    return s.replace(old, new, count)
s = io.open(IDX, encoding='utf-8').read()
def _run():
    global s
    # ---------- 2c. rebuild-on-show observer ----------
    old = ("    ul.append(li);\n  });\n"
           "  /* v4.3: the queue box scrolls to the playing song (centered)")

    # observer: rebuild a skipped queue once it becomes visible again
    anchor = ("if(rq._qi!==qi){rq._qi=qi;qCenter()}else ul.scrollTop=keepTop;\n}\n")
    add = ("if(rq._qi!==qi){rq._qi=qi;qCenter()}else ul.scrollTop=keepTop;\n}\n"
           "/* v4.3: rq() skips the rebuild while the queue list is not rendered;\n"
           "   rebuild it the moment it becomes visible again. */\n"
           "setTimeout(function(){try{\n"
           "  var tp=document.getElementById('t-play'),ul=document.getElementById('ql'),card=ul?ul.parentNode:null;\n"
           "  var kick=function(){try{if(rq._dirty&&ul&&ul.offsetParent){rq._dirty=0;rq()}}catch(_){}};\n"
           "  if(tp)new MutationObserver(kick).observe(tp,{attributes:true,attributeFilter:['hidden','style','class']});\n"
           "  if(card)new MutationObserver(kick).observe(card,{attributes:true,attributeFilter:['hidden','style','class']});\n"
           "}catch(_){}},0);\n")
    s = rep(s, anchor, add, 'rq observer')
    log.append('2c rq(): MutationObserver rebuilds the queue when it shows again')

    io.open(IDX, 'w', encoding='utf-8').write(s)
_run()
print('b722 part 2 applied')
