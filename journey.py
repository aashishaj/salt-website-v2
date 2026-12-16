# Artwork repeats across pages only when it refers to the same product, city or tool.
def braid(start,end):
 return ''.join(f'<path d="M0 {16+11*math.sin(i)} Q30 {16+18*math.cos(i)} 60 {16-11*math.sin(i)} T120 {16+11*math.sin(i)}" />' for i in [x*math.pi/12 for x in range(start,end)])
(D/'edge.svg').write_text('<svg xmlns="http://www.w3.org/2000/svg" width="120" height="32" fill="none" stroke="black" stroke-width=".45">'+braid(0,24)+'</svg>')

def fig(name,alt='',eager=False):
 return f'<img src="/etch/{name}.webp" alt="{alt}" loading="{"eager" if eager else "lazy"}" class="engraved" width="764" height="508">'
def rosette(n):
 waves=''.join(f'<ellipse rx="{96-i*.5}" ry="{34+n*2+i*.9}" transform="rotate({i*180/48})"/>' for i in range(48))
 return f'<svg class="seal-wheel" viewBox="-100 -100 200 200" aria-hidden="true" fill="none" stroke="currentColor" stroke-width=".38">{waves}</svg>'
def answers(prefix,head,keys,ill):
 return f'<section class="wrap split qa-set"><div><span class="eyebrow">{prefix}</span><h2>{head}</h2>{fig(ill)}</div><div>'+''.join(f'<details><summary>{questions[i][0]}</summary><p>{questions[i][1]}</p></details>' for i in keys)+'<a class="line" href="/faq/">Search all questions →</a></div></section>'
def trails(title,items):
 return '<section class="wrap trails"><h2>'+title+'</h2><div>'+''.join(f'<a href="/{slug}/">{fig(slug.replace("/","-"))}<span>{name} ↗</span></a>' for slug,name in items)+'</div></section>'
cities=[
('USD','US dollar','San Francisco','America/Los_Angeles'),('GBP','British pound','London','Europe/London'),('EUR','Euro','Paris','Europe/Paris'),('AED','UAE dirham','Dubai','Asia/Dubai'),('AUD','Australian dollar','Sydney','Australia/Sydney'),('SGD','Singapore dollar','Singapore','Asia/Singapore'),('HKD','Hong Kong dollar','Hong Kong','Asia/Hong_Kong'),('CHF','Swiss franc','Zurich','Europe/Zurich'),('CZK','Czech koruna','Prague','Europe/Prague'),('DKK','Danish krone','Copenhagen','Europe/Copenhagen'),('NOK','Norwegian krone','Oslo','Europe/Oslo'),('PLN','Polish złoty','Warsaw','Europe/Warsaw'),('SEK','Swedish krona','Stockholm','Europe/Stockholm')]
def citylist():
 return ''.join(f'<a href="/currencies/?code={c}" title="{name}">{c}</a>' for c,name,_,_ in cities)
def homepages():
 front=Path('home.html').read_text().split('<!--estimate-->')[0]
 deck=f'''<section class="currency-tease"><div class="wrap"><div><span class="eyebrow">International payments</span><h2>Thirteen currencies.<br><em>One bank account.</em></h2><p>Choose a currency to see how an invoice from abroad converts to a payment in rupees.</p><div class="codes">{citylist()}</div></div><a href="/currencies/" class="atlas-preview">{fig('GBP')}<span>Explore currencies ↗</span></a></div></section>'''
 cost=estimate.replace('How much will you receive?','What reaches<br><em>your bank?</em>').replace('Enter your invoice amount and adjust the example rate to see what you’ll receive after fees.','Salt charges 1.75% of the converted amount, including taxes. Change the invoice or the rate to see the fee in rupees.').replace('<div id="calc">','<div id="calc">'+rosette(2))
 desk=trails('Before you send the invoice',[('tools/invoice-target','Price a project'),('invoice','Build an invoice'),('purpose-code','Find a purpose code')])
 create('','Receive international payments in India','Salt helps Indian businesses and freelancers collect payments in 13 currencies and receive rupees. Check fees, download an FIRC or bring in foreign investment.',front+deck+cost+desk+answers('Help centre','A few things clients ask',[0,9,4,3],'swallows')+band('Your first payment','Open a Salt account ↗',signup))
