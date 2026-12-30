"""يبني صفحات الموقع. التشغيل من مجلد الموقع: python3 tools/build.py
مقال جديد: ملف content/اسم-بالانجليزي.md أوله: العنوان، ثم التاريخ 2026-12-27، ثم الملخص، ثم سطر فارغ ثم الفقرات."""
import glob, hashlib, html, json, os, re
from datetime import date
from urllib.parse import quote
MONTHS="يناير فبراير مارس أبريل مايو يونيو يوليو أغسطس سبتمبر أكتوبر نوفمبر ديسمبر".split()
def day(s):
    y,m,d=map(int,s.split('-')); return f'{d} {MONTHS[m-1]} {y}'
e=html.escape; j=''.join
NAME,ROLE="صالح أحمد الشيخ","أخصائي اتصال وإعلام"
BIO="أخصائي اتصال وإعلام بخبرة صحفية وإدارية، في التحرير الصحفي والرصد والتحليل الإعلامي."
W="https://www.alwatan.com.sa/"
ARCH=W+"author/%D8%B5%D8%A7%D9%84%D8%AD-%D8%A7%D9%84%D8%B4%D9%8A%D8%AE"
# الأهم أولًا في كل قسم. ما في TOP يظهر في الرئيسية
WORKS={
"سياسة وشأن عام":[(259273,"2015-04-18","الفشل يدفع طهران لاختلاق الإشاعات"),(250929,"2015-01-23","حرم المدينة المنورة ومساجدها تبكي عبدالله.. والمنابر تلهج بالدعاء"),(241786,"2014-10-22",'"أكاديميون": لنقف في وجه "المتربصين" بوطننا'),(280368,"2015-11-15","مدن العالم تتضامن مع باريس"),(207286,"2013-11-28","المفتي: احذروا القنوات الإعلامية المغرضة"),(207038,"2013-11-25",'السديس: حزم الجهات الأمنية وراء نجاح "الحج"')],
"قضايا وأحداث":[(216066,"2014-02-08",'حريق المدينة.. وفيات وإصابات بـ"العشرات" في حادثة "إشراق"'),(244952,"2014-11-24",'الشقاوي: 1700 مهندس بـ"شهادات مزورة" وسنكشف الأسماء قريبا'),(217074,"2014-02-17","المدينة المنورة.. حادث يصرع 10 معتمرين ويصيب 29"),(207429,"2013-11-29",'"مخالفون" يحتلون مبنى أمام إدارة "وافدي المدينة"'),(278043,"2015-10-26","تعاميم مسؤول تشل 6 بلديات")],
"اقتصاد":[(256962,"2015-03-28","أرامكو تخمد حريقا برأس تنورة والنفط يخسر دولارا"),(244797,"2014-11-23",'"التجارة" تغلق "إكسترا المدينة" وحملتها تعزز ثقة المستهلك'),(216560,"2014-02-13",'صالح كامل لـ"الوطن": إطلاق "صنع في المدينة".. قريبا'),(259861,"2015-04-23","ارتفاع أسعار تأمين المركبات 100%"),(282060,"2015-11-30","التخفيضات الوهمية تطال التجارة الإلكترونية")],
"ثقافة":[(219500,"2014-03-10",'باحث يتهم "أمانة المدينة" بإزالة أجزاء من جبل الرماة'),(226974,"2014-05-21",'"القيف".. أحدث حرف في "العربية"'),(277724,"2015-10-22","ناقد يثير الجدل بنفيه ثوابت الشعر الجاهلي"),(277887,"2015-10-24","فيلم سعودي: اكتشفنا أميركا قبل كولمبس"),(283877,"2015-12-16","الشنطي: الجامعات فشلت في التقاط مشروع التعريب")]}
POL,CASES=list(WORKS)[:2]
# أبرز الأعمال في الرئيسية بالترتيب: من WORKS برقم الخبر، وMORE لما ليس فيها
MORE=[("سياسة وشأن عام",w) for w in [(226952,"2014-05-21",'"أمير المدينة": مليارات التعليم تدفعنا لمنافسة العالم'),(226193,"2014-05-14",'فيصل بن سلمان للشباب: أنتم "الثروة الحقيقية"'),(199958,"2013-09-27",'فيصل بن سلمان يدشن معرض "بنيان"'),(200455,"2013-09-30",'انطلاق العمل بـ"محكمة الاستئناف" في "طيبة"')]]
TOP=[x for i in (226952,207038,199958,216560,226193,200455) for x in [(k,w) for k,v in WORKS.items() for w in v]+MORE if x[1][0]==i]
# قصاصة الخبر إن وجدت، والصور المصغرة في img/t برقم الخبر
CLIP={259273:"tehran",280368:"paris",216066:"fire",256962:"aramco",244797:"extra"}
# آخر التغريدات: الأحدث أولًا
TWEETS=[("2136158261821034657","2026-12-24","السجل العقاري يقدّم حلولًا مبتكرة ترتقي بتجربة قطاع الأعمال العقارية. #سجل_عقارك_الآن"),
("2136158078303375635","2026-12-24","تذكير مهم من السجل العقاري: مراجعة تفاصيل الطلب والتحقق من صحة البيانات قبل التقديم يختصر الوقت ويجعل التجربة أوضح. #سجل_عقارك_الآن"),
("2136157879887700229","2026-12-24","تكامل المكاتب الهندسية المخوّلة في اعتماد طلبات فرز الوحدات العقارية يرفع جودة المخرجات ويعزز حوكمة الإجراءات. #فرز_الوحدات_العقارية")]
# الخبرات والمهارات والدورات مطابقة لملف السيرة Saleh-Alshaikh-CV.docx: أي تعديل هنا يلزمه تعديل هناك
JOBS=[([("أخصائي رصد وتفتيش إلكتروني","إمداد (علم)، مشروع الهيئة العامة للعقار","2024 حتى الآن")],["رصد يومي لمحتوى الإعلانات العقارية عبر المنصات الرقمية ووسائل التواصل الاجتماعي.","تحليل المحتوى المنشور ومطابقته مع أنظمة الإعلان وضوابط الهيئة.","إعداد تقارير رصد يومية توثّق المخالفات وترفع لأصحاب القرار."]),
([("أخصائي دعم أعمال","إمداد (علم)","2017 – 2024")],["التواصل والتنسيق مع الإدارات والجهات المختصة.","إعداد التقارير والإحصائيات الدورية ورفعها للإدارة.","متابعة ملاحظات المستفيدين والرد على استفساراتهم."]),
([("أخصائي إعلامي","جمعية مكنون","2017")],["إعداد الأخبار والتقارير الإعلامية بما يتوافق مع سياسات النشر.","رصد ومراجعة المحتوى الإعلامي قبل النشر.","تنظيم المؤتمرات والاجتماعات الإعلامية والتنسيق مع الجهات المشتركة.","صياغة البيانات الإعلامية الرسمية.","تنفيذ أعمال العلاقات العامة والتواصل مع شركاء الجمعية والجهات الإعلامية."]),
([("متدرب إعلامي","شركة المياه الوطنية","2016")],["جمع وتحليل الأخبار المنشورة في وسائل الإعلام.","إعداد الردود الصحفية.","توثيق المواد الإعلامية.","إعداد الحملات الإعلامية."]),
([("متعاون إعلامي","قناة العربية","2015")],["المشاركة في التغطيات الميدانية والإعلامية.","إجراء المقابلات التلفزيونية وتوثيق المحتوى المرئي."]),
([("محرر صحفي","صحيفة الوطن السعودية","2011 – 2015")],["تحرير الأخبار والتقارير والتحقيقات.","التصوير الصحفي وإعداد المواد المرافقة للتقارير.","إجراء اللقاءات والمقابلات الصحفية.","التغطيات الميدانية للأحداث والمؤتمرات."])]
SKILLS=["تحرير وصياغة الأخبار والتقارير","كتابة البيانات الصحفية","رصد وتحليل المحتوى","الاتصال المؤسسي","التنسيق الإعلامي","إدارة المحتوى الرقمي","تنظيم الفعاليات والمؤتمرات","الحملات الإعلامية","العمل الجماعي","Microsoft Office"]
COURSES=["شهادة التسجيل المهني للإعلاميين","قواعد الكتابة السليمة للمحرر الصحفي، جامعة طيبة","التميز في خدمة المستفيدين، مركز مصادر التعلم"]
svg=lambda p:f'<svg viewBox="0 0 24 24" width="21" height="21" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{p}</svg>'
CONTACT=[("tel:+966544490544","الجوال","0544490544",'<path d="M5 4h4l2 5-2.5 1.5a11 11 0 0 0 5 5L15 13l5 2v4a2 2 0 0 1-2 2A16 16 0 0 1 3 6a2 2 0 0 1 2-2z"/>'),
("mailto:salehmedia1@gmail.com","البريد الإلكتروني","salehmedia1@gmail.com",'<rect x="3" y="5" width="18" height="14" rx="2"/><path d="m3.5 7 8.5 6 8.5-6"/>'),
("https://x.com/Salehmedia1","منصة إكس","@Salehmedia1",'<path d="M4 4h4.2L20 20h-4.2z"/><path d="M4.5 20l6.3-6.8M13.2 10.8 19.5 4"/>'),
("https://www.linkedin.com/in/saleh-alshaikh1","لينكدإن","saleh-alshaikh1",'<path stroke-width="2" d="M6 10v9M6 5.5v.1M11 19v-9M11 14a3.5 3.5 0 0 1 7 0v5"/>')]
WA='<path d="M4 20l1.2-4.1A8 8 0 1 1 8.2 19z"/><path d="M9 8.6c-.3 3.4 3 6.700 6.400 6.400l.8-1.700-2.100-1.200-1 .9a4.500 4.500 0 0 1-2.100-2.100l.9-1-1.200-2.100z"/>'
WHATS=("https://wa.me/966544490544","واتساب","0544490544",WA)  # في صفحة التواصل فقط
ICONS='<div class="social">'+j(f'<a href="{u}" aria-label="{n}">{svg(p)}</a>' for u,n,_,p in CONTACT)+'</div>'
NAV=[("index.html","الرئيسية"),("works.html","الأعمال"),("articles.html","المقالات والتقارير"),("papers.html","الصحف الورقية"),("photos.html","كاميرا صالح"),("about.html","نبذة عني"),("contact.html","التواصل")]
# رموز متحركة جنب العناوين
CAM='<span class="cam" aria-hidden="true">📸</span>'
NEWS='<span class="news" aria-hidden="true">📰<i></i><i></i><i></i></span>'
GAL='<link rel="stylesheet" href="photoswipe/photoswipe.css"><script type="module" src="gallery.js"></script>'
# عدّاد الزوار GoatCounter: يكتب هنا رمز الحساب، وإن كان فارغًا لا يضاف شيء للصفحات
GOAT="salehmedia1"
# روابط ذات صلة: في الفوتر الأسود أسفل كل الصفحات
USEFUL=[("وزارة الإعلام","https://media.gov.sa/"),("وكالة الأنباء السعودية (واس)","https://www.spa.gov.sa/"),("التواصل الحكومي","https://x.com/CGCSaudi"),("هيئة الصحفيين السعوديين","https://sju.org.sa/")]
LINKS='<nav class="rel" aria-label="روابط ذات صلة"><b>روابط ذات صلة</b><div>'+j(f'<a href="{u}" target="_blank" rel="noopener">{n}</a>' for n,u in USEFUL)+'</div></nav>'
SHARE=f'https://salehmedia1.com/share.jpg?v={hashlib.md5(open("share.jpg","rb").read()).hexdigest()[:8]}'
# أسماء مختصرة تظهر في القائمة المصغّرة على الجوال فقط
SHORT={"المقالات والتقارير":"المقالات","الصحف الورقية":"الصحف","كاميرا صالح":"الكاميرا","نبذة عني":"النبذة","إعلاميين سعوديين":"الإعلاميين"}
# تعريف صاحب الموقع لمحركات البحث (لا يظهر للزائر)
WHO='<script type="application/ld+json">'+json.dumps({"@context":"https://schema.org","@graph":[{"@type":"WebSite","@id":"https://salehmedia1.com/#site","url":"https://salehmedia1.com/","name":NAME,"alternateName":"صالح الشيخ","inLanguage":"ar"},{"@type":"Person","@id":"https://salehmedia1.com/#saleh","name":NAME,"alternateName":["صالح الشيخ","Saleh Alshaikh"],"url":"https://salehmedia1.com/","image":"https://salehmedia1.com/img/hero.jpg","jobTitle":ROLE,"sameAs":[c[0] for c in CONTACT if c[0].startswith("https://")]}]},ensure_ascii=False)+'</script>\n'
PAGES=[]
# زر المشاركة تحت كل مقال
def share(t,u):
    wa=svg(WA)
    x=svg(next(c[3] for c in CONTACT if c[1]=="منصة إكس"))
    link=svg('<path d="M10 14a4 4 0 0 0 5.700 0l3.100-3.100a4 4 0 0 0-5.700-5.700L12 6.300"/><path d="M14 10a4 4 0 0 0-5.700 0l-3.100 3.100a4 4 0 0 0 5.700 5.700l1.100-1.100"/>')
    ok=svg('<path d="M5 12.500l4.500 4.500L19 7.500"/>')
    return f'<div class="share"><span role="status">مشاركة</span><a aria-label="مشاركة عبر واتساب" href="https://wa.me/?text={quote(t+chr(10)+u)}" target="_blank" rel="noopener">{wa}</a><a aria-label="مشاركة عبر إكس" href="https://x.com/intent/post?text={quote(t)}&amp;url={quote(u,safe="")}" target="_blank" rel="noopener">{x}</a><button type="button" data-url="{u}" aria-label="نسخ الرابط">{link}{ok}</button></div><script src="../copy.js"></script>'
