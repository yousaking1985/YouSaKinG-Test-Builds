#!/usr/bin/env python3
"""faults_apply.py: the hidden faults screen plus two library-sheet fixes.

1. A recorder that runs from the first byte of the page and writes its state to
   localStorage: boot time, database load, library render, paint time of every
   action (sheet opens, tab switches, search, opening a song), long tasks, JS
   errors and unhandled rejections with their stack, failed requests and media
   errors, native bridge errors, and a breadcrumb of the last actions.  The
   writes are throttled and everything is wrapped, so nothing heavy runs on the
   render path and the log survives a freeze.
2. Four taps on the name YouSa at the bottom of the Appearance page open a
   password prompt (1985, Arabic-Indic or Western digits); the right password
   opens the faults report, with one button that copies the whole thing as
   plain text.
3. Library rows: song names and the artist line are cut instead of ending in
   dots, and the handle bar is lifted above the fixed list card so rows cannot
   paint through the bar while they scroll under it.

Nothing else is touched.
"""
import io, os, sys

JS0 = r"""(function(){
if(window.__ykFaults)return;
var K='yk-faults-v2';
var F={v:2,ops:{},errs:[],net:[],crumb:[],lt:[],lib:null,lastOpen:null};
try{var s=JSON.parse(localStorage.getItem(K)||localStorage.getItem('yk-faults-v1')||'null');
 if(s&&typeof s==='object'){F.ops=s.ops||{};F.errs=Array.isArray(s.errs)?s.errs.slice(-14):[];F.net=Array.isArray(s.net)?s.net.slice(-8):[];
  F.crumb=Array.isArray(s.crumb)?s.crumb.slice(-20):[];F.lt=Array.isArray(s.lt)?s.lt.slice(-6):[];F.lib=s.lib||null;F.lastOpen=s.lastOpen||null;F.lastErr=s.lastErr||null;}}catch(e){}
var saveT=0,dirty=false,lastSaveAt=0;
function save(){try{localStorage.setItem(K,JSON.stringify(F));lastSaveAt=Date.now();}catch(e){}}
function touch(now){dirty=true;if(now){if(Date.now()-lastSaveAt<400)return;save();dirty=false;return;}
 if(saveT)return;saveT=setTimeout(function(){saveT=0;if(dirty){dirty=false;save();}},1500);}
function hhmmss(d){d=d||new Date();return ('0'+d.getHours()).slice(-2)+':'+('0'+d.getMinutes()).slice(-2)+':'+('0'+d.getSeconds()).slice(-2);}
function clip(x,n){x=String(x==null?'':x).replace(/\s+/g,' ');return x.length>n?x.slice(0,n)+'…':x;}
function stackHead(x){try{x=String(x||'');var m=x.split('\n');return clip(m.slice(0,3).join(' | '),260);}catch(_){return '';}}
function addErr(ctx,msg,src,line,stack){
 var e={t:hhmmss(),c:clip(ctx,32),m:clip(msg,300)};
 if(src){try{e.s=String(src).split('/').pop()+':'+(line||'');}catch(_){}}
 var sh=stackHead(stack);if(sh)e.st=sh;
 F.lastErr=e;F.errs.push(e);if(F.errs.length>14)F.errs.shift();touch(true);
}
function net(url,status,kind,ms){
 try{F.net.push({t:hhmmss(),u:clip(url,140),s:status,k:kind,ms:Math.round(ms||0)});if(F.net.length>8)F.net.shift();touch(true);}catch(_){}
}
function crumb(l){try{F.crumb.push({t:hhmmss(),l:clip(l,64)});if(F.crumb.length>20)F.crumb.shift();touch();}catch(_){}}
function op(n,ms){ms=Math.round(ms);var k=clip(n,42);var o=F.ops[k];
 if(!o){if(Object.keys(F.ops).length>=30)return;o={max:0,last:0,n:0,tot:0};}
 o.last=ms;if(ms>o.max)o.max=ms;o.n++;o.tot+=ms;F.ops[k]=o;touch();}
function longTask(ms){try{if(ms<60)return;F.lt.push({t:hhmmss(),ms:Math.round(ms)});F.lt.sort(function(a,b){return b.ms-a.ms;});if(F.lt.length>6)F.lt.length=6;touch();}catch(_){}}
window.__ykFaults={F:F,touch:touch,save:save,addErr:addErr,net:net,crumb:crumb,op:op,hhmmss:hhmmss,clip:clip,longTask:longTask,
 firstPaint:(function(){try{return Math.round(performance.now());}catch(_){return 0;}})()};

window.addEventListener('error',function(ev){
 try{
  var t=ev&&ev.target;
  if(t&&t!==window&&t.tagName){
   var u=t.currentSrc||t.src||t.href||'';
   var tag=(t.tagName||'').toLowerCase();
   if(tag==='audio'||tag==='video'){
    var me=t.error;
    addErr('خطأ وسائط',(me?('code '+me.code+(me.message?' · '+me.message:'')):'خطأ تشغيل')+' · '+clip(String(u).split('/').pop(),80));
    net(u,0,'media',0);
   }else if(u){net(u,0,'resource-'+tag,0);}
   return;
  }
  if(ev&&ev.message)addErr('window.onerror',ev.message,ev.filename,ev.lineno,ev.error&&ev.error.stack);
 }catch(_){}
},true);
window.addEventListener('unhandledrejection',function(ev){try{var r=ev&&ev.reason;addErr('وعد مرفوض',(r&&(r.message||r))||'رفض',0,0,r&&r.stack);}catch(_){}});
try{var ce=console.error;console.error=function(){try{addErr('console.error',[].map.call(arguments,function(a){return a&&a.message?a.message:String(a);}).join(' '));}catch(_){}return ce.apply(console,arguments);};}catch(_){}

try{var iop=indexedDB.open.bind(indexedDB),dbDone=0;indexedDB.open=function(){var t=performance.now();var r=iop.apply(indexedDB,arguments);
 try{r.addEventListener('success',function(){if(!dbDone){dbDone=1;op('تحميل قاعدة البيانات',performance.now()-t);}});}catch(_){}return r;};}catch(_){}

try{var f0=window.fetch;if(f0)window.fetch=function(){var a=arguments[0],u=String((a&&a.url)||a||'');var t=performance.now();
 return f0.apply(this,arguments).then(function(r){if(r&&r.ok===false)net(u,r.status,'fetch',performance.now()-t);return r;},
 function(e){net(u,0,'فشل شبكة',performance.now()-t);throw e;});};}catch(_){}
try{var xs=XMLHttpRequest.prototype.send;XMLHttpRequest.prototype.send=function(){var x=this,t=performance.now();
 try{x.addEventListener('loadend',function(){try{if(x.status<200||x.status>=400)net(x.responseURL||'',x.status,'xhr',performance.now()-t);}catch(_){}});}catch(_){}
 return xs.apply(this,arguments);};}catch(_){}

try{if(window.PerformanceObserver){new PerformanceObserver(function(l){try{l.getEntries().forEach(function(e){longTask(e.duration);});}catch(_){}}).observe({entryTypes:['longtask']});}}catch(_){}

window.addEventListener('online',function(){crumb('الجهاز رجع أونلاين');});
window.addEventListener('offline',function(){crumb('الجهاز بقى أوفلاين');});
setInterval(function(){if(dirty){dirty=false;save();}},4000);
window.addEventListener('pagehide',function(){save();});
document.addEventListener('visibilitychange',function(){if(document.hidden)save();});
})();
"""

