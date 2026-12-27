import re,os,shutil,json,html,subprocess
from PIL import Image
import numpy as np
SITE=os.environ.get('SITE','https://YOUR-DOMAIN').rstrip('/');EP=os.environ.get('FORM_ENDPOINT','');BASE_PATH=os.environ.get('BASE_PATH','').rstrip('/')
def asset(path): return BASE_PATH+'/'+path.lstrip('/')
ROOT=os.path.dirname(os.path.abspath(__file__));S=ROOT+'/src';OUT=os.environ.get('OUT',ROOT+'/dist')
LOG=S+'/content/The_SJ_Academy_Master_Development_Log_v1.3.md'
MAP='<iframe src="https://www.google.com/maps/embed?pb=!1m18!1m12!1m3!1d3619.366556403548!2d67.049403!3d24.885475399999997!2m3!1f0!2f0!3f0!3m2!1i1024!2i768!4f13.1!3m3!1m2!1s0x3eb33fc46aa80335%3A0xb6bebb96826dfd72!2sTHE%20SJ%20ACADEMY!5e0!3m2!1sen!2s!4v1797274283742!5m2!1sen!2s" title="{t}" style="border:0" allowfullscreen="" loading="lazy" referrerpolicy="strict-origin-when-cross-origin"></iframe>'
MAPLINK='https://maps.app.goo.gl/KCZ2kx9MxBBRGUBq6'
EMAIL='thesjacademy@gmail.com'
IG='https://www.instagram.com/thesjacademy/';FB='https://www.facebook.com/p/The-SJ-Academy-61592103922502/'
E=html.escape
def cl(s):
    s=s.replace('`','').replace('**','').strip()
    return s[1:-1].strip() if s[:1]=='“' and s[-1:]=='”' else s
L=open(LOG,encoding='utf8').read().split('\n')
D={'en':{},'ur':{}};sec=lg=None
for ln in L:
    if ln.startswith('## 7.'):break
    m=re.match(r'### Section (\d\d)',ln)
    if m:sec=int(m[1]);lg=None;continue
    if ln.strip() in('**English**','**Urdu**'):
        lg='en' if 'Eng' in ln else 'ur';D[lg][sec]=[];continue
    m=re.match(r'^(\s*)- (.*)$',ln)
    if not lg or not m:continue
    t=m[2]
    if m[1]:D[lg][sec].append(('sub',cl(t)));continue
    s=re.match(r'^(\d\d) (.+?) — (.+)$',t)
    if s:D[lg][sec].append(('step',[s[1],cl(s[2]),cl(s[3])]));continue
    k=re.match(r'^([^:]+?):\s*(.*)$',t)
    if k:D[lg][sec].append((k[1].strip(),cl(k[2])))
def G(l,s,k,n=0):
    r=[v for a,v in D[l][s] if a.lower()==k.lower()];return r[n] if len(r)>n else ''
def STEPS(l,s):return [v for a,v in D[l][s] if a=='step']
def SUBS(l,s):return [v for a,v in D[l][s] if a=='sub']
def KV(l,s):
    o=[];c=None
    for a,v in D[l][s]:
        a=a.lower()
        if a in('label','headline','intro','closing','step','sub'):continue
        if l=='ur':
            if a.endswith('heading'):c=[v,''];o.append(c)
            elif a.endswith('body') and c:c[1]=v
        else:o.append([a and [k for k,x in D[l][s] if k.lower()==a][0],v])
    return o
PG={'':'Home','about':'About','academics':'Academics','skills-training':'Skills & Training','admissions':'Admissions','contact':'Contact'}
SEO={'en':{},'ur':{}};g=None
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
        if c[0] in PG.values():SEO[g][c[0]]=(c[1],c[2])
