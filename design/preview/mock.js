// Mockup only: links and forms that are not built yet explain themselves.
const toast=document.querySelector('.toast');let timer;
const say=m=>{toast.textContent=m;toast.classList.add('on');clearTimeout(timer);timer=setTimeout(()=>toast.classList.remove('on'),3200)};
document.addEventListener('click',e=>{const a=e.target.closest('[data-soon]');if(a){e.preventDefault();say(a.dataset.soon)}});
document.querySelectorAll('form').forEach(f=>f.addEventListener('submit',e=>{e.preventDefault();say('Sign-up is switched off in this mockup.')}));

// Poll mockup: nothing is sent or stored, and the percentages are examples.
document.querySelectorAll('[data-poll]').forEach(p=>{const bs=[...p.querySelectorAll('button')];
bs.forEach(b=>{const t=document.createElement('span');t.textContent=b.textContent;b.replaceChildren(t);b.setAttribute('aria-pressed','false');
b.addEventListener('click',()=>{bs.forEach(o=>{if(!o.querySelector('.bar')){const r=document.createElement('i');r.className='bar';o.prepend(r);const n=document.createElement('b');n.textContent=o.dataset.v+'%';o.append(n);r.offsetWidth;r.style.width=o.dataset.v+'%'}
o.classList.toggle('mine',o===b);o.setAttribute('aria-pressed',o===b)});p.querySelector('.pnote').textContent='Example results. Votes are not counted in this mockup.'})})});
