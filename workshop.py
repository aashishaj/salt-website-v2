# All six tools render directly into HTML. Interactive results are computed in the browser.
def workshop():
    options=''.join(f'<option>{c}</option>' for c in codes)
    def art(key):
        return f'<img class="wk-art" width="720" height="480" alt="" src="/etch/{key.replace("/","-")}.webp">'
    def number(key,label,value,mini='0.01',maxi='999999999',step='0.01'):
        return f'<label>{label}<input id="w-{key}" type="number" inputmode="decimal" min="{mini}" max="{maxi}" step="{step}" required value="{value}"></label>'
    currency=f'<label>Currency<select id="w-currency">{options}</select></label>'
    invoice=number('amount','Invoice amount',1000)
    rate=number('rate','Exchange rate in INR',85,'0.0001',10000,'0.0001')
    quote='<small>Rates are examples. Enter the rate you’ve been offered. Changing currency resets the rate.</small>'
    def readout(label,key,large=False):
        return f'<div class="wk-line{" wk-final" if large else ""}"><span>{label}</span><strong id="w-{key}">—</strong></div>'
    def stamp(n):
        paths=[]
        for i in range(18):
            paths.append(f'<ellipse rx="44" ry="{17+n}" cx="50" cy="50" transform="rotate({10*i} 50 50)"/>')
        return '<svg class="wk-seal" viewBox="0 0 100 100" fill="none" stroke="currentColor" stroke-width=".48" aria-hidden="true">'+''.join(paths)+'</svg>'
    def trail(key):
        return f'<a class="wk-return" href="/tools/">← All tools</a><span class="wk-num">{key} / 05</span>'
    def deck(key,head,text):
        return f'<div>{trail(key)}<h1>{head}</h1><p>{text}</p></div>'
    def emit(key,title,desc,markup):
        create(key,title,desc,f'<div class="wk wrap" data-work="{key.split("/")[-1]}">{markup}</div>')
    def nextlink(href,label,helptext):
        return f'<a class="wk-next" href="{href}">{stamp(5)}<span><b>{label} →</b><small>{helptext}</small></span></a>'
    def start(title):
        return f'<form id="w-form" class="wk-form" aria-label="{title}"><div class="wk-label">{title}<button type="reset">Reset</button></div>'
    response='<div role="status" class="wk-msg" id="w-msg"></div>'
    hub=[
        ('tools/invoice-target','Set an invoice amount','I need to receive a specific amount in rupees.'),
        ('tools/compare','Compare quotes','I have two rates and two sets of fees.'),
        ('tools/payout','Calculate a payout','One payment or a monthly retainer.'),
        ('invoice','Make an invoice','I’m ready to bill my client.'),
        ('purpose-code','Find a purpose code','My bank wants to know what the payment is for.')
    ]
    emit('tools','International payment tools for Indian freelancers and businesses','Calculate an INR payout, compare transfer quotes, price a project, prepare an invoice or look up a receipt purpose code. No login required.',f'''
    <div class="wk-hub"><div><div class="eyebrow">Payment tools</div><h1>Before you send<br><em>the invoice.</em></h1><p>Work out what to charge, put it on paper and check the details your bank may ask for. All five tools work without an account.</p>{art("tools")}</div>
    <div class="wk-index">{''.join(f'<a href="/{key}/"><i>0{i}</i><span><strong>{name}</strong><small>{copy}</small></span><span aria-hidden="true">↗</span></a>' for i,(key,name,copy) in enumerate(hub,1))}</div></div>
    '''+nextlink('/guides/receiving/','Getting paid from abroad for the first time?','Follow one payment from invoice to bank credit.'))
    emit('tools/payout','Recurring international payment calculator in INR','Estimate what a monthly overseas retainer is worth in rupees. Set a currency, rate and number of payments to see Salt fees and total expected credit.',f'''
    <div class="wk-stream"><div>{trail('03')}<h1>One payment<br>or <em>a retainer?</em></h1>
    <p>Estimate your income from a single invoice or a series of equal monthly payments. Try a different rate to see what that would mean for your budget.</p>
    {start('Payment details')}<div class="wk-duo">{invoice}{currency}</div>{rate}{quote}
    <label class="wk-count">Number of payments <span id="w-count">6</span><input type="range" id="w-repeat" aria-label="Number of payments" min="1" max="12" step="1" value="6"></label>
    {response}</form></div>
    <div class="wk-ledger"><svg viewBox="-170 -110 340 220" role="img" aria-label="A globe of overlapping engraved ribbons" id="chain"></svg>
    <div class="wk-printout" aria-live="polite">{readout("Converted per payment","gross")}{readout("Salt fee per payment · 1.75%","fee")}{readout("Net per payment","net")}{readout('<span id="w-period">Total over six payments</span>',"combined",True)}</div></div></div>
    <div class="wk-explain"><h2>How to read this estimate</h2><div><p>We convert each invoice at the rate you enter, deduct <a href="/pricing/">Salt’s fee</a> and multiply the result by the number of payments. We use the same rate each time so you can compare scenarios.</p><p>Your actual rate can change between transfers. Any additional bank charges reduce your payout.</p></div></div>'''
    +nextlink('/invoice/','Prepare an invoice','Add the project details and payment instructions for your client.'))
    emit('pricing','Salt pricing and international payment calculator in INR','See how Salt’s 1.75% fee affects overseas client payments. Calculate an estimated INR payout in any of 13 supported currencies.',f'''
    <div class="wk-price" id="estimate"><div>
    <div class="eyebrow">Pricing · Client payments</div><h1>One fee of <em>1.75%.</em></h1>
    <p>Salt charges 1.75% of the converted payment. There’s no annual fee, subscription or exchange rate markup. Download the FIRC for each payment free of charge.</p>
    <a class="btn" href="{signup}">Get started ↗</a>{art('pricing')}</div>
    {start('Payout calculator')}<div class="wk-duo">{invoice}{currency}</div>{rate}{quote}
    <div class="wk-printout" aria-live="polite">{readout("Converted to rupees","gross")}{readout("Salt fee · 1.75%","fee")}{readout("Estimated bank credit","net",True)}</div>{response}
    <small>Any charges from other banks can reduce the amount you receive.</small></form></div>
    <div class="wk-fees"><h2>What changes the final amount?</h2><div><h3>The conversion rate</h3><p>On a USD 1,000 invoice, a change of ₹0.50 per dollar moves the converted amount by ₹500 before fees.</p></div><div><h3>Bank deductions</h3><p>Ask the sender who will cover bank charges. If a bank deducts a fee on the way, the amount that reaches conversion may be lower.</p></div></div>
    <p>Raising capital instead? <a href="/table/">Table by Salt</a> quotes separately for investments.</p>'''+nextlink('/tools/compare/','Compare another quote','See both payouts in rupees using the same invoice.'))
    emit('tools/invoice-target','Reverse invoice calculator for a target INR payout','Work back from an INR target to an international invoice amount in 13 currencies. Account for Salt’s 1.75% fee and set your own exchange rate.',f'''
    <div class="wk-target">{deck('01','What should<br>I <em>charge?</em>','Start with the rupees you want to keep. We’ll work out the invoice amount that covers Salt’s fee at your chosen exchange rate.')}{art("tools/invoice-target")}</div>
    <div class="wk-back">{start("Target payout")}{number("amount","I want to receive (₹)",100000)}<div class="wk-duo">{rate}{currency}</div>{quote}{response}</form>
    <div class="wk-reverse" aria-live="polite">{stamp(8)}<div class="eyebrow">Invoice your client</div><strong id="w-bill">—</strong>{readout("Converted amount","gross")}{readout("Salt fee","fee")}{readout("Estimated payout","net")}</div></div>
    <div class="wk-explain"><h2>Why round up?</h2><p>After the fee, you keep 98.25% of the converted value. We divide your target by 0.9825 and the exchange rate, then round the invoice up to two decimal places. A different rate at settlement or bank charges can change the payout.</p></div>
    '''+nextlink('/invoice/','Build your invoice','Enter the amount above and add the details your client needs.'))
    emit('tools/compare','Compare international payment quotes in rupees','Calculate what two transfer quotes would leave in your Indian bank account. Adjust both exchange rates, a percentage fee and a fixed rupee charge.',f'''
    <div class="wk-compare">{art('tools/compare')}{deck('02','Which quote<br><em>pays more?</em>','A better exchange rate can outweigh a higher fee. Put the same invoice through both quotes to see the difference in rupees.')}</div>
    {start("Compare two quotes")}<div class="wk-duo wk-quote">{invoice}{currency}</div>{quote}
    <div class="wk-pair"><div><h2>Salt</h2>{rate}{readout('Salt fee · 1.75%','fee')}{readout('Fixed fee','fixedzero')}{readout('Estimated payout','net',True)}</div>
    <div><h2>Other provider</h2>{number("other","Other rate in INR",85,"0.0001",10000,'0.0001')}<div class="wk-duo">{number('percent','Fee (%)',2.5,0,100,'0.0001')}{number('fixed','Fixed fee (₹)',0,0)}</div>{readout('Estimated payout','alternative',True)}</div></div>
    {response}<div class="wk-answer" aria-live="polite" id="w-diff"></div>
    <div class="wk-chart" id="w-chart" aria-hidden="true"><div>Salt <span><i id="w-saltbar"></i></span></div><div>Other provider <span><i id="w-otherbar"></i></span></div></div><small>Both estimates apply the percentage to the converted amount. The fixed fee comes off last. Compare quotes taken at the same time and include any taxes in the other provider’s charges.</small></form>
    '''+nextlink('/guides/reconcile/','Read a payment breakdown','Check why the amount in your bank differs from your invoice.'))
    synonyms={'P0801':'IT hardware consultant','P0802':'IT software consulting tech technology implementation programmer','P0803':'database processing','P0804':'IT repair maintenance','P1004':'lawyer legal advice','P1005':'accountant audit bookkeeping tax consulting','P1006':'business consultant consultancy PR','P1007':'advertising marketing ads opinion polling exhibition','P1008':'R&D research development','P1009':'architect engineer technical services'}
    catalogue=''.join(f'<li data-terms="{escape(synonyms.get(k,""))}"><b>{k}</b><span>{escape(v)}</span><button type="button" aria-label="Copy {k}" data-copy="{k}">Copy</button></li>' for k,v in purposes.items())
    emit('purpose-code','Find an RBI receipt purpose code for service payments','Look up selected inward remittance codes by service or code. Check your short list against the RBI reference and confirm the classification with your bank.',f'''
    <div class="wk-finder"><div>{trail('05')}<h1>Find a <em>purpose code.</em></h1>
    <p>A receipt purpose code tells your bank why money came into India. Search for the work you delivered, even if your job title is different.</p>
    {art('purpose-code')}<p>These are selected service categories. Confirm the current code and reporting requirements with your bank before submitting anything.</p><a class="line" href="https://rbi.org.in/upload/notification/pdfs/52220.pdf">View the RBI reference (PDF) ↗</a></div>
    <div><label>Code or service<input type="search" placeholder="Try P0802 or software" id="w-find"></label>
    <div class="wk-tips">{''.join('<button type="button">'+s+'</button>' for s in ('All','Software','Consulting','Advertising','Legal'))}</div>
    <small id="w-count" role="status"></small>
    <ul id="w-codes">{catalogue}</ul>{response}</div></div>
    '''+nextlink('/guides/firc/','Looking for proof of a payment?','Find the FIRC for a completed transaction.'))
    emit('invoice','International invoice builder for service providers in India','Create an itemised service invoice in 13 currencies. Preview your client’s copy, print it or save a PDF from your browser without an account.',f'''
    <div class="wk-letter">{deck("04",'An invoice for<br><em>your client.</em>','Describe the work, set a due date and add the payment instructions for the currency you agreed on. Your entries stay in this tab.')}{art('invoice')}</div>
    <form id="w-invoice"><div class="wk-columns">
    <div><h2>Billing details</h2><label>Your business name and address<textarea rows="3" maxlength="500" required id="w-from"></textarea></label>
    <label>Client name and address<textarea rows="3" maxlength="500" required id="w-to"></textarea></label>
    <div class="wk-duo"><label>Invoice number<input id="w-no" maxlength="40" required></label>{currency}</div>
    <div class="wk-duo"><label>Issue date<input id="w-date" type="date" required></label><label>Due date<input id="w-due" type="date" required></label></div></div>
    <div><h2>Services</h2><div id="w-items"></div><button id="w-add" type="button">+ Add a service</button>
    {readout("Invoice total","total")}<label>Payment instructions and notes<textarea rows="4" id="w-notes" maxlength="1200" required></textarea></label>
    <small>Enter the full amount for each service. This template doesn’t calculate taxes. Include any tax details and registration numbers your accountant requires.</small></div>
    </div><button class="btn">Preview invoice ↓</button></form>
    <div id="w-preview" hidden><div class="wk-letterhead"><h2>Invoice</h2><b id="w-reference"></b></div>
    <div class="wk-columns"><div>From<p id="w-sender"></p></div><div>Bill to<p id="w-recipient"></p></div></div>
    <div class="wk-columns"><div>Issued <b id="w-issued"></b></div><div>Due <b id="w-deadline"></b></div></div>
    <div id="w-lines"></div>{readout("Amount due","balance",True)}<p id="w-instructions"></p>
    <div class="wk-actions"><button class="btn" id="w-print">Print or save PDF</button> <a href="#w-invoice">Edit invoice ↑</a></div></div>'''+nextlink('/guides/receiving/','Check your payment instructions','Find out which details to send with your invoice.'))
workshop()
