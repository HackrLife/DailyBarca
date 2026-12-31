// Small messages at the bottom of the page.
const toast=document.querySelector('.toast');let timer;
const say=m=>{toast.textContent=m;toast.classList.add('on');clearTimeout(timer);timer=setTimeout(()=>toast.classList.remove('on'),3200)};

// Share buttons use the edition's permanent address.
const link=document.querySelector('link[rel=canonical]')?.href||location.href.split(/[?#]/)[0],name=document.querySelector('h1')?.textContent.trim()||document.title;
document.querySelectorAll('[data-share]').forEach(a=>{const k=a.dataset.share;
if(k==='copy')a.addEventListener('click',e=>{e.preventDefault();const ok=()=>say('Link copied.'),no=()=>say(link);navigator.clipboard?navigator.clipboard.writeText(link).then(ok,no):no()});
else{a.href=k==='x'?'https://x.com/intent/post?text='+encodeURIComponent(name)+'&url='+encodeURIComponent(link):'https://wa.me/?text='+encodeURIComponent(name+' '+link);a.target='_blank';a.rel='noopener'}});

// Email sign-up is not connected yet. Every sign-up box says so before anyone types, and nothing is saved or sent.
document.querySelectorAll('form').forEach(f=>{const box=f.closest('.hero,.cta,.end,.sub')||f.parentElement,p=box.querySelector('.proof')||box.querySelector('p');
if(p)p.textContent='Email sign-up opens soon. Until then, read a new edition here every morning.';
f.addEventListener('submit',e=>{e.preventDefault();say('Email sign-up opens soon. Your address was not saved.')})});

// Light and dark mode. X posts are redrawn because their theme is fixed when they load.
const root=document.documentElement,mode=document.querySelector('.mode'),posts=[...document.querySelectorAll('.em.x')].map(e=>[e,e.innerHTML]);
const paint=redraw=>{const d=root.dataset.theme==='dark';mode.setAttribute('aria-label',d?'Switch to light mode':'Switch to dark mode');
if(d||redraw)posts.forEach(([e,h])=>{e.innerHTML=h.replace('data-theme="light"','data-theme="'+(d?'dark':'light')+'"')});if(redraw&&window.twttr&&twttr.widgets)twttr.widgets.load()};
mode.addEventListener('click',()=>{root.dataset.theme=root.dataset.theme==='dark'?'light':'dark';try{localStorage.setItem('theme',root.dataset.theme)}catch(e){}paint(true)});paint(false);

// Polls: the choice is marked on this page only. No results are shown, because votes are not counted yet.
document.querySelectorAll('[data-poll]').forEach(p=>{const bs=[...p.querySelectorAll('button')];bs.forEach(b=>{b.setAttribute('aria-pressed','false');b.addEventListener('click',()=>{bs.forEach(o=>{o.classList.toggle('mine',o===b);o.setAttribute('aria-pressed',o===b)});p.querySelector('.pnote').textContent="That's your pick. Votes aren't counted yet, so there are no results to show."})})});