JS1 = r"""(function(){
var A=window.__ykFaults;if(!A)return;
var F=A.F,PASS='1985';
function nowMs(){try{return performance.now();}catch(_){return Date.now();}}
function el(tag,css,txt){var e=document.createElement(tag);if(css)e.setAttribute('style',css);if(txt!=null)e.textContent=txt;return e;}
function num(n){try{return Number(n).toLocaleString('en-US');}catch(_){return String(n);}}
function mb(b){return (Math.round(b/1048576*10)/10)+' MB';}
function dur2sec(s){s=Math.round(s||0);var h=Math.floor(s/3600),m=Math.floor(s%3600/60);return h+':'+('0'+m).slice(-2);}

/* ---- 1. paint timing for every action, breadcrumbs, generic and cheap ---- */
function timed(label){var t0=nowMs();requestAnimationFrame(function(){requestAnimationFrame(function(){A.op(label,nowMs()-t0);});});}
function labelOf(t){
 try{
  var n=t.closest?t.closest('button,a,[role=button],li,.row'):null;if(!n)n=t;
  var txt=(n.getAttribute&&(n.getAttribute('aria-label')||n.textContent)||'').trim().replace(/\s+/g,' ').slice(0,22);
  var id=n.id?('#'+n.id):'';
  return (id||(n.tagName||'').toLowerCase())+(txt?' '+txt:'');
 }catch(_){return 'عنصر';}
}
document.addEventListener('click',function(ev){
 try{
  var t=ev.target;if(!t)return;
  var lab=labelOf(t);
  var inList=false;try{inList=!!(t.closest&&t.closest('#list'));}catch(_){}
  if(inList){window.__ykPlayT=nowMs();timed('فتح أغنية من المكتبة');A.crumb('المكتبة: '+lab);return;}
  var inNav=false;try{inNav=!!(t.closest&&t.closest('nav'));}catch(_){}
  if(inNav){timed('تبديل تبويب');A.crumb('تبويب: '+lab);return;}
  timed('فتح شاشة أو زر');
  A.crumb('ضغط: '+lab);
 }catch(_){}
},true);
document.addEventListener('input',function(ev){try{var t=ev.target;if(t&&t.id==='q'){timed('بحث');A.crumb('بحث: '+String(t.value||'').slice(0,22));}}catch(_){}},true);
document.addEventListener('playing',function(ev){try{if(window.__ykPlayT){A.op('بدء تشغيل الأغنية',nowMs()-window.__ykPlayT);window.__ykPlayT=0;}}catch(_){}},true);

/* ---- 2. first paint and library render ---- */
try{A.op('أول رسم للصفحة',A.firstPaint);}catch(_){}
(function(){
var nowF=function(){try{return performance.now();}catch(_){return Date.now();}};
function mark(label,d){try{A.op(label,d);var c=0;try{c=(document.getElementById('list')||{children:[]}).children.length;}catch(_){}
 if(label==='رسم المكتبة'){F.lib={ms:Math.round(d),songs:c,at:A.hhmmss()};}
 if(!F.lastOpen)F.lastOpen={at:A.hhmmss(),ms:Math.round(nowF())};
 A.touch();}catch(_){}}
function wrap(name,label){try{var f=window[name];if(typeof f!=='function'||f.__ykF)return false;
 var w=function(){var t=nowF();try{return f.apply(this,arguments);}finally{mark(label,nowF()-t);}};
 w.__ykF=1;window[name]=w;return true;}catch(_){return false;}}
var n=0,iv=setInterval(function(){
 var a=wrap('renderLib','رسم المكتبة');wrap('rq','رسم قائمة الأغاني');
 if(a&&window.rq&&window.rq.__ykF)clearInterval(iv);else if(++n>400)clearInterval(iv);
},25);
})();

/* ---- 3. native bridge errors ---- */
function wrapBridge(){try{var Y=window.YK;if(!Y||Y.__ykFW)return;Y.__ykFW=1;
 for(var k in Y){try{var v=Y[k];if(typeof v!=='function')continue;
  (function(kk,vv){try{Y[kk]=function(){try{return vv.apply(Y,arguments);}catch(e){A.addErr('جسر '+kk,(e&&e.message)||e);throw e;}};}catch(_){}})(k,v);
 }catch(_){}}}catch(_){}}
setTimeout(wrapBridge,0);setTimeout(wrapBridge,2000);

/* ---- 4. device snapshot ---- */
function envJSON(){try{if(window.YK&&typeof YK.env==='function'){return JSON.parse(YK.env()||'{}');}}catch(_){}return {};}
function dev(){
 var ua=navigator.userAgent||'',e=envJSON();
 var m=/Android\s+([0-9.]+)/.exec(ua),mo=/Android[^;]*;\s*([^;)]+?)(?:\s+Build|\))/.exec(ua),wv=/Chrome\/([0-9.]+)/.exec(ua);
 var lang='ar',theme='';
 try{lang=document.documentElement.getAttribute('lang')||localStorage.getItem('yk-lang')||'ar';}catch(_){}
 try{theme=document.documentElement.getAttribute('data-theme')||((JSON.parse(localStorage.getItem('yk-th')||'{}').m)||'')||'تلقائي';}catch(_){}
 var app='';try{app=(window.YK&&typeof YK.appVersion==='function')?YK.appVersion():'';}catch(_){}
 var ori='';try{ori=(screen.orientation&&screen.orientation.type)||((window.innerWidth>window.innerHeight)?'landscape':'portrait');}catch(_){}
 var con=null;try{con=navigator.connection||navigator.mozConnection||null;}catch(_){}
 return{manu:e.manu||'-',model:e.model||(mo?mo[1].trim():'-'),release:e.release||(m?m[1]:'-'),sdk:(e.sdk!=null?e.sdk:'-'),
  powerSave:(e.powerSave===true?'مفعّل':(e.powerSave===false?'مقفول':'؟')),
  webview:wv?wv[1]:'-',ua:ua,app:app||'-',vc:(e.vc!=null?e.vc:'-'),vn:e.vn||app||'-',
  w:(window.screen?screen.width:0),h:(window.screen?screen.height:0),dpr:(window.devicePixelRatio||1),
  ori:ori,lang:lang,theme:theme,
  online:(navigator.onLine?'أونلاين':'أوفلاين'),
  conn:con?(String(con.effectiveType||'')+(con.type?(' · '+con.type):'')+(con.downlink?(' · '+con.downlink+'Mb'):'')):'-',
  freeB:(e.freeBytes!=null?e.freeBytes:null),totalB:(e.totalBytes!=null?e.totalBytes:null),
  devMem:(navigator.deviceMemory||null)};
}

/* ---- 5. async extras: db stats, storage estimate, heap ---- */
function dbStats(cb){
 var out={n:0,dur:0,folders:0,ok:false};
 try{
  var r=indexedDB.open('yousaking',1);
  r.onerror=function(){cb(out);};
  r.onsuccess=function(){try{
   var db=r.result,tx=db.transaction('s','readonly'),st=tx.objectStore('s'),dirs={};
   var cnt=st.count();cnt.onsuccess=function(){out.n=cnt.result||0;};
   var cur=st.openCursor();
   cur.onsuccess=function(e){var c=e.target.result;
    if(!c){out.folders=Object.keys(dirs).length;out.ok=true;cb(out);return;}
    try{var v=c.value||{};
     if(typeof v.dur==='number'&&isFinite(v.dur))out.dur+=v.dur;
     var p=String(v.res||v.remote||'').replace(/[?#].*$/,'');var d=p.slice(0,p.lastIndexOf('/'));if(d)dirs[d]=1;
    }catch(_){}
    try{c.continue();}catch(_){out.ok=true;cb(out);}};
   cur.onerror=function(){out.ok=true;cb(out);};
  }catch(_){cb(out);}};
 }catch(_){cb(out);}
}
function snap(cb){
 var o={d:dev(),db:null,est:null,heap:null};
 var left=2;
 function done(){if(--left<=0)cb(o);}
 try{o.heap=(performance.memory?{used:performance.memory.usedJSHeapSize,total:performance.memory.totalJSHeapSize,limit:performance.memory.jsHeapSizeLimit}:null);}catch(_){}
 var p=null;try{p=(navigator.storage&&navigator.storage.estimate)?navigator.storage.estimate():null;}catch(_){}
 if(p&&p.then){p.then(function(e){o.est=e;done();},function(){done();});}else done();
 dbStats(function(d){o.db=d;done();});
}

/* ---- 6. readable plain-text report ---- */
function report(s){
 var L=[],d=s.d;
 L.push('تقرير YouSaKinG — '+d.vn+' (كود '+d.vc+')');
 L.push('');
 L.push('[الجهاز]');
 L.push('الماركة: '+d.manu+' · الموديل: '+d.model);
 L.push('أندرويد: '+d.release+' · SDK '+d.sdk+' · موفّر البطارية: '+d.powerSave);
 L.push('WebView: '+d.webview);
 L.push('الشاشة: '+d.w+'x'+d.h+' · كثافة '+d.dpr+' · '+d.ori);
 L.push('اللغة: '+d.lang+' · الثيم: '+d.theme);
 L.push('الشبكة: '+d.online+' · النوع '+d.conn);
 L.push('');
 L.push('[الإصدار]');
 L.push('versionName: '+d.vn+' · versionCode: '+d.vc);
 L.push('');
 L.push('[المكتبة]');
 if(s.db&&s.db.ok)L.push('عدد الأغاني: '+num(s.db.n)+' · عدد المجلدات: '+num(s.db.folders)+' · إجمالي المدة: '+dur2sec(s.db.dur)+' ساعة');
 else if(F.lib)L.push('عدد الأغاني (آخر رسم): '+num(F.lib.songs));
 if(F.lib)L.push('رسم المكتبة: '+F.lib.ms+' ms');
 L.push('');
 L.push('[الأوقات]');
 if(F.lastOpen)L.push('بدء التطبيق لحد المكتبة: '+F.lastOpen.ms+' ms');
 var ks=[];for(var k in F.ops){if(Object.prototype.hasOwnProperty.call(F.ops,k))ks.push([k,F.ops[k]]);}
 ks.sort(function(a,b){return b[1].max-a[1].max;});
 for(var i=0;i<ks.length;i++)L.push('- '+ks[i][0]+': أبطأ '+ks[i][1].max+' ms · آخر '+ks[i][1].last+' · '+ks[i][1].n+' مرة · متوسط '+Math.round(ks[i][1].tot/Math.max(1,ks[i][1].n))+' ms');
 if(F.lt&&F.lt.length){L.push('مهام طويلة (>60ms):');for(var q=0;q<F.lt.length;q++)L.push('- '+F.lt[q].t+' · '+F.lt[q].ms+' ms');}
 L.push('');
 L.push('[الأخطاء]');
 if(F.lastErr){L.push('آخر خطأ: '+F.lastErr.t+' · '+F.lastErr.c+' · '+F.lastErr.m+(F.lastErr.s?(' @'+F.lastErr.s):''));
  if(F.lastErr.st)L.push('  '+F.lastErr.st);}
 else L.push('آخر خطأ: مفيش');
 var es=F.errs||[];
 if(es.length){L.push('آخر الأخطاء ('+es.length+'):');
  for(var j=Math.max(0,es.length-14);j<es.length;j++){var e=es[j];L.push('- '+e.t+' · '+e.c+' · '+e.m+(e.s?(' @'+e.s):''));}}
 if(F.net&&F.net.length){L.push('');L.push('[فشل شبكة أو وسائط]');
  for(var z=0;z<F.net.length;z++){var n=F.net[z];L.push('- '+n.t+' · '+n.k+' · '+(n.s||'-')+' · '+n.ms+' ms · '+n.u);}}
 L.push('');
 L.push('[الذاكرة والتخزين]');
 if(s.heap)L.push('JS heap: '+mb(s.heap.used)+' من '+mb(s.heap.limit)+' (محجوز '+mb(s.heap.total)+')');
 if(d.devMem)L.push('ذاكرة الجهاز (تقديري): '+d.devMem+' GB');
 if(s.est&&s.est.usage!=null)L.push('تخزين التطبيق: '+mb(s.est.usage)+' من '+mb(s.est.quota));
 if(d.freeB!=null)L.push('مساحة الجهاز: فاضي '+mb(d.freeB)+' من '+mb(d.totalB));
 L.push('');
 L.push('[آخر الأحداث بالترتيب]');
 var cr=F.crumb||[];
 if(!cr.length)L.push('- مفيش');
 for(var c=Math.max(0,cr.length-20);c<cr.length;c++)L.push('- '+cr[c].t+' · '+cr[c].l);
 L.push('');
 L.push('UA: '+d.ua);
 return L.join('\n');
}

/* ---- 7. UI ---- */
function bg(){var w=el('div','position:fixed;inset:0;z-index:2147483000;background:rgba(6,4,14,.72);display:flex;align-items:flex-end;justify-content:center;direction:rtl');
 var b=el('div','width:100%;max-width:560px;max-height:92vh;overflow:auto;-webkit-overflow-scrolling:touch;background:var(--card,#141026);color:var(--ink,#f2eefc);border-radius:18px 18px 0 0;border-top:1px solid var(--line,#3a3355);padding:14px 14px 18px;box-sizing:border-box;font-family:inherit');
 w.appendChild(b);document.body.appendChild(w);return{w:w,b:b};}
function btn(txt,primary){return el('button',(primary?'background:var(--gb,#7c5cff)!important;color:var(--on,#fff)!important;border:0!important;':'background:transparent!important;color:var(--ink,#1b1330)!important;border:1px solid var(--line,#3a3355)!important;box-shadow:none!important;')+'font:inherit;font-size:13px;height:auto!important;padding:9px 10px!important;border-radius:12px!important;flex:1',txt);}
function head(o,title){var h=el('div','display:flex;align-items:center;gap:8px;margin-bottom:8px');
 h.appendChild(el('p','margin:0;font-weight:800;font-size:16px;flex:1',title));
 var x=el('button','background:transparent!important;border:0!important;box-shadow:none!important;color:var(--ink,#1b1330)!important;opacity:.85;font-size:20px;line-height:1;padding:2px 6px!important;height:auto!important;width:auto!important','✕');
 x.setAttribute('aria-label','إغلاق');x.onclick=function(){o.w.remove();};h.appendChild(x);o.b.appendChild(h);}
function sec(t){return el('p','margin:14px 0 4px;font-weight:800;font-size:13px;color:var(--mute,#a99fc4)',t);}
function row(k,v,plain){var r=el('div','display:flex;gap:10px;justify-content:space-between;align-items:baseline;padding:4px 0;border-bottom:1px solid var(--line,#241d3a)');
 var ks=el('span','color:var(--mute,#a99fc4);font-size:12px;flex:0 0 auto;max-width:52%;word-break:break-word',k);
 var vs=el('span','font-size:12px;font-weight:700;flex:1;text-align:left;word-break:break-word;'+(plain?'direction:rtl;unicode-bidi:plaintext':'direction:ltr;unicode-bidi:isolate'),v);
 r.appendChild(ks);r.appendChild(vs);return r;}
function legend(t){return el('p','margin:2px 0 6px;color:var(--mute,#a99fc4);font-size:11px',t);}

function copyText(txt,button){
 var ok=function(good){button.textContent=good?'اتنسخ ✓':'مقدرتش أنسخ';setTimeout(function(){button.textContent='انسخ التقرير';},1800);};
 var fb=function(){try{var ta=el('textarea','position:fixed;top:-1000px;left:-1000px;opacity:0');ta.value=txt;
  document.body.appendChild(ta);ta.focus();ta.select();var r=false;try{r=document.execCommand('copy');}catch(_){r=false;}ta.remove();return r;}catch(_){return false;}};
 try{if(navigator.clipboard&&navigator.clipboard.writeText){navigator.clipboard.writeText(txt).then(function(){ok(true);},function(){ok(fb());});return;}}catch(_){}
 ok(fb());}

function faults(){
 var o=bg();head(o,'تقرير الأعطال');
 o.b.appendChild(el('p','margin:0 0 4px;color:var(--mute,#a99fc4);font-size:12px','بيتسجّل لوحده من غير ما تفتح الشاشة.'));
 var body=el('div','');o.b.appendChild(body);
 var foot=el('div','display:flex;gap:8px;margin-top:14px');
 var cp=btn('انسخ التقرير',1),rf=btn('تحديث'),cl=btn('مسح السجل');
 foot.appendChild(cp);foot.appendChild(rf);foot.appendChild(cl);o.b.appendChild(foot);
 var current=null;
 function draw(s){
  current=report(s);body.innerHTML='';
  var d=s.d;
  body.appendChild(sec('الجهاز'));
  body.appendChild(row('الماركة',d.manu,1));
  body.appendChild(row('الموديل',d.model,1));
  body.appendChild(row('أندرويد',d.release+' · SDK '+d.sdk));
  body.appendChild(row('موفّر البطارية',d.powerSave,1));
  body.appendChild(row('WebView',d.webview));
  body.appendChild(row('الشاشة',d.w+'x'+d.h+' · @'+d.dpr));
  body.appendChild(row('الاتجاه',d.ori));
  body.appendChild(row('اللغة',d.lang));
  body.appendChild(row('الثيم',d.theme,1));
  body.appendChild(row('متصل',d.online,1));
  body.appendChild(row('نوع الاتصال',d.conn));
  body.appendChild(sec('الإصدار'));
  body.appendChild(row('versionName',d.vn));
  body.appendChild(row('versionCode',String(d.vc)));
  body.appendChild(row('نوع البناء',d.vn==='-'?'؟':(/test/i.test(d.vn)?'تجريبي':'رسمي'),1));
  body.appendChild(sec('المكتبة'));
  if(s.db&&s.db.ok){body.appendChild(row('عدد الأغاني',num(s.db.n)));body.appendChild(row('عدد المجلدات',num(s.db.folders)));
   body.appendChild(row('إجمالي المدة (ساعة)',dur2sec(s.db.dur)));}
  else if(F.lib)body.appendChild(row('عدد الأغاني',num(F.lib.songs)));
  if(F.lib)body.appendChild(row('رسم المكتبة',F.lib.ms+' ms'));
  body.appendChild(sec('الأوقات'));
  if(F.lastOpen)body.appendChild(row('بدء التطبيق لحد المكتبة',F.lastOpen.ms+' ms'));
  var ks=[];for(var k in F.ops){if(Object.prototype.hasOwnProperty.call(F.ops,k))ks.push([k,F.ops[k]]);}
  ks.sort(function(a,b){return b[1].max-a[1].max;});
  if(ks.length)body.appendChild(legend('أبطأ / آخر / عدد المرات — بالمللي ثانية'));
  for(var i=0;i<ks.length;i++)body.appendChild(row(ks[i][0],ks[i][1].max+' / '+ks[i][1].last+' / '+ks[i][1].n+'×'));
  if(F.lt&&F.lt.length){body.appendChild(sec('مهام طويلة'));for(var q=0;q<F.lt.length;q++)body.appendChild(row(F.lt[q].t,F.lt[q].ms+' ms'));}
  body.appendChild(sec('الأخطاء'));
  body.appendChild(row('آخر خطأ',F.lastErr?(F.lastErr.m+(F.lastErr.s?(' @'+F.lastErr.s):'')):'مفيش',1));
  if(F.lastErr)body.appendChild(row('وقت آخر خطأ',F.lastErr.t+' · '+F.lastErr.c));
  if(F.lastErr&&F.lastErr.st)body.appendChild(row('Stack',F.lastErr.st,1));
  var es=F.errs||[];
  if(es.length)body.appendChild(legend('آخر '+es.length+' خطأ بالترتيب'));
  for(var j=Math.max(0,es.length-14);j<es.length;j++){var e=es[j];body.appendChild(row(e.t+' · '+e.c,e.m+(e.s?(' @'+e.s):''),1));}
  if(F.net&&F.net.length){body.appendChild(sec('فشل شبكة أو وسائط'));
   for(var z=0;z<F.net.length;z++){var n=F.net[z];
    var wr=el('div','padding:5px 0;border-bottom:1px solid var(--line,#241d3a)');
    wr.appendChild(el('div','font-size:11px;color:var(--mute,#a99fc4);direction:ltr;unicode-bidi:isolate;text-align:left',n.t+' · '+n.k+' · '+(n.s||'-')+' · '+n.ms+' ms'));
    wr.appendChild(el('div','font-size:11px;direction:ltr;unicode-bidi:isolate;text-align:left;word-break:break-all',n.u));
    body.appendChild(wr);}}
  body.appendChild(sec('الذاكرة والتخزين'));
  if(s.heap)body.appendChild(row('JS heap',mb(s.heap.used)+' / '+mb(s.heap.limit)));
  if(d.devMem)body.appendChild(row('ذاكرة الجهاز',d.devMem+' GB'));
  if(s.est&&s.est.usage!=null)body.appendChild(row('تخزين التطبيق',mb(s.est.usage)+' / '+mb(s.est.quota)));
  if(d.freeB!=null)body.appendChild(row('مساحة فاضية',mb(d.freeB)+' / '+mb(d.totalB)));
  body.appendChild(sec('آخر الأحداث بالترتيب'));
  var cr=F.crumb||[];
  if(!cr.length)body.appendChild(row('-','مفيش',1));
  for(var c=Math.max(0,cr.length-20);c<cr.length;c++)body.appendChild(row(cr[c].t,cr[c].l,1));
  body.appendChild(sec('الـUser Agent'));
  body.appendChild(el('p','margin:0;font-size:11px;direction:ltr;unicode-bidi:isolate;word-break:break-all;color:var(--mute,#a99fc4)',d.ua));
  try{window.__ykFaults.lastReport=current;}catch(_){}
 }
 draw({d:dev(),db:null,est:null,heap:null});
 snap(function(s){try{draw(s);}catch(_){}});
 cp.onclick=function(){copyText(current||report({d:dev(),db:null,est:null,heap:null}),cp);};
 rf.onclick=function(){o.w.remove();faults();};
 cl.onclick=function(){F.ops={};F.errs=[];F.net=[];F.crumb=[];F.lt=[];F.lastErr=null;F.lib=null;F.lastOpen=null;A.save();o.w.remove();faults();};
}

function norm(v){return String(v||'').replace(/[\u0660-\u0669]/g,function(c){return String(c.charCodeAt(0)-0x0660);})
 .replace(/[\u06F0-\u06F9]/g,function(c){return String(c.charCodeAt(0)-0x06F0);}).replace(/[^0-9]/g,'');}
function ask(){
 var o=bg();head(o,'كلمة السر');
 o.b.appendChild(el('p','margin:0 0 10px;color:var(--mute,#a99fc4);font-size:13px','اكتب 1985 — بالأرقام العربي أو الإنجليزي.'));
 var inp=el('input','width:100%!important;box-sizing:border-box;opacity:1!important;position:static!important;font:inherit;font-size:24px;text-align:center;letter-spacing:.3em;padding:10px;border-radius:12px;border:1px solid var(--line,#3a3355)!important;background:transparent!important;color:var(--ink,#1b1330)!important;height:auto!important;min-height:52px');
 inp.type='text';inp.setAttribute('inputmode','numeric');inp.setAttribute('autocomplete','off');inp.setAttribute('dir','ltr');
 var msg=el('p','margin:8px 0 0;min-height:18px;font-size:13px;color:#ff6b6b','');
 var f=el('div','display:flex;gap:8px;margin-top:10px');
 var go=btn('دخول',1),cc=btn('إلغاء');
 function check(){var v=norm(inp.value);inp.value=v;
  if(v.length<PASS.length){msg.textContent='';return;}
  if(v===PASS){o.w.remove();A.crumb('فتح شاشة الأعطال');faults();}
  else{msg.textContent='كلمة السر غلط';inp.value='';try{inp.focus();}catch(_){}}}
 inp.addEventListener('input',check);
 inp.addEventListener('keydown',function(ev){if(ev.key==='Enter')check();});
 go.onclick=check;cc.onclick=function(){o.w.remove();};
 f.appendChild(go);f.appendChild(cc);o.b.appendChild(inp);o.b.appendChild(msg);o.b.appendChild(f);
 setTimeout(function(){try{inp.focus();}catch(_){}},60);
}

var taps=0,lastTap=0;
document.addEventListener('click',function(ev){
 var b=null;try{b=ev.target&&ev.target.closest?ev.target.closest('#t-look .credit b'):null;}catch(_){b=null;}
 if(!b)return;
 var t=Date.now();if(t-lastTap>1400)taps=0;lastTap=t;taps++;
 if(taps>=4){taps=0;ask();}
},true);
})();
"""