def page(path,title,body,desc,root='',img=''):
    PAGES.append(path); home=path=='index.html'; url="https://salehmedia1.com/"+('' if home else path)
    t=f'{NAME} | {ROLE}' if home else f'{title} | {NAME}'
    nav=j(f'<a href="{root+f if f!="index.html" else (root or "./")}"{" aria-current=page" if f==path else ""}>{f'<span>{n}</span><i aria-hidden="true">{SHORT[n]}</i>' if n in SHORT else n}</a>' for f,n in NAV)
    head='' if home else f'<h1 class="title">{e(title)}{dict([("photos.html",CAM),("clips.html",NEWS)]).get(path,"")}</h1>'
    hero,body=body if isinstance(body,tuple) else ('',body)
    out=f'''<!DOCTYPE html>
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
<meta property="og:type" content="website">
{f'<meta property="og:image" content="https://salehmedia1.com/{img}">' if img else f'<meta property="og:image" content="{SHARE}">{chr(10)}<meta property="og:image:width" content="1200">{chr(10)}<meta property="og:image:height" content="630">{chr(10)}<meta property="og:image:alt" content="{NAME}، {ROLE}">'}
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="{root}favicon.png" type="image/png" sizes="192x192">
<link rel="icon" href="{root}favicon.svg" type="image/svg+xml">
{'<meta name="google-site-verification" content="gGu4VLebb7an8XRslXQ1RE2uL5oBTSvKbnqN37LP4EM">'+chr(10)+WHO if home else ""}<link rel="preload" href="{root}fonts/arabic.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="{root}style.css">
</head>
<body>
<div class="sheet">
<header><div class="wrap bar"><a class="name" href="{root or './'}"><b>صالح أحمد</b> <i>الشيخ</i><small>{ROLE}</small></a><nav aria-label="صفحات الموقع">{nav}</nav><a class="cv" href="{root}Saleh-Alshaikh-CV.pdf" download="السيرة الذاتية - صالح الشيخ.pdf"><span><b>السيرة الذاتية</b><b aria-hidden="true">تم التحميل</b></span><i aria-hidden="true"><svg viewBox="0 0 24 24" width="22" height="22" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"><g class="arrow"><path d="M12 3v11M7.5 10l4.5 4.5L16.5 10"/></g><path class="tray" d="M4 16v4h16v-4"/><path class="tick" d="M5 12.5l4.5 4.5L19 7.5"/></svg></i></a></div></header>
{hero}<main class="wrap">
{head}{body}
</main>
<footer><div class="wrap">{LINKS}<div class="end"><span>جميع الحقوق محفوظة، صالح الشيخ 2026</span>{ICONS}</div></div></footer>
</div>
<script src="{root}reveal.js"></script>{f'<script data-goatcounter="https://{GOAT}.goatcounter.com/count" async src="https://gc.zgo.at/count.js"></script>' if GOAT else ''}
</body>
</html>
'''
    # رقم نسخة لكل ملف حتى يصل التحديث للزائر فورًا
    out=re.sub(r'(href|src)="((?:\.\./)?)([\w-]+\.(?:css|js))"',lambda m:f'{m[1]}="{m[2]}{m[3]}?v={hashlib.md5(open(m[3],"rb").read()).hexdigest()[:8]}"',out)
    # إكس ولينكدإن في نافذة جديدة
    out=re.sub(r'(<a [^>]*href="https://(?:x\.com|www\.linkedin\.com|wa\.me)/[^"]*")(?![^>]*target=)',r'\1 target="_blank" rel="noopener"',out)
    open(path,'w',encoding='utf-8').write(out)
