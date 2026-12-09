from pathlib import Path
from html.parser import HTMLParser
from urllib.parse import urlsplit, unquote
import json, re
root=Path(__file__).resolve().parents[1]; docs=root/'docs'
class Page(HTMLParser):
 def __init__(self): super().__init__(); self.ids=[]; self.refs=[]
 def handle_starttag(self,tag,attrs):
  a=dict(attrs)
  if 'id' in a:self.ids.append(a['id'])
  for k in ('href','src'):
   if k in a:self.refs.append(a[k])
pages={}
for f in docs.rglob('*.html'):
 p=Page();p.feed(f.read_text());assert len(p.ids)==len(set(p.ids)),f'Duplicate ID: {f}';pages[f.resolve()]=p
for f,p in pages.items():
 for ref in p.refs:
  u=urlsplit(ref)
  if u.scheme or u.netloc:continue
  dest=(f.parent/unquote(u.path)).resolve() if u.path else f
  assert dest.exists(),f'Broken link: {f.name} → {ref}'
  if u.fragment and dest in pages:assert unquote(u.fragment) in pages[dest].ids,f'Broken anchor: {ref}'
t=json.loads((root/'design-tokens.json').read_text()); css=(docs/'assets/tokens.css').read_text()
for theme,selector in [('light',':root'),('dark','html[data-theme="dark"]')]:
 block=css.split(selector+' {',1)[1].split('}',1)[0]
 for key,value in t['themes'][theme].items():assert re.search(r'--'+re.escape(key)+r'\s*:\s*'+re.escape(value)+r'\s*;',block),f'{theme}: {key}'
assert (docs/'assets/design-tokens.json').read_bytes()==(root/'design-tokens.json').read_bytes()
print(f'OK: {len(pages)} pages, liens, ancres, IDs et tokens.')
