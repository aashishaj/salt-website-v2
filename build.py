from pathlib import Path
from html import escape
import math,json,os
D=Path('dist')
domain='https://www.salt.pe'
signup='https://app.salt.pe/signup'
login='https://app.salt.pe/'
pages={}
def link(url,label,cls=''):
 return f'<a class="{cls}" href="{url}">{label}</a>'
def logo():
 return link('/','<img alt="SALT" width="86" height="30" src="/salt.svg">','logo')
products=[('/remittance/','International payments'),('/table/','Table by Salt · FDI')]
tools=[('/tools/invoice-target/','Invoice target'),('/tools/compare/','Compare costs'),('/tools/','All tools'),('/tools/payout/','Payout calculator'),('/purpose-code/','Purpose code finder'),('/invoice/','Invoice builder')]
resources=[('/guides/','Payment guides'),('/faq/','FAQs'),('/blog/','Blog'),('/trust/','Trust & safety')]
company=[('/press/','Press'),('/founders/','Founders'),('/investors/','Investors'),('/about/','About Salt'),('/contact/','Contact'),('/contact/#help','Payment support')]
legal=[(domain+'/'+path,name) for path,name in [('privacy','Privacy'),('tos','Terms'),('disclaimer','Disclaimer')]]
social=[('https://www.linkedin.com/company/saltpe/','LinkedIn'),('https://www.instagram.com/salt.pe/','Instagram'),('https://x.com/saltpe_','X'),('https://www.youtube.com/@salt_pe/featured','YouTube'),('https://www.facebook.com/saltpebank/','Facebook')]
exec(Path('nav.py').read_text())
header=f'''<a href="#main" class="skip">Skip to content</a><header class="wrap">{logo()}
<nav id="links" aria-label="Main">{group('Products',products)}<a href="/pricing/">Pricing</a>{group('Tools',tools)}{group('Resources',resources)}{group('Company',company)}</nav>
<a class="login" href="{login}">Log in</a><a class="btn" href="{signup}">Get started ↗</a><button id="menu" aria-expanded="false" aria-controls="links" aria-label="Menu">Menu</button></header>'''
footer='<footer><div class="footerline wrap"><a href="#top">Back to top ↑</a></div><div class="wrap foot"><div>'+logo()+'<a href="mailto:contact@salt.pe">contact@salt.pe</a><a href="mailto:founders@salt.pe">founders@salt.pe</a></div>'+''.join('<div><b>'+title+'</b>'+''.join(link(*i) for i in items)+'</div>' for title,items in [('Products',products+[('/pricing/','Pricing')]),('Tools',tools),('Resources',resources),('Company',company)])+'</div><div class="wrap social">'+''.join(link(*i) for i in social)+'</div><div class="wrap legal"><small>© 2026 Poziom Ventures Pvt. Ltd.</small>'+''.join(link(*i) for i in legal)+'</div></footer>'
def band(title,button,target):
 return f'<div class="blue"><div class="wrap"><h2>{title}</h2>{link(target,button,"btn")}</div></div>'
