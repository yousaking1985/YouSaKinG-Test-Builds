#!/usr/bin/env python3
"""b700: the freeze, the albumaty reasons, the DNS fallback and the faults password.

1. the proxy never blocks the thread the JS bridge shares: an albumaty page is fetched
   on its own thread and streamed back through a pipe, so the intercept returns at once.
   That was the freeze: a DNS lookup with no timeout held the thread for 132 seconds and
   every YK.* call queued behind it.
2. every other proxied request gets a two second DNS cap instead of an unbounded lookup
3. when the phone's DNS cannot resolve a host, the albumaty path asks three DoH endpoints
   for the address and then fetches the page from that address with the real Host header
4. the failure line names the reason: e.name (TypeError / AbortError), net:UnknownHost,
   timeout, SSL, connect, or HTTP <code>, plus the first 60 characters of the message
5. every attempt is written to the faults breadcrumb with the host, the result, the
   failure type and how long it took
6. the page stops calling the bridge from timers: the battery was read every 4 seconds,
   the background prompt every 2.5 and the sleep timer every 2
7. the faults screen keeps no password in the page: a PBKDF2 fingerprint instead of the
   text, no hint that prints it, a masked field, and five wrong tries lock it for a minute
8. nothing else is touched: the five fixes b698 shipped stay exactly as they were
"""
import hashlib
import io
import os
import re
import sys

ROOT = sys.argv[1] if len(sys.argv) > 1 else 'src/app/src/main/assets/www'
IDX = os.path.join(ROOT, 'index.html')
YK = os.path.join(ROOT, 'yk57.js')
JAVA = os.path.normpath(os.path.join(ROOT, '..', '..', 'java', 'com', 'YouSaKinG', 'app', 'MainActivity.java'))

done = []
s = io.open(IDX, encoding='utf-8').read()

# ---------------------------------------------------------------- albumaty JS
OLD_GET = """async function albGet(u,ms){ const c=new AbortController(),t=setTimeout(()=>c.abort(),ms||20000); let bad=false;
 try{ const r=await fetch(px(u),{signal:c.signal}); const txt=await r.text();
   if(!r.ok){ bad=true; albLog('HTTP '+r.status+' \u00b7 '+u.slice(0,70)+' \u00b7 '+String(txt).replace(/\\s+/g,' ').slice(0,200)); const e=new Error('http '+r.status); e.code=r.status; throw e }
   if(/just a moment|cf-challenge|challenge-platform|_cf_chl|attention required|verify you are human/i.test(txt)){ bad=true; albLog('\u062a\u062d\u062f\u064a Cloudflare \u00b7 '+u.slice(0,70)+' \u00b7 '+String(txt).replace(/\\s+/g,' ').slice(0,200)); const e=new Error('challenge'); e.code='challenge'; throw e }
   return txt; }
 catch(e){ if(!bad)albLog('\u0634\u0628\u0643\u0629 \u00b7 '+u.slice(0,70)+' \u00b7 '+String((e&&e.message)||e).slice(0,160)); throw e; }
 finally{ clearTimeout(t) } }
"""

NEW_GET = """async function albGet(u,ms){ const c=new AbortController(),t=setTimeout(()=>c.abort(),ms||9000); let bad=false;
 const t0=Date.now(),host=(function(){try{return String(u).split('/')[2]||String(u).slice(0,40)}catch(_){return String(u).slice(0,40)}})();
 try{ const r=await fetch(px(u),{signal:c.signal}); const txt=await r.text();
   if(txt.slice(0,6)==='YKERR:'){ bad=true;
     const why='net:'+txt.slice(6,26).trim();
     albLog('YKERR '+txt.slice(6,26).trim()+' \u00b7 '+host+' \u00b7 '+(Date.now()-t0)+'ms');
     const e=new Error('net'); e.code=why; e.why=why; e.detail=''; throw e }
   if(!r.ok){ bad=true;
     const hd=(r.headers&&r.headers.get)?(r.headers.get('x-yk-err')||''):'';
     const why=hd?('net:'+hd):('HTTP '+r.status);
     albLog('HTTP '+r.status+(hd?' '+hd:'')+' \u00b7 '+host+' \u00b7 '+String(txt).replace(/\\s+/g,' ').slice(0,120));
     const e=new Error('http '+r.status); e.code=r.status; e.why=why; e.detail=''; throw e }
   if(/just a moment|cf-challenge|challenge-platform|_cf_chl|attention required|verify you are human/i.test(txt)){ bad=true; albLog('\u062a\u062d\u062f\u064a Cloudflare \u00b7 '+host); const e=new Error('challenge'); e.code='challenge'; e.why='Cloudflare'; e.detail=''; throw e }
   albLog('\u062a\u0645 \u00b7 '+host+' \u00b7 '+(Date.now()-t0)+'ms');
   return txt; }
 catch(e){ if(!bad){
     const nm=(e&&e.name)?e.name:'net';
     const msg=String((e&&e.message)||'').slice(0,60);
     albLog('\u0641\u0634\u0644 \u00b7 '+host+' \u00b7 '+nm+(msg?' \u00b7 '+msg:'')+' \u00b7 '+(Date.now()-t0)+'ms');
     try{ if(!e.why)e.why=nm; if(e.code===undefined)e.code=nm; if(!e.detail)e.detail=msg }catch(_){}
   } throw e; }
 finally{ clearTimeout(t) } }
"""

