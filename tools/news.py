"""يجلب عناوين صحيفة الوطن من خدمة RSS ويحفظ العنوان والرابط فقط في news.json"""
import json, sys, urllib.request
import xml.etree.ElementTree as ET
FEED = 'https://www.alwatan.com.sa/rss.xml'
SHOW = {'محليات', 'اقتصاد', 'فن وثقافة', 'صحة ومجتمع', 'جودة حياة'}   # الأقسام التي تظهر في الشريط
SKIP = ('حوثي', 'صاروخ', 'مسير', 'هجوم', 'وفاة', 'مقتل', 'ضحايا')      # كلمات يُستبعد عنوانها

def parse(xml):
    out = []
    for i in ET.fromstring(xml).iter('item'):
        t, u, c = ((i.findtext(k) or '').strip() for k in ('title', 'link', 'category'))
        if t and u.startswith('https://www.alwatan.com.sa/') and c in SHOW and not any(w in t for w in SKIP):
            out.append({'t': t, 'u': u})
    return out[:10]

if __name__ == '__main__':
    q = urllib.request.Request(FEED, headers={'User-Agent': 'salehmedia1.com headline ticker'})
    items = parse(urllib.request.urlopen(q, timeout=30).read())
    if not items: sys.exit('لا توجد عناوين مناسبة')
    json.dump({'source': 'صحيفة الوطن', 'items': items}, open(sys.argv[1], 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
