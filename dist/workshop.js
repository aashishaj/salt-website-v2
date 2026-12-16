(()=>{
 const page=document.querySelector('[data-work]');if(!page)return;
 const get=key=>page.querySelector('#w-'+key),write=(key,value)=>{if(get(key))get(key).textContent=value};
 const fx=get('currency'),form=get('form'),kind=page.dataset.work;
 const num=key=>get(key).valueAsNumber;
 const format=n=>n.toLocaleString('en-IN',{minimumFractionDigits:2,maximumFractionDigits:2});
 const rupees=n=>'₹'+format(n/100);
 if(form){
   const sample={USD:85,GBP:110,EUR:95,AED:23,AUD:55,SGD:65,HKD:11,CHF:100,CZK:3.8,DKK:12.7,NOK:8,PLN:22,SEK:8.6};
   const compute=()=>{
     const amount=num('amount'),rate=num('rate'),reverse=kind==='invoice-target';
     if(kind==='payout'){
       const payments=num('repeat');
       write('count',payments);
       write('period',payments===1?'Total for one payment':'Total for '+payments+' payments');
       document.getElementById('chain').style.setProperty('--angle',(payments-6)*7+'deg');
     }
     const invalid=[...form.querySelectorAll('input')].find(i=>!i.validity.valid);
     const error=msg=>{if(get('chart'))get('chart').hidden=true;form.querySelectorAll('.wk-line strong').forEach(i=>i.textContent='—');
       ['bill','gross','fee','net','diff','combined'].forEach(key=>write(key,'—'));write('msg',msg)};
     if(invalid)return error('Check '+invalid.labels[0].textContent.toLowerCase()+'. '+invalid.validationMessage);
     const cents=reverse?Math.ceil(amount*100/(rate*.9825)):Math.round(amount*100);
     const gross=Math.round(cents*rate),fee=Math.round(gross*7/400),net=gross-fee;
     if(cents>99999999999||gross>1e14)return error('Choose a smaller amount or check the exchange rate.');
     if(gross===0)return error('The converted amount is less than one paisa. Try a larger amount.');
     write('msg',''); write('gross',rupees(gross));write('fee','−'+rupees(fee));write('net',rupees(net));
     if(kind==='payout')write('combined',rupees(net*num('repeat')));
     if(reverse)write('bill',fx.value+' '+format(cents/100));
     if(kind==='compare'){
       const other=Math.round(cents*num('other'));
       const alt=other-Math.round(other*num('percent')/100)-Math.round(num('fixed')*100);
       if(alt<0)return error('The other charges exceed the converted amount. Check the fee and rate.');
       write('fixedzero','₹0.00');write('alternative',rupees(alt));
       get('chart').hidden=false;
       const high=Math.max(net,alt,1);
       get('saltbar').style.width=100*net/high+'%';get('otherbar').style.width=100*alt/high+'%';
       write('diff',alt===net?'Both quotes pay the same amount.':rupees(Math.abs(net-alt))+' more with '+(net>alt?'Salt':'the other provider'));
     }
   };
   form.addEventListener('input',ev=>{
     if(ev.target===fx){get('rate').value=sample[fx.value];if(get('other'))get('other').value=sample[fx.value]}
     compute()
   });
   form.addEventListener('reset',()=>requestAnimationFrame(compute));
   form.addEventListener('submit',ev=>{ev.preventDefault();compute()});
   compute()
 }
 if(get('find')){
   const search=get('find'),rows=[...get('codes').children],tips=page.querySelectorAll('.wk-tips button');
   const apply=()=>{
     const text=search.value.toLowerCase().trim();let count=0;
     rows.forEach(row=>{const data=[row.firstChild.textContent,row.children[1].textContent,row.dataset.terms].join(' ').toLowerCase();
       row.hidden=!text.split(/\s+/).every(term=>data.includes(term));if(!row.hidden)count++});
     write('count',count?count+(count===1?' matching code':' matching codes'):'No match in this list. Try a broader term or check the RBI reference.');
     tips.forEach(button=>button.setAttribute('aria-pressed',(text||'all')===button.textContent.toLowerCase()));write('msg','')
   };
   search.addEventListener('input',apply);
   tips.forEach(btn=>btn.onclick=()=>{search.value=btn.textContent==='All'?'':btn.textContent;apply()});
   for(const btn of page.querySelectorAll('[data-copy]')){
     btn.onclick=async()=>{
       try{await navigator.clipboard.writeText(btn.dataset.copy);btn.textContent='Copied';write('msg','Copied '+btn.dataset.copy)}
       catch{const code=btn.parentElement.firstChild;const range=document.createRange();range.selectNodeContents(code);window.getSelection().removeAllRanges();window.getSelection().addRange(range);btn.textContent='Selected';write('msg','Use your device’s copy command for the selected code.')}
       setTimeout(()=>btn.textContent='Copy',1900);
     }
   }
   apply()
 }
 if(get('invoice')){
   const editor=get('invoice'),items=get('items'),preview=get('preview'),today=new Date();
   const iso=d=>new Date(d.getTime()-d.getTimezoneOffset()*60000).toISOString().slice(0,10);
   const dateString=key=>get(key).valueAsDate.toLocaleDateString('en-GB',{timeZone:'UTC',day:'numeric',month:'short',year:'numeric'});
   get('date').value=iso(today); today.setDate(today.getDate()+30);get('due').value=iso(today);
   const cost=row=>Math.round(row.querySelector('input').valueAsNumber*100);
   const printAmount=val=>fx.value+' '+format(val/100);
   const update=()=>{
     preview.hidden=true;get('due').min=get('date').value;get('add').hidden=items.children.length>=15;
     let sum=0;
     Array.from(items.children).forEach((row,index)=>{
       row.querySelector('button').hidden=items.children.length===1;
       row.querySelector('span').textContent='Service '+(index+1);
       sum+=cost(row)
     });
     write('total',Number.isFinite(sum)&&!items.querySelector('input:invalid')?printAmount(sum):'—');
     editor.querySelectorAll('textarea,input:not([type])').forEach(field=>field.setCustomValidity(field.value&&!field.value.trim()?'Enter some text.':''));
   };
   const add=()=>{
     const row=document.createElement('div');row.className='wk-item';
     row.innerHTML='<label><span>Service</span><textarea rows="2" maxlength="500" required></textarea></label><label>Amount<input required type="number" inputmode="decimal" min="0.01" step=".01" max="999999999"></label><button type="button" aria-label="Remove service">×</button>';
     row.querySelector('button').onclick=()=>{row.remove();update();get('add').focus()};
     items.append(row);update();
   };
   add();get('add').onclick=()=>{add();items.lastChild.querySelector('textarea').focus()};
   editor.oninput=update;
   editor.onsubmit=e=>{
     e.preventDefault();update();if(!editor.reportValidity())return;
     write('sender',get('from').value);write('recipient',get('to').value);write('reference',get('no').value);
     write('issued',dateString('date'));write('deadline',dateString('due'));write('instructions',get('notes').value);
     get('lines').replaceChildren();
     for(const row of items.children){
       const out=document.createElement('div');out.className='wk-line';
       const desc=document.createElement('span'),price=document.createElement('b');
       desc.textContent=row.querySelector('textarea').value;price.textContent=printAmount(cost(row));
       out.append(desc,price);get('lines').append(out)
     }
     write('balance',get('total').textContent);preview.hidden=false;
     preview.scrollIntoView({block:'start'});
   };
   get('print').onclick=()=>window.print();
 }
})();
(()=>{
 const currency=document.querySelector('#w-currency'),code=new URLSearchParams(location.search).get('code');
 if(currency&&[...currency.options].some(o=>o.value===code)){
 for(const option of currency.options)option.defaultSelected=option.value===code;currency.value=code;currency.dispatchEvent(new Event('input',{bubbles:true}));currency.dispatchEvent(new Event('change',{bubbles:true}));for(const field of document.querySelectorAll('#w-rate,#w-other'))field.defaultValue=field.value
 }
})();
(()=>{
 const globe=document.getElementById('chain');if(!globe)return;
 const turn=2*Math.PI;
 const NS='http://www.w3.org/2000/svg';
 const disk=(tag,parent,attributes={})=>{
   const node=document.createElementNS(NS,tag);
   for(const [name,value] of Object.entries(attributes))node.setAttribute(name,value);
   parent.appendChild(node);return node
 };
 const axis=disk('g',globe);
 for(let i=0;i<38;i++){
   let a=i*turn/76;
   disk('ellipse',axis,{rx:99,ry:30+48*(1+Math.sin(6*a))*.5,transform:'rotate('+(a*180/Math.PI)+')'})
 }
 const weave=disk('g',axis,{'class':'tropic'});
 for(let i=0;i<24;i++){
   let a=i/23;
   let d='M-164 '+(41-42*a)+' C-122 '+(45+52*a)+' -66 '+(-83+86*a)+' 0 '+(-10+20*a)+' S106 '+(-72+56*a)+' 164 '+(-40+41*a);
   disk('path',weave,{d});
 }
 if(!matchMedia('(prefers-reduced-motion:reduce)').matches){
  const anim=disk('animateTransform',weave,{attributeName:'transform',type:'rotate',values:'-9;8;-9',dur:'22s',repeatCount:'indefinite'});
 }
})();