if 'e.why=nm' in s:
    pass
else:
    assert s.count(OLD_GET) == 1, 'albGet anchor: %d' % s.count(OLD_GET)
    s = s.replace(OLD_GET, NEW_GET, 1)
    done.append('albGet names e.name and the message, and logs every attempt')

OLD_UI = "const c=(r&&r.code)?(' ('+r.code+')'):'';"
NEW_UI = ("const lab=(r&&(r.why||r.code))?(String(r.why||r.code)+(r.detail?(': '+String(r.detail).slice(0,60)):''))"
          ":((r&&r.message)?String(r.message).slice(0,60):'');"
          "const c=lab?(' ('+lab+')'):'';")
if OLD_UI in s:
    assert s.count(OLD_UI) == 1
    s = s.replace(OLD_UI, NEW_UI, 1)
    done.append('the failure line shows the reason and the first 60 characters of the message')

OLD_BUD = "if(n>=5)break; n++;"
if OLD_BUD in s:
    assert s.count(OLD_BUD) == 1
    s = s.replace(OLD_BUD, "if(n>=4||(Date.now()-T0)>26000)break; n++;", 1)
    OLD_VARS = "let h='',parsed={songs:[],albums:[],singers:[]},lastErr=null,n=0;const hosts="
    assert s.count(OLD_VARS) == 1
    s = s.replace(OLD_VARS, "let h='',parsed={songs:[],albums:[],singers:[]},lastErr=null,n=0,T0=Date.now();const hosts=", 1)
    done.append('at most four attempts inside a 26 second budget')

OLD_CAP = "if(window.__ykAlb.length<6)window.__ykAlb.push(String(m))"
if OLD_CAP in s:
    s = s.replace(OLD_CAP, "if(window.__ykAlb.length<14)window.__ykAlb.push(String(m))", 1)
    done.append('keep the last 14 attempts')

# ------------------------------------------------------- no bridge call on a timer
OLD_PULL = "function pull(){if(window.__ykScrolling)return;try{if(window.YK&&YK.radioSleepLeft){"
NEW_PULL = ("function pull(){if(window.__ykScrolling)return;"
            "if(!window.__ykRadioOn&&left<=0&&sheet.hidden)return;"
            "try{if(window.YK&&YK.radioSleepLeft){")
if OLD_PULL in s:
    assert s.count(OLD_PULL) == 1
    s = s.replace(OLD_PULL, NEW_PULL, 1)
    done.append('the sleep timer asks the bridge only while it is running or open')

# --------------------------------------------------------------- faults password
_m = re.search(r"var F=A\.F,PASS='([^']*)';", s)
if 'PASSH=' in s:
    pass
else:
    assert _m, 'the faults password constant was not found'
    _pw = _m.group(1)
    _SALT = 'yk-faults-salt-2026'
    _ITER = 150000
    _hex = hashlib.pbkdf2_hmac('sha256', _pw.encode('utf-8'), _SALT.encode('utf-8'), _ITER, 32).hex()
    del _pw
    _head = ("var F=A.F,PASSH='%s',PSALT='%s',PITER=%d;\n"
             "function phex(a){var u=new Uint8Array(a),h='';for(var i=0;i<u.length;i++){h+=('0'+u[i].toString(16)).slice(-2)}return h}\n"
             "function plock(){try{return Math.max(0,Number(localStorage.getItem('yk-faults-lock')||0)-Date.now())}catch(_){return 0}}\n"
             "async function pcheck(v){var e2=new TextEncoder();\n"
             " var k=await crypto.subtle.importKey('raw',e2.encode(v),'PBKDF2',false,['deriveBits']);\n"
             " var b=await crypto.subtle.deriveBits({name:'PBKDF2',salt:e2.encode(PSALT),iterations:PITER,hash:'SHA-256'},k,256);\n"
             " return phex(b)}" % (_hex, _SALT, _ITER))
    s = s.replace(_m.group(0), _head, 1)
    del _hex
    done.append('the faults password is a PBKDF2 fingerprint, not text')