assert all(len(SEO[x])==6 for x in SEO),SEO
M={'en':dict(nav=['Home','About','Academics','Skills & Training','Admissions','Contact'],skip='Skip to content',menu='Menu',th=['Auto','Light','Dark'],lang='Language',alt={'home':'A student studying at a desk in front of a chalkboard','admissions':'A woman and a man sitting at a table talking'},more='Learn more',maps='Open in Google Maps',nf='Page not found',er='Please fill in this field.',ep='Please enter a valid phone number.',eb='Please correct the highlighted fields.',wa='923122833429',ready='WhatsApp is opening with your enquiry. Review the message and press Send in WhatsApp.',fail='WhatsApp could not be opened. Please use the WhatsApp contact link above.',note='Your enquiry will open in WhatsApp. Review the message and press Send to submit it.',opts=['O Levels','Sindh Board','English Language','MS Office','Digital & IT Skills'],soc='Follow us',ft='Contact',email='Email',brand='The SJ Academy'),
'ur':dict(nav=['ہوم','ہمارے بارے میں','تعلیمی پروگرام','ہنر اور تربیت','داخلے','رابطہ کریں'],skip='مواد پر جائیں',menu='مینو',th=['خودکار','روشن','تاریک'],lang='زبان',alt={'home':'چاک بورڈ کے سامنے میز پر پڑھتا ہوا طالب علم','admissions':'میز پر بیٹھے بات کرتے ہوئے ایک خاتون اور ایک مرد'},more='مزید جانیں',maps='گوگل میپس میں کھولیں',nf='صفحہ نہیں ملا',er='براہِ کرم یہ خانہ پُر کریں۔',ep='براہِ کرم درست فون نمبر درج کریں۔',eb='براہِ کرم نمایاں خانوں کو درست کریں۔',wa='923122833429',ready='آپ کی درخواست واٹس ایپ میں کھل رہی ہے۔ پیغام کا جائزہ لیں اور بھیجنے کے لیے واٹس ایپ میں Send دبائیں۔',fail='واٹس ایپ نہیں کھل سکا۔ براہِ کرم اوپر موجود واٹس ایپ رابطہ استعمال کریں۔',note='آپ کی درخواست واٹس ایپ میں کھلے گی۔ پیغام کا جائزہ لے کر بھیجنے کے لیے واٹس ایپ میں Send دبائیں۔',opts=['او لیولز','سندھ بورڈ','انگریزی زبان','ایم ایس آفس','ڈیجیٹل اور آئی ٹی ہنر'],soc='ہمیں فالو کریں',ft='رابطہ',email='ای میل',brand='دی ایس جے اکیڈمی')}
def u(l,s=''):return BASE_PATH+f'/{l}/'+(s+'/' if s else '')
def iso(s):
    s=E(s);s=re.sub(r'(\+?\d[\d ]{8,}\d|F 199 A)',r'<bdi dir="ltr">\1</bdi>',s);return s
def tel(s):return f'<a class="tl" href="tel:+923122833429">{iso(s)}</a>'
ARW='<span class="ar" aria-hidden="true">→</span>'
IC={'p':'<path d="M5 4h4l2 5-2.5 1.5a11 11 0 0 0 5 5L15 13l5 2v4a2 2 0 0 1-2 2A16 16 0 0 1 3 6a2 2 0 0 1 2-2z"/>','c':'<circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/>','m':'<path d="M12 21s7-6.2 7-12a7 7 0 0 0-14 0c0 5.8 7 12 7 12z"/><circle cx="12" cy="9" r="2.5"/>','e':'<rect x="3" y="5" width="18" height="14" rx="2"/><path d="m3 7 9 6 9-6"/>'}
def ico(k):return f'<svg class="ic" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{IC[k]}</svg>'
def pill(t):return f'<p class="pill">{E(t)}</p>' if t else ''
def head(l,s,h='h2',cls=''):
    return f'<header class="sh rv">{pill(G(l,s,"label"))}<{h} class="{cls}">{E(G(l,s,"headline"))}</{h}></header>'
def link(l,slug,cls='btn s'):return f'<a class="{cls}" href="{u(l,slug)}">{E(M[l]["nav"][list(PG).index(slug)])} {ARW}</a>'
def ph(f,alt,cls=''):return f'<figure class="ph {cls} rv"><img src="{BASE_PATH}/assets/img/{f}" alt="{E(alt)}" width="1200" height="1500" loading="lazy"></figure>'
def steps(l):
    return '<ol class="steps">'+''.join(f'<li class="st rv"><span class="num">{n}</span><div><h3>{E(t)}</h3><p>{E(b)}</p></div></li>' for n,t,b in STEPS(l,6))+'</ol>'
def cta6(l, extra_class=''):
    ct=G(l,6,'CTA text') or G(l,6,'CTA body');pn=G(l,6,'CTA panel');cn=G(l,6,'Contact') or G(l,6,'Contact line')
    classes='cta rv'+(f' {extra_class}' if extra_class else '')
    return f'<section class="{classes}"><div class="w"><h2>{E(G(l,6,"CTA heading"))}</h2><p class="lead">{E(ct)}</p><p class="big">{E(pn)}</p><p class="cn">{tel(cn)}</p></div></section>'
