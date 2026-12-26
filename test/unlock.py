# Unlock, LYT Pass and the clip, on the page itself. Run: python3 test/unlock.py [folder for pictures]
# Needs Playwright, Google Chrome and the cryptography package.
import base64, json, pathlib, sys
from cryptography.hazmat.primitives.asymmetric import ec, utils
from cryptography.hazmat.primitives import hashes
from playwright.sync_api import sync_playwright
W=pathlib.Path(__file__).resolve().parent.parent/'web'; O='https://lytwrite.com'; SHOT=len(sys.argv)>1 and sys.argv[1]
b64=lambda b: base64.urlsafe_b64encode(b).decode().rstrip('=')
KEY=ec.generate_private_key(ec.SECP256R1()); N=KEY.public_key().public_numbers()
def seal(unlocks,iss='lytpass.com'):   # a pass, made the way lytpass.com makes one but with this test's own key
  h=b64(json.dumps({'alg':'ES256','typ':'JWT','kid':'8b6004c0'}).encode()); b=b64(json.dumps({'iss':iss,'sub':'user_1','unlocks':unlocks}).encode())
  r,s=utils.decode_dss_signature(KEY.sign((h+'.'+b).encode(),ec.ECDSA(hashes.SHA256()))); return h+'.'+b+'.'+b64(r.to_bytes(32,'big')+s.to_bytes(32,'big'))