ENVJ = r"""        /** Device, version and storage facts for the faults screen. */
        @JavascriptInterface
        public String env() {
            String manu = "", model = "", dev = "", rel = "", vn = "";
            int sdk = 0, vc = 0;
            boolean ps = false;
            long freeB = -1, totalB = -1;
            try { if (android.os.Build.MANUFACTURER != null) manu = android.os.Build.MANUFACTURER; } catch (Throwable t) { }
            try { if (android.os.Build.MODEL != null) model = android.os.Build.MODEL; } catch (Throwable t) { }
            try { if (android.os.Build.DEVICE != null) dev = android.os.Build.DEVICE; } catch (Throwable t) { }
            try { if (android.os.Build.VERSION.RELEASE != null) rel = android.os.Build.VERSION.RELEASE; } catch (Throwable t) { }
            try { sdk = android.os.Build.VERSION.SDK_INT; } catch (Throwable t) { }
            try {
                android.os.PowerManager pm = (android.os.PowerManager) getSystemService(android.content.Context.POWER_SERVICE);
                ps = pm != null && pm.isPowerSaveMode();
            } catch (Throwable t) { }
            try {
                android.content.pm.PackageInfo pi = getPackageManager().getPackageInfo(getPackageName(), 0);
                vc = pi.versionCode;
                if (pi.versionName != null) vn = pi.versionName;
            } catch (Throwable t) { }
            try {
                android.os.StatFs st = new android.os.StatFs(getFilesDir().getAbsolutePath());
                freeB = st.getAvailableBytes();
                totalB = st.getTotalBytes();
            } catch (Throwable t) { }
            return "{\"manu\":\"" + jesc(manu) + "\",\"model\":\"" + jesc(model) + "\",\"device\":\"" + jesc(dev)
                    + "\",\"release\":\"" + jesc(rel) + "\",\"sdk\":" + sdk + ",\"powerSave\":" + ps
                    + ",\"vc\":" + vc + ",\"vn\":\"" + jesc(vn) + "\",\"freeBytes\":" + freeB
                    + ",\"totalBytes\":" + totalB + "}";
        }

        private String jesc(String s) {
            if (s == null) return "";
            return s.replace("\\", "\\\\").replace("\"", "\\\"");
        }

"""