def home(l):
    h=lambda k:G(l,1,k)
    cta=h('CTAs').split(' / ')
    eb=h('Eyebrow')
    mq=[k if l=='en' else k for k,_ in KV(l,3)+KV(l,4)]
    mqh=''.join(f'<span>{E(x)}</span>' for x in mq)
    hero=f'''<section class="hero"><div class="ghost" aria-hidden="true">SJ</div><div class="w hg"><div class="ht">{pill(eb)}<h1>{E(h("Headline"))}</h1><p class="acc big">{E(h("Supporting heading"))}</p><p class="lead">{E(h("Body"))}</p><p class="cs"><a class="btn p" href="{u(l,"academics")}">{E(cta[0])}</a> <a class="btn s" href="{u(l,"contact")}">{E(cta[1])}</a></p><p class="loc">{E(h("Location"))}</p></div><figure class="ph hi"><img src="{BASE_PATH}/assets/img/home.jpg" alt="{E(M[l]["alt"]["home"])}" width="1200" height="1500" fetchpriority="high"></figure></div></section>
<div class="mq" aria-hidden="true"><div class="mt2">{mqh*4}</div></div>'''
    s2=f'''<section class="sec"><div class="w two">{head(l,2)}<div class="rv">{"".join(f"<p class=lead>{E(G(l,2,f'Paragraph {i}'))}</p>" for i in (1,2,3))}<p class="big acc">{E(G(l,2,"Closing"))}</p></div></div></section>'''
    c3=''.join(f'<article class="cd rv"><h3>{E(t)}</h3><p>{E(b)}</p></article>' for t,b in KV(l,3))
    s3=f'''<section class="sec inv"><div class="w">{head(l,3)}<p class="lead rv">{E(G(l,3,"Intro"))}</p><div class="grid2">{c3}</div><p class="big rv">{E(G(l,3,"Closing"))}</p><p>{link(l,"academics","btn p")}</p></div></section>'''
    r4=''.join(f'<li class="st rv"><span class="num">0{i+1}</span><div><h3>{E(t)}</h3><p>{E(b)}</p></div></li>' for i,(t,b) in enumerate(KV(l,4)))
    s4=f'''<section class="sec"><div class="w">{head(l,4)}<p class="lead rv">{E(G(l,4,"Intro"))}</p><ol class="steps">{r4}</ol><p class="big acc rv">{E(G(l,4,"Closing"))}</p><p>{link(l,"skills-training","btn p")}</p></div></section>'''
    c5=''.join(f'<article class="cd rv"><span class="num">0{i+1}</span><h3>{E(t)}</h3><p>{E(b)}</p></article>' for i,(t,b) in enumerate(KV(l,5)))
    s5=f'''<section class="sec inv"><div class="w">{head(l,5)}<p class="lead rv">{E(G(l,5,"Intro"))}</p><div class="grid4">{c5}</div><p class="big rv">{E(G(l,5,"Closing"))}</p></div></section>'''
    s6=f'''<section class="sec"><div class="w">{head(l,6)}<p class="lead rv">{E(G(l,6,"Intro"))}</p><h3 class="rv sub">{E(G(l,6,"Heading"))}</h3>{steps(l)}</div></section>{cta6(l,"home-cta")}<div class="w lk">{link(l,"admissions","btn p")}</div>'''
    return hero+s2+s3+s4+s5+s6
def admissions(l):
    return f'''<section class="pg"><div class="w two">{head(l,6,"h1")}<div>{ph("admissions.jpg",M[l]["alt"]["admissions"])}</div></div></section><section class="sec"><div class="w"><p class="lead rv">{E(G(l,6,"Intro"))}</p><h2 class="rv sub">{E(G(l,6,"Heading"))}</h2>{steps(l)}</div></section>{cta6(l,"admissions-cta")}<div class="w lk">{link(l,"contact","btn p")}</div>'''
