#!/usr/bin/env python3
# b722 part 3 of 4: four core fixes on top of 5.4.7 (index.html)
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
    # ---------- 3. piped ----------
    a = s.find('  const PIPED_FALLBACK=')
    b = s.find('  /* ---- Audius (full tracks, free API) ---- */')
    if a < 0 or b < 0 or b < a:
        raise SystemExit('FAIL piped: anchors not found')
    block = s[a:b]
    for need in ('pipedHosts', 'pipedTry', 'sPiped'):
        if need not in block:
            raise SystemExit('FAIL piped: %s missing from block' % need)
    newblock = """  /* v4.3: public instances churn, so: 3s per host, remember dead hosts, refresh the live
     list (cached 24h), and fall back to Invidious when every piped host fails. */
  const PIPED_FALLBACK=['https://pipedapi.kavin.rocks','https://pipedapi.adminforge.de','https://api.piped.private.coffee','https://pipedapi.leptons.xyz'];
  const INV_FALLBACK=['https://inv.nadeko.net','https://invidious.nerdvpn.de','https://yewtu.be'];
  const PD_MS=3000,PD_TTL=600e3;
  function pdDead(){const d=ls0('yk-pdead');return (d&&typeof d==='object')?d:{}}
  function pdMark(h){try{const d=pdDead();d[h]=Date.now();ls('yk-pdead',d)}catch(_){}}
  function pdAlive(h){const t=pdDead()[h];return !(t&&Date.now()-t<PD_TTL)}
  async function pipedHosts(){
    const c=ls0('yk-pipd');
    if(c&&Date.now()-c.t<24*3600e3&&c.h&&c.h.length)return c.h;
    try{
      const l=await jf('https://piped-instances.kavin.rocks/',PD_MS);
      const h=(l||[]).map(x=>x&&x.api_url).filter(Boolean).slice(0,8);
      if(h.length){ls('yk-pipd',{t:Date.now(),h});return h}
    }catch(_){}
    return PIPED_FALLBACK;
  }
  async function pipedTry(path){
    const hs=(await pipedHosts()).filter(pdAlive);
    const list=hs.concat(PIPED_FALLBACK.filter(x=>!hs.includes(x)&&pdAlive(x))).slice(0,6);
    let err;
    for(const h of list){
      try{return await jf(h.replace(/\\/$/,'')+path,PD_MS)}catch(e){pdMark(h);err=e}
    }
    throw err||new Error('piped');
  }
  async function invSearch(q){
    let err=null,any=false;
    for(const h of INV_FALLBACK){
      const base=h.replace(/\\/$/,'');
      try{
        const d=await jf(base+'/api/v1/search?q='+enc(q)+'&type=video',PD_MS);
        any=true;
        const items=(d||[]).filter(x=>x&&x.videoId).slice(0,15);
        if(!items.length)continue;
        return items.map(x=>mk('piped',x.videoId,x.title,x.author,(x.videoThumbnails&&x.videoThumbnails[0]&&x.videoThumbnails[0].url)||'','',async()=>{
          const v=await jf(base+'/api/v1/videos/'+x.videoId,PD_MS);
          const f=((v&&v.adaptiveFormats)||[]).filter(z=>z&&z.url&&/^audio\\//.test(z.type||''));
          f.sort((p,r)=>(r.bitrate||0)-(p.bitrate||0));
          if(!f.length)throw new Error('no stream');
          return px(f[0].url);
        },x.lengthSeconds));
      }catch(e){err=e}
    }
    if(err&&!any)throw err;
    return [];
  }
  async function sPiped(q){
    let d;
    try{d=await pipedTry('/search?q='+enc(q)+'&filter=music_songs')}
    catch(_){return invSearch(q)}
    return ((d&&d.items)||[]).filter(x=>x.url&&x.url.indexOf('v=')>-1).slice(0,15).map(x=>{
      const id=x.url.split('v=')[1].split('&')[0];
      return mk('piped',id,x.title,(x.uploaderName||'').replace(/ - Topic$/,''),x.thumbnail,'',async()=>{
        const s=await pipedTry('/streams/'+id);
        const a=(s.audioStreams||[]).filter(z=>z.url);
        const m4=a.filter(z=>/mp4|m4a/i.test(z.mimeType||z.format||''));
        const pool=m4.length?m4:a;
        pool.sort((p,r)=>(r.bitrate||0)-(p.bitrate||0));
        if(!pool.length)throw new Error('no stream');
        return px(pool[0].url);
      },x.duration);
    });
  }

"""
    s = s[:a] + newblock + s[b:]
    log.append('3 piped: 3s per host, dead-host memory (10 min), live list cached 24h, Invidious fallback')

    io.open(IDX, 'w', encoding='utf-8').write(s)
_run()
print('b722 part 3 applied')