NAME_RULE_OLD = 'li .n small{display:block;overflow:hidden;text-overflow:ellipsis;white-space:nowrap}'
NAME_RULE_NEW = 'li .n small{display:block;overflow:hidden;text-overflow:clip;white-space:nowrap}'

LIBCSS = ('<style id="yk-libfix-css">'
          ':root{--yk-rowgap:12px}'
          # no dots anywhere in the library and the queue
          'html body #t-lib#t-lib#t-lib #list#list#list li>.n>b{text-overflow:clip!important}'
          'html body #pllist#pllist .fc{text-overflow:clip!important}'
          'html body #ql#ql li>.n>b{text-overflow:clip!important}'
          # one value for the gap between a name and the row controls
          'html body #t-lib#t-lib#t-lib #list#list#list li>.n{padding-inline-end:var(--yk-rowgap)!important}'
          'html body #ql#ql li>.n{padding-inline-end:var(--yk-rowgap)!important}'
          # the handle bar covers the rows that scroll under it
          'html body #t-lib#t-lib #yk-lhandle{z-index:41!important;background-color:var(--card)!important}'
          '</style>')

APPVERSION_ANCHOR = """        @JavascriptInterface
        public String appVersion() {
            try {
                String v = getPackageManager().getPackageInfo(getPackageName(), 0).versionName;
                return v == null ? "" : v;
            } catch (Exception e) {
                return "";
            }
        }
"""