def contact(l):
    g=lambda k:G(l,7,k);sb=SUBS(l,7)
    if l=='en':
        d=[x.split(': ',1) for x in sb[:3]];hrs=[x.split(': ',1) for x in sb[1][len(d[1][0])+2:].split('; ')];flds=g('Fields').rstrip('.').split('; ');plh=g('Placeholders').rstrip('.').split('; ')
        pl,hl,al=d[0][0],d[1][0],d[2][0];num=d[0][1]
    else:
        hrs=[x.split(': ',1) for x in sb[:2]];fp=[x.split(' — ') for x in sb[2:6]];flds=[a for a,b in fp];plh=[b for a,b in fp]
        pl,hl,al=g('Phone label').split(' — ')[0],g('Hours label'),g('Address label');num=g('Phone label').split(' — ')[1]
    addr=g('Our Location') if l=='en' else g('Address')
    if l=='en':addr=[x for x in sb if x.startswith('Our Location')][0].split(': ',1)[1]
    if l=='en':hrs=[x.split(': ',1) for x in [y for y in sb if y.startswith('Opening')][0].split(': ',1)[1].split('; ')]
    rows=f'''<div class="row rv">{ico("p")}<div><h3>{E(pl)}</h3><p><a class="tl" href="tel:+923122833429">{iso(num)}</a> · <a class="tl" href="https://wa.me/923122833429" rel="noopener" target="_blank">WhatsApp</a></p></div></div><div class="row rv">{ico("e")}<div><h3>{E(M[l]["email"])}</h3><p><a class="tl" href="mailto:{EMAIL}">{EMAIL}</a></p></div></div><div class="row rv">{ico("c")}<div><h3>{E(hl)}</h3>{"".join(f"<p>{E(a)}: {E(b)}</p>" for a,b in hrs)}</div></div><div class="row rv">{ico("m")}<div><h3>{E(al)}</h3><p>{iso(addr)}</p></div></div>'''
    sel=''.join(f'<option>{E(o)}</option>' for o in M[l]['opts'])
    f=lambda i,lab,ph_,ex='':f'<div class="fd"><label for="f{i}">{E(lab)}</label>{ex.format(i=i,p=E(ph_))}<span class="er" role="alert"></span></div>'
    form=f'''<form id="enq" class="f rv" novalidate data-wa="{M[l]["wa"]}" data-lang="{l}" data-er="{E(M[l]["er"])}" data-ep="{E(M[l]["ep"])}" data-eb="{E(M[l]["eb"])}" data-ready="{E(M[l]["ready"])}" data-fail="{E(M[l]["fail"])}"><h2>{E(g("Form heading"))}</h2><p>{E(g("Form intro"))}</p>{f(1,flds[0],plh[0],'<input id="f{i}" name="name" autocomplete="name" placeholder="{p}" data-req>')}{f(2,flds[1],plh[1],'<input id="f{i}" name="phone" type="tel" inputmode="tel" autocomplete="tel" placeholder="{p}" data-req>')}{f(3,flds[2],plh[2],'<select id="f{i}" name="programme" data-req><option value="">{p}</option>'+sel+'</select>')}{f(4,flds[3],plh[3],'<textarea id="f{i}" name="message" rows="5" placeholder="{p}" data-req></textarea>')}<button class="btn p" type="submit">{E(g("CTA"))}</button><p class="stt" role="status"></p><p class="note">{E(M[l]["note"])}</p></form>'''
    soc=f'<p class="soc"><a href="{IG}" target="_blank" rel="noopener" aria-label="Instagram — The SJ Academy">Instagram</a> <a href="{FB}" target="_blank" rel="noopener" aria-label="Facebook — The SJ Academy">Facebook</a></p>'
    return f'''<section class="pg"><div class="w">{head(l,7,"h1")}<p class="lead rv">{E(g("Intro"))}</p></div></section><section class="sec"><div class="w two"><div>{rows}{soc}</div><div class="rv"><h2>{E(g("Location heading"))}</h2><p>{E(g("Location copy"))}</p><div class="map">{MAP.format(t=E(g("Location heading")))}</div><p><a class="btn s" href="{MAPLINK}" target="_blank" rel="noopener">{E(M[l]["maps"])} {ARW}</a></p></div></div></section><section class="sec inv"><div class="w two"><div class="rv"><h2>{E(g("Question heading"))}</h2><p class="lead">{E(g("Question copy"))}</p><p class="big">{E(g("Closing"))}</p></div>{form}</div></section>'''
