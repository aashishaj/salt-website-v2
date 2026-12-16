products.append(('/currencies/','Supported currencies'))
artnotes={
'/remittance/':('remittance','Collect international client payments in India.'),
'/table/':('table','Receive foreign investment in your startup.'),
'/currencies/':('USD','Explore 13 invoice currencies.'),
'/tools/':('tools','Choose a tool for your next invoice.'),
'/tools/invoice-target/':('tools-invoice-target','Start with your target in rupees.'),
'/tools/compare/':('tools-compare','Compare the net value of two offers.'),
'/tools/payout/':('crystals','Plan one or several payments.'),
'/purpose-code/':('purpose-code','Find a code for your service.'),
'/invoice/':('invoice','Make an itemised invoice and save a PDF.'),
'/guides/':('guides','From quoting a price to filing the receipt.'),
'/faq/':('faq','Find an answer by topic or keyword.'),
'/blog/':('blog','Read essays from Udita and Ankit.'),
'/trust/':('trust','Learn who handles your money.'),
'/about/':('about','How an overseas payment led to Salt.'),
'/founders/':('swallows','Meet Udita Pal and Ankit Parasher.'),
'/investors/':('oak','Meet the people who backed Salt.'),
'/press/':('press','Interviews, profiles and funding news.'),
'/contact/':('contact','Get help with a payment or investment.')
}
def group(title,items):
 links=''
 for href,label in items:
  art,sub=artnotes[href]
  links+=f'<a href="{href}"><img src="/etch/{art}.webp" width="86" height="58" loading="lazy" alt=""><span>{label}<small>{sub}</small></span></a>'
 return f'<details><summary>{title}</summary><aside class="flyout">{links}</aside></details>'
tools=[tools[i] for i in [2,0,1,3,5,4]]
company=[company[i] for i in [3,1,2,0,4]]
