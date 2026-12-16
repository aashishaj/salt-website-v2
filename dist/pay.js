const el=id=>document.getElementById(id), money=n=>'₹'+n.toLocaleString('en-IN',{minimumFractionDigits:2,maximumFractionDigits:2});
const rates={USD:85,GBP:110,EUR:95,AED:23,AUD:55,SGD:65,HKD:11,CHF:100,CZK:3.8,DKK:12.7,NOK:8,PLN:22,SEK:8.6};
const curr=el('currency'),rate=el('rate'),amount=el('amount');
if(curr){
function calculate(){
 let gross=Math.round(amount.valueAsNumber*rate.valueAsNumber*100),fee=Math.round(gross*.0175);
 let ok=amount.valueAsNumber>0&&rate.valueAsNumber>0&&amount.validity.valid&&rate.validity.valid;
 el('gross').textContent=ok?money(gross/100):'—';
 el('fee').textContent=ok?'−'+money(fee/100):'—';
 el('total').textContent=ok?money((gross-fee)/100):'Check amount and rate';
}
function choose(code){
 curr.value=code;rate.value=rates[code];el('unit').textContent=code;
 
 calculate();
}

curr.onchange=()=>choose(curr.value);rate.oninput=amount.oninput=calculate;choose(curr.value);
}
const menu=el('menu'),nav=el('links');
function openNav(on){nav.classList.toggle('show',on);menu.setAttribute('aria-expanded',on);menu.textContent=on?"Close":"Menu";menu.setAttribute("aria-label",on?"Close menu":"Menu")}
menu.onclick=()=>openNav(!nav.classList.contains('show'));
function closeNav(target){for(let d of nav.querySelectorAll('details'))if(!target?.closest('summary')||!d.contains(target))d.open=false;if(!target?.closest('header')||target.closest('a'))openNav(false)}
document.addEventListener('click',e=>closeNav(e.target));document.addEventListener('keydown',e=>{if(e.key==='Escape')closeNav()})
if(el('topic')){
 const topic=el('topic');
 const preset=new URLSearchParams(location.search).get('topic');if(['payment','investment','account','firc'].includes(preset))topic.value=preset;
 function draft(){el('hint').textContent=({payment:'Include the payment reference and transfer date.',investment:'Tell us the investor’s country, currency and stage of the deal.',account:'Tell us what you do and which currencies you expect to receive.',firc:'Include the date and reference of the payment for which you need the certificate.'})[topic.value];el('draft').href='mailto:'+(['payment','firc'].includes(topic.value)?'support':'contact')+'@salt.pe?subject='+encodeURIComponent(topic.selectedOptions[0].text)+'&body='+encodeURIComponent('Hello Salt,\n\n'+({payment:'Payment reference: \nTransfer date: \nQuestion: ',firc:'I need help locating my FIRC.\nTransaction reference: \nDate: ',account:'I would like to receive payments in: \nMy business: ',investment:'Investor country: \nCurrency: \nStage of the deal: '}[topic.value]))}
 topic.onchange=draft;draft()
}
nav.addEventListener('focusout', e=>{if(e.relatedTarget&&e.relatedTarget!==menu&&!nav.contains(e.relatedTarget)) closeNav()});
document.querySelectorAll('nav a').forEach(a=>{if(a.pathname===location.pathname&&!a.hash)a.setAttribute('aria-current','page')});