homepages()

def remit():
 hero=f'''<div class="harbour scenic"><div><span class="eyebrow">Inward remittance</span><h1>Paid abroad.<br><em>Received in India.</em></h1><p>Give your client bank details in their currency. They pay from their bank, and you receive rupees in yours.</p><div class="actions"><a class="btn" href="{signup}">Get started ↗</a><a class="line" href="#example">See a payment ↓</a></div></div></div>'''
 examples=[
 ('Design studio','art','A studio in Pune','The client in London approves the final packaging and pays the studio’s £1,200 invoice.','GBP','1,200','110','1,32,000','2,310','1,29,690'),
 ('Developer','tech','A developer in Kochi','A US client pays $2,000 for the month’s engineering work. The developer checks the payment against the monthly retainer.','USD','2,000','85','1,70,000','2,975','1,67,025'),
 ('Consultant','hands','A consultant in Delhi','A Paris agency pays €800 after a two-day workshop. The consultant checks the rupee amount before closing the invoice.','EUR','800','95','76,000','1,330','74,670')]
 example='<section class="wrap sample" id="example"><div class="eyebrow">Worked examples</div><h2>Follow an <em>invoice.</em></h2><div class="sample-tabs">'+''.join(f'<button data-pick="{i}" aria-pressed="{str(i==0).lower()}">{row[0]}</button>' for i,row in enumerate(examples))+'</div>'
 for i,(_,img,name,desc,code,value,rate,gross,fee,total) in enumerate(examples):
  example+=f'''<div class="sample-case" data-case="{i}" {"hidden" if i else ""}>{fig(img)}<div><h3>{name}</h3><p>{desc}</p><dl><dt>Client sends</dt><dd>{code} {value}</dd><dt>Example rate</dt><dd>₹{rate} per {code}</dd><dt>Converted amount</dt><dd>₹{gross}</dd><dt>Salt fee · 1.75%</dt><dd>− ₹{fee}</dd><dt>Estimated credit</dt><dd>₹{total}</dd></dl><small>Illustration only. The actual rate and any external bank charges can change the credit.</small><a class="line" href="/pricing/?code={code}#estimate">Try another amount →</a></div></div>'''
 example+='</section>'
 process=f'''<section class="blueprint"><div class="wrap"><div class="eyebrow">How it works</div><h2>Who does what?</h2><div class="triptych">
 <div><i>01</i><h3>You send the invoice</h3><p>Agree on the currency. Copy its receiving details from Salt and include them with the invoice number, amount and due date.</p><a href="/invoice/">Make an invoice →</a></div>
 <div><i>02</i><h3>Your client pays</h3><p>Your client sends a bank transfer using the invoice number as the reference. They don’t need to open a Salt account.</p><a href="/guides/receiving/">See what to send →</a></div>
 <div><i>03</i><h3>You match the credit</h3><p>Check the rate, fee and rupee amount in Salt. Download the free Foreign Inward Remittance Certificate (FIRC) and file it with the invoice.</p><a href="/guides/firc/">Find the certificate →</a></div>
 </div></div></section>'''
 countries=f'''<section class="wrap split local"><div>{fig("astrolabe")}</div><div><h2>Which currency can I invoice in?</h2><p>Salt supports 13 currencies. Local collection details are available in six. Check your dashboard for the instructions that apply to your account before you bill a client.</p><div class="codes">{citylist()}</div></div></section>'''
 create('remittance','Inward remittance for Indian businesses and freelancers','Receive international bank transfers in 13 currencies, settle in INR and download a free FIRC. See how Salt calculates the 1.75% fee on client payments.',hero+example+process+countries+answers('Receiving money','After your client pays',[4,5,13,18],'guides-firc')+band('Ready to collect a payment?','Get started ↗',signup))
