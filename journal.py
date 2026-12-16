# Public reading room and guides for client payments.
def sj_art(slug, caption='', lazy=False):
    return f'<img class="sj-art" width="750" height="500" src="/etch/{slug}.webp" alt="{caption}"'+(' loading="lazy"' if lazy else '')+'>'

def sj_page(slug,title,desc,body,typ="WebPage"):
    create(slug,title,desc,'<div class="sj wrap sj-'+slug.split('/')[-1]+'">'+body+'</div>', typ)

def sj_rule():
    return '<svg class="sj-guilloche" aria-hidden="true" viewBox="0 0 800 42" preserveAspectRatio="none" fill="none" stroke="currentColor" stroke-width=".52">'+''.join(f'<path d="M0 {21+x} C120 {21-x*3} 160 {21+x*3} 270 {21-x} S440 {21+x} 540 {21-x} S700 {21+x*3} 800 {21-x}"/>' for x in range(-11,12,2))+'</svg>'

sj_topics=[
    ('receiving','Before you bill','Getting paid from abroad','Which details go on the invoice? What should your client put in the transfer reference?'),
    ('reconcile','At settlement','Checking the rupee amount','Follow a $1,000 payment from the agreed price to the amount your bank credits.'),
    ('firc','After payment','Finding your FIRC','Download the certificate for a payment and check it against your records.')
]
def sj_label(n):
    return f'<div class="sj-meta"><a href="/guides/">Payment guides</a><span>0{n} / 03</span><span>{sj_topics[n-1][1]}</span></div>'
def sj_more(n):
    slug,caption,title,_=sj_topics[n%3]
    return sj_rule()+f'<a class="sj-forward" href="/guides/{slug}/"><span class="sj-kicker">Read next</span><span>{title} →</span>{sj_art("guides-"+slug,lazy=True)}</a>'

sj_page('guides','International payment guides for Indian businesses','Find out how to invoice overseas clients, check an INR payout and download a Foreign Inward Remittance Certificate from Salt.',f'''
<div class="sj-librarian"><div><span class="sj-kicker">Guides for Indian businesses</span>
<h1>One invoice.<br><em>Three questions.</em></h1><p>Follow an international payment from the day you set a price to the day you file the paperwork.</p></div>
{sj_art('guides')}</div>
<div class="sj-shelf">'''+''.join(f'''
<a href="/guides/{slug}/"><span class="sj-index">0{i}</span>{sj_art('guides-'+slug)}<div><span class="sj-kicker">{label}</span>
<h2>{topic}</h2><p>{sub}</p></div><span class="sj-arrow" aria-hidden="true">↗</span></a>''' for i,(slug,label,topic,sub) in enumerate(sj_topics,1))+'''
</div><div class="sj-end"><p>Receiving capital from an investor? The paperwork follows a different process.</p><a class="line" href="/table/">Read about foreign investment →</a></div>''','CollectionPage')

sj_page('guides/receiving','How to invoice an overseas client from India','Agree on a currency, send your Salt receiving details and match the transfer to your invoice. Includes a payment request you can copy.',sj_label(1)+f'''
<div class="sj-voyage"><h1>Sending your first<br><em>overseas invoice</em></h1>{sj_art("guides-receiving")}
<p>Start with one question for your client’s accounts team. Which currency will they actually send?</p></div>
<div class="sj-dock"><div class="sj-itinerary">
<div><h2>Agree on a price</h2>
<p>A studio in London might pay its freelancers in US dollars. Write down the currency code alongside the amount, even if you’ve already agreed on a price over a call.</p>
<p>If your budget is in rupees, <a href="/tools/invoice-target/">work back from your target</a> before quoting a fee.</p></div>
<div><h2>Choose the right details</h2>
<p>Open your <a href="https://app.salt.pe/">Salt account</a> and look for receiving instructions for the agreed currency. Copy the account name and bank details together. If you can’t find the currency, <a href="/contact/?topic=account">ask Salt</a> before sending anything.</p></div>
<div><h2>Give the transfer a reference</h2>
<p>Include the service, invoice date, number, currency, amount and due date. Add any tax or registration details your accountant requires. Ask your client to quote the invoice number when they pay.</p>
<p>Keep a copy of the invoice you sent. Once the payment arrives, check its reference against the bank credit and save your FIRC with the invoice.</p>
<a class="line" href="/invoice/">Prepare an invoice ↗</a></div></div>
<div class="sj-note"><span class="sj-kicker">A note for your client</span><h2>Ready to send?</h2>
<label for="sj-copy">Edit the example before copying.</label>
<textarea id="sj-copy" spellcheck="true" rows="10">Hello,

I’ve attached invoice ST-021 for USD 1,000 for the November design work. Please pay by 15 December using the USD receiving details on the invoice.

Could you include ST-021 as the payment reference and share the transfer confirmation once it’s sent?

Thank you!</textarea>
<button type="button" class="btn" id="sj-copier">Copy message</button><small role="status" id="sj-clipboard"></small></div></div>'''+sj_more(1),'Article')

