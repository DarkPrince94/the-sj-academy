"""QA for dist/. Run: python3 qa.py  (needs `pip install playwright` + `playwright install chromium`). Writes QA-REPORT.md and qa-evidence/."""
import atexit,os,re,json,sys,subprocess,time,html as H,socket
import numpy as np
from PIL import Image
from playwright.sync_api import sync_playwright
R=os.path.dirname(os.path.abspath(__file__));D=R+'/dist';EV=R+'/qa-evidence';os.makedirs(EV,exist_ok=True)
SITE=os.environ.get('SITE','https://YOUR-DOMAIN').rstrip('/');PORT=8765;SL=['','about','academics','skills-training','admissions','contact'];res=[]
REPORT=R+'/QA-REPORT.md'
open(REPORT,'w',encoding='utf8').write('# QA report\\nStatus: RUNNING — do not treat this as a completed result.\\n')
def mark_incomplete():
    try:
        if open(REPORT,encoding='utf8').read().startswith('# QA report\\nStatus: RUNNING'):
            open(REPORT,'w',encoding='utf8').write('# QA report\\nStatus: INCOMPLETE — QA exited before all checks completed. Do not treat as a passing report.\\n')
    except OSError: pass
atexit.register(mark_incomplete)
def ok(n,c,d=''):res.append((n,'PASS' if c else 'FAIL',str(d)[:170]))
def path(l,s):return f'/{l}/'+(s+'/' if s else '')
def read(p):return open(D+p,encoding='utf8').read()
L=open(R+'/src/content/The_SJ_Academy_Master_Development_Log_v1.3.md',encoding='utf8').read().split('\n')
names={'Home':'','About':'about','Academics':'academics','Skills & Training':'skills-training','Admissions':'admissions','Contact':'contact'};SEO={'en':{},'ur':{}};g=None
in_seo=False
for ln in L:
    if ln.startswith('### 8.1 '):in_seo=True;continue
    if ln.startswith('### 8.2 '):break
    if not in_seo:continue
    s=ln.strip('#* ')
    if s=='English':g='en'
    elif s=='Urdu':g='ur'
    elif ln.startswith('| ') and g:
        c=[x.strip().replace('\\|','|') for x in re.split(r'(?<!\\)\|',ln)[1:-1]]
        if c[0] in names:SEO[g][names[c[0]]]=(c[1],c[2])
need={'':['home.jpg'],'about':['founder.jpeg'],'academics':['academics.jpg','academics1.jpg'],'skills-training':['skills-training.jpg','skills-training1.jpg'],'admissions':['admissions.jpg'],'contact':[]}
bad=[]
for l in('en','ur'):
    for s in SL:
        t=read(path(l,s)+'index.html');n=f'{l}/{s or "home"}'
        chk={'lang/dir':f'<html lang="{l}" dir="{"rtl" if l=="ur" else "ltr"}"' in t,'one h1':t.count('<h1')==1,'canonical self':f'<link rel="canonical" href="{SITE}{path(l,s)}">' in t,
        'hreflang en/ur/x-default':all(f'hreflang="{x}" href="{SITE}{path(x,s)}"' in t for x in('en','ur')) and f'hreflang="x-default" href="{SITE}/"' in t,
        'SEO title+description exact':f'<title>{H.escape(SEO[l][s][0])}</title>' in t and f'content="{H.escape(SEO[l][s][1])}"' in t,
        'images present':all('/assets/img/'+f in t for f in need[s]),'all imgs have alt':all(re.search(r'alt="[^"]+"',i) for i in re.findall(r'<img [^>]*>',t)),
        'JSON-LD valid':bool(json.loads(re.search(r'ld\+json">(.*?)</script>',t,re.S)[1])),'OG+favicon':'og:image' in t and 'rel="icon"' in t}
        for k,v in chk.items():
            if not v:bad.append(f'{n}: {k}')
        for m in re.findall(r'(?:href|src)="(/[^"#]*)"',t):
            if not os.path.exists(D+(m+'index.html' if m.endswith('/') else m)):bad.append(f'{n}: broken {m}')
        if s=='contact' and '!2sTHE%20SJ%20ACADEMY!5e0' not in t:bad.append(n+': map embed missing')
