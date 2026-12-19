from pathlib import Path
from playwright.sync_api import sync_playwright
url=(Path(__file__).resolve().parents[1]/'assets/demo.html').as_uri()
with sync_playwright() as p:
 b=p.chromium.launch()
 for width in [320,390,1366]:
  t=b.new_page(viewport=dict(width=width,height=850))
  t.goto(url)
  for s,r in [('۱۲٬۳۴۵','۱٬۲۳۴٫۵'),('١٢٠','۱۲'),('0','۰'),('1,000','۱۰۰'),('999999999999999999','۹۹٬۹۹۹٬۹۹۹٬۹۹۹٬۹۹۹٬۹۹۹٫۹')]:
   t.fill('#amount',s);t.press('#amount','Enter');assert t.inner_text('#result')==r+' تومان'
  for s in ['', '-2','1.2','۱۲,۲','a','9'*19]:
   t.fill('#amount',s);t.press('#amount','Enter');assert t.get_attribute('#amount','aria-invalid')=='true'
  t.click('[type=reset]');assert not t.inner_text('#result')
  for i,key in enumerate(['صادرکننده','یکسان','اقلام'],1):
   t.select_option('#unit',index=i);assert key in t.inner_text('#next')
  assert t.evaluate('document.documentElement.scrollWidth<=innerWidth')
  t.close()
 b.close()
print('PASS')