HP='header-' if os.environ.get('HEADER_LOGO','lockup')=='lockup' else ''
def mark_english_runs(markup):
    # Wrap Latin-script text nodes only; leave Urdu, markup and attributes untouched.
    words=re.compile(r"(?<![A-Za-z])([A-Za-z][A-Za-z0-9]*(?:[ \u00a0&’'.,:/+()@\\-–—]+[A-Za-z0-9]+)*)")
    return re.sub(r'>([^<>]+)<',lambda m:'>'+words.sub(lambda x:f'<bdi class="en-run" lang="en" dir="ltr">{x[1]}</bdi>',m[1])+'<',markup)

def layout(l,slug,body):
    o='ur' if l=='en' else 'en';t,d=SEO[l][PG[slug]];m=M[l]
    alt=''.join(f'<link rel="alternate" hreflang="{x}" href="{SITE}{u(x,slug)}">' for x in('en','ur'))+f'<link rel="alternate" hreflang="x-default" href="{SITE}/">'
    ld={"@context":"https://schema.org","@type":["EducationalOrganization","LocalBusiness"],"name":"The SJ Academy","url":SITE+u(l),"logo":SITE+BASE_PATH+"/assets/img/logo-light.png","image":SITE+BASE_PATH+"/assets/img/og.png","telephone":"+92 312 283 3429","email":EMAIL,"address":{"@type":"PostalAddress","streetAddress":"House F 199 A, Bihar Colony, Near Yadgar Fish, behind Bilal Autos, Jamshed Road 3","addressLocality":"Karachi","addressCountry":"PK"},"openingHoursSpecification":[{"@type":"OpeningHoursSpecification","dayOfWeek":["Monday","Tuesday","Wednesday","Thursday","Friday"],"opens":"15:00","closes":"21:00"}],"hasMap":MAPLINK,"sameAs":[IG,FB]}
    nav=''.join(f'<a href="{u(l,s)}"{" aria-current=page" if s==slug else ""}>{E(m["nav"][i])}</a>' for i,s in enumerate(PG))
    th=''.join(f'<button type="button" data-th="{k}" aria-pressed="false" aria-label="{E(m["th"][i])}" title="{E(m["th"][i])}">{["A","☀","☾"][i]}</button>' for i,k in enumerate(('auto','light','dark')))
    sw=f'<span class="lg" aria-label="{E(m["lang"])}"><a href="{u("en",slug)}" hreflang="en" lang="en"{" aria-current=true" if l=="en" else ""}>English</a><i>|</i><a href="{u("ur",slug)}" hreflang="ur" lang="ur"{" aria-current=true" if l=="ur" else ""}>اردو</a></span>'
    logo=lambda c,h='':f'<img class="{c}" src="{BASE_PATH}/assets/img/logo-{h}{"dark" if c=="ld" else "light"}.png" alt="{E(m["brand"])}" width="180" height="100">'
    hrsl=SUBS('en',7)
    ft=f'<footer class="ft"><div class="w fg"><div><a class="brand" href="{u(l)}">{logo("ll")}{logo("ld")}</a></div><div><p>{tel("0312 283 3429")}</p><p><a href="mailto:{EMAIL}">{EMAIL}</a></p><p>{iso(G(l,7,"Our Location") if l=="en" else G(l,7,"Address"))}</p></div><div><p>{E(m["soc"])}</p><p class="soc"><a href="{IG}" target="_blank" rel="noopener">Instagram</a> <a href="{FB}" target="_blank" rel="noopener">Facebook</a></p></div></div><p class="w cp">© 2026 {E(m["brand"])}</p></footer>'
    page=f'''<!doctype html><html lang="{l}" dir="{"rtl" if l=="ur" else "ltr"}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{E(t)}</title><meta name="description" content="{E(d)}"><link rel="canonical" href="{SITE}{u(l,slug)}">{alt}<meta property="og:type" content="website"><meta property="og:title" content="{E(t)}"><meta property="og:description" content="{E(d)}"><meta property="og:url" content="{SITE}{u(l,slug)}"><meta property="og:image" content="{SITE}{BASE_PATH}/assets/img/og.png"><meta property="og:locale" content="{l}_PK"><meta property="og:locale:alternate" content="{o}_PK"><meta name="twitter:card" content="summary_large_image"><link rel="icon" href="{BASE_PATH}/assets/img/favicon-32.png" sizes="32x32"><link rel="apple-touch-icon" href="{BASE_PATH}/assets/img/favicon-192.png"><link rel="preload" href="{BASE_PATH}/assets/fonts/{"gulzar-regular" if l=="ur" else "anton"}.{"ttf" if l=="ur" else "woff2"}" as="font" type="{"font/ttf" if l=="ur" else "font/woff2"}" crossorigin><link rel="stylesheet" href="{BASE_PATH}/assets/css/style.css"><script src="{BASE_PATH}/assets/js/theme.js"></script><script type="application/ld+json">{json.dumps(ld,ensure_ascii=False)}</script></head><body><a class="skip" href="#main">{E(m["skip"])}</a><header class="hd"><div class="w hb"><a class="brand" href="{u(l)}">{logo("ll",HP)}{logo("ld",HP)}</a><nav id="nav" aria-label="{E(m["menu"])}">{nav}</nav><div class="ctl">{sw}<span class="thm" role="group">{th}</span><button class="mt" type="button" aria-expanded="false" aria-controls="nav" aria-label="{E(m["menu"])}"><span></span><span></span></button></div></div></header><main id="main">{body}</main>{ft}<script src="{BASE_PATH}/assets/js/site.js" defer></script></body></html>'''
    if l=='ur':
        before,tail=page.split('</header>',1)
        visible,script=tail.split('<script src=',1)
        page=before+'</header>'+mark_english_runs(visible)+'<script src='+script
    return page

