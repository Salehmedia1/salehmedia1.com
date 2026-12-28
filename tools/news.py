"""يجلب آخر عناوين «السعودية» من خلاصة العربية الرسمية (https://www.alarabiya.net/tools/mrss) ويحفظ العنوان والرابط فقط"""
import json, sys, urllib.request
import xml.etree.ElementTree as ET
from email.utils import parsedate_to_datetime
FEED = 'https://www.alarabiya.net/feed/rss2/ar/saudi-today.xml'

def pick(xml):
    out = []
    for i in ET.fromstring(xml).iter('item'):
        t, u, d = ((i.findtext(k) or '').strip() for k in ('title', 'link', 'pubDate'))
        if t and d and u.startswith('https://www.alarabiya.net/'):
            out.append((parsedate_to_datetime(d), t, u))
    out.sort(key=lambda x: x[0], reverse=True)
    return [{'t': t, 'u': u} for _, t, u in out[:20]]

if __name__ == '__main__':
    q = urllib.request.Request(FEED, headers={'User-Agent': 'salehmedia1.com headline ticker'})
    items = pick(urllib.request.urlopen(q, timeout=30).read())
    if not items: sys.exit('لا توجد عناوين')
    json.dump({'source': 'العربية', 'items': items}, open(sys.argv[1], 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
