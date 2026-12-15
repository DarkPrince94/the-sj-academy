(()=>{const K='sj-theme',h=document.documentElement;
const hr=()=>+new Intl.DateTimeFormat('en-GB',{hour:'numeric',hourCycle:'h23',timeZone:'Asia/Karachi'}).format(new Date());
const get=()=>{try{return localStorage.getItem(K)||'auto'}catch(e){return'auto'}};
const apply=()=>{const m=get(),x=hr();h.dataset.theme=m==='auto'?(x>=6&&x<18?'light':'dark'):m;h.dataset.mode=m;
document.querySelectorAll('[data-th]').forEach(b=>b.setAttribute('aria-pressed',String(b.dataset.th===m)))};
window.SJ={set:m=>{try{localStorage.setItem(K,m)}catch(e){}apply()},apply};
apply();setInterval(()=>{if(get()==='auto')apply()},6e4);document.addEventListener('DOMContentLoaded',apply)})();
