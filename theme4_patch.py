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
        'var c=String(t.c||\'\').toLowerCase();if(c===\'#ccaa6d\')document.documentElement.setAttribute(\'data-metal\',\'gold\')}'
        'catch(_){}})();</script>')
once("var en=(lg==='en');d.lang=en?'en':'ar';d.dir=en?'ltr':'rtl';try{if(window.YK&&YK.setUiLang)YK.setUiLang(en?'en':'ar')}catch(_){}\n}catch(e){}})();</script>",
     "var en=(lg==='en');d.lang=en?'en':'ar';d.dir=en?'ltr':'rtl';try{if(window.YK&&YK.setUiLang)YK.setUiLang(en?'en':'ar')}catch(_){}\n}catch(e){}})();</script>" + BOOT,
     'boot')

# ---------------------------------------------------------------- style
CSS = """<style id="yk-theme4">
/* logo 4 (Dec 30, 2026): a dark petrol background mode and a shiny gold accent, both taken from the icon itself.
   Petrol is its own background palette; the accent stays whatever the user picked, so the two are separate knobs.
   The app's button language is kept: gray-glossy controls become petrol-glossy, the accent still marks the icons,
   the selected chip and the hairline. Gold is metal (the crown's ramp), not one flat yellow. */
:root[data-theme="petrol"]{--bg:#0E212F;--card:#14303C;--ink:#F1F6F8;--mute:#9DB3BB;--line:rgba(201,164,95,.45);--warn:#ff8f7a;color-scheme:dark;--bgimg:radial-gradient(120% 82% at 50% -6%,#1E4655 0%,#163440 30%,#0F2634 60%,#0E212F 78%,#0A1022 100%)}
:root[data-theme="petrol"] body,:root[data-theme="petrol"] header{background:var(--bgimg)!important;background-attachment:fixed!important}
:root[data-theme="petrol"] .card{background:linear-gradient(180deg,#1A3F4C 0%,#12303A 100%)!important;border:1px solid rgba(201,164,95,.42)!important;box-shadow:inset 0 1px 0 rgba(255,255,255,.10)!important}
:root[data-theme="petrol"] #hctl button{background:linear-gradient(180deg,#1E4553,#12303A)!important;border:1px solid var(--gbd,var(--gb))!important;color:var(--gb)!important}
:root[data-theme="petrol"] .tr button:not(#pp){background:transparent!important;border-color:transparent!important;color:var(--gb)!important}
:root[data-theme="petrol"] nav{background:#0A1A24!important;border-top:1px solid rgba(201,164,95,.35)!important}
:root[data-theme="petrol"] nav button{background:transparent!important;border:0!important;box-shadow:none!important;color:#9DB3BB!important}
:root[data-theme="petrol"] nav button.on{color:var(--gb)!important;background:transparent!important}
:root[data-theme="petrol"] .card button.on{background:var(--gbfill,var(--gb))!important;color:var(--on)!important;border-color:var(--gbfill,var(--gb))!important}
/* every gray-glossy control becomes petrol-glossy: the same selector the app uses, so nothing is left gray */
:root[data-theme="petrol"] main button:not(.on):not(.selected):not(.yk-x):not(.pri):not(.dng):where(:not(.ykib,.yk-bare)):not(.pv-button):not(.play-circle):not(.fav-heart):not(.pla-play):not(.pla):not(#drv):not(#slp-open):not(#lng):not(.slp-x),:root[data-theme="petrol"] main select,:root[data-theme="petrol"] .fbox button.sec,:root[data-theme="petrol"] .fbox button.mi,:root[data-theme="petrol"] #pld .fbox button.sec{background:linear-gradient(180deg,rgba(255,255,255,.13) 0%,rgba(255,255,255,.04) 46%,rgba(255,255,255,0) 50%),linear-gradient(#1E4553,#12303A)!important;border:1px solid rgba(201,164,95,.42)!important;box-shadow:inset 0 1px 0 rgba(255,255,255,.10)!important}
:root[data-theme="petrol"] #so{background-image:url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 12 8'%3E%3Cpath d='M1 1.5l5 5 5-5' fill='none' stroke='%23CCAA6D' stroke-width='1.8' stroke-linecap='round' stroke-linejoin='round'/%3E%3C/svg%3E"),linear-gradient(180deg,rgba(255,255,255,.13) 0%,rgba(255,255,255,.04) 46%,rgba(255,255,255,0) 50%),linear-gradient(#1E4553,#12303A)!important}
:root[data-theme="petrol"] #mode{grid-template-columns:repeat(3,minmax(0,1fr))!important}
/* the gold is metal, not one flat yellow: the crown's own ramp (#FCE6B2 -> #CCAA6D -> #A48144) plus a light sweep */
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
:root[data-metal="gold"] body li button.pla-play{background-image:linear-gradient(112deg,rgba(255,255,255,.45) 0 13%,rgba(255,255,255,0) 38%),linear-gradient(158deg,#FCE6B2 0%,#F6DFA4 16%,#DEC184 34%,#CCAA6D 52%,#A48144 72%,#BB985A 88%,#E3C284 100%)!important;color:#2A1E08!important;border-color:#A48144!important}
/* the one big gold mass: the play button, so the theme reads like the crown instead of thin lines on dark */
:root[data-metal="gold"] body main .tr button#pp#pp#pp#pp{background-image:linear-gradient(112deg,rgba(255,255,255,.50) 0 12%,rgba(255,255,255,.10) 26%,rgba(255,255,255,0) 42%),linear-gradient(158deg,#FCE6B2 0%,#F6DFA4 15%,#DEC184 33%,#CCAA6D 52%,#A48144 73%,#BB985A 88%,#E3C284 100%)!important;background-color:#CCAA6D!important;color:#2A1E08!important;border-color:#A48144!important;box-shadow:0 0 22px rgba(204,170,109,.45)!important}
:root[data-metal="gold"] body li button.pla-play::before{border-left-color:#2A1E08!important}
:root[data-metal="gold"] body li button.pla-play.is-playing::before{background:linear-gradient(90deg,#2A1E08 0 36%,transparent 36% 64%,#2A1E08 64%)!important}
</style>"""
once('#mode{grid-template-columns:repeat(5,minmax(0,1fr))!important;gap:6px!important}','#mode{grid-template-columns:repeat(3,minmax(0,1fr))!important;gap:6px!important}','mode-cols')
once(':root[data-skin="youpro"] .card button.on{background:var(--gbfill,var(--gb))!important;color:var(--on)!important;border-color:var(--gbfill,var(--gb))!important}\n</style>',
     ':root[data-skin="youpro"] .card button.on{background:var(--gbfill,var(--gb))!important;color:var(--on)!important;border-color:var(--gbfill,var(--gb))!important}\n</style>' + CSS,
     'style')

# ---------------------------------------------------------------- controls
JS = """<script id="yk-theme4-js">(function(){
var GOLD='#CCAA6D',pb;
/* one more ready theme: the shiny gold of the crown */
THEMES.push(['دهبي لامع','goldlogo',GOLD]);
Object.assign(EN,{'دهبي لامع':'Shiny gold'});
var gb2=btn('دهبي لامع',function(){theme(GOLD,curM())});
var sw=document.createElement('i');sw.className='sw';
sw.style.background='linear-gradient(150deg,#FCE6B2,#DEC184 40%,#CCAA6D 62%,#A48144)';sw.style.boxShadow='inset 0 0 0 1px rgba(0,0,0,.35)';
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
                    ('id="yk-theme4"', 'style'),
                    ('id="yk-theme4-js"', 'js'),
                    ("THEMES.push(['دهبي لامع','goldlogo',GOLD])", 'gold theme'),
                    ("MODES.push(['بترولي غامق','petrol'])", 'petrol mode')]:
    if needle not in h:
        raise SystemExit('missing after patch: ' + tag)
print('theme4 applied: index.html %d bytes' % len(h))
