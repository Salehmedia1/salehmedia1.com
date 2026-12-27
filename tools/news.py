"""يجلب آخر عناوين سبق من خلاصتها الرسمية (الشروط: https://sabq.org/rss) ويحفظ العنوان والرابط فقط"""
import json, sys, urllib.request
FEED = 'https://sabq.org/api/rss/articles.json?limit=20'

def pick(feed):
    return [{'t': i['title'].strip(), 'u': i['url']} for i in feed['items'] if i.get('title') and i.get('url', '').startswith('https://sabq.org/')]

if __name__ == '__main__':
    q = urllib.request.Request(FEED, headers={'User-Agent': 'salehmedia1.com headline ticker'})
    items = pick(json.load(urllib.request.urlopen(q, timeout=30)))
    if not items: sys.exit('لا توجد عناوين')
    json.dump({'source': 'سبق', 'items': items}, open(sys.argv[1], 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