def parse_cp():
    t=open(S+'/content/SJ_Academy_About_Academics_Skills_Training_Final_Copy.md',encoding='utf8').read().split('## IMPLEMENTATION NOTES')[0]
    out={};P=re.split(r'^# \d\. (.+?)\s*$',t,flags=re.M)
    for name,body in zip(P[1::2],P[2::2]):
        slug={'ABOUT':'about','ACADEMICS':'academics','SKILLS & TRAINING':'skills-training'}[name.strip()]
        B=re.split(r'^## (English|اردو)\s*$',body,flags=re.M)
        for lg,txt in zip(B[1::2],B[2::2]):
            secs=[]
            for ch in re.split(r'^### ',txt,flags=re.M)[1:]:
                h,_,rest=ch.partition('\n');rest=rest.split('\n---')[0];it=[];pa=[];bo=[]
                for p in re.split(r'\n\s*\n',rest.strip()):
                    p=p.strip()
                    if not p:continue
                    m=re.match(r'^\*\*(.+?)\*\*\s*\n(.+)$',p,re.S)
                    if m:it.append((m[1].strip(),m[2].strip()))
                    elif re.match(r'^\*\*(.+)\*\*$',p):bo.append(p[2:-2].strip())
                    else:pa.append(p)
                secs.append(dict(h=h.strip(),items=it,paras=pa,bold=bo))
            out[(slug,'en' if lg=='English' else 'ur')]=secs
    return out
CP=parse_cp()
IMG={'about':('founder.jpeg','top'),'academics':('academics.jpg',''),'skills-training':('skills-training.jpg','')}
IMG2={'academics':'academics1.jpg','skills-training':'skills-training1.jpg'}
ALT={'en':{'founder.jpeg':'M. Bilal, founder of The SJ Academy, standing beside the Academy sign','academics.jpg':'A man using a drawing tablet and stylus at a desk','academics1.jpg':'A man in a black shirt working on a laptop','skills-training.jpg':'A laptop and a notebook on a round table','skills-training1.jpg':'A computer, a laptop and open books on a white table'},
'ur':{'founder.jpeg':'ایم بلال، دی ایس جے اکیڈمی کے بانی، اکیڈمی کے سائن کے ساتھ','academics.jpg':'میز پر ڈرائنگ ٹیبلٹ اور سٹائلس استعمال کرتا ہوا ایک شخص','academics1.jpg':'لیپ ٹاپ پر کام کرتا ہوا سیاہ قمیض والا شخص','skills-training.jpg':'گول میز پر رکھا لیپ ٹاپ اور نوٹ بک','skills-training1.jpg':'سفید میز پر کمپیوٹر، لیپ ٹاپ اور کھلی کتابیں'}}
def dedicated(l,slug):
    S=CP[(slug,l)];t=S[0];cs=S[-1];f1,pos=IMG[slug]
    o=f'<section class="pg"><div class="w two"><div class="rv"><h1>{E(t["h"])}</h1>'+''.join(f'<p class="big acc">{E(b)}</p>' for b in t['bold'])+''.join(f'<p class="lead">{E(p)}</p>' for p in t['paras'])+f'</div>{ph(f1,ALT[l][f1],pos)}</div></section>'
    for s in S[1:-1]:
        if s['items']:
            rows=''.join(f'<li class="st rv"><span class="num">0{k+1}</span><div><h3>{E(a)}</h3><p>{E(b)}</p></div></li>' for k,(a,b) in enumerate(s['items']))
            o+=f'<section class="sec inv"><div class="w"><h2 class="rv">{E(s["h"])}</h2>'+''.join(f'<p class="lead">{E(p)}</p>' for p in s['paras'])+f'<ol class="steps">{rows}</ol></div></section>'
        else:
            o+=f'<section class="sec"><div class="w two"><h2 class="rv">{E(s["h"])}</h2><div class="rv">'+''.join(f'<p class="lead">{E(p)}</p>' for p in s['paras'])+''.join(f'<p class="big acc">{E(b)}</p>' for b in s['bold'])+'</div></div></section>'
    if slug in IMG2:o+=f'<div class="w">{ph(IMG2[slug],ALT[l][IMG2[slug]],"wide")}</div>'
    nxt=['academics','skills-training'] if slug=='about' else ['admissions']
    return o+f'<section class="cta"><div class="w"><p class="big">{E(cs["bold"][0])}</p><p>'+''.join(link(l,x) for x in nxt+['contact'])+'</p></div></section>'
