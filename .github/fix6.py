import io, sys


ROOT = sys.argv[1] if len(sys.argv)>1 else '.'
p = ROOT + '/src/app/src/main/assets/www/index.html'
h = io.open(p, encoding='utf-8', newline='').read()

def once(old, new, tag):
    global h
    n = h.count(old)
    if n != 1:
        raise SystemExit('anchor %s found %d times' % (tag, n))
    h = h.replace(old, new, 1)

BRIDGE = '''<script id="yk-bridge-js">(function(){
 if(window.__ykBridgeJS)return;window.__ykBridgeJS=1;
 /* b587: the JS bridge runs every call one at a time on one thread, so a slow native call
    (dlog writes prefs on disk) parks every other call behind it. Polls read this cache;
    one background refresh every few seconds is enough for a status line. */
 var RS={raw:'',at:0};
 window.__ykRSread=function(){try{all();var r=(window.YK&&YK.radioState)?YK.radioState():'';if(typeof r==='string'&&r){RS.raw=r;RS.at=Date.now();try{if(!JSON.parse(r).station)window.__ykRadioOn=0}catch(_){}}return RS.raw}catch(e){return RS.raw}};
 window.__ykRSclr=function(){RS.raw='';RS.at=0};
 /* b588: the bridge is only touched while the radio is engaged; local playback never asks it. */
 window.__ykRSget=function(){
  if(!window.__ykRadioOn)return RS.raw;
  var age=Date.now()-RS.at;
  if(age>5000&&!window.__ykRSq){window.__ykRSq=1;setTimeout(function(){window.__ykRSq=0;try{window.__ykRSread()}catch(e){}},0)}
  return RS.raw};
 setTimeout(function(){try{var s=JSON.parse(window.__ykRSread()||'{}');if(s&&s.station)window.__ykRadioOn=1}catch(e){}},300);
 var ST={};window.__ykBridgeStats=function(){return ST};
 function rec(n,d){var s=ST[n]||(ST[n]={n:0,tot:0,max:0,slow:0});s.n++;s.tot+=d;if(d>s.max)s.max=d;
  if(d<=50)return;s.slow++;
  try{var F=window.__ykFrames&&window.__ykFrames();
   if(F&&F.ev&&F.ev.push)F.ev.push({t:new Date().toLocaleTimeString('en-GB'),ms:Math.round(d),src:'bridge',
    cu:{c:[['BR '+n,Math.round(d)]],lo:''},scr:'#bridge',sh:'-',sc:'-',li:'-',len:0,row:'-'})}catch(e){}
  try{localStorage.setItem('yk-bridge',JSON.stringify(ST))}catch(e){}}
 function wrap(o,n){try{if(!o||typeof o[n]!=='function'||o[n].__ykw)return;var f=o[n];
  var w=function(){var t=performance.now();try{return f.apply(this,arguments)}finally{rec(n,performance.now()-t)}};
  w.__ykw=1;o[n]=w}catch(e){}}
 var NS=['radioState','dbgGet','notifDone','batState','phoneVolume','phoneVolumeMax','appVersion','radioSleepLeft','sectionVolume','fileDate','radioSleep'];
 function all(){for(var i=0;i<NS.length;i++)wrap(window.YK,NS[i])}
 all();var c=0,iv=setInterval(function(){all();if(++c>60)clearInterval(iv)},500);
})()</script>'''
once('<script id="yk-scrollgate-js">', BRIDGE + '<script id="yk-scrollgate-js">', 'bridge')

once("setInterval(()=>{if(!window.YK||!YK.radioState)return;try{const s=JSON.parse(YK.radioState());",
     "setInterval(()=>{if(!window.__ykRSget)return;try{const s=JSON.parse(window.__ykRSget()||'{}');", 'iv1000')

once("function tick(){\n if(!window.YK||!YK.radioState)return;\n let s;try{s=JSON.parse(YK.radioState())}catch(_){return}",
     "function tick(){\n if(!window.__ykRSget)return;\n let s;try{s=JSON.parse(window.__ykRSget()||'{}')}catch(_){return}", 'statstick')