def patch_html(html):
    t = io.open(html, encoding='utf-8').read()
    if 'yk-faults-js0' not in t:
        i = t.find('<head>')
        if i < 0:
            sys.exit('faults: <head> not found')
        t = t[:i + 6] + '<script id="yk-faults-js0">' + JS0 + '</script>' + t[i + 6:]
        j = t.rfind('</body>')
        if j < 0:
            sys.exit('faults: </body> not found')
        t = t[:j] + '<script id="yk-faults-js1">' + JS1 + '</script>' + t[j:]
        print('faults: recorder and screen injected')
    else:
        print('faults: recorder already injected')
    if 'yk-libfix-css' not in t:
        n = t.count(NAME_RULE_OLD)
        if n != 1:
            sys.exit('libfix: the artist-line rule was found %d times, expected 1' % n)
        t = t.replace(NAME_RULE_OLD, NAME_RULE_NEW)
        k = t.find('</head>')
        if k < 0:
            sys.exit('libfix: </head> not found')
        t = t[:k] + LIBCSS + t[k:]
        print('libfix: dots removed, handle bar raised above the list card')
    else:
        print('libfix: already applied')
    if t.count('id="yk-faults-js0"') != 1 or t.count('id="yk-faults-js1"') != 1 or t.count('id="yk-libfix-css"') != 1:
        sys.exit('faults: injection markers are not unique')
    io.open(html, 'w', encoding='utf-8', newline='').write(t)
    print('faults: index.html now %d bytes' % len(t))


def patch_java(html):
    root = html
    for _ in range(6):
        root = os.path.dirname(root)
    p = os.path.join(root, 'app/src/main/java/com/YouSaKinG/app/MainActivity.java')
    if not os.path.exists(p):
        sys.exit('faultsenv: MainActivity.java not found at %s' % p)
    t = io.open(p, encoding='utf-8').read()
    if 'public String env()' in t:
        print('faultsenv: already applied')
        return
    n = t.count(APPVERSION_ANCHOR)
    if n != 1:
        sys.exit('faultsenv: appVersion anchor found %d times, expected 1' % n)
    t = t.replace(APPVERSION_ANCHOR, APPVERSION_ANCHOR + '\n' + ENVJ)
    io.open(p, 'w', encoding='utf-8', newline='').write(t)
    print('faultsenv: env() added to the Bridge')


if __name__ == '__main__':
    if len(sys.argv) < 2:
        sys.exit('usage: faults_apply.py <index.html>')
    patch_html(sys.argv[1])
    patch_java(sys.argv[1])