CSS=open(S+'/css/style.css',encoding='utf8').read();JS=open(S+'/js/site.js',encoding='utf8').read();TH=open(S+'/js/theme.js',encoding='utf8').read()
shutil.rmtree(OUT,ignore_errors=True)
os.makedirs(OUT,exist_ok=True)
shutil.copy(ROOT+'/google1fcfe7a98b8bf550.html',OUT+'/google1fcfe7a98b8bf550.html')
shutil.copy(ROOT+'/BingSiteAuth.xml',OUT+'/BingSiteAuth.xml')
for d in('assets/css','assets/js','assets/fonts','assets/img','en','ur'):os.makedirs(f'{OUT}/{d}',exist_ok=True)
CSS=CSS.replace('url(/assets/',f'url({BASE_PATH}/assets/')
open(f'{OUT}/assets/css/style.css','w').write(CSS);open(f'{OUT}/assets/js/site.js','w').write(JS);open(f'{OUT}/assets/js/theme.js','w').write(TH)
from fontTools.ttLib import TTFont
tf=TTFont(S+'/assets/fonts/AASameerQamri-Regular.ttf');shutil.copy(S+'/assets/fonts/AASameerQamri-Regular.ttf',f'{OUT}/assets/fonts/aa-sameer-qamri.ttf');tf.flavor='woff2';tf.save(f'{OUT}/assets/fonts/aa-sameer-qamri.woff2')
shutil.copy(S+'/assets/fonts/Gulzar-Regular.ttf',f'{OUT}/assets/fonts/gulzar-regular.ttf')
shutil.copy(S+'/assets/fonts/anton.woff2',f'{OUT}/assets/fonts/anton.woff2');shutil.copy(S+'/assets/fonts/inter.woff2',f'{OUT}/assets/fonts/inter.woff2')
from PIL import ImageOps
for f in os.listdir(S+'/assets/img'):
    im=ImageOps.exif_transpose(Image.open(f'{S}/assets/img/{f}')).convert('RGB')
    if im.width>1600:im=im.resize((1600,round(im.height*1600/im.width)),Image.LANCZOS)
    im.save(f'{OUT}/assets/img/{f}',quality=82,optimize=True,progressive=True)
lo=Image.open(S+'/assets/logo/The_SJ_Academy_Logo.png').convert('RGBA');lo=lo.crop((92,115,1606,812));lo.save(f'{OUT}/assets/img/logo-light.png',optimize=True)
a=np.array(lo);rgb=a[...,:3].astype(int);dk=((rgb.max(2)-rgb.min(2))<45)&(rgb.mean(2)<120);a[dk,:3]=255;Image.fromarray(a).save(f'{OUT}/assets/img/logo-dark.png',optimize=True)
rows=(np.array(lo)[...,3]>20).any(1);bands=[];st=None
for y,v in enumerate(rows):
    if v and st is None:st=y
    if not v and st is not None:bands.append((st,y));st=None