def create(slug,title,desc,content,typ='WebPage'):
 path='/'+slug+'/' if slug else '/'
 pages[path]=title
 entity={'@context':'https://schema.org','@graph':[{'@type':'Organization','@id':domain+'/#company','name':'Salt','url':domain+'/','legalName':'Poziom Ventures Private Limited','foundingDate':'2020','sameAs':['https://www.ycombinator.com/companies/salt','https://www.linkedin.com/company/saltpe/'],'email':'contact@salt.pe'},{'@type':typ,'name':title,'description':desc,'url':domain+path,'publisher':{'@id':domain+'/#company'}}]}
 if slug: entity['@graph'].append({'@type':'BreadcrumbList','itemListElement':[{'@type':'ListItem','position':i,'name':n,'item':domain+u} for i,(u,n) in enumerate([('/','Salt'),(path,title)],1)]})
 entity['@graph'][0]['sameAs']=[ycUrl for ycUrl,_ in social]+['https://www.ycombinator.com/companies/salt']
 entity['@graph'][0]['logo']=domain+'/salt.svg'
 if not slug:entity['@graph'].append({'@type':'WebSite','name':'Salt','url':domain+'/','publisher':{'@id':domain+'/#company'}})
 if slug.startswith('guides/'):entity['@graph'][1].update({'@type':'Article','headline':title,'author':{'@id':domain+'/#company'}})
 entity['@graph'][0]['founder']=[{'@type':'Person','name':name,'sameAs':[u]} for u,name in people]
 if slug=='faq':
  import re
  entity['@graph'][1].update({'@type':'FAQPage','mainEntity':[{'@type':'Question','name':q,'acceptedAnswer':{'@type':'Answer','text':re.sub('<[^>]+>','',a)}} for q,a in questions]})
 if slug in ['table','remittance']:
  entity['@graph'].append({'@type':'Service','name':'Table by Salt' if slug=='table' else 'Salt inward remittance','provider':{'@id':domain+'/#company'},'description':desc})
 lib='people' if slug in ('press','trust','about','contact','founders','investors') else 'workshop' if slug.startswith('tools') or slug in ('pricing','invoice','purpose-code') else 'journal' if slug.startswith('guides') or slug=='blog' else 'journey'
 art=('/etch/'+slug.replace('/','-')+'.webp') if slug and slug!='currencies' else ('/etch/USD.webp' if slug else '/marsh.webp')
 art={'founders':'/etch/swallows.webp','investors':'/etch/oak.webp','tools/payout':'/etch/crystals.webp'}.get(slug,art)
 if lib=='workshop' and slug!='tools':
  entity['@graph'].append({'@type':'WebApplication','name':title,'url':domain+path,'applicationCategory':'FinanceApplication','operatingSystem':'Web browser','offers':{'@type':'Offer','price':0,'priceCurrency':'INR'}})
 target=D/slug;target.mkdir(exist_ok=True,parents=True)
 (target/'index.html').write_text(f'''<!doctype html><html lang="en-IN"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1"><meta name="theme-color" content="#eef5ff">
<title>{escape(title)} | Salt</title><meta name="description" content="{escape(desc)}">
<link rel="canonical" href="{domain+path}"><meta property="og:image" content="{domain}{art}"><meta property="og:title" content="{escape(title)} | Salt"><meta property="og:description" content="{escape(desc)}"><meta property="og:type" content="website"><meta property="og:url" content="{domain+path}">
<link rel="icon" href="/favicon.svg">
<script type="application/ld+json">{json.dumps(entity)}</script><script defer src="/pay.js"></script><script defer src="/motion.js"></script><link rel="stylesheet" href="/salt.css"><link rel="stylesheet" href="/design.css"><link rel="stylesheet" href="/{lib}.css"><script defer src="/{lib}.js"></script></head>
<body id="top" data-page="{slug or 'home'}"><div class="mast">{header}</div><main id="main">{content}</main>{footer}</body></html>''')
codes='USD GBP EUR AED AUD SGD HKD CHF CZK DKK NOK PLN SEK'.split()
purposes={'P0801':'Hardware consulting','P0802':'Software implementation or consulting outside SOFTEX coverage','P0803':'Database work and data processing','P0804':'Computer and software repair or maintenance','P1002':'Commission on exports or imports','P1004':'Legal work','P1005':'Accounting, bookkeeping, audits and tax advice','P1006':'Management consulting and public relations','P1007':'Advertising, trade fairs, market research and opinion polls','P1008':'Research and development','P1009':'Architecture, engineering and technical work','P1012':'Distribution','P1013':'Environmental work'}
calc='''<div id="calc"><label for="amount">Your client pays</label><div class="amount"><input id="amount" type="number" min="0" max="999999999" step="any" value="1000"><div class="pick"><select aria-label="Invoice currency" id="currency">'''+''.join(f'<option>{c}</option>' for c in codes)+'''</select></div></div>
<div class="row"><label for="rate">Example rate per <b id="unit">USD</b></label><div>₹ <input id="rate" type="number" step="any" min="0" max="100000" value="85"></div></div>
<div class="row">Converted amount <span id="gross">₹85,000.00</span></div>
<div class="row">Salt fee (1.75%) <span id="fee">−₹1,487.50</span></div>
<div class="result">Estimated payout <output id="total" aria-live="polite">₹83,512.50</output></div>
<small>For illustration only. Confirm your exchange rate and any bank charges before a transfer.</small></div>'''
calc=calc.replace('Your client pays','Invoice amount').replace('Example rate per','Example rate per').replace('For illustration only. Confirm your exchange rate and any bank charges before a transfer.','Example exchange rate. Your final payout depends on the rate at conversion and any bank charges.')
estimate='<section class="wrap split" id="estimate"><div><div class="eyebrow">Payout calculator</div><h2>How much will you receive?</h2><p>Enter your invoice amount and adjust the example rate to see what you’ll receive after fees.</p><a class="line" href="/pricing/">See how pricing works</a></div>'+calc+'</section>'
questions=[
('Can my client pay without a Salt account?','Yes. Send the bank details shown in your Salt account with your invoice. Your client can transfer the money directly from their bank.'),
('Which currencies can I receive?','You can invoice in USD, GBP, EUR, AED, AUD, SGD, HKD, CHF, CZK, DKK, NOK, PLN and SEK. The payout goes to your Indian account in rupees.'),
('How much does Salt charge for international payments?','Salt charges 1.75% of the converted amount, including taxes. There’s no subscription or annual fee. Check whether your client’s bank charges separately. <a href="/pricing/">See a worked example</a>.'),
('How do I get a Foreign Inward Remittance Certificate (FIRC)?',f'Find the transaction in your <a href="{login}">Salt dashboard</a> and download its Foreign Inward Remittance Certificate free of charge. <a href="/guides/firc/">Read the FIRC guide</a>.'),
('How long does an international payment take?','Allow about 24 hours for an inward transfer. Timing can vary by bank and route. For a deadline, check with us before the transfer. <a href="/contact/#help">Ask about a pending payment</a>.'),
('Can I keep a balance in dollars?','No. Salt’s receiving details let you collect payments for settlement in India. You cannot hold a foreign balance or spend it overseas.'),
('Who processes the funds?','Regulated partners process transfers. Salt provides the platform and transaction records. <a href="/trust/">Learn who handles your payment</a>.'),
('What’s a purpose code?','A purpose code describes the reason for a payment. <a href="/purpose-code/">Search common service codes</a> and confirm the applicable one with your bank.'),
('Can I use Salt for overseas investment in my startup?','Yes. <a href="/table/">Table by Salt</a> is the separate service for inbound investment. Contact the team for eligibility, fees and documentation.')]
people=[('https://www.linkedin.com/in/uditapal','Udita Pal'),('https://www.linkedin.com/in/ankitparasher','Ankit Parasher')]
questions+=[
('Does my client need to complete KYC with Salt?','Clients can pay by bank transfer without signing up for Salt or completing a separate Salt onboarding process. Banks may request payment information.'),
('Do I need a company abroad?','No. Salt offers local collection details in six currencies without overseas incorporation. Ask which details are available for your business before invoicing.'),
('Is there an exchange rate markup?','Salt charges no FX markup on client payments. The 1.75% transfer fee includes taxes. Your bank or an intermediary may charge separately.'),
('Where can I check the exchange rate used?','Open your transaction history in the Salt dashboard. Compare the exchange rate, fees and settlement amount with the credit in your bank statement.'),
('What if a transfer is missing?','Ask the sender for the transfer reference and date, then email <a href="mailto:support@salt.pe">support@salt.pe</a>. Include the amount and currency. Keep login codes and passwords private.'),
('What is the difference between a client payment and FDI?','A client pays an invoice for goods or services. A foreign investor puts capital into your company. Use <a href="/table/">Table by Salt</a> to discuss foreign direct investment before sharing bank details.'),
('How much does Table by Salt cost?','Request a deal-specific quote. The 1.75% client payment fee is separate. Table includes FIRC and C-KYC at no additional charge.'),
('Can I track an investment?','Yes. Table provides live deal tracking for investment transfers. Ask your adviser which corporate filings remain after the funds arrive.'),
('Who can help with onboarding?','For account help, email <a href="mailto:support@salt.pe">support@salt.pe</a>. To escalate an unresolved onboarding issue, write to <a href="mailto:founders@salt.pe">founders@salt.pe</a>.')]
questions.extend([('How do I match an INR credit to my invoice?','Open the payment in Salt. Compare the amount sent, the exchange rate and the fee with your bank credit. Save the invoice and FIRC together. <a href="/guides/reconcile/">See a worked example</a>.'),('Who founded Salt?','Udita Pal and Ankit Parasher started Salt in Bengaluru in 2020. <a href="/founders/">Contact the founders</a>.'),('How do I estimate what to charge a client?','Enter your target in rupees and a rate in the <a href="/tools/invoice-target/">invoice calculator</a>. It accounts for Salt’s fee. Check your exchange rate again before you send the invoice.')])
for module in ('journey','people','journal','workshop','profiles'):
 exec(Path(module+'.py').read_text())
