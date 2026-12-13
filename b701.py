#!/usr/bin/env python3
"""b701: albumaty stops parsing a 376 KB page into a DOM on the main thread.

The singer index (cat/1.html) was fetched and run through DOMParser plus a
querySelectorAll on the JS thread on the first search, which is the 10 second frame.
Now it is scanned as text, the result is cached in localStorage for a week, and every
stage of a search writes its own timing line into the faults breadcrumb.
"""
import io
import os
import sys

ROOT = sys.argv[1] if len(sys.argv) > 1 else 'src/app/src/main/assets/www'
IDX = os.path.join(ROOT, 'index.html')

done = []
s = io.open(IDX, encoding='utf-8').read()

OLD_ARTISTS = """  async function albArtists(q){
    if(!albArtistIndex)albArtistIndex=hf('https://www.albumaty.com/cat/1.html',15000).then(h=>{
      const d=new DOMParser().parseFromString(h,'text/html'),seen=new Set(),out=[];
      d.querySelectorAll('.country-singers a[href]').forEach(a=>{
        const m=a.getAttribute('href').match(/^https:\\/\\/www\\.albumaty\\.com\\/singer\\/(\\d+)\\.html$/);
        if(!m||seen.has(m[1]))return;seen.add(m[1]);
        const name=a.textContent.replace(/^\\s*\u0627\u063a\u0627\u0646\u064a\\s*/,'').replace(/\\s+/g,' ').trim();
        if(name)out.push({id:m[1],name});
      });return out;
    }).catch(e=>{albArtistIndex=null;throw e});"""

NEW_ARTISTS = """  const ALB_CAT='https://www.albumaty.com/cat/1.html',ALB_CAT_KEY='yk-alb-cat-v1',ALB_CAT_TTL=7*86400000;
  /* text scan, no DOM: the index page is 376 KB and DOMParser froze the screen for seconds */
  function albCatParse(h){
    const t0=performance.now();
    const re=/<div class="country-singers">\\s*<a href="https:\\/\\/www\\.albumaty\\.com\\/singer\\/(\\d+)\\.html">([^<]*)<\\/a>/g;
    const seen=new Set(),out=[];let m;
    while((m=re.exec(h))){ if(seen.has(m[1]))continue; seen.add(m[1]);
      const name=unh(m[2]).replace(/^\\s*\u0627\u063a\u0627\u0646\u064a\\s*/,'').replace(/\\s+/g,' ').trim();
      if(name)out.push({id:m[1],name}); }
    albLog('\u0641\u0647\u0631\u0633 \u0627\u0644\u0645\u0637\u0631\u0628\u064a\u0646: '+out.length+' \u0627\u0633\u0645 \u00b7 '+Math.round(performance.now()-t0)+'ms');
    return out;
  }
  function albCatCached(){
    try{ const raw=localStorage.getItem(ALB_CAT_KEY); if(!raw)return null;
      const o=JSON.parse(raw);
      if(o&&o.a&&o.a.length&&o.t&&(Date.now()-o.t)<ALB_CAT_TTL)return o.a; }catch(_){}
    return null;
  }
  async function albArtists(q){
    if(!albArtistIndex){
      const cached=albCatCached();
      if(cached){ albArtistIndex=Promise.resolve(cached); albLog('\u0641\u0647\u0631\u0633 \u0627\u0644\u0645\u0637\u0631\u0628\u064a\u0646 \u0645\u0646 \u0627\u0644\u0643\u0627\u0634 \u00b7 '+cached.length); }
      else albArtistIndex=hf(ALB_CAT,15000).then(h=>{
        const out=albCatParse(h);
        try{ localStorage.setItem(ALB_CAT_KEY,JSON.stringify({t:Date.now(),a:out})) }catch(_){}
        return out;
      }).catch(e=>{albArtistIndex=null;throw e});
    }"""

if 'albCatParse(' in s:
    pass
else:
    assert s.count(OLD_ARTISTS) == 1, 'albArtists anchor: %d' % s.count(OLD_ARTISTS)
    s = s.replace(OLD_ARTISTS, NEW_ARTISTS, 1)
    done.append('the singer index is scanned as text, not parsed into a DOM')

OLD_FALLBACK = """      artists=[];const d=new DOMParser().parseFromString(h,'text/html');
      const heading=[...d.querySelectorAll('h2')].find(e=>e.textContent.trim()==='\u0627\u0644\u0641\u0646\u0627\u0646\u064a\u0646');
      const ul=heading&&heading.parentElement.parentElement.querySelector('ul');
      if(ul)ul.querySelectorAll('a[href]').forEach(a=>{const m=a.getAttribute('href').match(/\\/singer\\/(\\d+)\\.html$/);if(m)artists.push(albArtist(m[1],a.textContent.trim()))});"""
NEW_FALLBACK = """      artists=[];const re2=/<a href="https:\\/\\/www\\.albumaty\\.com\\/singer\\/(\\d+)\\.html">([^<]*)<\\/a>/g;let m2;
      while((m2=re2.exec(h))){const nm2=unh(m2[2]).replace(/\\s+/g,' ').trim();if(nm2)artists.push(albArtist(m2[1],nm2))}"""
if 're2=' in s:
    pass
else:
    assert s.count(OLD_FALLBACK) == 1, 'artist fallback anchor: %d' % s.count(OLD_FALLBACK)
    s = s.replace(OLD_FALLBACK, NEW_FALLBACK, 1)
    done.append('the singer fallback scans text too, no second DOM')

OLD_HEAD = """    const [artistState,searchState]=await Promise.allSettled([albArtists(q),albSearch(q)]);"""
NEW_HEAD = """    const T0=performance.now();
    const [artistState,searchState]=await Promise.allSettled([
      albArtists(q).then(v=>{albLog('\u0645\u0637\u0631\u0628\u064a\u0646 '+Math.round(performance.now()-T0)+'ms');return v}),
      albSearch(q).then(v=>{albLog('\u0628\u062d\u062b '+Math.round(performance.now()-T0)+'ms');return v})]);"""
if 'const T0=performance.now();' in s:
    pass
else:
    assert s.count(OLD_HEAD) == 1, 'sAlbumaty head anchor: %d' % s.count(OLD_HEAD)
    s = s.replace(OLD_HEAD, NEW_HEAD, 1)
    done.append('each search stage writes its own timing line')

OLD_TAIL = """    const results=artists.concat(await albHydrate(out));"""
NEW_TAIL = """    const results=artists.concat(await albHydrate(out));
    albLog('\u0643\u0644\u064a '+Math.round(performance.now()-T0)+'ms \u00b7 '+results.length+' \u0646\u062a\u064a\u062c\u0629');"""
if '\u0643\u0644\u064a '+'' in s and 'albHydrate(out));\n    albLog(' in s:
    pass
else:
    assert s.count(OLD_TAIL) == 1, 'sAlbumaty tail anchor: %d' % s.count(OLD_TAIL)
    s = s.replace(OLD_TAIL, NEW_TAIL, 1)
    done.append('the whole search reports its total time')

io.open(IDX, 'w', encoding='utf-8', newline='').write(s)

for need in ('albCatParse(', 'albCatCached(', 'yk-alb-cat-v1', 'const T0=performance.now();',
             "albLog('\u0643\u0644\u064a '", 're2='):
    assert need in s, 'missing after patch: ' + need
assert "d.querySelectorAll('.country-singers a[href]')" not in s, 'the old DOM scan is still there'

print('b701: ' + (', '.join(done) if done else 'nothing new (already applied)'))
print('b701 ok: index.html %d bytes' % len(s.encode('utf-8')))