item=lambda w:f'<article class="row"><div><h3><a href="{W}article/{w[0]}">{e(w[2])}</a></h3><small>{day(w[1])}</small></div>{pic(w)}</article>'
posts=[]
for f in glob.glob('content/*.md'):
    if os.path.basename(f).startswith('_'): continue
    head,_,text=open(f,encoding='utf-8').read().strip().partition('\n\n')
    t,d,s=[x.strip() for x in head.split('\n')]
    posts.append((d,os.path.basename(f)[:-3],t,s,text))
posts.sort(reverse=True)
# صورة المقال اختيارية: img/a/اسم-المقال.jpg
apic=lambda g:f'img/a/{g}.jpg' if os.path.exists(f'img/a/{g}.jpg') else ''
os.makedirs('articles',exist_ok=True)
for d,slug,t,s,text in posts:
    page(f'articles/{slug}.html',t,f'<div class="read"><small>{day(d)}</small><p class="deck">{e(s)}</p>{f'<img class="lead" src="../{apic(slug)}" alt="{e(t)}">' if apic(slug) else ''}'+j(f'<p>{e(p)}</p>' for p in text.split('\n\n'))+share(t,f'https://salehmedia1.com/articles/{slug}.html')+'</div>',s,'../',apic(slug))
plist=lambda P:j(f'<article>{f"<a href=\"articles/{g}.html\" tabindex=\"-1\" aria-hidden=\"true\"><img class=\"thumb\" src=\"{apic(g)}\" alt=\"\" loading=\"lazy\"></a>" if apic(g) else ""}<h3><a href="articles/{g}.html">{e(t)}</a></h3><small>{day(d)}</small><p>{e(s)}</p></article>' for d,g,t,s,_ in P)
photo=f'<img class="portrait" src="photo.jpg" alt="صورة {NAME}">' if os.path.exists('photo.jpg') else ''
TV=[("قناة العربية","UCahpxixMCwoANAftn6IxkTg"),("قناة الإخبارية","UCV01ajGl6nt09h40iDoHDNg")]
# كل بث يفتح في نافذة جديدة
LIVE=[(n,f'https://www.youtube.com/channel/{c}/live') for n,c in TV]+[("إذاعة الرياض","https://radioplus.sba.sa/live/2")]
live='<section class="live"><h2>بث مباشر</h2>'+j(f'<div class="tv"><a href="{u}" target="_blank" rel="noopener"><span aria-hidden="true">&#9654;</span> {n}</a></div>' for n,u in LIVE)+'</section>'
def size(i):
    d=open(f'img/{i}.jpg','rb').read(); k=2
    while d[k+1] not in (0xC0,0xC1,0xC2): k+=2+int.from_bytes(d[k+2:k+4],'big')
    return int.from_bytes(d[k+7:k+9],'big'),int.from_bytes(d[k+5:k+7],'big')