sj_page('guides/reconcile','Why your INR payout differs from your invoice','Check how the amount sent, INR exchange rate and 1.75% Salt fee affect your payout. Compare two example rates for a USD 1,000 transfer.',sj_label(2)+f'''
<div class="sj-watch"><div><h1>Where did the<br><em>difference</em> go?</h1><p>Two identical dollar invoices can leave different amounts in your bank account. Here’s how to check the arithmetic.</p></div>{sj_art("guides-reconcile")}</div>
<div class="sj-balance"><div><span class="sj-kicker">Worked example</span><h2>One thousand dollars, two exchange rates.</h2>
<p>Suppose your client pays USD 1,000 in full. If the rate moves by just 50 paise per dollar, the converted amount changes by ₹500 before fees.</p>
<p>Try changing the rate. The fee changes too because Salt charges 1.75% of the rupee amount, including taxes.</p></div>
<div class="sj-tape"><div class="sj-switch" role="group" aria-label="Example INR rate per US dollar"><button aria-pressed="true" data-sj-rate="85">₹85.00</button><button aria-pressed="false" data-sj-rate="84.5">₹84.50</button></div>
<dl aria-live="polite"><div><dt>Amount sent</dt><dd>USD 1,000</dd></div><div><dt>Converted amount</dt><dd id="sj-gross">₹85,000.00</dd></div><div><dt>Salt fee</dt><dd id="sj-fee">− ₹1,487.50</dd></div><div><dt>INR payout</dt><dd id="sj-net">₹83,512.50</dd></div></dl>
<small>Illustrative rates. This example assumes no additional bank charges.</small></div></div>
<div class="sj-audit"><h2>Still short?</h2><div><h3>Check the amount sent</h3><p>Look at your client’s transfer confirmation. Did they pay the full invoice, or was this one instalment?</p></div>
<div><h3>Check the amount received</h3><p>Compare what left the sender’s bank with what reached the conversion step. Ask about intermediary fees if the two amounts differ.</p></div>
<div><h3>Check the settlement</h3><p>Use the rate recorded for that transfer. If your bank credit still differs, <a href="/contact/?topic=payment">contact support</a> with the reference and date.</p></div></div><a class="line" href="/pricing/#estimate">Calculate your own payout →</a>'''+sj_more(2),'Article')

sj_page('guides/firc','How to get an FIRC for a payment received in India','What a Foreign Inward Remittance Certificate records, where to find it in Salt and what to check before filing it with your invoice.',sj_label(3)+f'''
<div class="sj-letter">{sj_art('guides-firc')}<div><h1>Where’s<br><em>my FIRC?</em></h1><p>Open your Salt dashboard, find the incoming payment and download the certificate attached to it. Salt provides the FIRC free of charge.</p><a class="btn" href="https://app.salt.pe/">Open Salt dashboard ↗</a></div></div>
<div class="sj-contents"><div><span class="sj-kicker">The document</span><h2>What does it show?</h2><p>A Foreign Inward Remittance Certificate (FIRC) records money received from abroad. It helps you connect the client’s foreign currency transfer to the rupees that reached your Indian account.</p>
<p>Your invoice describes the work and the price. The FIRC helps document how the money arrived. File both with your bank credit.</p></div>
<div><span class="sj-kicker">Filing checklist</span><h2>Keep the records together</h2><div class="sj-checks">
<label><input type="checkbox">Match the payer’s name to the client or the entity that paid on their behalf.</label>
<label><input type="checkbox">Compare the currency and amount with the payment confirmation.</label>
<label><input type="checkbox">Check the date and transfer reference against your dashboard.</label>
<label><input type="checkbox">Save the certificate alongside the invoice and bank entry.</label></div><small role="status" id="sj-count">0 of 4 checked · This page only</small></div></div>
<div class="sj-trouble"><h2>Something missing?</h2><div><details open><summary>My payment has arrived but I can’t find the certificate</summary><p>Check the individual payment record in Salt. If there’s no download, send <a href="/contact/?topic=firc">support</a> the payment date and reference. Keep login details and identity documents out of the email.</p></details>
<details><summary>The payer’s name is different</summary><p>Ask your client which legal entity made the payment. Compare their transfer confirmation with the FIRC. If the details still differ, ask Salt to review the payment record.</p></details>
<details><summary>I need proof for a filing</summary><p>Confirm which document and format the filing requires with your bank or adviser. If the money was an investment in your company, <a href="/table/">start with Table by Salt</a>.</p></details></div></div>'''+sj_more(3),'Article')

