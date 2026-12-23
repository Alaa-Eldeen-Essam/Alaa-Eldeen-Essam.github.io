"""Builds the site into dist/. Edit the text here, then run: python src/build.py
Each text is a pair: (English, Arabic). /work/ and /ar/work/ have no contact details, for freelance platforms."""
import html, os, pathlib, sys
R=pathlib.Path(__file__).resolve().parent.parent; os.chdir(R)
SITE='https://alaa-eldeen-essam.github.io'; GH='https://github.com/Alaa-Eldeen-Essam'
WA='https://wa.me/201014277699?text='; MAIL='alaaeeldeen@gmail.com'
SERVICES=[
(('Chatbots and AI agents','روبوتات محادثة ووكلاء ذكاء اصطناعي'),('On Telegram, WhatsApp or your website. They answer from your own data, take orders and hand over to you when they should.','على تليجرام أو واتساب أو موقعك. تجيب من بياناتك أنت، وتستقبل الطلبات، وتحوّل المحادثة إليك عند الحاجة.')),
(('Workflow automation','أتمتة سير العمل'),('n8n workflows that move data between your apps, send reports and publish content without you.','سير عمل على n8n ينقل البيانات بين تطبيقاتك ويرسل التقارير وينشر المحتوى دون تدخلك.')),
(('Documents into data','تحويل المستندات إلى بيانات'),('Text, tables and named fields pulled from scans, invoices and PDFs into Excel or your system.','استخراج النصوص والجداول والحقول من الصور الممسوحة والفواتير وملفات PDF إلى Excel أو نظامك.')),
(('Custom AI models','نماذج ذكاء اصطناعي مخصصة'),('Object detection, face recognition, classification and prediction, trained on your data and ready to use as an API.','كشف الأجسام والتعرف على الوجوه والتصنيف والتنبؤ، مدرّبة على بياناتك وجاهزة للاستخدام كواجهة API.')),
(('Subtitles and video','الترجمة النصية والفيديو'),('Arabic and English subtitles, transcripts, translation and vertical clips for social media.','ترجمة نصية بالعربية والإنجليزية وتفريغ وترجمة ومقاطع عمودية لوسائل التواصل.')),
(('Web scraping and Excel dashboards','جمع بيانات المواقع ولوحات Excel'),('Public data collected from websites, messy spreadsheets cleaned, and dashboards that answer your questions.','جمع البيانات العامة من المواقع، وتنظيف الجداول غير المنظمة، وبناء لوحات معلومات تجيب عن أسئلتك.')),
]
PROJECTS=[
('04',('Chatbot that takes restaurant orders','بوت تليجرام يستقبل طلبات المطعم'),
 ('It answers questions about the menu, allergies and delivery, adds up the order, and saves it only after the customer says yes. It works on a website or on Telegram, in English and Arabic.','يجيب عن أسئلة قائمة الطعام والتوصيل والحساسية، ويحسب الإجمالي، ويحفظ كل طلب مؤكد في Google Sheets. يمكن للعميل الكتابة بالعربية أو الإنجليزية أو كلتيهما.'),
 ('Replies took 1 to 10 seconds in my tests.','استغرق الرد من 11 إلى 39 ثانية على خطة ذكاء اصطناعي مجانية.'),'n8n, Gemini, RAG, Google Sheets, Telegram',None),
('01',('Customer support agent that knows your help centre','وكيل دعم عملاء يعرف مركز المساعدة لديك'),
 ('It walks customers through a fix, explains plans and prices, and opens a support request with a reference number when the problem stays.','يرشد العميل لحل المشكلة خطوة بخطوة، ويشرح الباقات والدفع، ويفتح تذكرة دعم برقم مرجعي إذا استمرت المشكلة.'),
 ('Answers from 7 help documents. Most replies took 1 to 6 seconds in my tests.','يجيب من 7 مستندات مساعدة خلال 2 إلى 10 ثوانٍ تقريباً.'),'FastAPI, React, LangChain, Gemini, Qdrant, Docker','Nile-Connect-Support-AI'),
('11',('Document assistant that shows its sources','مساعد قانوني يذكر رقم المادة'),
 ('Ask in plain English. It answers only from your document, highlights the exact sentence, and says so when the document has no answer. I also built an Arabic version for legal texts.','اسأل بالعامية المصرية. يجيب فقط من نصوص القوانين الرسمية التي ترفعها، ويعرض المادة ودرجة الثقة، ويعتذر عند غياب الدليل.'),
 ('99 articles of the GDPR searched, with answers in 2 to 6 seconds.','أصبح قانون من 112 صفحة جاهزاً للبحث خلال 25 ثانية تقريباً، والإجابة عادةً خلال 2 إلى 6 ثوانٍ.'),('Python, FastAPI, Gemini, RAG','FastAPI, React, PostgreSQL, pgvector, Gemini'),('','egyptian-legal-advisor')),
('10',('Arabic and English subtitles for any lecture','ترجمة نصية عربية وإنجليزية لأي محاضرة'),
 ('Upload a lecture and get synced subtitles in both languages, as files or burned into the video. It can also run fully offline, so private recordings stay private.','ارفع محاضرة واحصل على ترجمة نصية متزامنة باللغتين، كملفات أو داخل الفيديو نفسه. ويمكن تشغيله دون إنترنت لتبقى التسجيلات خاصة.'),
 ('A 2-minute lecture takes 9 to 41 seconds online, or about 2.5 minutes offline.','محاضرة مدتها دقيقتان تستغرق من 9 إلى 41 ثانية عبر الإنترنت، أو نحو دقيقتين ونصف دون إنترنت.'),'Whisper, TranslateGemma, Gemini, FastAPI, FFmpeg','egyptian-lecture-subtitler'),
('03',('Attendance from an ordinary camera','تسجيل الحضور من كاميرا عادية'),
 ('Add a person with one photo. The system recognises them on camera, logs attendance by itself and marks strangers as unknown.','أضف الشخص بصورة واحدة، فيتعرف عليه النظام أمام الكاميرا ويسجل حضوره تلقائياً، ويظهر الغرباء كأشخاص غير معروفين.'),
 ('About 3 frames per second on a normal processor, with no graphics card.','نحو 3 إطارات في الثانية على معالج عادي دون كارت شاشة.'),'InsightFace, FastAPI, PostgreSQL, pgvector, Docker','face-recognition-attendance-system'),
]
MORE=[
('02',('Lecture video into exam questions','تحويل المحاضرة إلى أسئلة اختبار'),('A 5-minute lecture became 6 questions in about 71 seconds, each linked to the minute it was taught.','تحولت محاضرة مدتها 5 دقائق إلى 6 أسئلة خلال 71 ثانية تقريباً، وكل سؤال مرتبط بدقيقة شرحه.')),
('06',('Face-mask detection','كشف ارتداء الكمامة'),('Models I trained myself. About 10 frames per second on a normal processor.','نماذج درّبتها بنفسي. نحو 10 إطارات في الثانية على معالج عادي.')),
('05',('Automatic YouTube Shorts','نشر YouTube Shorts تلقائياً'),('An 8.6-second video was converted to vertical and published in about 15 seconds.','تحويل فيديو مدته 8.6 ثانية إلى مقاس عمودي ونشره خلال 15 ثانية تقريباً.')),
('09',('Fixing names typed without spaces','تصحيح الأسماء المكتوبة دون مسافات'),('97.8% correct on names it had never seen, in under a millisecond each.','دقة 97.8% على أسماء لم يرها من قبل، في أقل من جزء من الألف من الثانية للاسم.')),
('08',('Training an Arabic language model','تدريب نموذج لغوي عربي'),('12,194 scanned pages turned into training data, then a 67-minute run on a laptop graphics card.','تحويل 12,194 صفحة ممسوحة إلى بيانات تدريب، ثم تدريب مدته 67 دقيقة على كارت شاشة لابتوب.')),
]
DATA=[ # image, width, height, title, text, result, stack, file
('dashboard',1500,1189,('A year of sales on one Excel page','مبيعات عام كامل في صفحة Excel واحدة'),
 ('Choose a country and the key figures and monthly chart update by formula, with no macros. Every cleaning step is listed, so the numbers can be checked.','اختر الدولة فتتحدث الأرقام الرئيسية والرسم الشهري بالمعادلات دون وحدات ماكرو. وكل خطوة تنظيف مسجلة لتتمكن من مراجعة الأرقام.'),
 ('541,909 raw rows became 519,519 clean ones.','تحوّل 541,909 صفاً خاماً إلى 519,519 صفاً نظيفاً.'),'Excel, Python, pandas','sales_dashboard.xlsx'),
('books',1500,754,('A whole online catalogue in one spreadsheet','كتالوج إلكتروني كامل في جدول واحد'),
 ('A scraper opens every product page and saves the title, category, price, rating, stock and link, with a summary sheet by category.','يفتح البرنامج صفحة كل منتج ويحفظ العنوان والتصنيف والسعر والتقييم والكمية والرابط، مع ورقة ملخص لكل تصنيف.'),
 ('1,000 books in 104 seconds, with no duplicates and no empty values.','1,000 كتاب خلال 104 ثوانٍ، دون تكرار ودون قيم فارغة.'),'Python, BeautifulSoup, Excel','books.xlsx'),
]
STEPS=[
(('You describe the task','تصف المهمة'),('A few lines or a voice note is enough.','تكفي بضعة أسطر أو رسالة صوتية.')),
(('I send a written plan','أرسل خطة مكتوبة'),('What you get, the price and the delivery date.','ما ستستلمه والسعر وموعد التسليم.')),
(('You see it working early','تراه يعمل مبكراً'),('I show a first version on your data, then adjust it.','أعرض نسخة أولى على بياناتك ثم أعدّلها.')),
(('You own the result','النتيجة ملكك'),('Full code or workflow, a written guide and a short video.','الكود أو سير العمل كاملاً مع دليل مكتوب وفيديو قصير.')),
]
WAI='<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 2a10 10 0 0 0-8.6 15.1L2 22l5-1.3A10 10 0 1 0 12 2Zm0 18.2a8.2 8.2 0 0 1-4.2-1.2l-.3-.2-3 .8.8-2.9-.2-.3A8.2 8.2 0 1 1 12 20.200Zm4.500-6.100c-.2-.1-1.500-.7-1.700-.8s-.4-.1-.6.1-.6.8-.8 1-.3.2-.5.100a6.700 6.700 0 0 1-3.300-2.900c-.3-.4.2-.4.700-1.300.1-.2 0-.3 0-.4l-.8-1.800c-.2-.5-.4-.4-.6-.4h-.5a1 1 0 0 0-.7.300 2.900 2.900 0 0 0-.9 2.200 5 5 0 0 0 1.100 2.700 11.500 11.500 0 0 0 4.400 3.900c1.600.7 2.300.8 3.100.6a2.600 2.600 0 0 0 1.700-1.200 2.100 2.100 0 0 0 .1-1.200c0-.1-.2-.2-.4-.3Z"/></svg>'
MLI='<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M4 5h16a2 2 0 0 1 2 1.300l-10 6-10-6A2 2 0 0 1 4 5Zm-2 3.600 10 6 10-6V17a2 2 0 0 1-2 2H4a2 2 0 0 1-2-2Z"/></svg>'
def page(L,contact):
    i=0 if L=='en' else 1; t=lambda en,ar:html.escape((en,ar)[i],quote=False); g=lambda p:t(*p)
    base='' if L=='en' else 'ar/'; path=base+('' if contact else 'work/'); up='../'*path.count('/') or './'
    A=up+'assets/'; other=('ar/' if L=='en' else '')+('' if contact else 'work/')
    from urllib.parse import quote
    wa=WA+quote(('Hi Alaaeldeen, I saw your website and need help with: ','مرحباً علاء الدين، رأيت موقعك وأحتاج إلى مساعدة في: ')[i])
    wab=lambda s:f'<a class="b" href="{wa}">{WAI}{s}</a>'
    vid=lambda n,name:f'<div class="v"><video controls preload="none" playsinline poster="{A}v/{n}-{L}.jpg" src="{A}v/{n}-{L}.mp4" aria-label="{t("Demo video: ","فيديو توضيحي: ")}{name}"></video></div>'
    title=t('Alaaeldeen Essam | AI chatbots, automation and custom AI models','علاء الدين عصام | روبوتات محادثة وأتمتة ونماذج ذكاء اصطناعي')
    desc=t('Freelance AI engineer. Chatbots that answer from your data, n8n automation, document extraction, subtitles and custom models. Watch working demos.','مهندس ذكاء اصطناعي مستقل. روبوتات محادثة تجيب من بياناتك، وأتمتة n8n، واستخراج بيانات المستندات، وترجمة نصية ونماذج مخصصة. شاهد نماذج تعمل.')
    o=[f'''<!DOCTYPE html>
<html lang="{L}" dir="{'ltr' if i==0 else 'rtl'}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title}</title><meta name="description" content="{desc}">
<script>document.documentElement.dataset.theme=localStorage.theme||(matchMedia('(prefers-color-scheme:dark)').matches?'dark':'light')</script>
<link rel="icon" href="{A}icon.svg" type="image/svg+xml"><link rel="stylesheet" href="{A}style.css">''']
    if contact: o.append(f'''<link rel="canonical" href="{SITE}/{path}"><link rel="alternate" hreflang="en" href="{SITE}/"><link rel="alternate" hreflang="ar" href="{SITE}/ar/">
<meta property="og:type" content="website"><meta property="og:title" content="{title}"><meta property="og:description" content="{desc}"><meta property="og:url" content="{SITE}/{path}"><meta property="og:image" content="{SITE}/assets/og-{L}.jpg"><meta name="twitter:card" content="summary_large_image">''')
    else: o.append('<meta name="robots" content="noindex">')
    o.append(f'''</head><body><a class="skip" href="#work">{t('Skip to projects','انتقل إلى المشاريع')}</a>
<header><div class="w"><a class="name" href="#top">{t('Alaaeldeen Essam','علاء الدين عصام')}</a>
<nav aria-label="{t('Main','الرئيسية')}"><a href="#work">{t('Projects','المشاريع')}</a><a href="#services">{t('Services','الخدمات')}</a><a href="#about">{t('About','نبذة')}</a></nav>
<a class="lang" href="{up}{other}" lang="{'ar' if i==0 else 'en'}">{'العربية' if i==0 else 'English'}</a><button class="th" id="th" aria-label="{t('Dark theme','المظهر الداكن')}"><svg class="m" viewBox="0 0 24 24" aria-hidden="true"><path d="M20 14.5A8.5 8.5 0 0 1 9.500 4 8.500 8.500 0 1 0 20 14.500Z"/></svg><svg class="s" viewBox="0 0 24 24" aria-hidden="true"><circle cx="12" cy="12" r="4"/><path d="M12 2v2M12 20v2M2 12h2M20 12h2M5 5l1.400 1.400M17.600 17.600 19 19M5 19l1.400-1.400M17.600 6.400 19 5"/></svg></button>{wab(t('WhatsApp','واتساب')) if contact else ''}</div></header>
<main id="top"><div class="hero"><div class="w"><div><h1>{t('AI that answers your customers and does your repetitive work','ذكاء اصطناعي يرد على عملائك وينجز مهامك المتكررة')}</h1>
<p>{t("I'm Alaaeldeen, a freelance AI engineer. I build chatbots, automations and custom AI models around your own data. Watch the demos below, then tell me what you need.","أنا علاء الدين، مهندس ذكاء اصطناعي مستقل. أبني روبوتات محادثة وأتمتة ونماذج مخصصة حول بياناتك أنت. شاهد النماذج أدناه ثم أخبرني بما تحتاجه.")}</p>
<div class="act">{wab(t('Message me on WhatsApp','راسلني على واتساب')) if contact else ''}<a class="b {'q' if contact else ''}" href="#work">{t('Watch the demos','شاهد النماذج')}</a></div></div>
<figure><div class="shot"><video id="hero" muted loop playsinline preload="metadata" poster="{A}v/hero-{L}.jpg" src="{A}v/hero-{L}.mp4" aria-label="{t('A customer orders food by chatting with the restaurant bot','عميل يطلب الطعام بمحادثة بوت المطعم')}"></video></div>
<figcaption>{t('A real conversation with my restaurant bot. The order is saved only after a yes.','محادثة حقيقية مع بوت المطعم، وينتهي الطلب في Google Sheets.')}</figcaption></figure></div></div>
<section class="tint" id="services"><div class="w"><h2>{t('What I can build for you','ما الذي يمكنني بناؤه لك')}</h2><div class="sv">''')
    o+= [f'<div><h3>{g(a)}</h3><p>{g(b)}</p></div>' for a,b in SERVICES]
    o.append(f'''</div></div></section><section id="work"><div class="w"><h2>{t('Projects you can watch working','مشاريع يمكنك مشاهدتها وهي تعمل')}</h2>
<p class="lead">{t('These are working demos I built on my own, not client projects. The numbers are what I measured while testing them.','هذه نماذج تعمل بنيتها بنفسي وليست مشاريع لعملاء، والأرقام هي ما قسته أثناء اختبارها.')}</p>''')
    for n,a,b,r,s,repo in PROJECTS:
        s,repo=[x[i] if isinstance(x,tuple) else x for x in (s,repo)]
        code=f' <a href="{GH}/{repo}">{t("See the code","شاهد الكود")}</a>' if repo and contact else ''
        o.append(f'<article class="pj">{vid(n,g(a))}<div><h3>{g(a)}</h3><p>{g(b)}</p><p class="res">{g(r)}</p><p class="st"><bdi>{s}</bdi>.{code}</p></div></article>')
    links=f'<div class="act"><a class="b" href="{SITE}/hibr/">{t("Visit the Hibr site","زر موقع Hibr")}</a><a class="b q" href="{GH}/hibr">{t("Source code","الكود المصدري")}</a></div>' if contact else ''
    o.append(f'''</div></section><section class="hb"><div class="w"><div><h2>{t('Hibr, my OCR app you can install today','Hibr، تطبيقي لقراءة المستندات، متاح للتثبيت اليوم')}</h2>
<p>{t('Hibr turns scans, photos and PDFs into text on your own computer. It runs more than 25 OCR engines, reads over 100 languages, and lets you compare engines on the same page.','يحوّل Hibr المستندات الممسوحة والصور وملفات PDF إلى نص على جهازك. يشغّل أكثر من 25 محركاً، ويقرأ أكثر من 100 لغة، ويتيح لك مقارنة المحركات على الصفحة نفسها.')}</p>
<p>{t('It is free and open source, with a desktop app for Windows, macOS and Linux.','وهو مجاني ومفتوح المصدر، وله تطبيق مكتبي لأنظمة Windows وmacOS وLinux.')}</p>{links}</div>
<img src="{A}hibr.webp" width="1440" height="860" loading="lazy" alt="{t('Hibr reading a Japanese receipt, with the recognised text listed beside it','Hibr يقرأ إيصالاً يابانياً ويعرض النص بجانبه')}"></div></section>
<section><div class="w"><h2>{t('More demos','نماذج أخرى')}</h2><div class="mo">''')
    o+= [f'<article>{vid(n,g(a))}<h3>{g(a)}</h3><p>{g(b)}</p></article>' for n,a,b in MORE]
    o.append(f'''</div></div></section><section id="data"><div class="w"><h2>{t('Data work you can open in Excel','أعمال بيانات يمكنك فتحها في Excel')}</h2>
<p class="lead">{t('Two samples on public data. Download the files and try them.','نموذجان على بيانات عامة. نزّل الملفين وجرّبهما.')}</p>''')
    for n,w,h,a,b,r,s,f in DATA:
        o.append(f'<article class="pj"><a href="{A}d/{n}.webp"><img src="{A}d/{n}.webp" width="{w}" height="{h}" loading="lazy" alt="{g(a)}"></a><div><h3>{g(a)}</h3><p>{g(b)}</p><p class="res">{g(r)}</p><p class="st"><bdi>{s}</bdi>. <a href="{A}d/{f}" download>{t("Download the Excel file","نزّل ملف Excel")}</a></p></div></article>')
    o.append(f'''<p class="st src">{t('Sources: Online Retail, UCI Machine Learning Repository','المصادر: Online Retail من UCI Machine Learning Repository')} (<a href="https://doi.org/10.24432/C5BW33">doi</a>, CC BY 4.0){t(', cleaned and summarised. Books from books.toscrape.com, a practice site with made-up prices.','، بعد التنظيف والتلخيص. والكتب من books.toscrape.com، وهو موقع للتدريب وأسعاره غير حقيقية.')}</p>''')
    o.append(f'</div></section><section class="tint"><div class="w"><h2>{t("How a project runs","كيف يسير المشروع")}</h2><ol>')
    o+= [f'<li><h3>{g(a)}</h3><p>{g(b)}</p></li>' for a,b in STEPS]
    cred=f'''<p><a href="https://www.credly.com/users/alaa-eldeen-essam-nasser.a97f6328/badges/credly">{t('Check my AWS certificates on Credly','تحقق من شهادات AWS على Credly')}</a></p>''' if contact else ''
    o.append(f'''</ol></div></section><section class="ab" id="about"><div class="w"><img src="{A}photo.jpg" width="400" height="400" loading="lazy" alt="{t('Alaaeldeen Essam','علاء الدين عصام')}"><div><h2>{t('Who you will work with','مع من ستعمل')}</h2>
<p>{t("I'm an AI engineer in Giza, Egypt, with a bachelor's degree in computer engineering and AI. I handle the whole job myself, from training a model to putting it online.",'أنا مهندس ذكاء اصطناعي في الجيزة، مصر، وحاصل على بكالوريوس في هندسة الحاسبات والذكاء الاصطناعي. أتولى العمل كاملاً بنفسي، من تدريب النموذج حتى تشغيله على الإنترنت.')}</p>
<p>{t('I hold two AWS certifications: Machine Learning Engineer – Associate and AI Practitioner. I work in Arabic and English.','أحمل شهادتين من AWS: مهندس تعلم آلة (Machine Learning Engineer – Associate) وممارس ذكاء اصطناعي (AI Practitioner). أعمل بالعربية والإنجليزية.')}</p>{cred}</div></div></section>''')
    if contact: o.append(f'''<section class="ct" id="contact"><div class="w"><h2>{t('Tell me what is taking your time','أخبرني بما يستهلك وقتك')}</h2><p>{t('Send a short description of the task. I will tell you honestly whether AI can help.','أرسل وصفاً قصيراً للمهمة، وسأخبرك بصدق إن كان الذكاء الاصطناعي يفيدك فيها.')}</p>
<div class="act">{wab(t('Message me on WhatsApp','راسلني على واتساب'))}<a class="b q" href="mailto:{MAIL}?subject={quote(('Project enquiry','استفسار عن مشروع')[i])}">{MLI}{t('Email me','راسلني بالبريد')}</a></div><div class="ln"><a href="tel:+201014277699"><bdi dir="ltr">+20 101 427 7699</bdi></a><a href="mailto:{MAIL}">{MAIL}</a><a href="https://www.linkedin.com/in/alaa-eldeen-essam-3163b3372/">LinkedIn</a><a href="{GH}">GitHub</a></div></div></section>''')
    o.append(f'''</main><footer><div class="w">© 2026 {t('Alaaeldeen Essam. Music and footage credits appear at the end of each video.','علاء الدين عصام. حقوق الموسيقى واللقطات مذكورة في نهاية كل فيديو.')}</div></footer>
<script>const T=document.getElementById('th'),D=document.documentElement,Y=()=>T.setAttribute('aria-pressed',D.dataset.theme=='dark');Y();T.onclick=()=>{{localStorage.theme=D.dataset.theme=D.dataset.theme=='dark'?'light':'dark';Y()}};const v=[...document.querySelectorAll('video[controls]')];v.forEach(a=>{{a.controls=false;const b=document.createElement('button');b.setAttribute('aria-label',a.getAttribute('aria-label'));b.innerHTML='<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M3 0v24l20-12z"/></svg>';b.onclick=()=>{{b.remove();a.controls=true;a.focus();a.play()}};a.after(b);a.addEventListener('play',()=>v.forEach(o=>o!==a&&o.pause()))}});const h=document.getElementById('hero');if(matchMedia('(prefers-reduced-motion:reduce)').matches)h.controls=true;else h.play().catch(()=>h.controls=true)</script></body></html>''')
    p=R/'dist'/path; p.mkdir(parents=True,exist_ok=True); (p/'index.html').write_text('\n'.join(o),encoding='utf-8')
for L in('en','ar'):
    for c in(True,False): page(L,c)
A=R/'dist/assets'
(A/'style.css').write_text((R/'src/fonts.css').read_text(encoding='utf-8')+'\n'+(R/'src/style.css').read_text(encoding='utf-8'),encoding='utf-8')
(A/'icon.svg').write_text('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 32 32"><rect width="32" height="32" rx="8" fill="#0a7446"/><path d="M9.500 23 16 8.500 22.500 23M12 18h8" fill="none" stroke="#fff" stroke-width="2.800" stroke-linecap="round" stroke-linejoin="round"/></svg>')
(R/'dist/.nojekyll').write_text(''); print('built')