_a0 = s.index('function ask(){')
_a1 = s.index('var inp=el(', _a0)
_OLD_TITLE = "var o=bg();head(o,'\u0643\u0644\u0645\u0629 \u0627\u0644\u0633\u0631');"
_NEW_TITLE = ("var o=bg();head(o,(document.documentElement.lang==='en')?'Enter password'"
              ":'\u0625\u062f\u062e\u0644 \u0643\u0644\u0645\u0629 \u0627\u0644\u0633\u0631');")
_seg = s[_a0:_a1]
if _OLD_TITLE in _seg:
    _seg = _seg.replace(_OLD_TITLE, _NEW_TITLE, 1)
    done.append('the dialog title reads Enter password / \u0625\u062f\u062e\u0644 \u0643\u0644\u0645\u0629 \u0627\u0644\u0633\u0631')
_h = re.search(r"o\.b\.appendChild\(el\('p','[^']*','[^']*'\)\);", _seg)
if _h:
    _seg = _seg[:_h.start()] + _seg[_h.end():]
    done.append('the hint line under the title is gone')
s = s[:_a0] + _seg + s[_a1:]

if "inp.type='text';inp.setAttribute('inputmode','numeric')" in s:
    s = s.replace("inp.type='text';inp.setAttribute('inputmode','numeric')",
                  "inp.type='password';inp.setAttribute('inputmode','numeric')", 1)
    done.append('the field is a password field')

OLD_CHECK_START = 'function check(){var v=norm(inp.value);inp.value=v;'
NEW_CHECK = """async function check(){var v=norm(inp.value);inp.value=v;
  var lk=plock();
  if(lk>0){msg.textContent=(document.documentElement.lang==='en')?'Locked, try again in '+Math.ceil(lk/1000)+'s':'\u0645\u0642\u0641\u0648\u0644\u060c \u062c\u0631\u0651\u0628 \u0628\u0639\u062f '+Math.ceil(lk/1000)+' \u062b\u0627\u0646\u064a\u0629';return}
  if(!v){msg.textContent='';return}
  var h='';try{h=await pcheck(v)}catch(_){h=''}
  if(h&&h===PASSH){try{localStorage.setItem('yk-faults-bad','0')}catch(_){}o.w.remove();A.crumb('\u0641\u062a\u062d \u0634\u0627\u0634\u0629 \u0627\u0644\u0623\u0639\u0637\u0627\u0644');faults();return}
  var bad=1;try{bad=Number(localStorage.getItem('yk-faults-bad')||0)+1;localStorage.setItem('yk-faults-bad',String(bad))}catch(_){}
  A.crumb('\u0645\u062d\u0627\u0648\u0644\u0629 \u0643\u0644\u0645\u0629 \u0633\u0631 \u0641\u0627\u0634\u0644\u0629 ('+bad+')');
  if(bad>=5){try{localStorage.setItem('yk-faults-bad','0');localStorage.setItem('yk-faults-lock',String(Date.now()+60000))}catch(_){}
    msg.textContent=(document.documentElement.lang==='en')?'Too many tries - locked for a minute':'\u0645\u062d\u0627\u0648\u0644\u0627\u062a \u0643\u062a\u064a\u0631 \u2014 \u0627\u0644\u0634\u0627\u0634\u0629 \u0645\u0642\u0641\u0648\u0644\u0629 \u062f\u0642\u064a\u0642\u0629';}
  else msg.textContent=(document.documentElement.lang==='en')?'Wrong password':'\u0643\u0644\u0645\u0629 \u0627\u0644\u0633\u0631 \u063a\u0644\u0637';
  inp.value='';try{inp.focus();}catch(_){}}"""
