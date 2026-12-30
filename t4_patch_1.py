import io, sys

ROOT = sys.argv[1] if len(sys.argv) > 1 else 'src/app/src/main/assets/www'
p = ROOT + '/index.html'
h = io.open(p, encoding='utf-8', newline='').read()


def once(old, new, tag):
    global h
    n = h.count(old)
    if n != 1:
        raise SystemExit('anchor %s found %d times' % (tag, n))
    h = h.replace(old, new, 1)


# ---------------------------------------------------------------- contrast engine
once("var MODESET=['','light','dark','black'];",
     "var MODESET=['','light','dark','black','petrol'];", 'modeset')
once("var SURF={light:'#ffffff',dark:'#201b3f',black:'#0b0b10'};",
     "var SURF={light:'#ffffff',dark:'#201b3f',black:'#0b0b10',petrol:'#0E212F'};", 'surf')

# ---------------------------------------------------------------- first frame
BOOT = ('<script id="yk-metal-boot">(function(){try{var t=JSON.parse(localStorage.getItem(\'yk-th\')||\'{}\');'
        'var c=String(t.c||\'\').toLowerCase();if(c===\'#cdad6a\')document.documentElement.setAttribute(\'data-metal\',\'gold\')}'
        'catch(_){}})();</script>')
once("var en=(lg==='en');d.lang=en?'en':'ar';d.dir=en?'ltr':'rtl';try{if(window.YK&&YK.setUiLang)YK.setUiLang(en?'en':'ar')}catch(_){}\n}catch(e){}})();</script>",
     "var en=(lg==='en');d.lang=en?'en':'ar';d.dir=en?'ltr':'rtl';try{if(window.YK&&YK.setUiLang)YK.setUiLang(en?'en':'ar')}catch(_){}\n}catch(e){}})();</script>" + BOOT,
     'boot')

# ---------------------------------------------------------------- the gold paint itself
# one vertical ramp, reused by fills, strokes, borders and text, so every gold surface is the same metal
GOLD_DEFS = ('<svg id="yk-gold-defs" aria-hidden="true" focusable="false" width="0" height="0" '
             'style="position:absolute;width:0;height:0;overflow:hidden"><defs>'
             '<linearGradient id="ykGoldV" x1="0" y1="0" x2="0" y2="1">'
             '<stop offset="0" stop-color="#FDE3A2"/><stop offset=".10" stop-color="#F1D594"/>'
             '<stop offset=".26" stop-color="#D6B77A"/><stop offset=".48" stop-color="#C7A568"/>'
             '<stop offset=".70" stop-color="#B08F52"/><stop offset=".88" stop-color="#8B6C31"/>'
             '<stop offset="1" stop-color="#7A5C2A"/></linearGradient>'
             '<linearGradient id="ykGoldIcon" x1="0" y1="0" x2="0" y2="1">'
             '<stop offset="0" stop-color="#FFEDBE"/><stop offset=".34" stop-color="#EBD0A0"/>'
             '<stop offset=".68" stop-color="#D3B27A"/><stop offset="1" stop-color="#9A7A3C"/></linearGradient>'
             '<linearGradient id="ykGoldEdge" x1="0" y1="0" x2="1" y2="0">'
             '<stop offset="0" stop-color="#7A5C2A"/><stop offset=".28" stop-color="#C7A568"/>'
             '<stop offset=".52" stop-color="#F1D594"/><stop offset=".74" stop-color="#C7A568"/>'
             '<stop offset="1" stop-color="#7A5C2A"/></linearGradient>'
             '</defs></svg>')
if h.count('<body') != 1:
    raise SystemExit('body tag found %d times' % h.count('<body'))
i = h.find('>', h.find('<body')) + 1
h = h[:i] + GOLD_DEFS + h[i:]