ok('12 pages: lang/dir, single H1, canonical, hreflang, exact SEO title+description, required images, alt text, JSON-LD, OG, favicon, internal links',not bad,bad[:4])
sm=read('/sitemap.xml');ok('sitemap: 12 URLs, 24 alternates',sm.count('<loc>')==12 and sm.count('xhtml:link')==24)
ok('Bing Webmaster verification file is copied to site root',read('/BingSiteAuth.xml').strip()==open(R+'/BingSiteAuth.xml',encoding='utf8').read().strip())
rb=read('/robots.txt');ok('robots.txt allows crawling, references sitemap','Allow: /' in rb and 'Sitemap:' in rb)
ok('404 page exists (noindex)','noindex' in read('/404.html'));rt=read('/index.html');ok('root offers both language links (crawlable)','href="/en/"' in rt and 'href="/ur/"' in rt)
a=np.array(Image.open(R+'/src/assets/img/founder.jpeg').convert('L').resize((16,16)),int);b=np.array(Image.open(D+'/assets/img/founder.jpeg').convert('L').resize((16,16)),int)
ok('dist founder.jpeg matches uploaded photo (visual hash)',np.abs(a-b).mean()<4,np.abs(a-b).mean())
old=[os.path.join(r,f) for top in(D,R+'/src/css',R+'/src/js') for r,_,fs in os.walk(top) for f in fs if f.endswith(('.html','.css','.js','.xml')) and re.search(r'founder\.jpg\b|logo-placeholder',open(os.path.join(r,f),encoding='utf8').read())]
ok('no references to old founder image/logo placeholder in dist or CSS/JS',not old,old)
def lum(h):
    c=[int(h[i:i+2],16)/255 for i in(1,3,5)];c=[x/12.92 if x<=.03928 else((x+.055)/1.055)**2.4 for x in c];return .2126*c[0]+.7152*c[1]+.0722*c[2]
def cr(a,b):x,y=sorted((lum(a),lum(b)),reverse=True);return round((x+.05)/(y+.05),2)
for n,(f,bg) in{'light text':('#050505','#FFFFFF'),'light muted':('#3f3f3f','#FFFFFF'),'light accent text':('#B7410E','#FFFFFF'),'dark text':('#FFFFFF','#050505'),'dark muted':('#bdbdbd','#050505'),'dark accent text (#E8743B)':('#E8743B','#050505'),'white on orange CTA':('#FFFFFF','#B7410E'),'light muted on card':('#3f3f3f','#f2f2f2'),'dark muted on card':('#bdbdbd','#121212')}.items():
    c=cr(f,bg);ok(f'contrast {n} ≥4.5:1',c>=4.5,c)
def px(n):return np.array(Image.open(f'{D}/assets/img/{n}.png').convert('RGBA'))
for n in('logo-light','logo-dark','logo-header-light','logo-header-dark'):
    a=px(n);al=a[...,3];rgb=a[...,:3].astype(int);op=al>250;sat=rgb.max(2)-rgb.min(2)
    grey=int((op&(sat<25)&(rgb.mean(2)>200)).sum());blk=int((op&(sat<45)&(rgb.mean(2)<110)).sum());wht=int((op&(sat<45)&(rgb.mean(2)>230)).sum());org=int((op&(rgb[...,0]>150)&(rgb[...,2]<90)).sum())
    cor=all(c==0 for c in(al[0,0],al[0,-1],al[-1,0],al[-1,-1]))
    if 'dark' in n:ok(f'{n}.png: transparent corners, alpha identical to its light original (nothing added, no baked background), orange present',cor and np.array_equal(al,px(n.replace('dark','light'))[...,3]) and org>1000,org)
    else:ok(f'{n}.png: genuinely transparent (corners alpha 0, no baked light/grey/checkerboard pixels), orange present',cor and grey==0 and org>1000,(grey,org))
    if 'dark' in n:ok(f'{n}.png: all lettering white (no black pixels left), white lettering present',blk==0 and wht>1000,(blk,wht))
    else:ok(f'{n}.png: original black SJ lettering kept',blk>1000,blk)