sj_posts=[
('what-fund-admins-inherit-when-capital-comes-in','What lands on a fund administrator’s desk when capital arrives','Ankit Parasher','11 Dec 2026','Fund operations',5),
('how-accelerators-shape-foreign-capital-flows','How accelerators help foreign capital reach India','Udita Pal','04 Dec 2026','Fundraising',5),
('first-foreign-investment-second-tests-ops','The second foreign investment tests your process','Udita Pal','27 Nov 2026','Fundraising',4),
('inward-remittance-fund-reputation-signal','What a transfer tells investors about a fund','Udita Pal','18 Nov 2026','Remittance',5),
('capital-commitment-to-use-where-funds-lose-time','Where time slips away between commitment and deployment','Udita Pal','16 Nov 2026','Fund operations',5),
('global-capital-easy-raise-hard-receive','Why a global raise can be harder to receive than to close','Ankit Parasher','13 Nov 2026','Fundraising',4),
('fund-compliance-breaks-when-capital-moves','Keeping fund records in step with incoming capital','Udita Pal','20 Oct 2026','Fund operations',5),
('fund-stack-global-capital-resilience','Building a fund that can handle overseas capital','Udita Pal','19 Oct 2026','Fund operations',5),
('gift-city-foreign-capital-ops-shift','Why funds are looking at GIFT City again','Udita Pal','15 Oct 2026','Fundraising',5),
('what-global-lps-notice-indian-funds-ops','What overseas investors look for in Indian funds','Ankit Parasher','14 Oct 2026','Fundraising',5)]
sj_page('blog','Blog on cross-border payments and startup funding','Essays by Salt founders Udita Pal and Ankit Parasher on raising capital overseas, inward remittances, the work of fund administrators and starting Salt.',f'''
<div class="sj-issue"><span>Salt / Blog</span><span>Bengaluru, India</span></div>
<div class="sj-feature"><div><h1>From the<br><em>founders</em></h1><p>Udita Pal and Ankit Parasher write about what happens between a signed agreement and the money reaching India.</p></div>
<a class="sj-type" href="https://www.salt.pe/blog/why-do-we-call-salt-salt-ckuo6uoy633291ns9554ibq12">{sj_art("blog")}<span class="sj-kicker">From the archive · Udita Pal</span><h2>Why we called it Salt ↗</h2></a></div>
<div class="sj-sort"><h2>Selected essays</h2><div class="sj-switch" role="group" aria-label="Filter by author"><button aria-pressed="true" data-sj-author="">All</button><button aria-pressed="false" data-sj-author="Udita Pal">Udita Pal</button><button aria-pressed="false" data-sj-author="Ankit Parasher">Ankit Parasher</button></div></div>
<div class="sj-list">'''+''.join(f'''
<a href="https://www.salt.pe/blog/{slug}" data-by="{author}"><div><span class="sj-kicker">{topic}</span><span>{date}</span></div><h3>{title}</h3><span>{author}<br>{mins} min read</span><span class="sj-arrow" aria-hidden="true">↗</span></a>''' for slug,title,author,date,topic,mins in sj_posts)+'''
</div><div class="sj-end"><span id="sj-posts" role="status">10 essays</span><a href="https://salt.pe/blog/2" class="line">Earlier posts ↗</a></div>''','CollectionPage')
