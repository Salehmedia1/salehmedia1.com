"""يبني صفحات الموقع. التشغيل من مجلد الموقع: python3 tools/build.py
مقال جديد: ملف content/اسم-بالانجليزي.md أوله: العنوان، ثم التاريخ 2026-12-27، ثم الملخص، ثم سطر فارغ ثم الفقرات."""
import glob, html, os
from datetime import date
MONTHS="يناير فبراير مارس أبريل مايو يونيو يوليو أغسطس سبتمبر أكتوبر نوفمبر ديسمبر".split()
def day(s):
    y,m,d=map(int,s.split('-')); return f'{d} {MONTHS[m-1]} {y}'
e=html.escape; j=''.join
NAME,ROLE="صالح أحمد الشيخ","أخصائي اتصال وإعلام"
BIO="أخصائي اتصال وإعلام بخبرة صحفية وإدارية، في التحرير الصحفي والرصد والتحليل الإعلامي."
W="https://www.alwatan.com.sa/"
ARCH=W+"author/%D8%B5%D8%A7%D9%84%D8%AD-%D8%A7%D9%84%D8%B4%D9%8A%D8%AE"
LEAD=(207429,"2013-11-29",'"مخالفون" يحتلون مبنى أمام إدارة "وافدي المدينة"',"عمالة مخالفة لأنظمة الإقامة والعمل سكنت مبنى لم يكتمل أمام إدارة الوافدين في المدينة المنورة، تطالب بترحيلها، والجوازات تؤكد أن إجراءاتها مستمرة كل يوم.")
WORKS={
"محليات":[LEAD[:3],(278043,"2015-10-26","تعاميم مسؤول تشل 6 بلديات"),(238090,"2014-09-10",'"إمارة المدينة" تتواصل مع المواطنين عبر "وجيز"'),(279868,"2015-11-11","السكري يهدد 25% من المواطنين"),(282805,"2015-12-06","ضبط شاحنة تحمل 20 طنا من الحطب بينبع"),(276792,"2015-10-15","تكريم 8 آلاف كشاف خدموا الحجاج")],
"اقتصاد":[(282060,"2015-11-30","التخفيضات الوهمية تطال التجارة الإلكترونية"),(279409,"2015-11-06","ارتفاع أسعار الملابس الشتوية في المدينة المنورة"),(276275,"2015-10-10","ارتفاع مبيعات المجوهرات في المدينة المنورة 50%"),(279033,"2015-11-04","تراجع أسعار إطارات المركبات 25%"),(278914,"2015-11-03","انخفاض الحرارة يشعل الحطب في المواقع الإلكترونية")],
"ثقافة":[(277724,"2015-10-22","ناقد يثير الجدل بنفيه ثوابت الشعر الجاهلي"),(277887,"2015-10-24","فيلم سعودي: اكتشفنا أميركا قبل كولمبس"),(236966,"2014-09-01",'إحياء سيرة المؤرخ "الرحيلي" بـ"أدبي المدينة"'),(283877,"2015-12-16","الشنطي: الجامعات فشلت في التقاط مشروع التعريب"),(273735,"2015-09-14","الشنطي: الرواية ثلاثة أرباع الأدب")]}
JOBS=[("أخصائي تفتيش إلكتروني","إمداد (علم)، مشروع الهيئة العامة للعقار","2024 حتى الآن",[]),
("أخصائي دعم أعمال","إمداد (علم)، مشروع أمانة منطقة الرياض، وقبله مشروع هيّاك في المطار","2017 – 2024",["إعداد تقارير دورية للرصد الإعلامي وتحليل المحتوى.","استقبال البلاغات وشكاوى المستفيدين وتحليلها.","دعم الاتصال المؤسسي والتنسيق مع الجهات ذات العلاقة."]),
("أخصائي إعلامي","جمعية مكنون","2017",["إعداد الأخبار والتقارير وصياغة البيانات الصحفية.","تنظيم المؤتمرات والاجتماعات والتنسيق مع الشركاء الإعلاميين.","مراجعة المحتوى قبل النشر."]),
("متدرب إعلامي","شركة المياه الوطنية","2016",["رصد الأخبار وتحليلها، وإعداد مسودات الردود الصحفية.","المساهمة في الحملات الإعلامية."]),
("متعاون إعلامي","قناة العربية","2015",["المشاركة في التغطيات الميدانية والأخبار العاجلة.","إجراء مقابلات تلفزيونية وتوثيق المحتوى المرئي."]),
("محرر صحفي","صحيفة الوطن السعودية","2011 – 2015",["تحرير الأخبار والتقارير والتحقيقات.","تغطية الفعاليات والمؤتمرات وإجراء المقابلات."])]
SKILLS=["كتابة الأخبار والبيانات الصحفية","الرصد والتحليل الإعلامي","التنسيق الإعلامي","إدارة المحتوى الرقمي","الاتصال المؤسسي","تنظيم الفعاليات والمؤتمرات","الحملات الإعلامية"]
COURSES=["شهادة التسجيل المهني للإعلاميين","قواعد الكتابة السليمة للمحرر الصحفي، جامعة طيبة","التميز في خدمة المستفيدين، مركز مصادر التعلم"]
svg=lambda p:f'<svg viewBox="0 0 24 24" width="21" height="21" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{p}</svg>'
CONTACT=[("tel:+966544490544","الجوال","0544490544",'<path d="M5 4h4l2 5-2.5 1.5a11 11 0 0 0 5 5L15 13l5 2v4a2 2 0 0 1-2 2A16 16 0 0 1 3 6a2 2 0 0 1 2-2z"/>'),
("mailto:salehmedia1@gmail.com","البريد الإلكتروني","salehmedia1@gmail.com",'<rect x="3" y="5" width="18" height="14" rx="2"/><path d="m3.5 7 8.5 6 8.5-6"/>'),
("https://x.com/Salehmedia1","منصة إكس","@Salehmedia1",'<path d="M4 4h4.2L20 20h-4.2z"/><path d="M4.5 20l6.3-6.8M13.2 10.8 19.5 4"/>'),
("https://www.linkedin.com/in/saleh-alshaikh1","لينكدإن","saleh-alshaikh1",'<path stroke-width="2" d="M6 10v9M6 5.5v.1M11 19v-9M11 14a3.5 3.5 0 0 1 7 0v5"/>')]
ICONS='<div class="social">'+j(f'<a href="{u}" aria-label="{n}">{svg(p)}</a>' for u,n,_,p in CONTACT)+'</div>'
NAV=[("index.html","الرئيسية"),("works.html","الأعمال"),("articles.html","المقالات والتقارير"),("about.html","نبذة عني"),("contact.html","التواصل")]
def page(path,title,body,desc,root=''):
    home=path=='index.html'; url="https://salehmedia1.com/"+('' if home else path)
    t=f'{NAME} | {ROLE}' if home else f'{title} | {NAME}'
    nav=j(f'<a href="{root+f if f!="index.html" else (root or "./")}"{" aria-current=page" if f==path else ""}>{n}</a>' for f,n in NAV)
    head='' if home else f'<h1 class="title">{e(title)}</h1>'
    hero,body=body if isinstance(body,tuple) else ('',body)
    open(path,'w',encoding='utf-8').write(f'''<!DOCTYPE html>
<html lang="ar" dir="rtl">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(t)}</title>
<meta name="description" content="{e(desc)}">
<link rel="canonical" href="{url}">
<meta property="og:title" content="{e(t)}">
<meta property="og:description" content="{e(desc)}">
<meta property="og:url" content="{url}">
<link rel="icon" href="{root}favicon.svg" type="image/svg+xml">
<link rel="preload" href="{root}fonts/arabic.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="{root}style.css">
</head>
<body>
<div class="sheet">
<header><div class="wrap bar"><a class="name" href="{root or './'}"><b>صالح أحمد</b> <i>الشيخ</i><small>{ROLE}</small></a><nav aria-label="صفحات الموقع">{nav}</nav></div></header>
{hero}<main class="wrap">
{head}{body}
</main>
<footer><div class="wrap"><span>{NAME}، الرياض</span>{ICONS}</div></footer>
</div>
</body>
</html>
''')
item=lambda w,tag='h3':f'<article><{tag}><a href="{W}article/{w[0]}">{e(w[2])}</a></{tag}><small>{day(w[1])}</small></article>'
posts=[]
for f in glob.glob('content/*.md'):
    if os.path.basename(f).startswith('_'): continue
    head,_,text=open(f,encoding='utf-8').read().strip().partition('\n\n')
    t,d,s=[x.strip() for x in head.split('\n')]
    posts.append((d,os.path.basename(f)[:-3],t,s,text))
