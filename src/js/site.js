(()=>{const d=document,h=d.documentElement;h.classList.add('js');
try{localStorage.setItem('sj-lang',h.lang)}catch(e){}
d.querySelectorAll('.lg a').forEach(a=>a.addEventListener('click',()=>{try{localStorage.setItem('sj-lang',a.lang)}catch(e){}}));
const b=d.querySelector('.mt'),n=d.getElementById('nav');
if(b&&n){
const cl=()=>{n.classList.remove('open');b.setAttribute('aria-expanded','false')};
b.addEventListener('click',()=>{const o=!n.classList.contains('open');n.classList.toggle('open',o);b.setAttribute('aria-expanded',String(o))});
n.addEventListener('click',e=>{if(e.target.closest('a'))cl()});
d.addEventListener('keydown',e=>{if(e.key==='Escape'&&n.classList.contains('open')){cl();b.focus()}});
}
d.querySelectorAll('[data-th]').forEach(x=>x.addEventListener('click',()=>SJ.set(x.dataset.th)));
const R=d.querySelectorAll('.rv');
if('IntersectionObserver' in window){const o=new IntersectionObserver(es=>es.forEach(e=>{if(e.isIntersecting){e.target.classList.add('in');o.unobserve(e.target)}}),{rootMargin:'0px 0px -8% 0px'});R.forEach(x=>o.observe(x));setTimeout(()=>R.forEach(x=>x.classList.add('in')),3000)}else R.forEach(x=>x.classList.add('in'));
const f=d.getElementById('enq');
if(f){const st=f.querySelector('[role=status]'),M=f.dataset;
f.addEventListener('submit',async e=>{e.preventDefault();let bad=0;
f.querySelectorAll('[data-req]').forEach(i=>{const v=i.value.trim(),ok=i.type==='tel'?v.replace(/\D/g,'').length>=10:!!v;i.setAttribute('aria-invalid',String(!ok));i.parentElement.querySelector('.er').textContent=ok?'':(i.type==='tel'?M.ep:M.er);if(!ok)bad++});
if(bad){st.textContent=M.eb;f.querySelector('[aria-invalid=true]').focus();return}
if(!M.endpoint){st.textContent=M.na;return}
try{const r=await fetch(M.endpoint,{method:'POST',headers:{'Content-Type':'application/json',Accept:'application/json'},body:JSON.stringify(Object.fromEntries(new FormData(f)))});if(!r.ok)throw 0;st.textContent=M.ok;f.reset()}catch(x){st.textContent=M.fail}})}})();