once("if(window.YK&&YK.radioState){const st=JSON.parse(YK.radioState());",
     "if(window.__ykRSget){const st=JSON.parse(window.__ykRSget()||'{}');", 'radioactive')

# queue-number fit: no body-wide observer, no layout read unless the number really changed
old_fit_start = '<script id="yk-qfit-js">'
i = h.index(old_fit_start)
j = h.index('</script>', i) + len('</script>')
NEWFIT = ('<script id="yk-qfit-js">(function(){var S=[14,13,12,11],last="";\n'
 ' function fit(force){if(window.__ykScrolling)return;var qh=document.getElementById("qh");if(!qh)return;\n'
 '  var txt=qh.textContent||"";if(!force&&txt===last)return;last=txt;\n'
 '  var m=txt.match(/[0-9]+/);var d=m?m[0].length:0;var max=d>=4?13:14;var i;\n'
 '  for(i=0;i<S.length;i++){if(S[i]<=max){qh.style.setProperty("font-size",S[i]+"px","important");if(qh.scrollWidth<=qh.clientWidth+1)return}}}\n'
 ' function later(){clearTimeout(window.__ykFitT);window.__ykFitT=setTimeout(function(){fit(1)},140)}\n'
 ' if(document.readyState==="loading")document.addEventListener("DOMContentLoaded",later);else later();\n'
 ' document.addEventListener("click",later,true);addEventListener("resize",later);\n'
 ' setInterval(function(){fit(0)},1200);\n'
 '})()</script>')
h = h[:i] + NEWFIT + h[j:]

# heart pass: ignore mutations outside the song lists, and flush in smaller chunks
once("for(var i=0;i<ms.length;i++){var m=ms[i];\n    if(m.type==='characterData'){",
     "for(var i=0;i<ms.length;i++){var m=ms[i];\n    try{var tt=m.target;if(tt&&tt.nodeType===1&&tt.closest&&!tt.closest('#list')&&!tt.closest('#ql')&&!tt.closest('#q-lib'))continue}catch(_){}\n    if(m.type==='characterData'){", 'mofilter')

once(" function flush(){dt=null;var a=Array.from(dirty);dirty.clear();var B=12;",
     " function flush(){dt=null;var a=Array.from(dirty);dirty.clear();var B=6;", 'flush6')

# radio engage / disengage flags
once("function closeRadio(){if(window.YK&&YK.radioStop)YK.radioStop();",
     "function closeRadio(){window.__ykRadioOn=0;if(window.__ykRSclr)window.__ykRSclr();if(window.YK&&YK.radioStop)YK.radioStop();", 'closeRadio')

once("a.pause();o.pause();YK.radioPlay(station);",
     "a.pause();o.pause();window.__ykRadioOn=1;setTimeout(function(){try{window.__ykRSread()}catch(_){}},0);YK.radioPlay(station);", 'radioPlay')

# --- b592: cut the idle churn reported from the phone (no visual change) ---
once("tick();setInterval(tick,400);addEventListener('resize',tick);addEventListener('scroll',tick,true);",
     "tick();setInterval(tick,400);addEventListener('resize',tick);\n"
     "var __rsp=0;function __rss(){if(__rsp)return;__rsp=1;requestAnimationFrame(function(){__rsp=0;tick()})}\n"
     "addEventListener('scroll',__rss,true);", 'rsrch-scroll')

once("var n=nav();if(n)document.documentElement.style.setProperty('--yk-rbot',Math.round(window.innerHeight-n.top+8)+'px');",
     "var n=nav();if(n){var v=Math.round(window.innerHeight-n.top+8)+'px';\n"
     " if(v!==document.documentElement.style.getPropertyValue('--yk-rbot'))document.documentElement.style.setProperty('--yk-rbot',v)}", 'rsrch-var')

once("new MutationObserver(function(){if(l.hidden)return;var r=sheet();if(!r)return;r.style.transition='none';lf();r.offsetHeight;r.style.transition=''})",
     "new MutationObserver(function(){if(l.hidden)return;if(window.__ykLfQ)return;window.__ykLfQ=1;requestAnimationFrame(function(){window.__ykLfQ=0;try{if(l.hidden)return;var r=sheet();if(!r)return;r.style.transition='none';lf();r.offsetHeight;r.style.transition=''}catch(_){}})})", 'libsheet')

