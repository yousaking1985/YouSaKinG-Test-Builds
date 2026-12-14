#!/usr/bin/env python3
# b722 part 1 of 4: four core fixes on top of 5.4.7 (index.html)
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
    # ---------- 1. closeRadio ----------
    old = ("function closeRadio(){window.__ykRadioOn=0;if(window.YK&&YK.radioStop)YK.radioStop();"
           "if(window.__ykRSclr)window.__ykRSclr();try{if(window.YKPlayback&&YKPlayback.sync)"
           "YKPlayback.sync()}catch(_){}$('r-player').hidden=true;$('r-status').textContent='';}")
    new = ("function closeRadio(){window.__ykRadioOn=0;"
           "try{if(window.YK&&YK.radioStop)YK.radioStop()}catch(_){}"
           "try{if(window.__ykRSclr)window.__ykRSclr()}catch(_){}"
           "try{if(window.YKPlayback&&YKPlayback.sync)YKPlayback.sync()}catch(_){}"
           "$('r-player').hidden=true;$('r-status').textContent='';}")
    s = rep(s, old, new, 'closeRadio')
    log.append('1 closeRadio: 2 bridge/clear calls wrapped in try/catch (values unchanged)')

    # ---------- 2a. rq(): header, skip while hidden, row cap ----------
    old = ("function rq(){\n"
           "  const ul=$('ql'),keepTop=ul.scrollTop;ul.innerHTML='';"
           "$('qh').textContent=((document.documentElement.lang==='en')?'Queue (':'قائمة الانتظار (')+q.length+')';\n"
           "  q.forEach((s,i)=>{\n")
    new = ("function rq(){\n"
           "  const ul=$('ql'),keepTop=ul?ul.scrollTop:0;\n"
           "  const __qh=$('qh');if(__qh)__qh.textContent=((document.documentElement.lang==='en')?'Queue (':'قائمة الانتظار (')+q.length+')';\n"
           "  if(!ul)return;\n"
           "  if(!ul.offsetParent){rq._dirty=1;return}\n"
           "  rq._dirty=0;\n"
           "  ul.innerHTML='';\n"
           "  q.forEach((s,i)=>{\n")
    s = rep(s, old, new, 'rq header')
    log.append('2a rq(): rebuild only while #ql is rendered (no row cap)')

    # ---------- 2b. the 15 inline style writes -> one CSS rule ----------
    old = ("x.style.setProperty('color','var(--warn)','important');"
           "x.style.setProperty('background','transparent','important');"
           "x.style.setProperty('border','0','important');"
           "x.style.setProperty('box-shadow','none','important');"
           "x.style.setProperty('font-size','18px','important');"
           "x.style.setProperty('font-weight','800','important');"
           "x.style.setProperty('width','30px','important');"
           "x.style.setProperty('height','30px','important');"
           "x.style.setProperty('min-width','30px','important');"
           "x.style.setProperty('padding','0','important');"
           "x.style.setProperty('flex','0 0 30px','important');"
           "x.style.setProperty('display','flex','important');"
           "x.style.setProperty('align-items','center','important');"
           "x.style.setProperty('justify-content','center','important');"
           "x.style.setProperty('line-height','1','important');")
    s = rep(s, old, '', 'yk-qx inline styles')
    css = ('<style id="yk-qcss">#ql .yk-qx{color:var(--warn)!important;background:transparent!important;'
           'border:0!important;box-shadow:none!important;font-size:18px!important;font-weight:800!important;'
           'width:30px!important;height:30px!important;min-width:30px!important;padding:0!important;'
           'flex:0 0 30px!important;display:flex!important;align-items:center!important;'
           'justify-content:center!important;line-height:1!important}</style>')
    s = rep(s, '<head>\n', '<head>\n' + css + '\n', 'yk-qcss style')
    log.append('2b rq(): 15 style.setProperty(!important) per row -> one #ql .yk-qx rule (same values)')

    io.open(IDX, 'w', encoding='utf-8').write(s)
_run()
print('b722 part 1 applied')