FH=px('logo-light').shape[0];HH=px('logo-header-light').shape[0];ok('header logo is the tagline-free lockup (shorter than full logo, same width)',HH<FH*.95 and px('logo-header-light').shape[1]==px('logo-light').shape[1],(HH,FH))
al=px('logo-light')[...,3]>20;rw=al.any(1);bd=[];s0=None
for y,v in enumerate(rw):
    if v and s0 is None:s0=y
    if not v and s0 is not None:bd.append((s0,y));s0=None
TF=(bd[-1][1]-bd[-1][0])/FH
srv=subprocess.Popen([sys.executable,'-m','http.server',str(PORT),'--directory',D],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
def stop_server():
    if srv.poll() is None:
        srv.terminate()
        try: srv.wait(timeout=3)
        except subprocess.TimeoutExpired: srv.kill()
atexit.register(stop_server)
for _ in range(50):
    if srv.poll() is not None: raise RuntimeError(f'Local QA server exited with code {srv.returncode}')
    try:
        with socket.create_connection(('127.0.0.1',PORT),timeout=.2): break
    except OSError: time.sleep(.1)
else: raise RuntimeError('Local QA server did not become ready within five seconds')
B=f'http://127.0.0.1:{PORT}'
DEV={'desktop':dict(viewport={'width':1440,'height':900}),'tablet':dict(viewport={'width':820,'height':1180},has_touch=True),'mobile':dict(viewport={'width':390,'height':844},has_touch=True,is_mobile=True)}
with sync_playwright() as p:
    br=p.chromium.launch();ver=br.version
    for dev,opt in DEV.items():
        for th in('light','dark'):
            ctx=br.new_context(**opt);ctx.add_init_script(f"try{{localStorage.setItem('sj-theme','{th}')}}catch(e){{}}");pg=ctx.new_page();errs=[]
            pg.on('console',lambda m:errs.append(m.text) if m.type=='error' else None);pg.on('pageerror',lambda e:errs.append(str(e)));pg.on('response',lambda r:errs.append(f'{r.status} {r.url}') if r.status>=400 else None)
            iss=[];fo=[]
            for l in('en','ur'):
                for s in SL:
                    pg.goto(B+path(l,s));pg.evaluate("window.scrollTo({top:document.body.scrollHeight,behavior:'instant'})");pg.wait_for_timeout(200);pg.evaluate("window.scrollTo({top:0,behavior:'instant'});document.querySelectorAll('.rv').forEach(e=>e.classList.add('in'))")
                    r=pg.evaluate("()=>({ov:document.documentElement.scrollWidth-innerWidth,th:document.documentElement.dataset.theme,br:[...document.images].filter(i=>i.complete&&!i.naturalWidth).length,f:document.fonts.check('1rem Gulzar'),el:[...document.querySelectorAll('body *')].filter(e=>{if(e.closest('.mq,.ghost,.skip'))return false;const r=e.getBoundingClientRect(),c=getComputedStyle(e);return r.width>0&&c.display!=='none'&&(r.right>innerWidth+1||r.left<-1)}).map(e=>e.tagName+'.'+e.className).slice(0,3)})")
                    n=f'{l}/{s or "home"}'
                    if r['ov']>1:iss.append(f'{n} overflow {r["ov"]}px')
                    if r['th']!=th:iss.append(f'{n} theme {r["th"]}')
                    if r['br']:iss.append(f'{n} broken img')
                    if r['el']:iss.append(f'{n} element beyond viewport {r["el"]}')
                    if l=='ur' and not r['f']:fo.append(n)
                    if s in('','about'):pg.wait_for_timeout(150);pg.screenshot(path=f'{EV}/{dev}-{th}-{l}-{s or "home"}.jpg',full_page=True,type='jpeg',quality=55)
            ok(f'{dev}/{th}: 12 pages no horizontal overflow (page-level and element-level), theme applied, no broken images',not iss,iss[:3]);ok(f'{dev}/{th}: no console errors / failed requests',not errs,errs[:2]);ok(f'{dev}/{th}: Gulzar primary Urdu font loaded on Urdu pages',not fo,fo[:2]);ctx.close()
    for dev in('desktop','tablet','mobile'):
        for th in('light','dark'):
            ctx=br.new_context(**DEV[dev]);ctx.add_init_script(f"try{{localStorage.setItem('sj-theme','{th}')}}catch(e){{}}");pg=ctx.new_page();bl=[]
            for l in('en','ur'):
                pg.goto(B+path(l,''));pg.wait_for_timeout(300)
                r=pg.evaluate("()=>{const v=s=>[...document.querySelectorAll(s)].find(i=>getComputedStyle(i).display!='none'),h=v('.hd .brand img'),f=v('.ft .brand img'),a=h.getBoundingClientRect(),b=f.getBoundingClientRect();return {hs:h.src,hh:a.height,hw:a.width,hn:h.naturalWidth,fs:f.src,fh:b.height,fw:b.width,hb:document.querySelector('.hb').scrollWidth-document.querySelector('.hb').clientWidth}}")
                nm='The SJ Academy' if l=='en' else 'دی ایس جے اکیڈمی'
                nl=pg.locator('.hd').get_by_role('link',name=nm,exact=True).count()
                if f'logo-header-{th}.png' not in r['hs'] or f'/logo-{th}.png' not in r['fs']:bl.append(f'{l}: wrong file {r["hs"][-24:]} / {r["fs"][-16:]}')
                if r['hh']<(36 if dev=='mobile' else 44) or r['hn']<500:bl.append(f'{l}: header logo small {r["hh"]:.0f}px')
                if nl!=1:bl.append(f'{l}: header logo link name count {nl}')
                if r['hb']>1:bl.append(f'{l}: header overflows {r["hb"]}px')
                if r['fh']*TF<7:bl.append(f'{l}: footer tagline {r["fh"]*TF:.1f}px')
                pg.screenshot(path=f'{EV}/header-{dev}-{th}-{l}.png',clip={'x':0,'y':0,'width':DEV[dev]['viewport']['width'],'height':90})
                pg.locator('.ft .brand').screenshot(path=f'{EV}/footer-logo-{dev}-{th}-{l}.png')
            ok(f'logo {dev}/{th}: header lockup file per theme, ≥{36 if dev=="mobile" else 44}px high, link has accessible name, header fits; footer full logo tagline cap-height ≥7px (en+ur)',not bl,bl[:3]);ctx.close()
    ctx=br.new_context(viewport={'width':1440,'height':900});pg=ctx.new_page();sw=[]
    for l in('en','ur'):
        for s in SL:
            pg.goto(B+path(l,s));o='ur' if l=='en' else 'en';pg.click(f'.lg a[hreflang="{o}"]');pg.wait_for_url(lambda u,e=path(o,s):u.endswith(e));sw.append(1)
    ok('language switch lands on equivalent page (12/12)',len(sw)==12)
    for l in('en','ur'):
        pg.goto(B+path(l,'about'));ok(f"{l}: logo link→{path(l, '')}; active nav = About",pg.get_attribute('.hd .brand','href')==path(l,'') and pg.get_attribute('nav a[aria-current=page]','href')==path(l,'about'))
    for th in('light','dark'):
        pg.evaluate(f"SJ.set('{th}')");a=pg.evaluate("[...document.querySelectorAll('.hd .brand img')].filter(i=>getComputedStyle(i).display!='none').map(i=>i.alt)");ok(f'logo link has accessible name ({th})',len(a)==1 and len(a[0])>3,a)
    pg.evaluate("SJ.set('auto')");pg.goto(B+'/en/');pg.click('[data-th=dark]');pg.goto(B+'/ur/contact/');t1=pg.evaluate("document.documentElement.dataset.theme");pg.close();pg=ctx.new_page();pg.goto(B+'/en/about/')
    ok('manual Dark persists across pages and new tab/session',t1=='dark' and pg.evaluate("document.documentElement.dataset.theme")=='dark')
    try:
        pg.click('[data-th=auto]');got=[]
        for iso,exp in(('2026-12-15T00:59:00Z','dark'),('2026-12-15T01:00:00Z','light'),('2026-12-15T12:59:00Z','light'),('2026-12-15T13:00:00Z','dark')):
            pg.clock.set_fixed_time(iso);pg.reload();got.append(pg.evaluate("document.documentElement.dataset.theme")==exp)
        ok('Auto follows Karachi time (05:59 dark, 06:00 light, 17:59 light, 18:00 dark PKT)',all(got),got)
    except Exception as e:ok('Auto schedule test',False,e)
    ctx.close()
    ctx=br.new_context(viewport={'width':1440,'height':900});pg=ctx.new_page()
    for l in('en','ur'):
        pg.goto(B+path(l,''));pg.wait_for_timeout(8000);ok(f'{l} home: scrolling programme strip has visible text mid-animation',pg.evaluate("[...document.querySelectorAll('.mt2 span')].some(s=>{const r=s.getBoundingClientRect();return r.right>0&&r.left<innerWidth&&r.width>20})"))
    ctx.close()
    for dev,opt in DEV.items():
        ctx=br.new_context(**opt);pg=ctx.new_page();pg.goto(B+'/en/')
        if dev=='desktop':
            ok('desktop navigation: all six links visible; hamburger hidden',pg.evaluate("()=>{const n=document.getElementById('nav'),b=document.querySelector('.mt'),a=[...n.querySelectorAll('a')];return getComputedStyle(n).display!=='none'&&a.length===6&&a.every(x=>{const r=x.getBoundingClientRect(),s=getComputedStyle(x);return s.display!=='none'&&s.visibility==='visible'&&r.width>0&&r.height>0})&&getComputedStyle(b).display==='none'}"))
        else:
            visible=pg.evaluate("()=>{const b=document.querySelector('.mt'),r=b.getBoundingClientRect(),s=getComputedStyle(b);return s.display!=='none'&&s.visibility==='visible'&&r.width>0&&r.height>0}")
            pg.click('.mt');o1=pg.evaluate("()=>{const n=document.getElementById('nav'),r=n.getBoundingClientRect(),s=getComputedStyle(n);return n.classList.contains('open')&&s.display!=='none'&&s.visibility==='visible'&&r.height>innerHeight*.5&&r.top<innerHeight&&r.bottom>innerHeight*.8}")
            pg.keyboard.press('Escape');o2=pg.evaluate("document.getElementById('nav').classList.contains('open')")
            pg.click('.mt');pg.click('nav a[href="/en/about/"]');pg.wait_for_url('**/en/about/');ok(f'{dev} menu: button visible, full-height panel opens, Escape closes, link navigates and menu closes',visible and o1 and not o2 and not pg.evaluate("document.getElementById('nav').classList.contains('open')"))
        if dev=='mobile':
            pg.goto(B+'/ur/');r=pg.evaluate("()=>({runs:document.querySelectorAll('.en-run[lang=en][dir=ltr]').length,font:getComputedStyle(document.querySelector('.en-run')).fontFamily,h2:parseFloat(getComputedStyle(document.querySelector('h2')).fontSize),h3:parseFloat(getComputedStyle(document.querySelector('h3')).fontSize)})")
            ok('Urdu mobile: embedded English isolated and rendered in Inter',r['runs'] > 0 and 'Inter' in r['font'],r)
            ok('mobile heading sizes increased (h2 ≥ 40px, h3 ≥ 25px)',r['h2']>=40 and r['h3']>=25,r)
        ctx.close()
    ctx=br.new_context(**DEV['mobile']);pg=ctx.new_page()
    for l in('en','ur'):
        pg.goto(B+path(l,'about'));d=pg.evaluate("()=>{const i=document.querySelector('main img'),r=i.getBoundingClientRect();return {s:i.src,a:i.alt,r:r.width/r.height,w:r.width}}");ok(f'mobile {l} About: founder.jpeg shown, alt names M. Bilal, ratio 3:4',d['s'].endswith('/founder.jpeg') and ('Bilal' in d['a'] or 'بلال' in d['a']) and .72<d['r']<.78,d)
    ctx.close()
    ctx=br.new_context(viewport={'width':1440,'height':900});pg=ctx.new_page()
    for l in('en','ur'):
        pg.goto(B+path(l,'contact'))
        pg.click('#enq button');e1=pg.evaluate("[...document.querySelectorAll('#enq .er')].filter(x=>x.textContent).length")
        pg.evaluate("window.__submitCount=0;document.getElementById('enq').addEventListener('submit',()=>window.__submitCount++,true)")
        pg.fill('#f1','Test name');pg.fill('#f2','03122833429');pg.select_option('#f3',index=1);pg.fill('#f4','Hello')
        r=pg.evaluate("()=>({st:document.querySelector('#enq [role=status]').textContent,v:document.getElementById('f4').value,fs:parseFloat(getComputedStyle(document.querySelector('#enq label')).fontSize),dir:getComputedStyle(document.querySelector('#enq label')).direction,ta:getComputedStyle(document.querySelector('#enq label')).textAlign,ic:document.querySelector('.row .ic').getBoundingClientRect().left>document.querySelector('.row h3').getBoundingClientRect().left,values:[...document.querySelectorAll('#enq [data-req]')].map(x=>({id:x.id,value:x.value,invalid:x.getAttribute('aria-invalid'),error:x.parentElement.querySelector('.er').textContent})),errorsAfter:[...document.querySelectorAll('#enq .er')].filter(x=>x.textContent).length,submitCount:window.__submitCount,wa:document.getElementById('enq').dataset.wa,lang:document.getElementById('enq').dataset.lang})")
        pg.route("https://wa.me/**",lambda route:route.abort())
        with pg.expect_request(lambda request:request.url.startswith('https://wa.me/'),timeout=10000) as request_info:
            pg.click('#enq button')
        opened_url=request_info.value.url
        r['url']=opened_url
        try:
            from urllib.parse import urlparse,parse_qs
            msg=parse_qs(urlparse(r['url']).query).get('text',[''])[0]
        except Exception:msg=''
        expected=('دی ایس جے اکیڈمی' in msg and 'Test name' in msg and '03122833429' in msg and 'Hello' in msg) if l=='ur' else ('New enquiry' in msg and 'Test name' in msg and '03122833429' in msg and 'Hello' in msg)
        ok(f'{l} form: all four fields required; WhatsApp URL contains enquiry; entries kept',e1==4 and r['url'].startswith('https://wa.me/923122833429?text=') and expected and r['v']=='Hello',{'initial_errors':e1,'errors_after_submit':r['errorsAfter'],'field_states':r['values'],'submit_events':r['submitCount'],'form_wa':r['wa'],'form_lang':r['lang'],'status':r['st'],'url':r['url'],'message':msg})
        if l=='ur':ok('ur contact: icons right of text; form labels larger, RTL, start(right)-aligned',r['ic'] and r['fs']>20 and r['dir']=='rtl' and r['ta']=='start',r)
    pg.goto(B+'/ur/admissions/');v=pg.evaluate("()=>[...document.querySelectorAll('.st')].map(s=>{const n=s.querySelector('.num').getBoundingClientRect(),h=s.querySelector('h3').getBoundingClientRect(),b=s.getBoundingClientRect();return [n.left>h.left,Math.abs((n.top+n.bottom)/2-(b.top+b.bottom)/2)<8]})");ok('ur admissions: step numbers on far right, vertically centred',all(a and b for a,b in v),v)
    pg.goto(B+'/en/contact/');h=pg.evaluate("[...document.querySelectorAll('a')].map(a=>a.href)");ok('contact links: tel, WhatsApp, Maps, Instagram, Facebook exact',all(x in h for x in('tel:+923122833429','https://wa.me/923122833429','https://maps.app.goo.gl/KCZ2kx9MxBBRGUBq6','https://www.instagram.com/thesjacademy/','https://www.facebook.com/p/The-SJ-Academy-61592103922502/')))
    ok('English contact email: visible and opens mail app', 'thesjacademy@gmail.com' in pg.locator('body').inner_text() and pg.locator('a[href="mailto:thesjacademy@gmail.com"]').count()==2)
    pg.goto(B+'/ur/contact/');ok('Urdu contact email: visible and opens mail app', 'thesjacademy@gmail.com' in pg.locator('body').inner_text() and pg.locator('a[href="mailto:thesjacademy@gmail.com"]').count()==2)
    pg.goto(B+'/en/');pg.keyboard.press('Tab');f1=pg.evaluate("document.activeElement.className");[pg.keyboard.press('Tab') for _ in range(3)];ow=pg.evaluate("parseFloat(getComputedStyle(document.activeElement).outlineWidth)");ok('keyboard: skip link first, visible focus outline',f1=='skip' and ow>=2,(f1,ow))
    ctx.close();ctx=br.new_context(viewport={'width':1440,'height':900},reduced_motion='reduce');pg=ctx.new_page();pg.goto(B+'/en/');q=pg.evaluate("()=>[[...document.querySelectorAll('.rv')].every(e=>getComputedStyle(e).opacity==='1'),getComputedStyle(document.querySelector('.mt2')).animationName]");ok('reduced motion: content visible, marquee stopped',q[0] and q[1]=='none',q);ctx.close();br.close()
stop_server()
f=sum(1 for r in res if r[1]=='FAIL')
open(REPORT,'w',encoding='utf8').write(f'# QA report (generated by qa.py)\nStatus: Implemented (reported). Tested (reported): automated checks run by the build author. Independently verified: NO. Accepted: NO.\nEnvironment: headless Chromium {ver} via Playwright, build served locally from dist/. Reported by the build author; not independently verified.\nResult: {len(res)-f} passed, {f} failed.\n\n| Check | Result | Detail |\n|---|---|---|\n'+'\n'.join(f'| {a} | {b} | {c.replace("|","/")} |' for a,b,c in res)+'''

## Not performed
- Safari/Firefox and real phones or tablets; screen-reader testing; Lighthouse/CLS measurement.
- Reachability of external sites (maps, Instagram, Facebook) and real tel/WhatsApp hand-off: sandbox has no general internet, so only the link targets were checked. The Google Maps embed itself was not rendered.
- Automatic detection of clipped Urdu dots/diacritics: only visual review of sample screenshots in qa-evidence/.
- Live WhatsApp app launch and actual message delivery were not performed; automated QA verifies the generated prefilled WhatsApp URL and does not send a message.
- Independent verification (the project is not independently verified or accepted).
- Logo legibility is judged from measured pixel sizes and a visual look at sample screenshots only.
''')
print(len(res)-f,'passed',f,'failed');[print(r) for r in res if r[1]=='FAIL']
if f:
    sys.exit(1)
