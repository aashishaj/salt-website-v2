(()=>{
 const j=document.querySelector('.sj');
 if(!j)return;
 const $=s=>j.querySelector(s), all=s=>Array.from(j.querySelectorAll(s));
 const money=n=>new Intl.NumberFormat('en-IN',{style:'currency',currency:'INR'}).format(n);
 const buttons=all('.sj-switch button');
 buttons.forEach(button=>button.addEventListener('click',()=>{
   buttons.forEach(b=>b.setAttribute('aria-pressed',String(b===button)));
   if(button.dataset.sjRate){
     const gross=Number(button.dataset.sjRate)*1000,fee=Math.round(gross*1.75)/100;
     $('#sj-gross').textContent=money(gross);$('#sj-fee').textContent='− '+money(fee);$('#sj-net').textContent=money(gross-fee);
   }else{
     const author=button.dataset.sjAuthor;
     all('[data-by]').forEach(a=>a.hidden=Boolean(author&&a.dataset.by!==author));
     $('#sj-posts').textContent=all('[data-by]:not([hidden])').length+' essays'+(author?' by '+author:'');
   }
 }));
 $('.sj-checks')?.addEventListener('change',()=>$('#sj-count').textContent=all('.sj-checks input:checked').length+' of 4 checked · This page only');
 $('#sj-copier')?.addEventListener('click',async()=>{
   const area=$('#sj-copy'),status=$('#sj-clipboard');
   if(!area.value.trim()){area.focus();status.textContent='Write a message first.';return}
   try{await navigator.clipboard.writeText(area.value);status.textContent='Copied to clipboard.'}
   catch{area.focus();area.select();status.textContent='Text selected. Use Copy on your device.'}
 });
 $('#sj-copy')?.addEventListener('input',()=>$('#sj-clipboard').textContent='');
})();
