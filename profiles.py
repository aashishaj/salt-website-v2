def profiles():
    yc='https://www.ycombinator.com/companies/salt'
    funding='https://timesofindia.indiatimes.com/business/india-business/salt-raises-500000-in-the-pre-seed-round/articleshow/86948389.cms'
    founder_notes=[
        ('Udita Pal','uditapal','UP','When an invoice had been paid but the money was out of reach','Udita was consulting for clients overseas when her bank froze her account. Her client had sent the money. She still had to explain the payment before she could use it.','That gap between “sent” and “received” is where her work on Salt began. She writes about what it takes for investors, accelerators and Indian companies to move money across borders.','https://yourstory.com/herstory/2022/03/co-founder-indias-first-cross-border-neo-bank-salt','Read Udita’s story in HerStory'),
        ('Ankit Parasher','ankitparasher','AP','What happens after a client clicks send?','Before Salt, Ankit co-founded LetsTransport. At Salt, he turned his attention to what happens between a client’s bank transfer and the credit in an exporter’s account.','His writing follows a transfer all the way to the fund administrator who needs to reconcile it. He looks at where records go missing and how a team can catch those gaps earlier.','https://www.mymobileindia.com/complete-lifecycle-for-international-financial-transactions-salt-co-founder-ankit-parasher/','Read Ankit’s interview in My Mobile India')]
    entries=''
    for name,handle,mono,title,story,focus,profile,label in founder_notes:
        article=next(i for i in sj_posts if i[2]==name)
        entries+=f"""<section id="{name.split()[0].lower()}" class="voice">
        <div class="signature"><span class="p-seal" aria-hidden="true"><i>{mono}</i></span><h2>{name}</h2><a class="line" href="https://www.linkedin.com/in/{handle}">Connect on LinkedIn ↗</a></div>
        <div><h3>{title}</h3><p>{story}</p><p>{focus}</p>
        <a class="voice-link" href="{profile}">{label} ↗</a><a class="voice-link" href="https://www.salt.pe/blog/{article[0]}"><span>Essay by {name.split()[0]}</span>{article[1]} ↗</a></div></section>"""
    content=f'''<div class="wrap p-company">
    <div class="p-dateline"><a href="/about/">← Our story</a><a href="mailto:founders@salt.pe">Write to both founders ↗</a></div>
    <div class="duet"><div><span class="p-kicker">Co-founders</span><h1>Udita Pal<br><em>&amp; Ankit Parasher</em></h1>
    <p>In 2020, Udita and Ankit started Salt in Bengaluru. They wanted an Indian business to be able to tell what happened to an overseas payment without calling its bank.</p>
    <a href="#udita" class="line">Meet Udita ↓</a> &nbsp; <a href="#ankit" class="line">Meet Ankit ↓</a></div>
    <img src="/etch/swallows.webp" width="760" height="507" alt="Two swallows crossing paths"></div>
    {entries}<section class="p-media"><div><h2>A note to<br><em>the founders</em></h2></div><div><p>Have an idea for Salt, or a question about something we wrote? Both founders can be reached at <a href="mailto:founders@salt.pe">founders@salt.pe</a>.</p><p>For a payment that hasn’t arrived, <a href="/contact/?topic=payment">send the reference to support</a>. The team can look it up.</p></div></section></div>'''
    create('founders','Meet Salt founders Udita Pal and Ankit Parasher','Meet the founders of Salt in Bengaluru. Read their interviews and essays, find their LinkedIn profiles and contact them directly by email.',content,'AboutPage')
    investors=f'''<div class="p-company wrap">
    <div class="p-dateline"><a href="/about/">← Our story</a><a href="/press/">Read the coverage ↗</a></div>
    <div class="grove"><div><span class="p-kicker">Investors</span><h1>Who backed<br><em>Salt?</em></h1>
    <p>Our first investors included founders who knew what it took to run a business in India. The following winter, we joined Y Combinator.</p></div>
    <img width="760" height="507" src="/etch/oak.webp" alt="An Indian banyan spreading its roots"></div>
    <section class="ledger-entry"><div class="p-kicker">October 2021<br>Pre-seed</div>
    <div><h2>$500,000</h2><p>Prashant Pansare, Amit Goel, Vishrut Bubna and <a href="https://supermorpheus.com/investment-portfolio">Supermorpheus</a> were among the first backers of Salt.</p>
    <p>Founders from companies including Orange Health, Bizongo, LetsTransport, Cloudnine Hospitals and IIMjobs also took part in the round.</p>
    <a class="line" href="{funding}">Funding coverage in The Times of India ↗</a></div></section>
    <section class="ledger-entry"><div class="p-kicker">Winter 2022<br>Accelerator</div>
    <div><h2>Y Combinator</h2><p>Salt joined Y Combinator’s Winter 2022 batch. By then, our work had grown from helping consultants receive an overseas payment to helping Indian companies keep track of the documents that go with it.</p><a class="line" href="{yc}">Salt on Y Combinator ↗</a></div></section>
    <section class="p-media"><div><h2>Raising your<br><em>own round?</em></h2></div><div><p>When your investor is overseas and your company is in India, start with the details both sides need before the first wire.</p><a class="btn" href="/table/">Explore Table by Salt →</a></div></section></div>'''
    create('investors','Salt investors and funding history','Read about Salt’s $500,000 pre-seed round, its early backers and its place in the Winter 2022 batch of Y Combinator.',investors,'AboutPage')
profiles()