# ---------------------------------------------------------------- style
CSS = """<style id="yk-theme4">
/* logo 4 (Dec 30, 2026): a dark petrol background mode and a shiny gold accent, both taken from the icon itself.
   Petrol is its own background palette; the accent stays whatever the user picked, so the two are separate knobs.
   The gold is one vertical metal ramp (#FDE3A2 -> #F1D594 -> #C7A568 -> #7A5C2A) and it is painted on every gold
   surface: fills, icon strokes and fills, the hairline around cards, and gold text. */
:root[data-theme="petrol"]{--bg:#0E212F;--card:#14303C;--ink:#F1F6F8;--mute:#9DB3BB;--line:rgba(201,164,95,.45);--warn:#ff8f7a;color-scheme:dark;--bgimg:radial-gradient(120% 82% at 50% -6%,#1B3F4C 0%,#143039 32%,#0E212F 64%,#0B1726 84%,#0A1022 100%)}
:root[data-theme="petrol"] body,:root[data-theme="petrol"] header{background:var(--bgimg)!important;background-attachment:fixed!important}
/* the frame around every card is a metal edge, not a flat tint */
:root[data-theme="petrol"] .card{border:1px solid transparent!important;background-image:linear-gradient(180deg,#173441,#0F2531),linear-gradient(160deg,#8B6C31,#C7A568 30%,#F1D594 52%,#C7A568 72%,#7A5C2A)!important;background-origin:border-box!important;background-clip:padding-box,border-box!important;box-shadow:inset 0 1px 0 rgba(255,255,255,.10)!important}
:root[data-theme="petrol"] #hctl button{background:linear-gradient(180deg,#183A44,#0E2430)!important;border:1px solid var(--gbd,var(--gb))!important;color:var(--gb)!important}
:root[data-theme="petrol"] .tr button:not(#pp){background:transparent!important;border-color:transparent!important;color:var(--gb)!important}
:root[data-theme="petrol"] nav{background:#0A1A24!important;border-top:1px solid transparent!important;border-image:linear-gradient(90deg,#7A5C2A,#C7A568 22%,#F1D594 50%,#C7A568 78%,#7A5C2A) 1!important}
:root[data-theme="petrol"] nav button{background:transparent!important;border:0!important;box-shadow:none!important;color:#9DB3BB!important}
:root[data-theme="petrol"] nav button.on{color:var(--gb)!important;background:transparent!important}
:root[data-theme="petrol"] .card button.on{background:var(--gbfill,var(--gb))!important;color:var(--on)!important;border-color:var(--gbfill,var(--gb))!important}
/* every gray-glossy control becomes petrol-glossy: the same selector the app uses, so nothing is left gray */
:root[data-theme="petrol"] main button:not(.on):not(.selected):not(.yk-x):not(.pri):not(.dng):where(:not(.ykib,.yk-bare)):not(.pv-button):not(.play-circle):not(.fav-heart):not(.pla-play):not(.pla):not(#drv):not(#slp-open):not(#lng):not(.slp-x),:root[data-theme="petrol"] main select,:root[data-theme="petrol"] .fbox button.sec,:root[data-theme="petrol"] .fbox button.mi,:root[data-theme="petrol"] #pld .fbox button.sec{background:linear-gradient(180deg,rgba(255,255,255,.13) 0%,rgba(255,255,255,.04) 46%,rgba(255,255,255,0) 50%),linear-gradient(#17323E,#0E2430)!important;border:1px solid rgba(201,164,95,.42)!important;box-shadow:inset 0 1px 0 rgba(255,255,255,.10)!important}
:root[data-theme="petrol"] #so{background-image:url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 12 8'%3E%3Cpath d='M1 1.5l5 5 5-5' fill='none' stroke='%23C7A568' stroke-width='1.8' stroke-linecap='round' stroke-linejoin='round'/%3E%3C/svg%3E"),linear-gradient(180deg,rgba(255,255,255,.13) 0%,rgba(255,255,255,.04) 46%,rgba(255,255,255,0) 50%),linear-gradient(#17323E,#0E2430)!important}
:root[data-theme="petrol"] #mode{grid-template-columns:repeat(3,minmax(0,1fr))!important}
/* ---- the metal on filled surfaces: light on top, mid metal in the body, shadow at the bottom ---- */
:root[data-metal="gold"] body .big,
:root[data-metal="gold"] body #wok,
:root[data-metal="gold"] body #upd-go,
:root[data-metal="gold"] body .play-circle,
:root[data-metal="gold"] body .q-now-controls button:first-child,
:root[data-metal="gold"] body .frow button,
:root[data-metal="gold"] body #plhead button.pri,
:root[data-metal="gold"] body .slp-box button.on,
:root[data-metal="gold"] body #upd-bar i,
:root[data-metal="gold"] body .yk-chart i,
:root[data-metal="gold"] body .radio-tabs .selected,
:root[data-metal="gold"] body li button.pla-play{background-image:linear-gradient(180deg,rgba(255,255,255,.52) 0 5%,rgba(255,255,255,.16) 13%,rgba(255,255,255,0) 26%),linear-gradient(0deg,rgba(255,226,172,.20) 0 3%,rgba(255,226,172,0) 14%),linear-gradient(180deg,#FFEDBE 0%,#F8E2AA 9%,#E9CE96 18%,#DBBB82 34%,#CFA96F 55%,#B8975B 78%,#927139 93%,#6F5527 100%)!important;color:#241A08!important;border-color:#A48144!important}
:root[data-metal="gold"] body .tr button#pp#pp#pp#pp{background-image:linear-gradient(180deg,rgba(255,255,255,.55) 0 5%,rgba(255,255,255,.18) 13%,rgba(255,255,255,0) 26%),linear-gradient(0deg,rgba(255,226,172,.22) 0 3%,rgba(255,226,172,0) 14%),linear-gradient(180deg,#FFEDBE 0%,#F8E2AA 9%,#E9CE96 18%,#DBBB82 34%,#CFA96F 55%,#B8975B 78%,#927139 93%,#6F5527 100%)!important;background-color:#CCAA6E!important;color:#241A08!important;border-color:#A48144!important;box-shadow:0 0 22px rgba(205,173,106,.42),inset 0 1px 0 rgba(255,255,255,.35)!important}
:root[data-metal="gold"] body li button.pla-play::before{border-left-color:#241A08!important}
:root[data-metal="gold"] body li button.pla-play.is-playing::before{background:linear-gradient(90deg,#241A08 0 36%,transparent 36% 64%,#241A08 64%)!important}
/* ---- the same metal on the icons: their paths are painted by the ramp instead of one flat colour ---- */
:root[data-metal="gold"] svg [fill="currentColor"]{fill:url(#ykGoldIcon)!important}
:root[data-metal="gold"] svg [stroke="currentColor"]{stroke:url(#ykGoldIcon)!important}
:root[data-metal="gold"] svg[style*="fill:currentColor"],:root[data-metal="gold"] svg[style*="fill: currentColor"]{fill:url(#ykGoldIcon)!important}
:root[data-metal="gold"] svg[style*="stroke:currentColor"]{stroke:url(#ykGoldIcon)!important}
/* ...except inside a surface that is already solid gold: there the icon stays dark */
:root[data-metal="gold"] body #pp svg [fill="currentColor"],:root[data-metal="gold"] body #pp svg [stroke="currentColor"],
:root[data-metal="gold"] body #pp svg[style*="fill:currentColor"],
:root[data-metal="gold"] body .card button.on svg [fill="currentColor"],:root[data-metal="gold"] body .card button.on svg [stroke="currentColor"],
:root[data-metal="gold"] body .card button.on svg[style*="fill:currentColor"],
:root[data-metal="gold"] body .play-circle svg [fill="currentColor"],:root[data-metal="gold"] body .play-circle svg [stroke="currentColor"],
:root[data-metal="gold"] body .big svg [fill="currentColor"],:root[data-metal="gold"] body .big svg[style*="fill:currentColor"],
:root[data-metal="gold"] body #wok svg [fill="currentColor"],:root[data-metal="gold"] body #wok svg[style*="fill:currentColor"],
:root[data-metal="gold"] body #upd-go svg [fill="currentColor"],:root[data-metal="gold"] body #upd-go svg[style*="fill:currentColor"],
:root[data-metal="gold"] body .frow button svg [fill="currentColor"],:root[data-metal="gold"] body .frow button svg[style*="fill:currentColor"],
:root[data-metal="gold"] body #plhead button.pri svg [fill="currentColor"],:root[data-metal="gold"] body #plhead button.pri svg[style*="fill:currentColor"],
:root[data-metal="gold"] body li button.pla-play svg [fill="currentColor"],:root[data-metal="gold"] body li button.pla-play svg[style*="fill:currentColor"],
:root[data-metal="gold"] body .radio-tabs .selected svg [fill="currentColor"],:root[data-metal="gold"] body .radio-tabs .selected svg[style*="fill:currentColor"]{fill:#241A08!important;stroke:#241A08!important}
/* ---- and on the gold text: the current tab, the app name, the section titles, the now-playing line ---- */
:root[data-metal="gold"] header h1,
:root[data-metal="gold"] nav button.on,
:root[data-metal="gold"] .radio-group,
:root[data-metal="gold"] .q-library-title b,
:root[data-metal="gold"] #npl1,
:root[data-metal="gold"] #yk-now .ykw>.ykn,
:root[data-metal="gold"] #yk-now .d,
:root[data-metal="gold"] .credit b,
:root[data-metal="gold"] .slp-box b{background-image:linear-gradient(180deg,#F6DFA4 0%,#DEC086 22%,#C7A568 58%,#9A7736 100%)!important;-webkit-background-clip:text!important;background-clip:text!important;-webkit-text-fill-color:transparent!important;color:transparent!important}
</style>"""
once('#mode{grid-template-columns:repeat(5,minmax(0,1fr))!important;gap:6px!important}',
     '#mode{grid-template-columns:repeat(3,minmax(0,1fr))!important;gap:6px!important}', 'mode-cols')