CLIPS=[("tehran","الفشل يدفع طهران لاختلاق الإشاعات"),("fire","فاجعة المدينة، تصوير: صالح الشيخ"),("paris","مدن العالم تتضامن مع باريس"),("safety","التقنية تواكب الهجمات بالتحقق من السلامة"),("doors","100 باب للمسجد النبوي.. تجسد فنون العمارة الإسلامية"),("aramco","أرامكو تخمد حريقا برأس تنورة والنفط يخسر دولارا"),("ibrad",'مساجد تطبق "الإبراد".. و"الإسلامية" تلوح بالعقوبات'),("vendors",'الاستعانة بـ"مراقبين موسميين" للحد من الباعة الجائلين في المدينة المنورة'),("qeef",'"القيف" يفجر خلافا لغويا في الجامعة الإسلامية'),("extra",'"التجارة" تغلق "إكسترا المدينة" وحملتها تعزز ثقة المستهلك'),("sites",'المواقع التاريخية تستقطب زائري "طيبة"'),("carwash","تضاعف أسعار مغاسل السيارات"),("tutors","معلمو الخصوصية يستنفرون والمدارس تواجههم بالتقوية"),
("dome","القبة الخضراء في المسجد النبوي، رصد وتصوير: صالح الشيخ"),("notes","مكتبات تتاجر بالملخصات.. والطلاب يتسابقون"),("front","استغلال.. المكتبات تتربح من بيع الملخصات للطلاب"),("aqeeq","مشاركون بملتقى العقيق يوصون بدراسة إرث الربيع"),("academics",'"أكاديميون": لنقف في وجه "المتربصين" بوطننا'),("season",'المدينة المنورة تستنفر لـ"الموسم الثاني"'),("health","85 متطوعا لتثقيف الحجاج صحيا"),("stones",'"الأحجار الكريمة" تجذب القادمين إلى المدينة المنورة'),("crash",'إصابة 9 حجاج بحادث في "طيبة"'),("cafes",'"المقاهي" تتحول لـ"غرف مذاكرة" قبل الاختبارات'),("bunyan",'فيصل بن سلمان يدشن معرض "بنيان"'),("poetry",'أمسية عن "طيبة" في "الجامعة الإسلامية"'),("guides",'برنامج إرشادي في "السياحة الثقافية"'),
("veggies",'ركود في "خضار طيبة" بعد الارتفاعات'),("miqat",'"ذو الحليفة".. تحفة معمارية تعانقها نوايا "حجاج الشام"'),("visitors","والمواقع التاريخية وجهة زوار مدينة الرسول"),("sleeper",'التحقيق مع مدير مدرسة "الطالب النائم"'),("appeal",'انطلاق العمل بـ"محكمة الاستئناف" في "طيبة"'),("simsim",'"افتح يا سمسم" يطل في يناير المقبل'),("rights","التجارة تواصل معارضها للتعريف بحقوق المستهلكين"),("engineers",'الشقاوي: 1700 مهندس بـ"شهادات مزورة" وسنكشف الأسماء قريبا'),("housing",'"الهندسية": المجتمع يرفض ثقافة البناء الاقتصادي'),("bodyclock",'ضبط "الساعة البيولوجية" للطلاب يؤرق الأسر'),("grains","تجار الحبوب يقطعون 1500 كلم لبيعها في المدينة المنورة"),("cleaners",'توقف عمال النظافة يكدس النفايات في "طيبة"'),("municipal",'"أمانة طيبة" تستعين بـ"البلديات" لمواجهة أزمة النظافة'),("airport",'هدايا المغادرين ترفع مبيعات "مطار المدينة" للضعف'),("begging","المدينة المنورة.. تسول الأطفال يضايق زوار المعالم التاريخية"),("school","أسعار الأدوات المدرسية تواصل الارتفاع واستياء من المستهلكين"),("yanbu","والبرد ينعش الواجهة البحرية في ينبع"),("column","إزالة مخالفة بمخالفة، مقال عن تحقيقي في صحيفة الوطن")]
# أول 6 قصاصات في الرئيسية، والكل في صفحة clips.html
cuts=lambda C,x='':f'<div class="photos wall{x}">'+j(f'<a href="img/{i}.jpg"{" class=wide" if size(i)[0]>size(i)[1]*1.25 else ""}><img src="img/{i}.jpg" alt="{e(c)}{"" if i=="column" else "، قصاصة من صحيفة الوطن"}" width="{size(i)[0]}" height="{size(i)[1]}" loading="lazy"><b>{e(c)}</b></a>' for i,c in C)+'</div>'
clips=f'<section class="camera"><h2><a href="clips.html">قصاصات من العدد الورقي{NEWS}</a></h2>{cuts(CLIPS[:6])}<div class="more"><a class="next" href="clips.html">المزيد</a></div></section>{GAL}'
# كاميرا صالح: الصور في img/p، والأحدث إضافة أولًا. أول 4 تظهر في الرئيسية والباقي في صفحة photos.html
PHOTOS=["8824","9214","5436","3056","8900","9226","7963","8048","9926","5682","9413","8898","2957","3267","9176"]
# نسخ مصغّرة للعرض في img/p/s تُولَّد تلقائيًا (تحتاج مكتبة Pillow)، والأصل يفتح عند الضغط
os.makedirs('img/p/s',exist_ok=True)
for i in PHOTOS:
    for w in (560,1120):
        if not os.path.exists(f'img/p/s/{i}-{w}.jpg'):
            from PIL import Image, ImageOps
            m=ImageOps.exif_transpose(Image.open(f'img/p/{i}.jpg')).convert('RGB'); m.resize((w,round(m.height*w/m.width)),Image.LANCZOS).save(f'img/p/s/{i}-{w}.jpg',quality=80,optimize=True,progressive=True)
shots=lambda P:'<div class="photos">'+j(f'<a href="img/p/{i}.jpg"><img src="img/p/s/{i}-560.jpg" srcset="img/p/s/{i}-560.jpg 560w, img/p/s/{i}-1120.jpg 1120w" sizes="(max-width:1180px) 48vw, 550px" alt="من تصوير {NAME}" width="{size("p/"+i)[0]}" height="{size("p/"+i)[1]}" loading="lazy"></a>' for i in P)+'</div>'
camera=f'<section class="camera"><h2><a href="photos.html">كاميرا صالح{CAM}</a></h2>{shots(PHOTOS[:4])}<div class="more"><a class="next" href="photos.html">المزيد</a></div></section>'
# مقالات تظهر في أبرز الأعمال بالرئيسية بدل جديد المقالات (صفحتها ورابطها كما هما)، وصورتها المربعة img/a/اسم-المقال-sq.jpg
FEATURED=['saudi-state-300-years']
feed=[x for x in posts if x[1] not in FEATURED]
latest=f'<section><h2><a href="articles.html">جديد المقالات</a></h2><div class="three">{plist(feed[:3])}</div></section>' if feed else ''
hot=BIO.replace('التحرير الصحفي','<a href="works.html">التحرير الصحفي</a>').replace('الرصد والتحليل الإعلامي','<a href="about.html">الرصد والتحليل الإعلامي</a>')
tick='<section class="ticker" aria-label="آخر الأخبار" hidden><div class="wrap"><b>آخر الأخبار</b><div class="run"><ul></ul></div><button type="button" aria-label="إيقاف الشريط">❚❚</button></div></section><script src="ticker.js"></script>'
now='<div class="now" hidden><div class="wrap"><b></b><span></span><span></span><time></time></div></div><script src="clock.js"></script>'
hero=now+tick+f'''<div class="hero"><div class="wrap"><div class="who"><h1>صالح الشيخ</h1><p class="say">{hot}</p>{ICONS}<a class="next" href="about.html">نبذة عني</a></div><img class="face" src="img/hero.jpg" alt="صورة {NAME}" width="1080" height="1080"></div></div>
'''
def pic(w):
    if not os.path.exists(f'img/t/{w[0]}.jpg'): return ''
    return f'<a class="pic" href="{W}article/{w[0]}" tabindex="-1" aria-hidden="true"><img src="img/t/{w[0]}.jpg?v={hashlib.md5(open(f"img/t/{w[0]}.jpg","rb").read()).hexdigest()[:6]}" alt="" width="400" height="400" loading="lazy"></a>'
