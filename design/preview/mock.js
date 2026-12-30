// Mockup only: links and forms that are not built yet explain themselves.
const toast=document.querySelector('.toast');let timer;
const say=m=>{toast.textContent=m;toast.classList.add('on');clearTimeout(timer);timer=setTimeout(()=>toast.classList.remove('on'),3200)};
document.addEventListener('click',e=>{const a=e.target.closest('[data-soon]');if(a){e.preventDefault();say(a.dataset.soon)}});
document.querySelectorAll('form').forEach(f=>f.addEventListener('submit',e=>{e.preventDefault();say('Sign-up is switched off in this mockup.')}));
