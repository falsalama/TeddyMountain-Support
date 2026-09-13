from pathlib import Path
from html.parser import HTMLParser
from urllib.parse import urlsplit,unquote
import json,xml.etree.ElementTree as ET
R=Path(__file__).resolve().parents[1];B='https://falsalama.github.io/TeddyMountain-Support/'
class Page(HTMLParser):
 def __init__(self,s):
  super().__init__(convert_charrefs=True);self.tags=[];self.ids=[];self.json=[];self.injson=False;self.buffer='';self.text=[];self.feed(s)
 def handle_starttag(self,tag,attrs):
  a=dict(attrs);self.tags.append((tag,a))
  if 'id' in a:self.ids.append(a['id'])
  if tag=='script':self.injson=a.get('type')=='application/ld+json';self.buffer=''
 def handle_endtag(self,tag):
  if tag=='script' and self.injson:self.json.append(json.loads(self.buffer));self.injson=False
 def handle_data(self,s):
  if self.injson:self.buffer+=s
  else:self.text.append(s)
checks=0

def check(c,m):
 global checks
 checks+=1
 if not c:raise AssertionError(m)
pages={p.name:Page(p.read_text()) for p in R.glob('*.html')}
titles=set();descs=set()
for name,page in pages.items():
 raw=(R/name).read_text()
 import re
 title=re.search(r'<title>(.*?)</title>',raw,re.S).group(1)
 check(bool(title) and title not in titles,name+' unique title');titles.add(title)
 check(raw.lower().startswith('<!doctype html>'),name+' doctype')
 check(len(page.ids)==len(set(page.ids)),name+' duplicate IDs')
 check(sum(t=='h1' for t,a in page.tags)==1,name+' one h1')
 check(any(t=='html' and a.get('lang')=='en' for t,a in page.tags),name+' language')
 check(any(t=='meta' and a.get('name')=='viewport' for t,a in page.tags),name+' viewport')
 metas={a.get('name',a.get('property')):a.get('content') for t,a in page.tags if t=='meta'}
 desc=metas.get('description','');check(60<len(desc)<190,name+' useful description');check(desc not in descs,name+' unique description');descs.add(desc)
 expected=B+('' if name=='index.html' else name)
 canonical=[a.get('href') for t,a in page.tags if t=='link' and a.get('rel')=='canonical']
 check(canonical==[expected],name+' canonical')
 check(metas.get('og:url')==expected,name+' social URL')
 check(bool(metas.get('og:title')) and metas.get('og:description')==desc,name+' social text')
 check(metas.get('apple-itunes-app')=='app-id=6760923488',name+' smart banner')
 check(('noindex' in metas.get('robots',''))==(name=='404.html'),name+' indexing state')
 check(len(page.json)==1,name+' structured data')
 graph=page.json[0]['@graph'];apps=[n for n in graph if n['@type']=='MobileApplication']
 check(len(apps)==1 and apps[0]['installUrl'].endswith('id6760923488'),name+' app identity')
 check('aggregateRating' not in apps[0] and 'review' not in apps[0],name+' no invented reviews')
 for t,a in page.tags:
  for key in ['aria-labelledby','aria-describedby']:
   for ref in a.get(key,'').split():check(ref in page.ids,name+' accessible label target '+ref)
  if t=='script':check(a.get('type')=='application/ld+json',name+' no executable third-party scripts')
  if t=='img':
   check(all(k in a for k in ['alt','width','height']),name+' accessible dimensioned image')
   check(int(a['width'])>0 and int(a['height'])>0,name+' positive image dimensions')
  for key in (['href'] if t in ['a','link'] else ['src'] if t=='img' else []):
   value=a.get(key,'');check(bool(value),name+' empty reference')
   if value.startswith(('mailto:','tel:')):continue
   if value.startswith(B):value=value[len(B):]
   elif urlsplit(value).scheme:continue
   parsed=urlsplit(value); path=unquote(parsed.path)
   target=R/(path or name)
   if path in ['./','/']:target=R/'index.html'
   if target.is_dir():target=target/'index.html'
   check(target.is_file(),name+' missing '+value)
   if parsed.fragment:
    check(target.name in pages and unquote(parsed.fragment) in pages[target.name].ids,name+' broken anchor '+value)
parent=pages['parents.html'];faq=next(n for n in parent.json[0]['@graph'] if n['@type']=='FAQPage')
visible=' '.join(parent.text)
for question in faq['mainEntity']:
 check(question['name'] in visible,'FAQ question is visible')
 check(question['acceptedAnswer']['text'] in visible,'FAQ answer matches the visible answer')
locs=[x.text for x in ET.parse(R/'sitemap.xml').getroot().findall('{*}url/{*}loc')]
check(len(locs)==6 and len(set(locs))==6,'sitemap lists exactly the six public routes')
check(all(u.startswith(B) and '404' not in u for u in locs),'sitemap URLs canonical')
check('not yet included in the App Store version' in (R/'games.html').read_text(),'release previews explicitly separated')
print(f'PASS: {checks} static-site checks across {len(pages)} HTML pages. Metadata, app identity, links, anchors, images, FAQ parity, sitemap, no executable scripts verified.')
print('Total web assets:',sum(p.stat().st_size for p in (R/'assets').iterdir()),'bytes')