once("var now=!window.__ykScrolling,budget=8;",
     "var now=!window.__ykScrolling,budget=4;if(document.hidden)return;", 'heart-budget')

once(" var t=null;function later(){clearTimeout(t);t=setTimeout(fit,120)}",
     " var t=null;function later(){clearTimeout(t);t=setTimeout(fit,120)}\n"
     " var __f9sig='';function fitg(){var c=document.getElementById('t-lib');var s=(c?c.className+'|'+c.style.maxHeight+'|'+c.offsetHeight+'|'+window.innerHeight:'none');if(s===__f9sig)return;__f9sig=s;fit()}", 'fit900')

once(" setInterval(fit,900);", " setInterval(fitg,900);", 'fit900-iv')

# --- b592 continued: yk57.js fit loops, dots.js churn, equalizer build ---
NL = chr(10)
yk57p = ROOT + '/src/app/src/main/assets/www/yk57.js'
yy = io.open(yk57p, encoding='utf-8', newline='').read()
def yonce(old, new, tag):
    global yy
    n = yy.count(old)
    if n != 1:
        raise SystemExit('anchor %s found %d' % (tag, n))
    yy = yy.replace(old, new, 1)

yonce("t.style.height=Math.max(200,nt-top-8)+'px'}" + NL + "addEventListener('resize',fit);setInterval(fit,500);fit();",
      "var __h=Math.max(200,nt-top-8)+'px';if(t.style.height!==__h)t.style.height=__h}" + NL + "addEventListener('resize',fit);setInterval(fit,500);fit();", 'ykfit3')
yonce("b=p.getBoundingClientRect();x.style.top='0px'}", "b=p.getBoundingClientRect();if(x.style.top!=='0px')x.style.top='0px'}", 'ykfit4a')
yonce("setInterval(fit,150);", "setInterval(fit,600);", 'ykfit4iv')
yonce("d.style.setProperty('--yk-rbh',Math.round(box-sh-2)+'px');}",
      "var __v=Math.round(box-sh-2)+'px';if(d.style.getPropertyValue('--yk-rbh')!==__v)d.style.setProperty('--yk-rbh',__v);}", 'ykfit1')
yonce("function sched(){if(!raf)raf=requestAnimationFrame(fit)}",
      "function sched(){var t=Date.now();if(window.__ykSchT&&t-window.__ykSchT<120)return;window.__ykSchT=t;if(!raf)raf=requestAnimationFrame(fit)}", 'yk-sched')
yonce("function sch(){if(!q){q=1;requestAnimationFrame(fit)}}",
      "function sch(){var t=Date.now();if(window.__ykSch2&&t-window.__ykSch2<120)return;window.__ykSch2=t;if(!q){q=1;requestAnimationFrame(fit)}}", 'yk-sch')

yonce("if(tp)new MutationObserver(()=>{if(tp.hidden)return;",
      "var __tpH=tp?tp.hidden:false;if(tp)new MutationObserver(()=>{if(tp.hidden===__tpH)return;__tpH=tp.hidden;if(tp.hidden)return;", 'tp-mo')
io.open(yk57p, 'w', encoding='utf-8', newline='').write(yy)
print('yk57: fit guards in')

dp = ROOT + '/src/app/src/main/assets/www/dots.js'
dd = io.open(dp, encoding='utf-8', newline='').read()
old_d = "restore();apply();setInterval(apply,900);setInterval(popup,300);"
new_d = ("restore();setTimeout(apply,700);var __dsig='';" + NL +
 "setInterval(function(){var n=document.querySelectorAll('#r-stations .station').length+':'+document.querySelectorAll('#r-stations>details.radio-category').length;"
 "if(n!==__dsig){__dsig=n;apply()}},900);setInterval(popup,300);")
if dd.count(old_d) != 1:
    raise SystemExit('anchor dots init found %d' % dd.count(old_d))
dd = dd.replace(old_d, new_d, 1)
io.open(dp, 'w', encoding='utf-8', newline='').write(dd)
print('dots: deferred + guarded')