remit()

def capital():
 h='''<div class="scenic gateway"><div><span class="eyebrow">Table by Salt &nbsp; / &nbsp; FDI</span><h1>Raising capital<br><em>from abroad?</em></h1><p>Bring foreign investment into your Indian startup. Table helps both sides verify details, track the transfer and collect the paperwork.</p><a class="btn" href="/contact/?topic=investment">Discuss your round ↗</a></div></div>'''
 sides=[('Founder','Your company in India','investor',[('Confirm the terms','Share the investment amount, currency and investor location with Table. Check eligibility and the proposed structure with your advisers.'),('Verify the company','Provide business details and confirm the receiving bank account. Ask the team to confirm timing, the exchange rate and fees before the investor sends money.'),('Follow the deal','Track the transfer in Table. Match the bank credit to the deal and give the records to whoever is handling your company filings.')]),('Investor','Your investment in India','hands',[('Identify the recipient','Confirm the Indian company’s legal name and the agreed investment terms with the founder. Ask for the Table invitation for this deal.'),('Complete verification','Provide the requested identity details for investor KYC. Review the information Table uses for the FDI declaration.'),('Arrange the transfer','Confirm the final quote and verified receiving instructions. Follow the transfer and keep your confirmation with the agreement.')])]
 paths='<section class="wrap deal-flow"><span class="eyebrow">Foreign direct investment</span><h2>Two sides of <em>one round.</em></h2><div class="sample-tabs">'+''.join(f'<button data-pick="{i}" aria-pressed="{str(i==0).lower()}">I’m {"a founder" if not i else "an investor"}</button>' for i in [0,1])+'</div>'
 for i,(_,title,img,steps) in enumerate(sides):
  paths+=f'<div class="sample-case" data-case="{i}" {"hidden" if i else ""}><div>{fig(img)}<h3>{title}</h3></div><ol class="steps">'+''.join(f'<li><h3>{n}</h3><p>{d}</p></li>' for n,d in steps)+'</ol></div>'
 paths+='</section>'
 todo=['Confirm the investor’s country and legal name.','Agree on an amount and currency.','Verify the recipient and bank details with Table.','Review the rate, fees and expected transfer date.','Confirm who will handle filings after the transfer.']
 checks=''.join(f'<label><input type="checkbox">{q}</label>' for q in todo)
 record=f'''<section class="dossier"><div class="wrap split"><div><span class="eyebrow">Deal preparation</span><h2>Before the first wire</h2><p>Bring these five points to the call with your investor. This checklist stays in the tab and doesn’t submit anything to Salt.</p><p><a class="line" href="/contact/?topic=investment">Get a deal-specific quote ↗</a></p></div><div class="checklist"><div><b id="checked" role="status">0 of 5 confirmed</b><button id="reset-deal">Clear</button></div><progress max="5" value="0" aria-label="Items confirmed"></progress>{checks}</div></div></section>
 <section id="record" class="wrap split close-round"><div><div class="deals-total">{rosette(7)}<em>250+</em></div><p>Investment deals completed through Table with Indian startups.</p></div><div><h2>After the funds arrive</h2><p>Keep the investment agreement, bank credit and transfer confirmation together. Table includes the Foreign Inward Remittance Certificate (FIRC) and C-KYC at no extra charge.</p><p>Ask your company secretary and authorised dealer bank which reporting and allotment deadlines apply to your deal.</p></div></section>'''
 create('table','Foreign direct investment in India with Table by Salt','Raising a round from overseas? See how Table helps Indian founders and foreign investors with verification, FDI declarations, transfer tracking and records.',h+paths+record+answers('Table by Salt','Questions about FDI',[14,15,16],'bridge')+band('Tell us about your round','Contact Table ↗','/contact/?topic=investment'))
