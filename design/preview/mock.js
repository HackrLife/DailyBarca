// Mockup only: links and forms that are not built yet explain themselves.
const toast=document.querySelector('.toast');let timer;
const say=m=>{toast.textContent=m;toast.classList.add('on');clearTimeout(timer);timer=setTimeout(()=>toast.classList.remove('on'),3200)};
document.addEventListener('click',e=>{const a=e.target.closest('[data-soon]');if(a){e.preventDefault();say(a.dataset.soon)}});
document.querySelectorAll('form').forEach(f=>f.addEventListener('submit',e=>{e.preventDefault();say('Sign-up is switched off in this mockup.')}));

// Poll mockup: nothing is sent or stored, and the percentages are examples.
document.querySelectorAll('[data-poll=""]').forEach(p=>{const bs=[...p.querySelectorAll('button')];
bs.forEach(b=>{const t=document.createElement('span');t.textContent=b.textContent;b.replaceChildren(t);b.setAttribute('aria-pressed','false');
b.addEventListener('click',()=>{bs.forEach(o=>{if(!o.querySelector('.bar')){const r=document.createElement('i');r.className='bar';o.prepend(r);const n=document.createElement('b');n.textContent=o.dataset.v+'%';o.append(n);r.offsetWidth;r.style.width=o.dataset.v+'%'}
o.classList.toggle('mine',o===b);o.setAttribute('aria-pressed',o===b)});p.querySelector('.pnote').textContent='Example results. Votes are not counted in this mockup.'})})});

// Light and dark mode. X posts are redrawn because their theme is fixed when they load.
const root=document.documentElement,mode=document.querySelector('.mode'),posts=[...document.querySelectorAll('.em.x')].map(e=>[e,e.innerHTML]);
const paint=redraw=>{const d=root.dataset.theme==='dark';mode.setAttribute('aria-label',d?'Switch to light mode':'Switch to dark mode');
if(d||redraw)posts.forEach(([e,h])=>{e.innerHTML=h.replace('data-theme="light"','data-theme="'+(d?'dark':'light')+'"')});if(redraw&&window.twttr&&twttr.widgets)twttr.widgets.load()};
mode.addEventListener('click',()=>{root.dataset.theme=root.dataset.theme==='dark'?'light':'dark';try{localStorage.setItem('theme',root.dataset.theme)}catch(e){}paint(true)});paint(false);

// Polls in past editions: the choice is marked, and no results are shown because votes are not stored yet.
document.querySelectorAll('[data-poll="closed"]').forEach(p=>{const bs=[...p.querySelectorAll('button')];bs.forEach(b=>{b.setAttribute('aria-pressed','false');b.addEventListener('click',()=>{bs.forEach(o=>{o.classList.toggle('mine',o===b);o.setAttribute('aria-pressed',o===b)});p.querySelector('.pnote').textContent='Marked. Votes are not counted yet.'})})});