bands_old = "const bandsEl=$('bands');" + NL + "F.forEach((f,i)=>{"
if h.count(bands_old) != 1:
    print('BANDS ANCHOR MISS count=%d' % h.count(bands_old))
else:
    h = h.replace(bands_old, "const bandsEl=$('bands');" + NL + "function __ykBands(){" + NL + "F.forEach((f,i)=>{", 1)
    bands_tail = "  d.querySelector('input').addEventListener('input',e=>{gains[i]=+e.target.value;apply()});" + NL + "});"
    if h.count(bands_tail) == 1:
        h = h.replace(bands_tail, bands_tail + NL + "}" + NL + "setTimeout(__ykBands,900);document.addEventListener('click',function(){setTimeout(__ykBands,0)},{once:true});", 1)
        print('bands deferred')
    else:
        print('BANDS TAIL MISS count=%d' % h.count(bands_tail))

# --- b593: the t-play observer re-ran on every hidden write, and the sheet fits ran once per scroll event ---
once("function __rss(){if(__rsp)return;__rsp=1;requestAnimationFrame(function(){__rsp=0;tick()})}",
     "function __rss(){var t=Date.now();if(window.__ykRsT&&t-window.__ykRsT<100)return;window.__ykRsT=t;if(__rsp)return;__rsp=1;requestAnimationFrame(function(){__rsp=0;tick()})}", 'rsrch-gate')

io.open(p, 'w', encoding='utf-8', newline='').write(h)
print('fix6 applied to', p, len(h.encode()))

# playback rows: read the cached state instead of calling the bridge from the poll
pp = ROOT + '/src/app/src/main/assets/www/playback-rows.js'
ps = io.open(pp, encoding='utf-8', newline='').read()
old = "function readRaw(){try{return window.YK&&YK.radioState?JSON.parse(YK.radioState()):{}}catch(_){return {}}}"
n = ps.count(old)
if n != 1:
    raise SystemExit('anchor playback readRaw found %d times' % n)
ps = ps.replace(old, "let mine={};\n  function readRaw(){try{if(!window.__ykRadioOn)return mine;return window.__ykRSget?JSON.parse(window.__ykRSget()||'{}'):{}}catch(_){return {}}}", 1)
oldb = "function bump(station,status,audio){opt={station:station,status:status||'buffering',audio:audio,until:Date.now()+4000};sync()}"
if ps.count(oldb)!=1: raise SystemExit('anchor bump found %d' % ps.count(oldb))
ps = ps.replace(oldb, "function bump(station,status,audio){opt={station:station,status:status||'buffering',audio:audio,until:Date.now()+4000};mine={station:station,status:opt.status,audio:audio};sync()}", 1)
io.open(pp, 'w', encoding='utf-8', newline='').write(ps)
print('playback readRaw -> bridge cache')

# --- b590: the Quran library and the radio-status overlay also read the bridge; route them through
# the same cache so no direct YK.radioState() poll is left, and engage the cache only for native playback.
ql = ROOT + '/src/app/src/main/assets/www/quran-library.js'
q = io.open(ql, encoding='utf-8', newline='').read()
old_i = "if(!window.YK||!YK.radioState)return;try{const s=JSON.parse(YK.radioState());"
n_i = q.count(old_i)
if n_i != 2:
    raise SystemExit('anchor quran-library intervals found %d' % n_i)
q = q.replace(old_i, "if(!window.__ykRSget)return;try{const s=JSON.parse(window.__ykRSget()||'{}');")
for a, b, tag in [("a.pause();o.pause();YK.quranPlay(url,chosen);",
                   "a.pause();o.pause();window.__ykRadioOn=1;setTimeout(function(){try{window.__ykRSread()}catch(_){}},0);YK.quranPlay(url,chosen);", 'quranPlay1'),
                  ("YK.quranPlay(b.url,b.title);",
                   "window.__ykRadioOn=1;setTimeout(function(){try{window.__ykRSread()}catch(_){}},0);YK.quranPlay(b.url,b.title);", 'quranPlay2')]:
    if q.count(a) != 1:
        raise SystemExit('anchor %s found %d' % (tag, q.count(a)))
    q = q.replace(a, b, 1)
