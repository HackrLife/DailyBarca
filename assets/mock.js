// Small messages at the bottom of the page.
const toast=document.querySelector('.toast');let timer;
const say=m=>{toast.textContent=m;toast.classList.add('on');clearTimeout(timer);timer=setTimeout(()=>toast.classList.remove('on'),3200)};

// Share buttons use the edition's permanent address.
const link=document.querySelector('link[rel=canonical]')?.href||location.href.split(/[?#]/)[0],name=document.querySelector('h1')?.textContent.trim()||document.title;
document.querySelectorAll('[data-share]').forEach(a=>{const k=a.dataset.share;
if(k==='copy')a.addEventListener('click',e=>{e.preventDefault();const ok=()=>say('Link copied.'),no=()=>say(link);navigator.clipboard?navigator.clipboard.writeText(link).then(ok,no):no()});
else{a.href=k==='x'?'https://x.com/intent/post?text='+encodeURIComponent(name)+'&url='+encodeURIComponent(link):'https://wa.me/?text='+encodeURIComponent(name+' '+link);a.target='_blank';a.rel='noopener'}});

// Email sign-up. The address goes to the dailybarca form in Mailercloud, which emails a link to confirm it.
const FORM='https://formapi.mailercloud.com/form-submit/eWZLYUAxNTA5NEAxQDAwMDAwMDAwMDAwMDAwMDAwMDA=';
document.querySelectorAll('form').forEach(f=>{const i=f.querySelector('input'),b=f.querySelector('button'),n=document.createElement('p'),trap=document.createElement('input');
i.required=true;i.autocomplete='email';n.className='fnote';n.setAttribute('role','status');n.hidden=true;{const w=document.createElement('div');w.className='fw';f.replaceWith(w);w.append(f,n)}
trap.type='text';trap.hidden=true;trap.tabIndex=-1;trap.autocomplete='off';trap.setAttribute('aria-hidden','true');f.append(trap);
const tell=m=>{n.textContent=m;n.hidden=false};
f.addEventListener('submit',async e=>{e.preventDefault();if(trap.value||b.disabled)return;b.disabled=true;tell('One moment...');
try{const r=await fetch(FORM,{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({email:i.value.trim(),_mc_hp:''})}),d=await r.json();
if(r.ok&&Number(d.status)){f.reset();tell('Nearly there. Check your inbox and confirm your email to start getting dailybarca.')}
else tell(d.validationErrors&&d.validationErrors.email?'This is not a valid email.':d.message||'That did not work. Please try again.')}
catch(x){tell('That did not work, so your address was not saved. Please try again in a minute.')}
b.disabled=false})});

// Light and dark mode. X posts are redrawn because their theme is fixed when they load.
const root=document.documentElement,mode=document.querySelector('.mode'),posts=[...document.querySelectorAll('.em.x')].map(e=>[e,e.innerHTML]);
const paint=redraw=>{const d=root.dataset.theme==='dark';mode.setAttribute('aria-label',d?'Switch to light mode':'Switch to dark mode');
if(d||redraw)posts.forEach(([e,h])=>{e.innerHTML=h.replace('data-theme="light"','data-theme="'+(d?'dark':'light')+'"')});if(redraw&&window.twttr&&twttr.widgets)twttr.widgets.load()};
mode.addEventListener('click',()=>{root.dataset.theme=root.dataset.theme==='dark'?'light':'dark';try{localStorage.setItem('theme',root.dataset.theme)}catch(e){}paint(true)});paint(false);

// Polls: the choice is marked on this page only. No results are shown, because votes are not counted yet.
document.querySelectorAll('[data-poll]').forEach(p=>{const bs=[...p.querySelectorAll('button')];bs.forEach(b=>{b.setAttribute('aria-pressed','false');b.addEventListener('click',()=>{bs.forEach(o=>{o.classList.toggle('mine',o===b);o.setAttribute('aria-pressed',o===b)});p.querySelector('.pnote').textContent="That's your pick. Votes aren't counted yet, so there are no results to show."})})});
