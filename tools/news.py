"""يجلب عناوين العربية من خدمة RSS الرسمية ويحفظ العنوان والرابط فقط"""
import json, sys, urllib.request
import xml.etree.ElementTree as ET
FEED = 'https://www.alarabiya.net/feed/rss2/ar.xml'

def parse(xml):
    out = []
    for i in ET.fromstring(xml).iter('item'):
        t, u = ((i.findtext(k) or '').strip() for k in ('title', 'link'))
        if t and u.startswith('https://www.alarabiya.net/'):
            out.append({'t': t, 'u': u, 'd': (i.findtext('pubDate') or '').strip()})
    return out[:15]

if __name__ == '__main__':
    q = urllib.request.Request(FEED, headers={'User-Agent': 'salehmedia1.com headline ticker'})
    items = parse(urllib.request.urlopen(q, timeout=30).read())
    if not items: sys.exit('no items')
    json.dump({'source': 'العربية', 'items': items}, open(sys.argv[1], 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