if OLD_CHECK_START in s and "inp.addEventListener('input',check);" in s:
    _i = s.index(OLD_CHECK_START)
    _j = s.index("inp.addEventListener('input',check);", _i)
    s = (s[: _i] + NEW_CHECK + "\n inp.addEventListener('input',function(){msg.textContent='';});"
         + s[_j + len("inp.addEventListener('input',check);"):])
    done.append('five wrong tries lock the screen for a minute, logged without the value')

io.open(IDX, 'w', encoding='utf-8', newline='').write(s)

k = io.open(YK, encoding='utf-8').read()
OLD_ST = "setInterval(st,4000);st()"
NEW_ST = ("st();document.addEventListener('visibilitychange',function(){if(!document.hidden)st()});"
          "setTimeout(st,8000)")
if OLD_ST in k:
    assert k.count(OLD_ST) == 1, 'st interval anchor: %d' % k.count(OLD_ST)
    k = k.replace(OLD_ST, NEW_ST, 1)
    done.append('the battery state is read on open and on resume, not every 4 seconds')

OLD_TICK = "setInterval(tick,2500);setTimeout(tick,1500)"
if OLD_TICK in k:
    assert k.count(OLD_TICK) == 1, 'tick interval anchor: %d' % k.count(OLD_TICK)
    k = k.replace(OLD_TICK, "setInterval(tick,30000);setTimeout(tick,1500)", 1)
    done.append('the background-permission prompt checks every 30 seconds instead of 2.5')

io.open(YK, 'w', encoding='utf-8', newline='').write(k)

# ------------------------------------------------------------------------ native
j = io.open(JAVA, encoding='utf-8').read()

