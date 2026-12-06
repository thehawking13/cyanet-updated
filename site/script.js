const tabs=[...document.querySelectorAll('.tab')], panels=[...document.querySelectorAll('.panel')], menu=document.querySelector('.menu-toggle'), nav=document.querySelector('.tabs');
function showTab(id){if(!document.getElementById(id))return;tabs.forEach(t=>t.classList.toggle('active',t.dataset.tab===id));panels.forEach(p=>p.classList.toggle('active',p.id===id));nav.classList.remove('open');menu.setAttribute('aria-expanded','false');window.scrollTo({top:0,behavior:'smooth'});history.replaceState(null,'','#'+id);}
tabs.forEach(t=>t.addEventListener('click',()=>showTab(t.dataset.tab)));
document.querySelectorAll('[data-go]').forEach(b=>b.addEventListener('click',()=>showTab(b.dataset.go)));
menu.addEventListener('click',()=>{const open=nav.classList.toggle('open');menu.setAttribute('aria-expanded',String(open));});
const initial=location.hash.slice(1);if(initial&&document.getElementById(initial))showTab(initial);
