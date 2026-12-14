#!/usr/bin/env python3
# b722 part 4 of 4: four core fixes on top of 5.4.7 (index.html)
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
    # ---------- 4a. dur:0 on both import records ----------
    s = rep(s,
            "cover:t.cover||null,blob:f,added:Date.now()};",
            "cover:t.cover||null,blob:f,dur:0,added:Date.now()};",
            'import record 1')
    s = rep(s,
            "cover:t.cover||null,blob:null,uri:it.uri,size:it.size,mime:it.mime,added:Date.now()};",
            "cover:t.cover||null,blob:null,uri:it.uri,size:it.size,mime:it.mime,dur:0,added:Date.now()};",
            'import record 2')
    log.append('4a import: dur:0 on both library record shapes')

    # ---------- 4b. dbStats: count known durations ----------
    s = rep(s, "var out={n:0,dur:0,folders:0,ok:false};",
               "var out={n:0,dur:0,durN:0,folders:0,ok:false};", 'dbStats init')
    s = rep(s, "if(typeof v.dur==='number'&&isFinite(v.dur))out.dur+=v.dur;",
               "if(typeof v.dur==='number'&&isFinite(v.dur)&&v.dur>0){out.dur+=v.dur;out.durN++;}", 'dbStats sum')
    log.append('4b dbStats: durN counts songs with a known duration')

    # ---------- 4c. honest labels ----------
    s = rep(s,
            "L.push('عدد الأغاني: '+num(s.db.n)+' · عدد المجلدات: '+num(s.db.folders)+' · إجمالي المدة: '+dur2sec(s.db.dur)+' ساعة');",
            "L.push('عدد الأغاني: '+num(s.db.n)+' · عدد المجلدات: '+num(s.db.folders)+' · إجمالي المدة: '+dur2sec(s.db.dur)+' (س:د، '+num(s.db.durN||0)+' من '+num(s.db.n)+' أغنية مدتها معروفة)');",
            'report label')
    s = rep(s,
            "body.appendChild(row('إجمالي المدة (ساعة)',dur2sec(s.db.dur)));",
            "body.appendChild(row('إجمالي المدة (س:د)',dur2sec(s.db.dur)+' — '+num(s.db.durN||0)+' من '+num(s.db.n)));",
            'ui label')
    log.append('4c diag: total duration labelled with how many songs it covers')

    # ---------- 4d. fill dur from loadedmetadata ----------
    old = ("  [A0,A1].forEach(e=>{\n"
           "    ['play','playing','pause','loadedmetadata'].forEach(ev=>e.addEventListener(ev,()=>{if(e===a){st2();pos()}}));\n"
           "  });\n")
    new = ("  function ykDurSave(){\n"
           "    try{\n"
           "      const s=q[qi];if(!s||s.online||s.id==null)return;\n"
           "      const d=a.duration;if(!(d>0)||!isFinite(d))return;\n"
           "      const r=Math.round(d);if(s.dur&&Math.abs(s.dur-r)<2)return;\n"
           "      s.dur=r;try{dbop('put',s,1)}catch(_){}\n"
           "    }catch(_){}\n"
           "  }\n"
           "  [A0,A1].forEach(e=>{\n"
           "    ['play','playing','pause','loadedmetadata'].forEach(ev=>e.addEventListener(ev,()=>{if(e===a){st2();pos();if(ev==='loadedmetadata')ykDurSave()}}));\n"
           "  });\n")
    s = rep(s, old, new, 'dur capture')
    log.append('4d playback: loadedmetadata stores the real duration on the library record')

    io.open(IDX, 'w', encoding='utf-8').write(s)
_run()
print('b722 part 4 applied')