(D/'sitemap.xml').write_text('<?xml version="1.0" encoding="UTF-8"?><urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">'+''.join('<url><loc>'+domain+p+'</loc></url>' for p in pages)+'</urlset>')
(D/'robots.txt').write_text('User-agent: *\nAllow: /\nDisallow: /nium\nDisallow: /nium-alternative\nSitemap: '+domain+'/sitemap.xml\n')
(D/'international-payments').mkdir(exist_ok=True)
(D/'international-payments/index.html').write_text('<!doctype html><title>International payments | Salt</title><link rel="canonical" href="'+domain+'/remittance/"><meta http-equiv="refresh" content="0;url=/remittance/"><a href="/remittance/">International payments</a>')
(D/'404.html').write_text('<!doctype html><html lang="en"><meta name="viewport" content="width=device-width"><link rel="stylesheet" href="/salt.css"><title>Page not found | Salt</title><body><main class="wrap" style="text-align:center;padding:7vh 0"><a href="/"><img width="90" src="/salt.svg" alt="Salt"></a><img width="420" style="display:block;max-width:90%;margin:4vh auto;mix-blend-mode:multiply" src="/etch/astrolabe.webp" alt=""><h1>Off course.</h1><p style="margin:24px auto">We couldn’t find this page. Try the payment guides or head back to Salt.</p><a class="btn" href="/">Back to Salt</a> &nbsp; <a class="line" href="/guides/">Payment guides</a></main></body></html>')
print(len(pages),'pages')