A_MAP = '    private static final java.util.HashMap<String, String> ykCookies = new java.util.HashMap<String, String>();'
HELPERS = '''    private static final java.util.HashMap<String, String> ykCookies = new java.util.HashMap<String, String>();
    private static final java.util.HashMap<String, String> ykDoh = new java.util.HashMap<String, String>();

    /** The failure in one word, so the page can show it instead of guessing. */
    private static String ykErrName(Exception e) {
        if (e instanceof java.net.UnknownHostException) {
            return "UnknownHost";
        }
        if (e instanceof java.net.SocketTimeoutException) {
            return "timeout";
        }
        if (e instanceof javax.net.ssl.SSLException) {
            return "SSL";
        }
        if (e instanceof java.net.ConnectException) {
            return "connect";
        }
        if (e instanceof java.io.IOException) {
            return "IO";
        }
        return e.getClass().getSimpleName();
    }

    /** getByName with a hard cap: a blackholed resolver can never hold a thread. */
    private static java.net.InetAddress ykBoundedLookup(final String host, int ms) {
        java.util.concurrent.FutureTask<java.net.InetAddress> task =
                new java.util.concurrent.FutureTask<java.net.InetAddress>(
                        new java.util.concurrent.Callable<java.net.InetAddress>() {
                            public java.net.InetAddress call() throws Exception {
                                return java.net.InetAddress.getByName(host);
                            }
                        });
        Thread th = new Thread(task, "yk-dns");
        th.setDaemon(true);
        th.start();
        try {
            return task.get(ms, java.util.concurrent.TimeUnit.MILLISECONDS);
        } catch (Exception e) {
            task.cancel(true);
            return null;
        }
    }

    /** The phone's own DNS first; three DoH endpoints only when it fails. */
    private static String ykResolve(String host) {
        java.net.InetAddress a = ykBoundedLookup(host, 4000);
        if (a != null && !a.isLoopbackAddress()) {
            return a.getHostAddress();
        }
        String cached = ykDoh.get(host);
        if (cached != null) {
            return cached;
        }
        String[] eps = {"https://cloudflare-dns.com/dns-query", "https://1.1.1.1/dns-query",
                "https://8.8.8.8/resolve"};
        for (int i = 0; i < eps.length; i++) {
            try {
                java.net.URL u = new java.net.URL(eps[i] + "?name="
                        + java.net.URLEncoder.encode(host, "UTF-8") + "&type=A");
                java.net.HttpURLConnection c = (java.net.HttpURLConnection) u.openConnection();
                c.setConnectTimeout(6000);
                c.setReadTimeout(8000);
                c.setRequestProperty("Accept", "application/dns-json");
                int code = c.getResponseCode();
                if (code != 200) {
                    c.disconnect();
                    continue;
                }
                java.io.InputStream in = c.getInputStream();
                java.io.ByteArrayOutputStream bo = new java.io.ByteArrayOutputStream();
                byte[] b = new byte[4096];
                int n;
                while ((n = in.read(b)) > 0 && bo.size() < 65536) {
                    bo.write(b, 0, n);
                }
                in.close();
                c.disconnect();
                org.json.JSONArray arr = new org.json.JSONObject(new String(bo.toByteArray(), "UTF-8"))
                        .optJSONArray("Answer");
                for (int k2 = 0; arr != null && k2 < arr.length(); k2++) {
                    org.json.JSONObject a2 = arr.optJSONObject(k2);
                    if (a2 == null || a2.optInt("type") != 1) {
                        continue;
                    }
                    String d = a2.optString("data", "");
                    if (d.matches("[0-9]{1,3}(\\\\.[0-9]{1,3}){3}")) {
                        ykDoh.put(host, d);
                        return d;
                    }
                }
            } catch (Exception ignored) {
            }
        }
        return null;
    }

    private static byte[] ykReadAll(java.io.InputStream in) throws java.io.IOException {
        java.io.ByteArrayOutputStream bo = new java.io.ByteArrayOutputStream();
        byte[] b = new byte[8192];
        int n;
        while ((n = in.read(b)) > 0 && bo.size() < 4000000) {
            bo.write(b, 0, n);
        }
        in.close();
        return bo.toByteArray();
    }

    /** A page from the phone's own resolver, with the browser headers albumaty wants. */
    private static byte[] ykHttpGet(String url, String range) throws Exception {
        java.net.HttpURLConnection c = (java.net.HttpURLConnection) new java.net.URL(url).openConnection();
        c.setInstanceFollowRedirects(true);
        c.setConnectTimeout(6000);
        c.setReadTimeout(12000);
        c.setRequestProperty("User-Agent", "Mozilla/5.0 (Linux; Android 13; SM-G991B) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Mobile Safari/537.36");
        c.setRequestProperty("Accept", "text/html,application/xhtml+xml,application/xml;q=0.9,image/avif,image/webp,*/*;q=0.8");
        c.setRequestProperty("Accept-Language", "ar,en-US;q=0.9,en;q=0.8");
        c.setRequestProperty("Upgrade-Insecure-Requests", "1");
        c.setRequestProperty("Referer", "https://www.albumaty.com/");
        c.setRequestProperty("sec-ch-ua-mobile", "?1");
        c.setRequestProperty("sec-ch-ua-platform", "\\"Android\\"");
        c.setRequestProperty("Sec-Fetch-Dest", "document");
        c.setRequestProperty("Sec-Fetch-Mode", "navigate");
        c.setRequestProperty("Sec-Fetch-Site", "same-origin");
        if (range != null) {
            c.setRequestProperty("Range", range);
        }
        String host = new java.net.URL(url).getHost();
        String jar = ykCookies.get(host);
        if (jar != null) {
            c.setRequestProperty("Cookie", jar);
        }
        int code = c.getResponseCode();
        java.util.List<String> sc = c.getHeaderFields().get("Set-Cookie");
        if (sc != null && !sc.isEmpty()) {
            StringBuilder sb = new StringBuilder();
            for (int i = 0; i < sc.size(); i++) {
                String one = sc.get(i);
                int semi = one.indexOf(';');
                sb.append(semi > 0 ? one.substring(0, semi) : one).append("; ");
            }
            ykCookies.put(host, sb.toString());
        }
        if (code >= 400) {
            c.disconnect();
            java.net.ConnectException ce = new java.net.ConnectException("http " + code);
            throw ce;
        }
        byte[] body = ykReadAll(c.getInputStream());
        c.disconnect();
        return body;
    }

    /** Plain HTTP/1.1 GET to a fixed address with the real host in the Host header. */
    private static byte[] ykHttpGetIp(String ip, Uri u) {
        java.net.Socket sock = null;
        try {
            String path = u.getEncodedPath();
            if (path == null || path.length() == 0) {
                path = "/";
            }
            String q = u.getEncodedQuery();
            if (q != null && q.length() > 0) {
                path = path + "?" + q;
            }
            sock = new java.net.Socket();
            sock.connect(new java.net.InetSocketAddress(ip, 80), 6000);
            sock.setSoTimeout(12000);
            String req = "GET " + path + " HTTP/1.1\\r\\n"
                    + "Host: " + u.getHost() + "\\r\\n"
                    + "User-Agent: Mozilla/5.0 (Linux; Android 13; SM-G991B) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Mobile Safari/537.36\\r\\n"
                    + "Accept: text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8\\r\\n"
                    + "Accept-Language: ar,en-US;q=0.9,en;q=0.8\\r\\n"
                    + "Connection: close\\r\\n\\r\\n";
            java.io.OutputStream os = sock.getOutputStream();
            os.write(req.getBytes("UTF-8"));
            os.flush();
            String all = new String(ykReadAll(sock.getInputStream()), "ISO-8859-1");
            int split = all.indexOf("\\r\\n\\r\\n");
            if (split < 0) {
                return null;
            }
            String head = all.substring(0, split).toLowerCase();
            String body = all.substring(split + 4);
            if (head.indexOf(" 200") < 0) {
                return null;
            }
            if (head.indexOf("transfer-encoding: chunked") >= 0) {
                StringBuilder out = new StringBuilder();
                int i = 0;
                while (i < body.length()) {
                    int nl = body.indexOf("\\r\\n", i);
                    if (nl < 0) {
                        break;
                    }
                    int len;
                    try {
                        len = Integer.parseInt(body.substring(i, nl).trim(), 16);
                    } catch (Exception e) {
                        break;
                    }
                    if (len <= 0) {
                        break;
                    }
                    int from = nl + 2;
                    int to = Math.min(body.length(), from + len);
                    out.append(body, from, to);
                    i = to + 2;
                }
                body = out.toString();
            }
            return body.getBytes("ISO-8859-1");
        } catch (Exception ignored) {
            return null;
        } finally {
            try {
                if (sock != null) {
                    sock.close();
                }
            } catch (Exception ignored) {
            }
        }
    }

    /** One albumaty page on its own thread; the pipe is what the page reads. */
    private static void ykAlbFetch(Uri u, String cur, String range, java.io.OutputStream out) {
        byte[] body = null;
        String err = null;
        try {
            java.net.InetAddress ia = ykBoundedLookup(u.getHost(), 4000);
            if (ia != null && !ia.isLoopbackAddress() && !ia.isAnyLocalAddress()
                    && !ia.isSiteLocalAddress() && !ia.isLinkLocalAddress()) {
                body = ykHttpGet(cur, range);
            } else {
                String ip = ykResolve(u.getHost());
                if (ip == null) {
                    err = "UnknownHost";
                } else {
                    body = ykHttpGetIp(ip, u);
                    if (body == null) {
                        err = "DoH-fail";
                    }
                }
            }
        } catch (Exception e) {
            err = ykErrName(e);
        }
        try {
            if (body == null) {
                out.write(("YKERR:" + (err == null ? "empty" : err)).getBytes("UTF-8"));
            } else {
                out.write(body);
            }
        } catch (Exception ignored) {
        } finally {
            try {
                out.close();
            } catch (Exception ignored) {
            }
        }
    }
'''

