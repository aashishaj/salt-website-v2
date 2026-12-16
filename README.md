# Salt website · Developer handover

Version 2 · 16 December 2026  
Source commit `32faad2272e69ad6e1ba310050deff915e75fa6d`

This is the 23-page edition with the flamingo opening, illustrated currencies and Table by Salt. The working source and the complete static website are both included. The existing Salt application handles sign-in, account creation and payments.

## Run the site

Unzip the project, open a terminal in the folder containing this README, then run the command for your system.

**macOS or Linux**

```sh
python3 preview.py
```

**Windows**

```powershell
py -3 preview.py
```

Visit [http://127.0.0.1:8000/](http://127.0.0.1:8000/). Press Ctrl+C to stop the local server. If that port is busy, use `python3 preview.py 8080` and open port 8080. The paths start at the website root, so opening an HTML file directly from Finder or Explorer will miss assets and navigation links.

The included build is ready to serve. Development uses Python 3 and its standard library, tested with Python 3.12. No npm install, API key or database is needed to preview this code. JavaScript runs in the browser.

## Edit and rebuild

**Keep the entire `dist/` directory in source control.** It contains the original JavaScript, CSS, fonts, logo and illustrations. The build regenerates HTML and a few supporting files only. Deleting the directory would delete those source assets.

Run these commands from the project root after changing page content. On Windows, substitute `py -3` for `python3`.

```sh
python3 -X utf8 build.py
python3 -X utf8 verify.py
python3 preview.py
```

For this export, the verification script uses forward slashes for URL checks on Windows. The generator uses relative paths. Start with `build.py`, which loads the page modules in order into a shared namespace. Running a module by itself can leave required helpers undefined. Direct edits to generated HTML, `dist/edge.svg`, `dist/robots.txt` and `dist/sitemap.xml` will be replaced on the next build. CSS and JS edits only require a browser refresh.

| Change | Files to edit |
| --- | --- |
| Common page shell, metadata, FAQ answers, social links, logo references, production domain | `build.py` |
| Illustrated menus, menu descriptions and engraved footer motif | `nav.py` |
| Opening scene and first product links | `home.html`, `dist/motion.js`, `dist/salt.css` |
| Home, international payments, Table, currencies and FAQs | `journey.py`, `dist/journey.css`, `dist/journey.js` |
| Pricing, all tools, invoice print layout and calculator logic | `workshop.py`, `dist/workshop.css`, `dist/workshop.js` |
| Guides, example transfers, blog index and author filters | `journal.py`, `dist/journal.css`, `dist/journal.js` |
| Company history, press, trust, support and founder profiles | `people.py`, `profiles.py`, `dist/people.css`, `dist/people.js` |
| Global layout, navigation, home calculator and email drafts | `dist/salt.css`, `dist/design.css`, `dist/pay.js` |
| Brand assets and engravings | `dist/salt.svg`, `dist/favicon.svg`, `dist/*.webp`, `dist/etch/` |
| Inter fonts and license | `dist/*.woff`, `dist/OFL.txt` |

## Find a page

| Area | Routes |
| --- | --- |
| Home and products | `/`, `/remittance/`, `/table/`, `/currencies/`, `/pricing/` |
| Tools | `/tools/`, `/tools/invoice-target/`, `/tools/compare/`, `/tools/payout/`, `/invoice/`, `/purpose-code/` |
| Resources | `/guides/`, `/guides/receiving/`, `/guides/reconcile/`, `/guides/firc/`, `/blog/`, `/faq/`, `/trust/` |
| Company | `/about/`, `/founders/`, `/investors/`, `/press/`, `/contact/` |

The build also includes a redirect from `/international-payments/` to `/remittance/` and a custom `404.html`. A static host can serve the redirect as a permanent HTTP redirect instead.

## Check a release

1. Run `verify.py` with assertions enabled. It checks internal links and fragment IDs, metadata, JSON-LD parsing and sitemap counts. The expected page count is 23. Update the count and domain checks if either changes. Validate external links separately.
2. Try `/currencies/?code=GBP`. Check the London illustration and the currency carried into pricing and invoicing. On `/tools/payout/?code=GBP`, 1,000 at an example rate of 110 gives ₹1,08,075.00 after the displayed fee. Six payments total ₹6,48,450.00. Reset should keep GBP.
3. Open `/invoice/?code=AED`, enter two test services for 180 and 20, and preview the AED 200.00 total. Check the browser print preview with a long description. Use synthetic details for testing.
4. Switch sides on `/table/`, tick a checklist item and clear it. Check `/contact/?topic=investment` opens the correct topic. Verify support search, the mobile menu and reduced-motion mode.
5. When Node.js is available, run `node --check` on each JavaScript file in `dist/` for an extra syntax check. Node.js is optional.

## Deploy and preserve existing services

- Set the static host's publish directory to `dist` and serve its contents at the domain root with directory indexes enabled. Keep the Python sources, this file and verification utilities outside that public directory. Point the host’s 404 handler at `/404.html`. Preserve filename case, especially currency codes.
- For an existing Salt domain, preserve the original blog article URLs, archive pagination, `/media`, `/privacy`, `/tos` and `/disclaimer`. These link to content outside this bundle. Route them to the existing service or migrate them before switching traffic. Keep the new `/blog/` index distinct from the existing article paths.
- The canonical, social preview and sitemap URLs use `https://www.salt.pe`. Review `domain` in `build.py` and the production links in the page modules before changing domains. Protect preview environments separately. The included production robots file allows indexing of most paths.
- Log in and Get started link out to `app.salt.pe`. The public website contains no account backend, payment processing service, bank integrations or production credentials. The contact selector opens a mail draft. The invoice builder uses the browser’s print or PDF flow. The calculators and checklists run locally in the tab.
- Rates are editable examples, with defaults in `dist/pay.js` and `dist/workshop.js`. The displayed fee and worked examples also appear in the Python page modules. Confirm the approved fee, supported currencies, purpose codes, product claims and compliance wording with Salt before launch. A live rate feed would require a separate integration.
- This portable export leaves out Git history and account-specific hosting metadata. No change to DNS, site visibility or existing accounts is needed to use it locally. The included `SHA256SUMS` records the original export. Check it before editing if you want to confirm a transfer was intact.