once(':root[data-skin="youpro"] .card button.on{background:var(--gbfill,var(--gb))!important;color:var(--on)!important;border-color:var(--gbfill,var(--gb))!important}\n</style>',
     ':root[data-skin="youpro"] .card button.on{background:var(--gbfill,var(--gb))!important;color:var(--on)!important;border-color:var(--gbfill,var(--gb))!important}\n</style>' + CSS,
     'style')

# ---------------------------------------------------------------- controls
JS = """<script id="yk-theme4-js">(function(){
var GOLD='#CDAD6A',pb;
/* one more ready theme: the shiny gold of the crown */
THEMES.push(['دهبي لامع','goldlogo',GOLD]);
Object.assign(EN,{'دهبي لامع':'Shiny gold'});
var gb2=btn('دهبي لامع',function(){theme(GOLD,curM())});
var sw=document.createElement('i');sw.className='sw';
sw.style.background='linear-gradient(180deg,#FDE3A2,#D6B77A 30%,#C7A568 55%,#7A5C2A)';
sw.style.boxShadow='inset 0 0 0 1px rgba(0,0,0,.35)';
gb2.prepend(sw);$('thm').append(gb2);
/* one more background mode: the dark petrol of the icon */
MODES.push(['بترولي غامق','petrol']);
pb=btn('بترولي غامق',function(){theme(curC(),'petrol')});
$('mode').append(pb);
Object.assign(EN,{'بترولي غامق':'Dark petrol'});
var t1=theme;
theme=function(c,m,g){
  ls('yk-pet',m==='petrol'?1:0);
  t1(c,m,g);
  var d=document.documentElement;
  if(String(c||'').toLowerCase()===GOLD.toLowerCase())d.setAttribute('data-metal','gold');else d.removeAttribute('data-metal');
  if(m==='petrol'){[].forEach.call($('mode').children,function(x){x.classList.toggle('on',x===pb)})}else{pb.classList.remove('on')}
};
/* first launch of this Test opens on the logo-4 look, so it can be judged at once */
try{if(!ls('yk-t4def')){ls('yk-t4def',1);theme(GOLD,'petrol')}}catch(_){}
theme((ls('yk-th')||{}).c||curC(),(ls('yk-th')||{}).m||'');
})();</script>"""
once("theme((ls('yk-th')||{}).c||gbc,(ls('yk-th')||{}).m||'');\n})();\n</script>",
     "theme((ls('yk-th')||{}).c||gbc,(ls('yk-th')||{}).m||'');\n})();\n</script>" + JS,
     'js')

io.open(p, 'w', encoding='utf-8', newline='').write(h)

# ---------------------------------------------------------------- checks
for needle, tag in [("MODESET=['','light','dark','black','petrol']", 'modeset'),
                    ("petrol:'#0E212F'", 'surf'),
                    ('id="yk-metal-boot"', 'boot'),
                    ('id="yk-gold-defs"', 'gold defs'),
                    ('id="ykGoldV"', 'gold gradient'),
                    ('id="yk-theme4"', 'style'),
                    ('id="yk-theme4-js"', 'js'),
                    ("THEMES.push(['دهبي لامع','goldlogo',GOLD])", 'gold theme'),
                    ("MODES.push(['بترولي غامق','petrol'])", 'petrol mode')]:
    if needle not in h:
        raise SystemExit('missing after patch: ' + tag)
print('theme4 applied: index.html %d bytes' % len(h))