io.open(ql, 'w', encoding='utf-8', newline='').write(q)
print('quran-library: polls -> cache, quranPlay engages cache')

yk = ROOT + '/src/app/src/main/assets/www/yk57.js'
y = io.open(yk, encoding='utf-8', newline='').read()
old_y = "try{return window.YK&&YK.radioState?JSON.parse(YK.radioState()):{}}catch(e){return {}}"
if y.count(old_y) != 1:
    raise SystemExit('anchor yk57 radio found %d' % y.count(old_y))
y = y.replace(old_y, "try{return window.__ykRSget?JSON.parse(window.__ykRSget()||'{}'):{}}catch(e){return {}}", 1)
io.open(yk, 'w', encoding='utf-8', newline='').write(y)
print('yk57: radio helper -> cache')

# MainActivity: the debug log must not fsync on the JS bridge thread
mp = ROOT + '/src/app/src/main/java/com/YouSaKinG/app/MainActivity.java'
ms = io.open(mp, encoding='utf-8', newline='').read()
old = 'sp.edit().putString("log", sb.toString()).commit();'
n = ms.count(old)
if n != 1:
    raise SystemExit('anchor dlog commit found %d times' % n)
ms = ms.replace(old, 'sp.edit().putString("log", sb.toString()).apply();', 1)

io.open(mp, 'w', encoding='utf-8', newline='').write(ms)
print('dlog: commit -> apply')

# --- b593: YK.batState parked the bridge thread on a system binder call ---
mp2 = ROOT + '/src/app/src/main/java/com/YouSaKinG/app/MainActivity.java'
js = io.open(mp2, encoding='utf-8', newline='').read()
old_bat = ("        @JavascriptInterface" + NL +
 "        public boolean batState() {" + NL +
 "            try {" + NL +
 "                android.os.PowerManager pm = (android.os.PowerManager) getSystemService(android.content.Context.POWER_SERVICE);" + NL +
 "                return pm != null && pm.isIgnoringBatteryOptimizations(getPackageName());" + NL +
 "            } catch (Throwable t) {" + NL +
 "                return false;" + NL +
 "            }" + NL +
 "        }")
new_bat = ("        /* b593: isIgnoringBatteryOptimizations is a binder call into the system appops service; on a" + NL +
 "           busy device it parks the single WebView bridge thread for seconds. Answer from a cache and" + NL +
 "           refresh it on a background thread, so no JS call ever waits on the system. */" + NL +
 "        private volatile int batCache = -1;" + NL +
 "        private volatile long batAt = 0;" + NL +
 "        private volatile boolean batBusy = false;" + NL + NL +
 "        private void batRefresh() {" + NL +
 "            if (batBusy) return;" + NL +
 "            batBusy = true;" + NL +
 "            new Thread(() -> {" + NL +
 "                int v = 0;" + NL +
 "                try {" + NL +
 "                    android.os.PowerManager pm = (android.os.PowerManager) getSystemService(android.content.Context.POWER_SERVICE);" + NL +
 "                    v = (pm != null && pm.isIgnoringBatteryOptimizations(getPackageName())) ? 1 : 0;" + NL +
 "                } catch (Throwable t) {" + NL +
 "                    v = 0;" + NL +
 "                }" + NL +
 "                batCache = v;" + NL +
 "                batAt = System.currentTimeMillis();" + NL +
 "                batBusy = false;" + NL +
 "            }).start();" + NL +
 "        }" + NL + NL +
 "        @JavascriptInterface" + NL +
 "        public boolean batState() {" + NL +
 "            long now = System.currentTimeMillis();" + NL +
 "            if (batCache < 0 || now - batAt > 15000) batRefresh();" + NL +
 "            return batCache == 1;" + NL +
 "        }")
if js.count(old_bat) != 1:
    raise SystemExit('anchor batState found %d' % js.count(old_bat))
js = js.replace(old_bat, new_bat, 1)
io.open(mp2, 'w', encoding='utf-8', newline='').write(js)
print('batState: cached + background refresh')

