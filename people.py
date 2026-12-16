"""Company history, coverage, support and trust."""
def company_pages():
    origin = 'https://www.salt.pe/blog/why-do-we-call-salt-salt-ckuo6uoy633291ns9554ibq12'
    yc_href = 'https://www.ycombinator.com/companies/salt'
    first_round = 'https://timesofindia.indiatimes.com/business/india-business/salt-raises-500000-in-the-pre-seed-round/articleshow/86948389.cms'
    herstory = 'https://yourstory.com/herstory/2022/03/co-founder-indias-first-cross-border-neo-bank-salt'
    mobile = 'https://www.mymobileindia.com/complete-lifecycle-for-international-financial-transactions-salt-co-founder-ankit-parasher/'
    bs = 'https://www.business-standard.com/companies/start-ups/salt-revolutionises-b2b-cross-border-payments-for-indian-merchants-124061200652_1.html'
    forbes = 'https://www.forbes.com/profile/udita-pal/'
    press_mail = 'mailto:contact@salt.pe?subject=Media%20enquiry'
    def picture(file, alt='', first=False):
        return f'<img width="720" height="480" loading="{"eager" if first else "lazy"}" src="/etch/{file}.webp" alt="{alt}">'
    def seal(letters):
        return f'<span class="p-seal" aria-hidden="true"><i>{letters}</i></span>'
    def groupmark(text):
        return f'<div class="p-kicker">{text}</div>'
    def route():
        return """<svg class="p-route" viewBox="0 0 800 120" fill="none" aria-hidden="true" preserveAspectRatio="none">
        <path d="M6 100 Q390 -68 794 100" stroke="currentColor" stroke-dasharray="5 5"/>
        <circle cx="6" cy="100" r="5" fill="currentColor"/><circle cx="794" cy="100" r="5" fill="currentColor"/></svg>"""
    journey = [
        ('2019','kitchen','A name on a flight','On the way home from Singapore, Udita and Ankit picked an ingredient you’d find in a kitchen almost anywhere. They wanted money to reach people just as easily.',origin,'The story of our name'),
        ('2020','bangalore','Salt opens in Bengaluru','Udita Pal and Ankit Parasher started Salt to make it easier for Indian businesses to collect payments from clients overseas.',herstory,'Udita’s account'),
        ('2021','oak','Our first round','We raised $500,000 in pre-seed funding from investors and founders who had built companies of their own.',first_round,'Read the coverage'),
        ('2022','bridge','Y Combinator','Salt joined Y Combinator’s Winter 2022 batch with a platform that brought payments and business documents together.',yc_href,'See the YC profile')]
    timeline = ''.join(f'''<li>{picture(img)}<time datetime="{date}">{date}</time><h3>{t}</h3><p>{d}</p><a class="line" href="{u}">{label} ↗</a></li>''' for date,img,t,d,u,label in journey)
    about = f"""<div class="p-company">
    <section class="wrap p-overland"><div>{groupmark('Our story')}
    <h1>It started with<br> <em>a paid invoice.</em></h1>
    <p>Udita’s client had paid. Her bank had frozen her account. Before she could use the money she’d earned, she had to prove where it came from.</p>
    <p>That experience led Udita and Ankit to build Salt. Today, a business can see the payment, the fee and the paperwork together.</p>
    <a class="line" href="#founders">Meet the founders ↓</a></div>
    <figure>{picture('about','',True)}{route()}<figcaption><span>Singapore</span><span>Bengaluru</span></figcaption></figure></section>
    <section class="p-past" id="history"><div class="wrap"><h2>How we got <em>here</em></h2>
    <ol>{timeline}</ol></div></section>
    <section class="wrap p-founders" id="founders"><div>{groupmark('Co-founders')}<h2>Udita &amp; Ankit</h2><a class="line" href="/founders/">Read their profiles →</a><p>For a note to both founders, or if you’re stuck opening your account, email <a href="mailto:founders@salt.pe">founders@salt.pe</a>.</p></div>
    <div>{seal('UP')}<h3>Udita Pal</h3><p>As a consultant, Udita worked with clients in Europe and Africa. Those invoices shaped the questions she asked banks when she started Salt.</p>
    <a class="line" href="https://www.linkedin.com/in/uditapal" aria-label="Udita Pal on LinkedIn">LinkedIn ↗</a> <a class="line" href="{herstory}">HerStory interview ↗</a></div>
    <div>{seal('AP')}<h3>Ankit Parasher</h3><p>Before Salt, Ankit co-founded LetsTransport. In his first interviews about Salt, he explained why a business needs to track the paperwork as closely as the payment.</p>
    <a class="line" href="https://www.linkedin.com/in/ankitparasher" aria-label="Ankit Parasher on LinkedIn">LinkedIn ↗</a> <a class="line" href="{mobile}">Founder interview ↗</a></div></section>
    <section class="p-supporters" id="investors"><div class="wrap">
    {groupmark('Investors')}<h2>Who backed <em>Salt?</em></h2>
    <p>Our early backers include <a href="https://supermorpheus.com/investment-portfolio">Supermorpheus</a>, Prashant Pansare, Amit Goel and Vishrut Bubna. <a href="{yc_href}">Y Combinator</a> backed Salt in its Winter 2022 batch.</p>
    <a href="/investors/" class="btn">See our funding history →</a></div></section>
    <section class="wrap p-next"><h2>Salt today</h2><p>We help businesses <a href="/remittance/">collect international payments</a>. When a startup raises capital abroad, <a href="/table/">Table by Salt</a> helps the founders and investors follow the transfer. <a href="/table/#record">More than 250 deals</a> have gone through Table.</p></section>
    </div>"""
    create('about','About Salt, its founders and early investors','How Udita Pal and Ankit Parasher started Salt in Bengaluru, why they chose the name and who backed them. Find both founders on LinkedIn or email them directly.',about,'AboutPage')

    news = [
        ('2024-06-12','12 Jun 2024','Business Standard','Interviews','Ankit Parasher on the cost of getting paid across borders',bs),
        ('2024-05-15','15 May 2024','Forbes Asia','Profiles','Udita Pal in 30 Under 30 Asia for finance and venture capital',forbes),
        ('2022-06','Jun 2022','Inc42','Profiles','Salt joins a selection of Indian fintech startups to watch','https://inc42.com/startups/30-startups-to-watch-startups-that-caught-our-eye-in-june-2022-fintech-edition/'),
        ('2022-03-29','29 Mar 2022','TechCrunch','Funding','Meet the Indian companies in Y Combinator’s Winter 2022 batch','https://techcrunch.com/2022/03/29/y-combinator-india-winter-2022/'),
        ('2022-03-29','29 Mar 2022','YourStory · HerStory','Profiles','Two Indian startups with women founders join Y Combinator','https://yourstory.com/herstory/2022/03/two-women-led-indian-startups-in-y-combinator-winter-2022-cohort-salt-gosats'),
        ('2022-03-22','22 Mar 2022','YourStory · HerStory','Interviews','Udita on why overseas payments kept freezing her account',herstory),
        ('2021-11-18','18 Nov 2021','My Mobile India','Interviews','Ankit on finding Salt’s first customers',mobile),
        ('2021-10-11','11 Oct 2021','The Times of India','Funding','Salt raises $500,000 from angel investors and founders',first_round)]
    archive=''.join(f'<a class="p-clipping" data-group="{g}" href="{u}"><time datetime="{d}">{stamp}</time><strong>{outlet}</strong><span>{title}</span><i aria-hidden="true">↗</i></a>' for d,stamp,outlet,g,title,u in news)
    filters=''.join(f'<button type="button" aria-pressed="{str(i==0).lower()}">{g}</button>' for i,g in enumerate(['All','Interviews','Profiles','Funding']))
    press_page=f"""<div class="p-company wrap p-newsroom">
    <div class="p-dateline"><span>Bengaluru, India</span><a href="#media">Media enquiries ↓</a></div>
    <h1>Salt in the <em>press</em></h1>
    <section class="p-lead">{picture('press','',True)}<div>{groupmark('Business Standard · 12 June 2024')}
    <h2>Why the exchange rate is only part of the story</h2>
    <p>Ankit Parasher talks to Business Standard about the work behind a bank transfer, from handling an exporter’s invoice to bringing an overseas investor into a funding round.</p>
    <a class="line" href="{bs}">Read the feature ↗</a> <small>May require a subscription</small></div></section>
    <section id="coverage"><div class="p-archive"><h2>Coverage</h2><div hidden class="p-filter" role="group" aria-label="Filter articles">{filters}</div></div>
    <div class="p-clippings">{archive}</div>
    <div class="p-count"><span role="status" id="p-total">8 articles</span><a class="line" href="https://www.salt.pe/media">Earlier media mentions ↗</a></div></section>
    <section class="p-media" id="media"><div><h2>On deadline?</h2><p>For an interview, include your publication, topic, time zone and deadline.</p><a class="btn" href="{press_mail}">Request an interview ↗</a></div>
    <div>{groupmark('About the company')}<p>Udita Pal and Ankit Parasher founded Salt in Bengaluru in 2020. Salt helps Indian businesses collect overseas client payments. Its second product, Table by Salt, helps startups receive investments from abroad.</p>
    <a class="line" href="/founders/">Founder profiles →</a></div></section></div>"""
    create('press','Salt in the press and founder interviews','Read Salt coverage in Business Standard, Forbes Asia, TechCrunch and YourStory. Browse funding news and founder profiles, or request a media interview.',press_page,'CollectionPage')

    contact=f"""<div class="p-company wrap">
    <section class="p-post" id="help"><div>{groupmark('Contact Salt')}<h1>How can<br> <em>we help?</em></h1>
    <p>Choose a topic. We’ll open a draft in your email app with the right address and a few prompts.</p>{picture('contact','',True)}</div>
    <div class="p-letter"><div class="p-letterhead">Salt <i>Correspondence</i> {seal('S')}</div>
    <label for="topic">I’m writing about</label><select id="topic">
    <option value="payment">An existing payment</option><option value="firc">A missing FIRC</option>
    <option value="account">Opening an account</option><option value="investment">An investment with Table by Salt</option></select>
    <div class="p-to">To <a href="mailto:support@salt.pe" id="p-destination">support@salt.pe</a><button type="button" id="p-copy" hidden>Copy email</button></div>
    <p id="hint" aria-live="polite">Include the payment reference and transfer date.</p>
    <a id="draft" class="btn" href="mailto:support@salt.pe">Open email draft ↗</a>
    <small>Keep passwords, one-time codes and identity documents out of your email.</small>
    <span id="p-copied" role="status"></span></div></section>
    <section class="p-address"><h2>Direct lines</h2><div>
    <div><h3>Payment support</h3><p>For a missing transfer or certificate, have your payment reference handy.</p><a class="line" href="mailto:support@salt.pe">support@salt.pe</a></div>
    <div><h3>Udita &amp; Ankit</h3><p>Send the founders a note or <a href="/founders/">find them on LinkedIn</a>.</p><a class="line" href="mailto:founders@salt.pe">founders@salt.pe</a></div>
    <div><h3>Media &amp; partnerships</h3><p>Tell us what you’re working on or visit our <a href="/press/">press room</a>.</p><a class="line" href="mailto:contact@salt.pe">contact@salt.pe</a></div>
    </div></section><div class="p-postscript"><span>Looking for a quick answer?</span><a class="line" href="/faq/">Search all FAQs →</a></div></div>"""
    create('contact','Contact Salt support and the founders','Find the right Salt email for payment support, missing FIRCs, account setup, overseas investment or press. Reach founders Udita Pal and Ankit Parasher directly.',contact,'ContactPage')

    policies=''.join(f'<a href="{url}"><span>{title}</span>{detail} ↗</a>' for (url,title),detail in zip(legal,['How we handle your data','How our services work','Limits of website information']))
    trust=f"""<div class="p-company">
    <section class="p-beacon wrap"><div>{groupmark('Trust & safety')}<h1>Who handles<br> <em>your money?</em></h1>
    <p>Salt gives you the details to share with your client and the records to keep after payment. Our regulated payment partners process the funds.</p>
    <a class="line" href="#check">Check a payment request ↓</a></div>{picture('trust','',True)}</section>
    <section class="wrap p-chain"><h2>From your client<br>to your bank</h2><ol>
    <li><h3>You send the invoice</h3><p>Use receiving details from your <a href="{login}">Salt dashboard</a> for the currency on the invoice. Your client sends a bank transfer.</p></li>
    <li><h3>A payment partner processes the funds</h3><p>Poziom Ventures Private Limited operates Salt. Our <a href="https://www.salt.pe/tos">terms of service</a> explain the role of the payment provider. <a href="/contact/">Contact us</a> to confirm the provider for your transfer.</p></li>
    <li><h3>You check the credit</h3><p>Compare the amount your bank received in rupees with the rate and charges in your dashboard. Keep your <a href="/guides/firc/">FIRC</a> with the invoice.</p></li>
    </ol></section>
    <section id="check" class="p-check"><div class="wrap"><div>{groupmark('Payment checks')}<h2>Something <em>looks off?</em></h2>
    <p>If you think money went to the wrong account, contact your bank immediately and <a href="/contact/?topic=payment">alert Salt support</a>.</p></div>
    <div><details open><summary>Someone sent new bank details</summary><p>Pause the transfer. Check the instructions in your dashboard and contact support using an address you already know. Avoid replying to the message with the changed details.</p></details>
    <details><summary>My client paid, but the credit is missing</summary><p>Ask your client for the transfer reference and date. Check the currency, then send those details to <a href="mailto:support@salt.pe">support@salt.pe</a> so the team can trace the payment.</p></details>
    <details><summary>The amount is different</summary><p>Check what your client sent, the exchange rate and any fees. Our <a href="/guides/reconcile/">reconciliation guide</a> walks through an example.</p></details></div></div></section>
    <section class="wrap p-policies"><h2>Policies</h2><div>{policies}</div></section></div>"""
    create('trust','How Salt processes international payments','Understand the role of Salt and its payment partners, check receiving details and find help if an international payment is missing or looks wrong.',trust)
company_pages()