if st is not None:bands.append((st,len(rows)))
assert len(bands)>=2 and bands[-1][1]-bands[-1][0]<80,bands
cut=bands[-2][1]+4
for n in('light','dark'):
    im=Image.open(f'{OUT}/assets/img/logo-{n}.png');im.crop((0,0,im.width,cut)).save(f'{OUT}/assets/img/logo-header-{n}.png',optimize=True)
print('tagline band',bands[-1],'of',len(rows),'-> header crop height',cut)
mk=Image.open(S+'/assets/logo/The_SJ_Academy_Logo.png').convert('RGBA').crop((480,100,1040,760));sq=Image.new('RGBA',(700,700),'white');sq.alpha_composite(mk,(70,20))
sq.resize((192,192),Image.LANCZOS).save(f'{OUT}/assets/img/favicon-192.png');sq.resize((32,32),Image.LANCZOS).save(f'{OUT}/assets/img/favicon-32.png')
og=Image.new('RGBA',(1200,630),'white');w=lo.resize((900,int(900*lo.height/lo.width)),Image.LANCZOS);og.alpha_composite(w,(150,(630-w.height)//2));og.convert('RGB').save(f'{OUT}/assets/img/og.png',optimize=True)
for l in('en','ur'):
    for s,fn in(('',home),('about',lambda l:dedicated(l,'about')),('academics',lambda l:dedicated(l,'academics')),('skills-training',lambda l:dedicated(l,'skills-training')),('admissions',admissions),('contact',contact)):
        p=f'{OUT}/{l}/'+(s+'/' if s else '');os.makedirs(p,exist_ok=True);open(p+'index.html','w',encoding='utf8').write(layout(l,s,fn(l)))
t,d=SEO['en']['Home']
open(f'{OUT}/index.html','w',encoding='utf8').write(f'<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{E(t)}</title><meta name="description" content="{E(d)}"><link rel="canonical" href="{SITE}{BASE_PATH}/"><link rel="alternate" hreflang="en" href="{SITE}{u("en")}"><link rel="alternate" hreflang="ur" href="{SITE}{u("ur")}"><link rel="alternate" hreflang="x-default" href="{SITE}{BASE_PATH}/"><link rel="icon" href="{BASE_PATH}/assets/img/favicon-32.png"><link rel="stylesheet" href="{BASE_PATH}/assets/css/style.css"><script src="{BASE_PATH}/assets/js/theme.js"></script></head><body class="root"><main><img src="{BASE_PATH}/assets/img/logo-light.png" class="ll" alt="The SJ Academy" width="360" height="200"><img src="{BASE_PATH}/assets/img/logo-dark.png" class="ld" alt="The SJ Academy" width="360" height="200"><p class="lg big"><a href="{BASE_PATH}/en/" hreflang="en" lang="en">English</a><i>|</i><a href="{BASE_PATH}/ur/" hreflang="ur" lang="ur">اردو</a></p></main><script>try{{var l=localStorage.getItem("sj-lang")||((navigator.language||"").slice(0,2)==="ur"?"ur":"en");location.replace("{BASE_PATH}/"+l+"/")}}catch(e){{}}</script></body></html>')
open(f'{OUT}/404.html','w',encoding='utf8').write(layout('en','',f'<section class="pg"><div class="w"><h1>404</h1><p class="lead">Page not found · صفحہ نہیں ملا</p><p><a class="btn p" href="{BASE_PATH}/en/">English</a> <a class="btn s" href="{BASE_PATH}/ur/">اردو</a></p></div></section>').replace('<link rel="canonical"','<meta name="robots" content="noindex"><link rel="canonical"'))
sl=''.join(f'<url><loc>{SITE}{u(l,s)}</loc>'+''.join(f'<xhtml:link rel="alternate" hreflang="{x}" href="{SITE}{u(x,s)}"/>' for x in('en','ur'))+'</url>' for s in PG for l in('en','ur') if os.path.exists(f'{OUT}/{l}/{s}/index.html' if s else f'{OUT}/{l}/index.html'))
open(f'{OUT}/sitemap.xml','w').write(f'<?xml version="1.0" encoding="UTF-8"?><urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">{sl}</urlset>')
open(f'{OUT}/robots.txt','w').write(f'User-agent: *\nAllow: /\nSitemap: {SITE}{BASE_PATH}/sitemap.xml\n')
print('ok',sorted(os.listdir(OUT)),sum(os.path.getsize(os.path.join(r,f)) for r,_,fs in os.walk(OUT) for f in fs)//1024,'KB')
