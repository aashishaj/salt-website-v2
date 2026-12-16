(()=>{
const $=s=>document.querySelector(s),all=s=>[...document.querySelectorAll(s)];
const cases=all('[data-case]');
all('[data-pick]').forEach(button=>button.onclick=()=>{
 all('[data-pick]').forEach(opt=>opt.setAttribute('aria-pressed',opt===button));
 cases.forEach(panel=>panel.hidden=panel.dataset.case!==button.dataset.pick)
});
const checks=all('.checklist input');
if(checks.length){
 const update=()=>{let n=checks.filter(box=>box.checked).length;$('#checked').textContent=n+' of 5 confirmed';$('.checklist progress').value=n};
 checks.forEach(b=>b.onchange=update);$('#reset-deal').onclick=()=>{checks.forEach(b=>b.checked=false);update()};update();
}
if($('#ask')){
 let topic='all',input=$('#ask');
 function filter(){
  const norm=x=>x.toLowerCase().replace(/[^a-z0-9]+/g,' ').replace(/(currencies|currency)/g,'currency').replace(/(charges?|fees?)/g,'fee').replace(/(unpaid|pending|delayed|delay|late|lost)/g,'missing').replace(/(fdi|investment|investor|investments)/g,'invest').replace(/(payments|transfers|transfer|payment)/g,'payment').trim();
  let n=0,words=norm(input.value).split(/\s+/);
  all('[data-block]').forEach(block=>{
   let show=0;
   block.querySelectorAll('details').forEach(d=>{
    const txt=norm(d.innerText+' '+d.textContent+' '+block.firstElementChild.textContent+(d.id==='answer-14'?' invoice support help':''));
    d.hidden=(topic!=='all'&&block.dataset.block!==topic)||!words.every(w=>txt.includes(w));
    if(!d.hidden){show++;n++}
   });block.hidden=!show;
  });
  $('#answers-count').textContent=n?(words[0]?n+(n===1?' answer':' answers'):''):'No results. Try a shorter search or choose All questions.';
  all('[data-topic]').forEach(btn=>btn.setAttribute('aria-pressed',btn.dataset.topic===topic))
 }
 all('[data-topic]').forEach(button=>button.onclick=()=>{topic=button.dataset.topic;input.value='';filter()});
 input.oninput=()=>{topic='all';filter()};
 function readHash(){let d=document.getElementById(location.hash.slice(1));if(d?.matches('#faq details')){input.value='';topic='all';filter();d.open=true;d.scrollIntoView({block:'start'})}}
 addEventListener('hashchange',readHash);readHash()
}
if($('#atlas-name')){
 const links=all('[data-code]'),cities=all('[data-zone]');
 let current;
 function clocks(){
  for(let [id,zone] of [['#city-clock',current.zone],['#india-clock','Asia/Kolkata']])
   $(id).textContent=new Intl.DateTimeFormat('en-GB',{timeZone:zone,weekday:'short',hour:'2-digit',minute:'2-digit'}).format(new Date());
 }
 function choose(){
  let code=new URLSearchParams(location.search).get('code');
  let i=Math.max(0,links.findIndex(a=>a.dataset.code===code));
  code=links[i].dataset.code;current=cities[i].dataset;
  links.forEach((l,j)=>l.setAttribute('aria-current',i===j?'true':'false'));
  let plate=$('#city-image');
  if(!matchMedia('(prefers-reduced-motion:reduce)').matches){
    plate.onload=()=>plate.animate([{opacity:.15,clipPath:'inset(16% 10% 2% 10% round 40%)'},{opacity:1,clipPath:'inset(0% 0% 0% 0% round 0%)'}],{duration:880,easing:'cubic-bezier(.17,.78,.15,1)'});
  }
  plate.src='/etch/'+code+'.webp';plate.alt=current.city;
  $('#city-label').textContent=current.city;$('#atlas-name').textContent=current.name;$('.plate-count').textContent=String(i+1).padStart(2,'0')+' / 13';
  all('.chosen').forEach(s=>s.textContent=code);
  $('#to-price').href='/pricing/?code='+code+'#estimate';$('#to-invoice').href='/invoice/?code='+code;
  clocks()
 }
 links.forEach(l=>l.onclick=e=>{if(e.metaKey||e.ctrlKey||e.shiftKey)return;e.preventDefault();history.pushState({},'',l.href);choose()});
 addEventListener('popstate',choose);choose();setInterval(clocks,15000)
}
})();
