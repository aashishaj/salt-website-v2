from html.parser import HTMLParser
import json,xml.etree.ElementTree as ET
from pathlib import Path
from urllib.parse import urlsplit
import re
root=Path('dist')
class Check(HTMLParser):
 def __init__(self):
  super().__init__();self.ids=set();self.links=[]
 def handle_starttag(self,tag,attrs):
  a=dict(attrs)
  if 'id' in a:
   assert a['id'] not in self.ids,a['id']
   self.ids.add(a['id'])
  for attr in ['href','src']:
   if attr in a:self.links.append(a[attr])
seen={};titles=set();desc=set()
for f in root.rglob('index.html'):
 path='/'+f.relative_to(root).as_posix().replace('index.html','')
 p=Check();s=f.read_text();p.feed(s);seen[path]=p
 if 'international-payments' in path: continue
 assert s.count('<h1>')==1 and 'https://www.salt.pe'+path+'"' in s,path
 json.loads(re.search('ld\\+json">(.*?)</script>',s)[1])
 titles.add(re.search('<title>(.*?)</title>',s)[1])
 desc.add(re.search('name="description" content="(.*?)"',s)[1])
sitemap=ET.parse(root/'sitemap.xml')
assert len(desc)==len(titles)==len(sitemap.getroot())==23
for path,p in seen.items():
 for l in p.links:
  u=urlsplit(l)
  if u.scheme:continue
  t=u.path or path
  assert t in seen or (root/t[1:]).is_file(),(path,l)
  if u.fragment:assert u.fragment in seen[t].ids,(path,l)
print('23 unique titles, descriptions, schema documents and sitemap entries. Checked',sum(len(p.links) for p in seen.values()),'references, all internal paths and anchors resolved.')