CREDIT={226193:"واس"}  # مصدر الصورة إن لزم ذكره
def card(sec,w,date=True):
    tag=f'<span>{sec}</span>' if sec else ''
    n=len(w[2]); size='s1' if n<28 else 's2' if n<40 else 's3' if n<52 else 's4'  # العنوان القصير أكبر حتى يملأ نصفه
    return f'<article class="card {size}{"" if pic(w) else " solo"}"><div>{tag}<h3><a href="{W}article/{w[0]}">{e(w[2])}</a></h3><small>صحيفة الوطن{f"<time>{day(w[1])}</time>" if date else ""}{f"<em>الصورة: {CREDIT[w[0]]}</em>" if w[0] in CREDIT else ""}</small></div>{pic(w)}</article>'
def fcard(d,g,t):
    n=len(t); size='s1' if n<28 else 's2' if n<40 else 's3' if n<52 else 's4'
    sq=f'img/a/{g}-sq.jpg'
    img=f'<a class="pic" href="articles/{g}.html" tabindex="-1" aria-hidden="true"><img src="{sq}?v={hashlib.md5(open(sq,"rb").read()).hexdigest()[:6]}" alt="" width="400" height="400" loading="lazy"></a>' if os.path.exists(sq) else ''
    return f'<article class="card {size}{"" if img else " solo"}"><div><h3><a href="articles/{g}.html">{e(t)}</a></h3></div>{img}</article>'