A_DNS = '''                java.net.InetAddress ia = java.net.InetAddress.getByName(u.getHost());
                if (ia.isLoopbackAddress() || ia.isAnyLocalAddress()
                        || ia.isSiteLocalAddress() || ia.isLinkLocalAddress()) {
                    return proxyError(403, "Blocked");
                }
                c = (java.net.HttpURLConnection) new java.net.URL(cur).openConnection();'''

N_DNS = '''                boolean albHtml = u.getHost() != null && u.getHost().endsWith("albumaty.com")
                        && (u.getPath() == null || !u.getPath().endsWith(".mp3"));
                if (albHtml) {
                    java.io.PipedInputStream pin;
                    java.io.PipedOutputStream pout;
                    try {
                        pin = new java.io.PipedInputStream(65536);
                        pout = new java.io.PipedOutputStream(pin);
                    } catch (Exception pe) {
                        return proxyError(502, "Proxy error", "pipe");
                    }
                    final Uri fu = u;
                    final String fc = cur;
                    final String fr = range;
                    final java.io.OutputStream fo = pout;
                    Thread th = new Thread(new Runnable() {
                        public void run() {
                            ykAlbFetch(fu, fc, fr, fo);
                        }
                    }, "yk-alb");
                    th.setDaemon(true);
                    th.start();
                    Map<String, String> ah = new HashMap<String, String>();
                    ah.put("Access-Control-Allow-Origin", "*");
                    ah.put("X-YK-Async", "1");
                    ah.put("Cache-Control", "no-store");
                    return new WebResourceResponse("text/html", "utf-8", 200, "OK", ah, pin);
                }
                java.net.InetAddress ia = ykBoundedLookup(u.getHost(), 2000);
                if (ia == null) {
                    return proxyError(502, "Proxy error", "UnknownHost");
                }
                if (ia.isLoopbackAddress() || ia.isAnyLocalAddress()
                        || ia.isSiteLocalAddress() || ia.isLinkLocalAddress()) {
                    return proxyError(403, "Blocked");
                }
                c = (java.net.HttpURLConnection) new java.net.URL(cur).openConnection();'''