HTML=(W/'index.html').read_text(); LIVE="x:'aGU5SYQOv8Mak7IZaEliXhKXEp9RC1kyRpmhdRslxT8',y:'51VHMbKQFoyHmS4h3w_YcF42IMRIaMDe5TDjAZFSURg'"
assert HTML.count(LIVE)==1; HTML=HTML.replace(LIVE,"x:'%s',y:'%s'"%(b64(N.x.to_bytes(32,'big')),b64(N.y.to_bytes(32,'big'))))
SPY="window.__uri=[];window.__clip='';HTMLAnchorElement.prototype.click=function(){__uri.push(this.href)};Object.defineProperty(navigator,'clipboard',{value:{writeText:async t=>{__clip=t}}});Object.defineProperty(navigator,'platform',{value:'MacIntel'});"
with sync_playwright() as p:
  br=p.chromium.launch(executable_path='/usr/bin/google-chrome'); errs=[]
  def page(w=1280,h=860,hash='',store={},touch=False):
    c=br.new_context(viewport={'width':w,'height':h},has_touch=touch,user_agent='Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) Chrome/140'); c.add_init_script(SPY+(''.join("if(!sessionStorage.t)localStorage.setItem('lytw.%s',%s);"%(k,json.dumps(json.dumps(v))) for k,v in store.items())+'sessionStorage.t=1;'))
    pg=c.new_page(); pg.on('pageerror',lambda e:errs.append(str(e))); pg.sent=[]
    def route(r):
      u=r.request.url; pg.sent.append(u)
      if u.startswith('https://fonts.'): r.continue_(); return
      if not u.startswith(O): r.fulfill(content_type='text/html',body='elsewhere'); return
      f=u[len(O):].split('?')[0].strip('/') or 'index.html'; r.fulfill(content_type='text/html',body=HTML) if f=='index.html' else r.fulfill(path=str(W/f)) if (W/f).exists() else r.fulfill(status=404)
    c.route('**/*',route); pg.goto(O+'/'+hash); pg.wait_for_timeout(250); return pg
  shot=lambda pg,n: (pg.wait_for_timeout(450),pg.screenshot(path='%s/%s.png'%(SHOT,n))) if SHOT else None
  ls=lambda pg,k: pg.evaluate("JSON.parse(localStorage.getItem('lytw.%s'))"%k); theme=lambda pg: pg.evaluate("document.documentElement.dataset.lwTheme"); font=lambda pg: pg.evaluate("document.documentElement.dataset.font")
  # the header: Unlock sits between the middle and the right-hand tools; nothing overlaps, at any width, off or on
  for own in (None,{'any':True,'hard':False}):
    for w in (1600,1280,1090,1000,800,600,414,390,375,360,320):
      pg=page(w,store={'theme':'play',**({'own':own} if own else {})}); r=pg.evaluate("[...document.querySelectorAll('header .brand,header .count,header .bonus,header .ulk,header .tools')].map(e=>e.getBoundingClientRect()).filter(r=>r.width).map(r=>[r.left,r.right]).sort((a,b)=>a[0]-b[0])")
      assert all(a[1]<=b[0]+.5 for a,b in zip(r,r[1:])) and r[-1][1]<=w,(own,w,r); assert pg.evaluate("document.documentElement.scrollWidth")<=w
      if w>=1090: u=pg.locator('#unlockBtn').bounding_box(); assert u['x']>w/2 and u['x']+u['width']<w-250,(w,u)
      pg.context.close()
  for w in (1280,390):
    # try it on: worn by the page, never saved, stays after the panel closes, gone on a reload
    pg=page(w,store={'theme':'play'}); shot(pg,'%d-0-header'%w); pg.click('#unlockBtn'); shot(pg,'%d-1-panel'%w); pg.click('[data-pick=ct]'); assert theme(pg)=='ct' and ls(pg,'theme')=='play' and 'Trying Citrus' in pg.inner_text('.pbook'); shot(pg,'%d-2-trying'%w)
    pg.click('[data-pick=literata]'); assert font(pg)=='literata' and 'Citrus and Literata' in pg.inner_text('.pbook'); pg.keyboard.press('Escape'); assert theme(pg)=='ct'; pg.reload(); assert theme(pg)=='play' and font(pg)=='recursive'
    # revert
    pg.click('#unlockBtn'); pg.click('[data-pick=ik]'); pg.click('text=Revert to default'); assert theme(pg)=='play'
    # an ebook claim while trying a hardcover theme: the ebook things open, the theme comes off and says why
    pg.click('[data-pick=literata]'); pg.click('.pbook .pgo'); assert pg.locator('.pst a').count()==5; shot(pg,'%d-3-stores'%w); pg.click('text=I’ve already ordered it'); shot(pg,'%d-4-claim'%w)
    pg.click('.pbook .pgo'); assert 'Pick the edition' in pg.inner_text('.pmsg'); pg.click('.peds >> text=Ebook'); pg.fill('.pbook [type=text]','hello'); pg.click('.pbook .pgo'); assert 'order number' in pg.inner_text('.pmsg'); pg.fill('.pbook [type=text]','D01-4829105-7730264'); pg.fill('.pbook [type=email]','sam@'); pg.click('.pbook .pgo'); assert 'email' in pg.inner_text('.pmsg'); pg.fill('.pbook [type=email]','Sam@example.com'); pg.click('.pbook .pgo')
    assert ls(pg,'own')=={'any':True,'hard':False} and ls(pg,'font')=='literata' and pg.inner_text('#unlockBtn').strip()=='LYT Pass'; shot(pg,'%d-5-yours'%w)
    pg.click('[data-pick=pk]'); assert ls(pg,'theme')=='pk'; pg.reload(); assert theme(pg)=='pk' and font(pg)=='literata'; pg.click('#unlockBtn'); pg.click('[data-pick=to]'); assert ls(pg,'theme')=='pk' and pg.inner_text('.pbook .pgo')=='Get it with the hardcover'; pg.click('text=Revert to default'); assert theme(pg)=='pk'
    # nothing they typed left the page
    assert not any('583920417' in u or 'example.com' in u for u in pg.sent)
    # to LYT Pass, carrying the claim after the #
    pg.click('text=Use this on your other devices'); pg.wait_for_url('https://lytpass.com/**'); u=pg.url; assert u.startswith('https://lytpass.com/?app=write#claim='); c=u.split('#claim=')[1]; assert json.loads(base64.urlsafe_b64decode(c+'='*(-len(c)%4)))=={'edition':'ebook','order':'D01-4829105-7730264','email':'sam@example.com'}; pg.context.close()
  # coming back with a pass
  for un,own in ((['book'],{'any':True,'hard':False}),(['book','book-hardcover'],{'any':True,'hard':True})):
    pg=page(hash='#pass='+seal(un)); pg.wait_for_selector('.toast.show'); assert ls(pg,'own')==own and 'pass=' not in pg.url and pg.inner_text('#unlockBtn').strip()=='LYT Pass'; pg.click('.toast button'); assert pg.locator('#passCard.open').count()
    if own['hard']: assert pg.locator('text=Add the hardcover').count()==0; pg.click('[data-pick=ct]'); assert ls(pg,'theme')=='ct'; shot(pg,'pass-hardcover')
  t=seal(['book']); f=t.split('.'); f[1]=b64(json.dumps({'iss':'lytpass.com','unlocks':['book','book-hardcover']}).encode())
  for bad in ('.'.join(f),seal(['book'],'evil.com'),'aaa.bbb.ccc','junk'): pg=page(hash='#pass='+bad); pg.wait_for_selector('.toast.show'); assert 'didn’t work' in pg.inner_text('.toast') and ls(pg,'own') is None and 'pass=' not in pg.url
  # someone else's settings link can't dress the page in a theme that isn't theirs, and still works for the rest
  pg=page(store={'own':{'any':True,'hard':True},'theme':'ik','font':'fraunces','size':24}); code=pg.evaluate("LYTW.encode()"); pg=page(hash='#settings='+code,store={'theme':'play'}); pg.click('[data-a=yes]'); assert theme(pg)=='play' and font(pg)=='recursive' and ls(pg,'size')==24
  # Look has them too; Erase everything takes the unlock and the claim with it, Undo brings them back
  pg=page(store={'own':{'any':True,'hard':False},'theme':'cy','claim':{'edition':'ebook','order':'D01-1','email':'sam@example.com'}}); pg.click('#setBtn'); pg.click('[data-tab=look]'); shot(pg,'look'); pg.click('.lookbook [data-pick=y]'); assert ls(pg,'theme')=='y'; pg.click('#paneLook .chips >> text=Soft Paper'); assert theme(pg)=='paper'; pg.click('.lookbook [data-pick=ik]'); assert theme(pg)=='ik' and pg.locator('#passCard.open').count()
  pg.keyboard.press('Escape'); pg.click('#setBtn'); pg.click('[data-tab=about]'); pg.click('#eraseAll'); pg.click('#eraseAll'); assert pg.evaluate("localStorage.getItem('lytw.own')||localStorage.getItem('lytw.claim')") is None and pg.inner_text('#unlockBtn').strip()=='Unlock More' and theme(pg)=='play'; pg.click('.toast button'); pg.wait_for_timeout(500); assert ls(pg,'own')
  # the clip, in every theme
  for th in ('play','paper','dark','p','y','cy','pk','ct','ik','to','xo'):
    pg=page(store={'own':{'any':True,'hard':True},'theme':th,'draft':'One line\n\n- a\n- b','clock':'24'}); assert theme(pg)==th; pg.click('#clipBtn'); pg.wait_for_timeout(80); u=pg.evaluate('__uri'); assert len(u)==1 and u[0].startswith('obsidian://daily?&prepend=true&clipboard&content='),u; assert pg.evaluate('__clip').startswith('## Freewrite ') and pg.evaluate('__clip').endswith('\nOne line\n\n- a\n- b'); assert ls(pg,'draft')==''; pg.context.close()
  print('ok',errs); br.close(); assert not errs