cards=j(fcard(d,g,t) for d,g,t,s,_ in posts if g in FEATURED)+j(card(k,w,False) for k,w in TOP)  # الرئيسية بلا تواريخ
tweets=j(f'<li><a href="https://x.com/Salehmedia1/status/{i}">{e(t)}</a><small>{day(d).rsplit(" ",1)[0]}</small></li>' for i,d,t in TWEETS)
# إعلاميين سعوديين: (رمز بالإنجليزي، الاسم، الصفة، نبذة مختصرة للرئيسية، [فقرات التفاصيل]، [(السنة، المحطة)]، رابط حسابه أو "")، والصورة في img/m/الرمز.jpg
MEDIA=[
("aldossary","سلمان الدوسري","وزير الإعلام","وزير الإعلام، ورئيس تحرير الشرق الأوسط سابقًا.",
 ["صحفي سعودي تدرّج في صحف المجموعة السعودية للأبحاث والتسويق من محرر إلى رئيس تحرير، قبل تعيينه وزيرًا للإعلام. تخصصه الجامعي في الإدارة والاقتصاد."],
 [("1998","بدأ في صحيفة الاقتصادية."),("2004","مراسل صحيفة الشرق الأوسط في البحرين."),("2006","مسؤول التحرير في الإمارات."),("2009","مساعد رئيس تحرير الشرق الأوسط في لندن."),("2011","رئيس تحرير صحيفة الاقتصادية."),("2014 – 2016","رئيس تحرير صحيفة الشرق الأوسط."),("2021","عضو مجلس التحرير لقناتي العربية والحدث."),("2023","صدر أمر ملكي بتعيينه وزيرًا للإعلام.")],""),
("alahmari","عضوان الأحمري","رئيس تحرير إندبندنت عربية","رئيس تحرير إندبندنت عربية، ورئيس هيئة الصحفيين.",
 ["صحفي سعودي بدأ مراسلًا ومحررًا في صحيفة الوطن، ثم انتقل إلى الإعلام الرقمي وقيادة التحرير. درس في جامعة الملك سعود، ونال الماجستير في الوسائط الرقمية من جامعة نيويورك."],
 [("2003 – 2012","محرر ومراسل وكاتب في صحيفة الوطن."),("2012 – 2013","رئيس تحرير برنامج «الأسبوع في ساعة» على روتانا، وصحفي في صحيفة الحياة."),("2013 – 2018","رئيس القسم الرقمي في صحيفة الشرق الأوسط."),("2019","رئيس تحرير إندبندنت عربية منذ انطلاقتها."),("2020","يقدّم برنامجًا حواريًا على قناة الشرق."),("2024","رئيس مجلس إدارة هيئة الصحفيين السعوديين."),("2025","رئيس اتحاد غرب آسيا للصحفيين."),("2026","عضو اللجنة التنفيذية للاتحاد الدولي للصحفيين.")],""),
("alharthi","محمد الحارثي","رئيس المنتدى السعودي للإعلام","رئيس منتدى الإعلام، وهيئة الإذاعة والتلفزيون سابقًا.",
 ["صحفي سعودي بدأ مراسلًا في الشرق الأوسط وعرب نيوز، وقاد تحرير عدد من المطبوعات السعودية قبل رئاسته هيئة الإذاعة والتلفزيون. يحمل الماجستير في الصحافة الدولية من جامعة سيتي البريطانية."],
 [("1997","رئيس تحرير مجلة الرجل."),("2004","رئيس تحرير مجلتي سيدتي والجميلة."),("2013 – 2016","رئيس تحرير صحيفة عرب نيوز."),("2015","قدّم برنامج «بدون شك» على MBC."),("2019","رئيس المنتدى السعودي للإعلام."),("2020 – 2025","الرئيس التنفيذي لهيئة الإذاعة والتلفزيون."),("2021","انتُخب رئيسًا لاتحاد إذاعات الدول العربية.")],""),
("alrashed","عبدالرحمن الراشد","كاتب وإعلامي","كاتب في الشرق الأوسط، ومدير عام قناة العربية سابقًا.",
 ["كاتب وإعلامي سعودي من مواليد عام 1956، درس في الجامعة الأمريكية بواشنطن، وقاد تحرير «المجلة» و«الشرق الأوسط» قبل إدارته قناة العربية."],
 [("1980","مدير مكتب صحيفة الجزيرة في واشنطن."),("الثمانينيات","نائب رئيس تحرير «المجلة» في لندن، ثم رئيس تحريرها حتى 1998."),("1998 – 2003","رئيس تحرير صحيفة الشرق الأوسط."),("2004 – 2014","المدير العام لقناة العربية."),("2016","شخصية العام الإعلامية في جائزة الصحافة العربية بدبي.")],""),
("alshirian","داود الشريان","كاتب صحفي ومقدم برامج","كاتب صحفي، ومقدم برنامج «الثامنة» سابقًا.",
 ["صحفي وكاتب ومقدم برامج سعودي، وُلد في عنيزة عام 1954 ونشأ في الرياض، ودرس الإعلام في جامعة الملك سعود. تنقّل بين الصحافة الورقية والتلفزيون والإذاعة، وعُرف جماهيريًا ببرنامج «الثامنة»."],
 [("1976","بدأ في صحيفة الجزيرة، ثم أصبح مديرًا لتحرير مجلة اليمامة."),("1980","أول مراسل سعودي لوكالة أسوشيتد برس في المملكة."),("1987","رئيس تحرير مجلة الدعوة."),("1989","رئيس تحرير صحيفة «المسلمون» الدولية."),("1993","تولى تحرير صحيفة الحياة في السعودية."),("2004","قدّم برنامج «المقال» على تلفزيون دبي."),("2006","نائب المدير العام لقناة العربية، ومدير عام مجموعة MBC في السعودية."),("2009","رئيس تحرير موقع العربية نت."),("2012 – 2017","قدّم برنامج «الثامنة» على MBC."),("2017 – 2019","الرئيس التنفيذي لهيئة الإذاعة والتلفزيون.")],""),
("almalik","خالد المالك","رئيس تحرير صحيفة الجزيرة","رئيس تحرير صحيفة الجزيرة، وقادها على فترتين.",
 ["من أبرز رؤساء التحرير في الصحافة السعودية، وُلد في الرس بمنطقة القصيم عام 1943، وبدأ محررًا في الرياض واليمامة والجزيرة. ارتبط اسمه بصحيفة الجزيرة التي رأس تحريرها على فترتين."],
 [("1972","رئيس تحرير صحيفة الجزيرة لأول مرة، وتحولت في عهده من أسبوعية إلى يومية."),("1982","أشرف على إصدار صحيفة المسائية."),("1999","عاد رئيسًا لتحرير صحيفة الجزيرة."),("2016 – 2024","رئيس مجلس إدارة هيئة الصحفيين السعوديين."),("2022","شخصية العام الإعلامية في جائزة الإعلام العربي بدبي.")],""),
("aleidi","سليمان العيدي","مقدم برامج وكاتب صحفي","كاتب صحفي، ومن أبرز وجوه التلفزيون السعودي.",
 ["مقدم برامج وكاتب سعودي من عيون الجواء بمنطقة القصيم، ارتبط صوته بنشرات الأخبار والبيانات الرسمية في التلفزيون السعودي. يحمل الدكتوراه من جامعة الإمام محمد بن سعود الإسلامية."],
 [("البداية","العمل الإذاعي في حفر الباطن ثم الرياض، وبعده التلفزيون السعودي."),("برامجه","«مسابقة رمضان للكبار» و«لقاء الجمعة» و«فتاوى على الهواء»."),("الإدارة","وكيل الوزارة المساعد لشؤون التلفزيون، ومشرف عام على قناتي القرآن الكريم والسنة النبوية."),("2021","مستشار إعلامي في الرئاسة العامة لشؤون المسجد الحرام والمسجد النبوي.")],""),
("albishi","محمد البيشي","رئيس تحرير صحيفة الاقتصادية","رئيس تحرير الاقتصادية، ومتخصص في الاقتصاد.",
 ["صحفي سعودي متخصص في الاقتصاد والنفط، درس الصحافة في جامعة الملك سعود، وبدأ في صحيفة الاقتصادية محررًا قبل أن يعود إليها رئيسًا للتحرير."],
 [("1997 – 2012","محرر ثم مسؤول تحرير في صحيفة الاقتصادية."),("2012","رئيس قسم الاقتصاد في صحيفة الشرق الأوسط بلندن."),("2014","مساعد رئيس تحرير صحيفة الاقتصادية."),("2020","مدير تحرير أخبار الاقتصاد والأعمال في الشرق للأخبار."),("2024","رئيس تحرير صحيفة الاقتصادية، وعضو مجلس إدارة هيئة الصحفيين السعوديين.")],""),
("almodifer","عبدالله المديفر","مقدم برامج حوارية","مقدم «الليوان» و«في الصورة» على روتانا خليجية.",
 ["مقدم برامج سعودي من مواليد بريدة عام 1982، بدأ بالكتابة والإنتاج، ثم اشتهر بالبرامج الحوارية مع المسؤولين وأصحاب الرأي."],
 [("2003","كتب وأخرج أعمالًا قصيرة، وكتب مقالًا أسبوعيًا في صحيفة اليوم."),("2011","قدّم «لقاء الجمعة» على روتانا خليجية."),("2012 – 2015","قدّم «في الصميم» على روتانا خليجية."),("2018","انطلق برنامجه «في الصورة» على روتانا خليجية."),("2019","انطلق برنامجه الرمضاني «الليوان»."),("2021","حاور ولي العهد الأمير محمد بن سلمان في لقاء تلفزيوني."),("2026","قدّم موسمًا جديدًا من «الليوان» في رمضان.")],""),
("aldosari","سعود الدوسري","مقدم برامج (1968 – 2015)","مقدم برامج رحمه الله، في أوربت وMBC وروتانا.",
 ["مقدم برامج سعودي رحمه الله، بدأ من الإذاعة ثم انتقل إلى التلفزيون، وعُرف ببرامجه الحوارية ولقاءاته مع نجوم العالم العربي."],
 [("البداية","إذاعة الرياض."),("أوربت","قدّم برنامجي «حنين» و«ليلكم فن»."),("MBC","قدّم «نقطة تحول» و«تستاهل»."),("1995","جائزة أفضل مذيع عربي."),("2010","جائزة «جوردون أووردز»."),("2015","آخر برامجه «ليطمئن قلبي» على روتانا خليجية في رمضان، وتوفي في باريس في 7 أغسطس إثر نوبة قلبية.")],""),
("madkhali","خالد مدخلي","مذيع في قناة العربية","مقدم برنامج «سؤال مباشر» على قناة العربية.",
 ["مذيع سعودي من جازان، درس اللغة العربية، وبدأ من الإذاعة السعودية ثم الإخبارية، وعُرف بحواراته المباشرة مع المسؤولين والسياسيين."],
 [("2001","بدأ في إذاعة الرياض مقدمًا للبرامج ونشرات الأخبار."),("2003","انتقل إلى التلفزيون السعودي، ثم إلى قناة الإخبارية مذيعًا."),("2014","انضم إلى قناة العربية."),("2017","غادر العربية، وتولى إدارة قناة الإخبارية."),("2018","عاد إلى قناة العربية، ثم قدّم برنامج «سؤال مباشر».")],""),
("altomaihi","محمد الطميحي","مذيع في قناة العربية","مذيع أخبار وبرامج في قناة العربية منذ 2008.",
 ["مذيع سعودي تخصص في الإذاعة والتلفزيون بجامعة الإمام محمد بن سعود الإسلامية، وبدأ من الإذاعة قبل أن ينتقل إلى الشاشة."],
 [("2000","بدأ في إذاعة المملكة بالرياض."),("2002","انضم إلى إذاعة MBC FM، وشارك في تأسيس بانوراما FM."),("قبل 2008","مراسل إقليمي في الخليج لقناة الحرة."),("2008","انضم إلى قناة العربية."),("2015","حاور الرئيس المصري عبدالفتاح السيسي لقناة العربية.")],""),
("aljehani","تهاني الجهني","مذيعة في قناة العربية","مذيعة أخبار، وأول سعودية على قناة الحدث.",
 ["مذيعة سعودية بدأت من الصحافة الورقية، ثم المراسلة والإعداد التلفزيوني، قبل تقديم الأخبار والبرامج السياسية. تحمل بكالوريوس الأحياء وماجستير إدارة الأعمال التنفيذي من جامعة الملك عبدالعزيز."],
 [("البداية","صحيفتا البلاد والمدينة."),("LBC","مراسلة من السعودية، ثم معدّة لبرنامج «عيشوا معنا»."),("2008","شاركت في إعداد «صباح الخير يا عرب» على MBC."),("2012","انتقلت إلى دبي محررة في غرفة أخبار العربية."),("2013","قدّمت الأخبار على قناة الحدث كأول مذيعة سعودية فيها.")],""),
("naif","نايف الأحمري","مذيع في قناة العربية","مذيع أخبار في قناة العربية منذ عام 2018.",
 ["مذيع سعودي درس الإعلام في جامعة الملك خالد، وتدرّب في قناة العربية وهو طالب قبل أن يصبح من وجوهها الإخبارية."],
 [("2016","بدأ مراسلًا متعاونًا مع قناة العربية."),("2018","تخرّج وانضم إلى القناة، وظهر مذيعًا على شاشتها لأول مرة في 4 يوليو."),("2021","قرأ أول موجز أخبار للعربية من الرياض في 13 ديسمبر."),("2024","شارك في تغطية الانتخابات الأمريكية.")],""),
]
BLANK='<span class="ph"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.4" aria-hidden="true"><circle cx="12" cy="8" r="4"/><path d="M4 21c0-5 3.500-8 8-8s8 3 8 8"/></svg></span>'
mface=lambda i,n:f'<img src="img/m/{i}.jpg" alt="{e(n)}" loading="lazy">' if os.path.exists(f'img/m/{i}.jpg') else BLANK
# شريط الرئيسية: القائمة مكررة حتى تتصل الحركة بلا فراغ
def strip():
    if not MEDIA: return ''
    one=MEDIA*-(-8//len(MEDIA))
    li=lambda hid:j(f'<li><a href="media.html#{i}"{hid}>{mface(i,n)}<span><b>{e(n)}</b><small>{e(b)}</small></span></a></li>' for i,n,r,b,d,m,u in one)
    return f'<section class="figures"><h2><a href="media.html">إعلاميين سعوديين</a></h2><div class="belt"><ul style="--n:{len(one)}">{li("")}</ul><ul style="--n:{len(one)}" aria-hidden="true">{li(' tabindex="-1"')}</ul></div><a class="next" href="media.html">المزيد</a></section>'
page('media.html','إعلاميين سعوديين','<div class="people">'+j(f'<article id="{i}">{mface(i,n)}<div><h2>{e(n)}</h2><small>{e(r)}</small>'+j(f'<p>{e(x)}</p>' for x in d)+(f'<h3>أبرز المحطات</h3><dl>'+j(f'<dt>{e(y)}</dt><dd>{e(x)}</dd>' for y,x in m)+'</dl>' if m else '')+(f'<a href="{e(u)}">حسابه</a>' if u else '')+'</div></article>' for i,n,r,b,d,m,u in MEDIA)+'</div>' if MEDIA else '<p class="deck">قريبًا.</p>','إعلاميين سعوديين: صورهم ومعلومات عنهم.')
page('index.html',NAME,(hero,f'''<div class="front"><div>{latest}<section><h2><a href="works.html">أبرز الأعمال</a></h2><div class="cards">{cards}</div><a class="btn" href="works.html">كل الأعمال</a></section></div><aside><div class="up">{live}<section class="tweets"><h2>منشورات منصة X<a class="xme" href="https://x.com/Salehmedia1" aria-label="حسابي في منصة إكس">{svg(next(c[3] for c in CONTACT if c[1]=="منصة إكس"))}</a></h2><div class="feed" hidden></div><ul class="lines mine">{tweets}</ul></section><script src="tweets.js"></script></div>{strip()}</aside></div>
{camera}{clips}<script src="intro.js"></script>'''),f'الموقع الشخصي لـ{NAME}، {ROLE} في الرياض: أعمال صحفية ومقالات وخبرات.')
page('works.html','الأعمال',f'<p class="deck">مختارات من الأعمال</p><section class="top"><h2>{POL}</h2><div class="cards">{j(card("",w) for w in sorted(WORKS[POL],key=lambda w:not pic(w)))}</div></section><div class="columns">{j(f"<section><h2>{k}</h2>{j(item(w) for w in v)}</section>" for k,v in list(WORKS.items())[1:])}</div><a class="btn" href="{ARCH}">الأرشيف الكامل في صحيفة الوطن: 233 مادة</a>',f'مختارات من أعمال {NAME} الصحفية.')
page('articles.html','المقالات والتقارير',f'<div class="list">{plist(posts)}</div>' if posts else f'<p class="deck">هنا أنشر مقالاتي وتقاريري الجديدة. وحتى يصدر أولها، تجد ما كتبته سابقًا في <a href="works.html">صفحة الأعمال</a>.</p>',f'مقالات وتقارير {NAME}.')
STORY=["بدأت محررًا في صحيفة الوطن عام 2011. وفي 2015 تعاونت مع قناة العربية في التغطيات الميدانية والمقابلات التلفزيونية.",
"ثم انتقلت من الصحافة إلى الاتصال المؤسسي: تدربت في إعلام شركة المياه الوطنية، وعملت أخصائيًا إعلاميًا في جمعية مكنون، أكتب بياناتها الصحفية وأنسّق مع شركائها الإعلاميين.",
"ومنذ 2017 أعمل في إمداد (علم)، واليوم على مشروع الهيئة العامة للعقار."]
page('about.html','نبذة عني',f'''<div class="about"><div><p class="deck">أخصائي اتصال وإعلام وعلاقات عامة، بخبرة عملية في الصحافة والتلفزيون والاتصال المؤسسي. أجيد تحرير الأخبار والتقارير، وصياغة البيانات الصحفية، والتغطية الميدانية وإجراء المقابلات، وتنظيم المؤتمرات، والتنسيق مع وسائل الإعلام.</p>{j(f"<p>{x}</p>" for x in STORY)}</div>{photo}</div>
<section><h2>الخبرات</h2><ol class="jobs">{j(f'<li><div>{j(f"<h3>{t}</h3><p>{o}</p><small>{y}</small>" for t,o,y in R)}</div><ul>{j(f"<li>{b}</li>" for b in B)}</ul></li>' for R,B in JOBS)}</ol></section>
<div class="columns"><section><h2>المؤهل العلمي</h2><p>بكالوريوس اتصال وإعلام، جامعة طيبة. المعدل 4.25 من 5.</p></section><section><h2>المهارات</h2><ul class="lines">{j(f"<li>{s}</li>" for s in SKILLS)}</ul></section><section><h2>الدورات التدريبية والشهادات</h2><ul class="lines">{j(f"<li>{s}</li>" for s in COURSES)}</ul></section></div>
<a class="btn" href="contact.html">تواصل معي</a>''',f'نبذة عن {NAME}: مسيرته وخبراته ومؤهلاته في الاتصال والإعلام.')
page('contact.html','التواصل',f'<div class="contact">{j(f"""<a href="{u}">{svg(p)}<span><small>{n}</small><b dir="ltr">{v}</b></span></a>""" for u,n,v,p in CONTACT[:2])}</div><div class="apps">{j(f"""<a href="{u}">{svg(p)}<b>{n}</b></a>""" for u,n,_,p in [WHATS]+CONTACT[2:])}</div>',f'طرق التواصل مع {NAME}.')

# الصحف الورقية: كل رابط يفتح صفحة أعداد الصحيفة
# الشرق الأوسط: رقم العدد يزيد واحدًا كل يوم، والعدد 17561 صدر في 2026-12-27
PAPERS=[("الشرق الأوسط","لندن","https://aawsat.com/files/pdf/issue17561/"),("عكاظ","جدة","https://www.okaz.com.sa/digital"),("الرياض","الرياض","https://www.alriyadh.com/pdf"),("الوطن","أبها","https://www.alwatan.com.sa/print"),("المدينة","جدة","https://www.al-madina.com/issue"),("البلاد","جدة","https://albiladdaily.com/pdfs/"),("عرب نيوز","بالإنجليزية","https://www.pressreader.com/newspapers/n/arab-news/issues")]
# أغلفة الصحف من مواقعها الرسمية. daily: رابط يتبدل كل يوم بالتاريخ ({Y}{M}{D}) أو رقم العدد ({N} للشرق الأوسط، {R} للرياض: العدد 21279 صدر في 2026-12-30)، وإذا لم يصدر غلاف اليوم يرجع لليوم السابق حتى 3 أيام. fixed: غلاف ثابت. fb: صورة FlippingBook عريضة يُقصّ منها الغلاف
COVERS={"الشرق الأوسط":("daily","https://aawsat.com/files/pdf/issue{N}/files/assets/html/skin/images/fbThumb.jpg",True),
"عكاظ":("daily","https://www.okaz.com.sa/digitals/{Y}/{M}/{D}/files/assets/html/skin/images/fbThumb.jpg",True),
"الرياض":("daily","https://a5.alriyadh.com/media/pdf/{R}/files/assets/flash/pages/page0001.jpg",False),
"البلاد":("daily","https://albiladdaily.com/wp-content/uploads/{Y}/{M}/{D}-{M}-{Y}.jpg",False),
"الوطن":("fixed","https://media.alwatan.com.sa/print/covers/2026-12/cover-9138-0642de73.webp",False),
"المدينة":("fixed","https://www.al-madina.com/pdf/2026/12/30/madina-20261230-1-220736.jpg?ts=220736",False),
"عرب نيوز":("fixed","https://assets.maestronewsroom.com/media/30f6532d-717b-4366-9158-9c455299fcd9/print-editions/cover-52024-3c4010af2f34.webp",False)}
def cover(n):
    if n not in COVERS: return '<i aria-hidden="true"></i>'
    k,u,fb=COVERS[n]
    src=f'data-src="{u}"' if k=='daily' else f'src="{u}"'
    return f'<i class="cover{" fb" if fb else ""}" aria-hidden="true"><img {src} alt="" loading="lazy" referrerpolicy="no-referrer" onerror="this.parentNode.className=\'\'"></i>'
page('papers.html','الصحف الورقية','<p class="deck">أعداد الصحف السعودية كما تصدر على الورق. اختر الصحيفة ليفتح عددها.</p><p class="today" hidden></p><div class="papers">'+j(f'<a href="{u}" target="_blank" rel="noopener"><small>{c}</small><b>{n}</b>{cover(n)}<span>تصفح العدد</span></a>' for n,c,u in PAPERS)+"""</div><script>(function(){var t=document.querySelector('.today');t.textContent=new Intl.DateTimeFormat('ar-SA-u-ca-gregory-nu-latn',{weekday:'long',day:'numeric',month:'long',year:'numeric',timeZone:'Asia/Riyadh'}).format(new Date());t.hidden=false;var d=new Intl.DateTimeFormat('en-CA',{timeZone:'Asia/Riyadh',year:'numeric',month:'2-digit',day:'2-digit'}).format(new Date()),n=17561+Math.round((Date.parse(d)-Date.parse('2026-12-27'))/864e5);if(n>17561)document.querySelector('.papers a[href*="aawsat"]').href='https://aawsat.com/files/pdf/issue'+n+'/';document.querySelectorAll('.papers img[data-src]').forEach(function(m){var t=m.dataset.src,b=0,f=function(){var x=new Date(Date.parse(d)-b*864e5),Y=x.getUTCFullYear(),M=('0'+(x.getUTCMonth()+1)).slice(-2),D=('0'+x.getUTCDate()).slice(-2);m.src=t.split('{Y}').join(Y).split('{M}').join(M).split('{D}').join(D).split('{N}').join(n-b).split('{R}').join(n-17561+21276-b)};m.onerror=function(){if(++b<4)f();else m.parentNode.className=''};f()})})()</script>""",'أعداد الصحف السعودية الورقية اليومية في مكان واحد.')
page('clips.html','قصاصات من العدد الورقي',cuts(CLIPS,' all')+GAL,f'قصاصات من أعمال {NAME} في العدد الورقي.')
# لقطة الافتتاح: كاميرا ويد تضغط زر التصوير ثم تختفي بعد ثانيتين (tools/snap.html)
page('photos.html','كاميرا صالح',open('tools/snap.html',encoding='utf-8').read()+shots(PHOTOS).replace('class="photos"','class="photos all"')+GAL,f'صور من تصوير {NAME}.')

# خريطة الموقع وملف robots لمحركات البحث
open('sitemap.xml','w',encoding='utf-8').write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'+j(f'<url><loc>https://salehmedia1.com/{"" if p=="index.html" else p}</loc></url>\n' for p in sorted(PAGES,key=lambda p:p!='index.html'))+'</urlset>\n')
open('robots.txt','w').write('User-agent: *\nAllow: /\n\nSitemap: https://salehmedia1.com/sitemap.xml\n')

# واجهة ما قبل الإطلاق: GATE=الرمز python3 tools/build.py، والدخول من الرابط salehmedia1.com/#الرمز
# للإطلاق الرسمي: python3 tools/build.py بدون GATE
if os.environ.get('GATE'):
    import base64
    from cryptography.hazmat.primitives.ciphers.aead import AESGCM
    b64=lambda b:base64.b64encode(b).decode()
    salt=hashlib.sha256(b'salehmedia1.com').digest()[:16]; key=hashlib.pbkdf2_hmac('sha256',os.environ['GATE'].encode(),salt,600000)
    gate=open('tools/gate.html',encoding='utf-8').read()
    for f in glob.glob('*.html')+glob.glob('articles/*.html'):
        # العنوان والوصف وإثبات الملكية تبقى ظاهرة لقوقل أثناء القفل
        head='\n'.join(re.findall(r'<title>.*?</title>|<meta name="(?:description|google-site-verification)"[^>]*>|<link rel="canonical"[^>]*>',open(f,encoding='utf-8').read()))
        iv=os.urandom(12); data=AESGCM(key).encrypt(iv,open(f,'rb').read(),None)
        root='../' if '/' in f else ''
        open(f,'w',encoding='utf-8').write(gate.replace('{head}',head).replace('{root}',root).replace('{salt}',b64(salt)).replace('{iv}',b64(iv)).replace('{data}',b64(data)))