capital()
def atlas():
 atlas=f'''<div class="wrap atlas"><div class="atlas-heading"><div><span class="eyebrow">Supported currencies</span><h1>13 <em>currencies.</em><br>Settled in <em>rupees.</em></h1></div><p>Choose the currency your client will send. The city clocks help you plan a call across time zones. Your client can be based elsewhere.</p></div>'''
 atlas+='<div class="atlas-codes">'+''.join(f'<a href="?code={c}" aria-label="{c} · {name}" data-code="{c}">{c}</a>' for c,name,_,_ in cities)+'</div>'
 atlas+='''<div class="atlas-window"><figure><img src="/etch/USD.webp" id="city-image" alt="San Francisco" width="764" height="508"><figcaption><span><b id="city-label">San Francisco</b><time id="city-clock"></time></span><span><b>Bengaluru</b><time id="india-clock"></time></span></figcaption></figure>
 <div><div class="plate-count">01 / 13</div><h2 id="atlas-name">US dollar</h2><p>For a transfer in <b class="chosen">USD</b>, include the currency code on the invoice and copy the matching receiving instructions from Salt. You’ll receive INR in your Indian bank account.</p><a class="btn" href="/pricing/?code=USD#estimate" id="to-price">Estimate <span class="chosen">USD</span> to INR →</a><p><a href="/invoice/?code=USD" id="to-invoice">Create an invoice in <span class="chosen">USD</span> ↗</a></p></div></div>
 <div class="atlas-end"><div><h2>Before you send bank details</h2><p>Confirm the currency with your client, even when you know where their office is. A client in London may ask to pay in US dollars.</p><p>Local receiving details are available in six currencies. Check the options for your business in the <a href="https://app.salt.pe/">Salt dashboard</a>.</p></div>
 <div><h3>All supported currencies</h3><ul>'''+''.join(f'<li><a data-zone="{zone}" data-name="{name}" data-city="{city}" href="?code={c}">{c} · {name}</a></li>' for c,name,city,zone in cities)+'</ul></div></div></div>'
 create('currencies','13 supported currencies for payments to India','See all 13 invoice currencies supported by Salt, check local times, estimate INR payouts and prepare an invoice for your client.',atlas)
atlas()
def faqpage():
 groups=[('Receiving payments',[0,1,4,5,9,10,13]),('Fees & rates',[2,11,12,20]),('Documents',[3,7,18]),('Investment',[8,14,15,16]),('About Salt',[6,17,19])]
 main=f'''<div class="wrap archive"><div class="help-hero"><div><span class="eyebrow">Salt help centre</span><h1>What would you<br><em>like to know?</em></h1><label for="ask">Search payments, fees and foreign investment</label><input type="search" id="ask" placeholder="Try “FIRC” or “unpaid invoice”"></div>{fig('faq','',True)}</div>
 <div id="faq"><div class="library-menu"><div class="eyebrow">Browse by topic</div><button data-topic="all" aria-pressed="true">All questions</button>'''+''.join(f'<button data-topic="{i}" aria-pressed="false">{title}</button>' for i,(title,_) in enumerate(groups))+'''<p><a href="/contact/">Write to Salt ↗</a></p></div><div><div id="answers-count" role="status"></div>'''
 for i,(title,ids) in enumerate(groups):
  main+=f'<div data-block="{i}"><h2>{title}</h2>'+''.join(f'<details id="answer-{n+1}"><summary>{questions[n][0]}</summary><p>{questions[n][1]}</p><a class="answer-link" href="#answer-{n+1}">Link to this answer ↗</a></details>' for n in ids)+'</div>'
 main+='</div></div></div>'
 create('faq','International payment and FDI FAQs','Find answers about receiving payments in India, Salt’s fee, supported currencies, bank credits, FIRC downloads and investment through Table.',main+band('Still have a question?','Talk to Salt ↗','/contact/'))
faqpage()