posts.sort(reverse=True)
for d,slug,t,s,text in posts:
    page(f'articles/{slug}.html',t,f'<div class="read"><small>{day(d)}</small><p class="deck">{e(s)}</p>'+j(f'<p>{e(p)}</p>' for p in text.split('\n\n'))+'</div>',s,'../')
plist=lambda P:j(f'<article><h3><a href="articles/{g}.html">{e(t)}</a></h3><small>{day(d)}</small><p>{e(s)}</p></article>' for d,g,t,s,_ in P)
photo=f'<img class="portrait" src="photo.jpg" alt="صورة {NAME}">' if os.path.exists('photo.jpg') else ''
TV=[("قناة العربية","UCahpxixMCwoANAftn6IxkTg"),("قناة الإخبارية","UCV01ajGl6nt09h40iDoHDNg")]
live='<section class="live"><h2>بث مباشر</h2>'+j(f'<div class="tv"><button type="button" data-ch="{c}"><span aria-hidden="true">&#9654;</span> {n}</button></div>' for n,c in TV)+'<div class="radio"><b>إذاعة مونت كارلو الدولية</b><audio controls preload="none" src="https://montecarlodoualiya128k.ice.infomaniak.ch/mc-doualiya.mp3"></audio></div></section><script src="live.js"></script>'
CLIPS=[("extra",'"التجارة" تغلق "إكسترا المدينة" وحملتها تعزز ثقة المستهلك'),("carwash","تضاعف أسعار مغاسل السيارات"),("aramco","أرامكو تخمد حريقا برأس تنورة والنفط يخسر دولارا")]
clips='<section class="clips"><h2>قصاصات من العدد الورقي</h2><div class="three">'+j(f'<a href="img/{i}.jpg"><img src="img/{i}.jpg" alt="{e(c)}، قصاصة من صحيفة الوطن" loading="lazy"><b>{e(c)}</b></a>' for i,c in CLIPS)+'</div></section>'
latest=f'<section><h2>جديد المقالات</h2><div class="three">{plist(posts[:3])}</div></section>' if posts else ''
cols=j(f'<section><h2>{k}</h2>{j(item(w) for w in [x for x in v if x[0]!=LEAD[0]][:3])}</section>' for k,v in WORKS.items())
hot=BIO.replace('التحرير الصحفي','<a href="works.html">التحرير الصحفي</a>').replace('الرصد والتحليل الإعلامي','<a href="about.html">الرصد والتحليل الإعلامي</a>')
tick='<section class="ticker" aria-label="آخر الأخبار من سبق" hidden><div class="wrap"><b>آخر الأخبار</b><div class="run"><ul></ul></div><button type="button" aria-label="إيقاف الشريط">❚❚</button></div></section><script src="ticker.js"></script>'
hero=tick+f'''<div class="hero"><div class="wrap"><div class="who"><h1>صالح الشيخ</h1><p class="say">{hot}</p>{ICONS}<a class="next" href="about.html">نبذة عني</a></div><img class="face" src="img/hero.jpg" alt="صورة {NAME}" width="1080" height="1080"></div></div>
'''
card=lambda s,w:f'<article class="card"><span>{s}</span><h3><a href="{W}article/{w[0]}">{e(w[2])}</a></h3><small>صحيفة الوطن، {day(w[1])}</small></article>'
cards=j(card(k,w) for r in range(2) for k,v in WORKS.items() for w in [v[r]])
page('index.html',NAME,(hero,f'''<div class="front"><div>{latest}<section><h2>أعمال مختارة</h2><div class="cards">{cards}</div><a class="btn" href="works.html">كل الأعمال</a></section></div><aside>{live}<section class="tweets"><h2>آخر تغريداتي</h2><div class="feed" hidden></div><p>تابع جديد ما أكتبه على إكس.</p><a class="btn" href="https://x.com/Salehmedia1">@Salehmedia1</a></section><script src="tweets.js"></script></aside></div>
{clips}<script src="intro.js"></script>'''),f'الموقع الشخصي لـ{NAME}، {ROLE} في الرياض: أعمال صحفية ومقالات وخبرات.')
page('works.html','الأعمال',f'<p class="deck">مختارات مما نُشر لي في صحيفة الوطن بين 2013 و2015.</p><div class="columns">{j(f"<section><h2>{k}</h2>{j(item(w) for w in v)}</section>" for k,v in WORKS.items())}</div><a class="btn" href="{ARCH}">الأرشيف الكامل في صحيفة الوطن: 233 مادة</a>',f'مختارات من أعمال {NAME} الصحفية.')
page('articles.html','المقالات والتقارير',f'<div class="list">{plist(posts)}</div>' if posts else f'<p class="deck">هنا أنشر مقالاتي وتقاريري الجديدة. وحتى يصدر أولها، تجد ما كتبته سابقًا في <a href="works.html">صفحة الأعمال</a>.</p>',f'مقالات وتقارير {NAME}.')
STORY=["بدأت محررًا في صحيفة الوطن عام 2011، ونُشرت لي فيها 233 مادة بين خبر وتقرير، في المحليات والاقتصاد والثقافة. وفي 2015 تعاونت مع قناة العربية في التغطيات الميدانية والمقابلات التلفزيونية.",
"ثم انتقلت من الصحافة إلى الاتصال المؤسسي: تدربت في إعلام شركة المياه الوطنية، وعملت أخصائيًا إعلاميًا في جمعية مكنون، أكتب بياناتها الصحفية وأنسّق مع شركائها الإعلاميين.",
"ومنذ 2017 أعمل في إمداد (علم) على مشاريع حكومية: هيّاك في المطار، ثم أمانة منطقة الرياض، واليوم الهيئة العامة للعقار."]
page('about.html','نبذة عني',f'''<div class="about"><div><p class="deck">{BIO}</p>{j(f"<p>{x}</p>" for x in STORY)}</div>{photo}</div>
<section><h2>الخبرات</h2><ol class="jobs">{j(f'<li><div><h3>{t}</h3><p>{o}</p><small>{y}</small></div>{"<ul>"+j(f"<li>{b}</li>" for b in B)+"</ul>" if B else ""}</li>' for t,o,y,B in JOBS)}</ol></section>
<div class="columns"><section><h2>المؤهل العلمي</h2><p>بكالوريوس اتصال وإعلام، جامعة طيبة. المعدل 4.25 من 5.</p></section><section><h2>المهارات</h2><ul class="lines">{j(f"<li>{s}</li>" for s in SKILLS)}</ul></section><section><h2>الدورات والشهادات</h2><ul class="lines">{j(f"<li>{s}</li>" for s in COURSES)}</ul></section></div>
<a class="btn" href="contact.html">تواصل معي</a>''',f'نبذة عن {NAME}: مسيرته وخبراته ومؤهلاته في الاتصال والإعلام.')
page('contact.html','التواصل',f'<div class="contact">{j(f"""<a href="{u}">{svg(p)}<span><small>{n}</small><b dir="ltr">{v}</b></span></a>""" for u,n,v,p in CONTACT)}</div>',f'طرق التواصل مع {NAME}.')