A_CATCH = '''        } catch (Exception e) {
            if (c != null) {
                c.disconnect();
            }
            return proxyError(502, "Proxy error");
        }'''

N_CATCH = '''        } catch (Exception e) {
            if (c != null) {
                c.disconnect();
            }
            String en = ykErrName(e);
            MainActivity.dlog(MainActivity.this, "proxy: " + en + " " + e.getMessage());
            return proxyError(502, "Proxy error", en);
        }'''

A_ERR = '''    private WebResourceResponse proxyError(int code, String msg) {
        Map<String, String> h = new HashMap<String, String>();
        h.put("Access-Control-Allow-Origin", "*");
        return new WebResourceResponse("text/plain", "utf-8", code, msg, h,
                new ByteArrayInputStream(msg.getBytes()));
    }'''

N_ERR = '''    private WebResourceResponse proxyError(int code, String msg) {
        return proxyError(code, msg, null);
    }

    private WebResourceResponse proxyError(int code, String msg, String err) {
        Map<String, String> h = new HashMap<String, String>();
        h.put("Access-Control-Allow-Origin", "*");
        if (err != null) {
            h.put("X-YK-Err", err);
        }
        return new WebResourceResponse("text/plain", "utf-8", code, msg, h,
                new ByteArrayInputStream(msg.getBytes()));
    }'''

if 'ykAlbFetch(' in j:
    pass
else:
    assert j.count(A_MAP) == 1, 'cookies map anchor: %d' % j.count(A_MAP)
    j = j.replace(A_MAP, HELPERS, 1)
    assert j.count(A_DNS) == 1, 'dns anchor: %d' % j.count(A_DNS)
    j = j.replace(A_DNS, N_DNS, 1)
    assert j.count(A_CATCH) == 1, 'catch anchor: %d' % j.count(A_CATCH)
    j = j.replace(A_CATCH, N_CATCH, 1)
    assert j.count(A_ERR) == 1, 'proxyError anchor: %d' % j.count(A_ERR)
    j = j.replace(A_ERR, N_ERR, 1)
    done.append('albumaty pages are fetched off the bridge thread; DNS is capped for the rest')

io.open(JAVA, 'w', encoding='utf-8', newline='').write(j)

for need in ('const t0=Date.now(),host=', 'e.why=nm', 'e.code=nm', "txt.slice(0,6)==='YKERR:'",
             'String(r.why||r.code)+(r.detail?', 'const c=lab?', 'n>=4||(Date.now()-T0)>26000',
             'if(!window.__ykRadioOn&&left<=0&&sheet.hidden)return;', 'PASSH=', 'function pcheck(',
             "inp.type='password'", 'yk-faults-lock', 'Enter password',
             '\u0625\u062f\u062e\u0644 \u0643\u0644\u0645\u0629 \u0627\u0644\u0633\u0631'):
    assert need in s, 'missing after patch: ' + need
k2 = io.open(YK, encoding='utf-8').read()
for need in ("document.addEventListener('visibilitychange',function(){if(!document.hidden)st()})",
             'setInterval(tick,30000)'):
    assert need in k2, 'missing in yk57.js: ' + need
for need in ('ykResolve(', 'ykHttpGetIp(', 'ykHttpGet(', 'ykAlbFetch(', 'X-YK-Err',
             'ykErrName(', 'ykDoh', 'ykBoundedLookup('):
    assert need in j, 'missing after patch: ' + need

print('b700: ' + (', '.join(done) if done else 'nothing new (already applied)'))
print('b700 ok: index.html %d bytes, yk57.js %d bytes, MainActivity.java %d bytes'
      % (len(s.encode('utf-8')), len(k2.encode('utf-8')), len(j.encode('utf-8'))))
