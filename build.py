"""Builds every page of the site from shared pieces (header, footer, hero, image slots, space template).

Edit this file, then run:  python3 build.py
It rewrites the .html files next to it. style.css, site.js and images/ are edited directly.
"""
import os, hashlib
OUT = os.path.dirname(os.path.abspath(__file__))
# cache-buster: changes only when style.css or site.js change
VER = hashlib.md5(b"".join(open(os.path.join(OUT, f), "rb").read() for f in ("style.css", "site.js"))).hexdigest()[:8]
os.makedirs(OUT + "/images", exist_ok=True)

NAV = [("index.html","דף הבית"),("story.html","הסיפור שלי"),("mishkan.html","המשכן"),
       ("spaces","המרחבים שלי"),("events.html","אירועים ומפגשים"),("contact.html","יצירת קשר")]
SPACES = [("kol-hanshama.html","קול הנשמה"),("livui.html","ליווי והכוונה רוחנית"),("derech-haahava.html","דרך האהבה"),
          ("bechazara-leahava.html","בחזרה לאהבה"),("veahavat-lach.html","ואהבת לך")]

def slot(name, label, ratio="4/3", cls=""):
    """Image slot: shows images/<name> if the file exists, otherwise a labelled placeholder."""
    if "hero-img" in cls:
        return '<div class="halo">' + slot(name, label, ratio, cls.replace("hero-img","hero-fig")) + '</div>'
    return (f'<figure class="slot {cls}" style="--ratio:{ratio}">'
            f'<div class="slot-ph"><span class="slot-ico">▢</span><b>{label}</b><small>images/{name}</small></div>'
            f'<img src="images/{name}" alt="{label}" loading="lazy" onerror="this.remove()"></figure>')

def page(fn, title, desc, body, active):
    nav = ""
    for idx,(href, t) in enumerate(NAV):
        if href == "spaces":
            sub = "".join('<a href="%s"%s>%s</a>' % (h, ' class="cur"' if h == active else "", n) for h, n in SPACES)
            cur = ' class="cur"' if active in [h for h, _ in SPACES] else ""
            nav += f'<div class="dd" style="--i:{idx}"><button{cur} aria-expanded="false">{t}<i class="caret"></i></button><div class="dd-menu">{sub}</div></div>'
        else:
            cur = ' class="cur"' if href == active else ""
            nav += f'<a href="{href}"{cur} style="--i:{idx}">{t}</a>'
    return f'''<!doctype html>
<html lang="he" dir="rtl">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title} | מירב מאור</title>
<meta name="description" content="{desc}">
<meta property="og:title" content="{title} | מירב מאור">
<meta property="og:description" content="{desc}">
<meta property="og:type" content="website">
<meta property="og:locale" content="he_IL">
<meta property="og:url" content="https://aviramo.github.io/meiravlove/{fn}">
<meta property="og:image" content="https://aviramo.github.io/meiravlove/images/og-share.jpg">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta name="twitter:card" content="summary_large_image">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Bellefair&family=Frank+Ruhl+Libre:wght@400;500;700&family=Amatic+SC:wght@400;700&family=Gveret+Levin&family=Rubik:wght@500;600;700&family=Assistant:wght@300;400;500;600;700&display=swap">
<script>try{{var p=sessionStorage.getItem('pt');if(p){{sessionStorage.removeItem('pt');var a=p.split(',');var d=document.documentElement;d.classList.add('pt-in');d.style.setProperty('--px',a[0]+'px');d.style.setProperty('--py',a[1]+'px')}}}}catch(e){{}}</script>
<link rel="stylesheet" href="style.css?v={VER}">
</head>
<body class="{'home' if fn=='index.html' else ''}">
<header class="hdr"><div class="wrap hdr-in">
<a class="logo" href="index.html"><span><b class="logo-name">מירב מאור</b><small>אהבה זה כל הסיפור<svg class="logo-heart" viewBox="0 0 24 22" aria-hidden="true"><path d="M12.2 20.4C7 16.3 2.4 12.6 2.2 8.1 2.1 4.9 4.5 2.4 7.4 2.5c1.9.1 3.5 1.2 4.6 3 1.2-1.9 3-3 4.9-2.9 3 .1 5.2 2.7 5 5.8-.3 4.6-4.9 8.1-9.7 12z" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round"/></svg></small></span></a>
<button class="burger" aria-label="תפריט" aria-expanded="false"><span></span><span></span><span></span></button>
<nav class="nav">{nav}</nav>
</div></header>
<main>
{body}
</main>
<footer class="ftr"><div class="wrap ftr-grid">
<div class="ftr-brand"><p class="ftr-t">מירב מאור</p><p>מרחבי ריפוי, חיבור והיזכרות בתדר של אהבה.</p>
<p class="ftr-soc"><a href="https://wa.me/972503854445" target="_blank" rel="noopener">וואטסאפ</a><a href="https://www.instagram.com/meiravmaor/" target="_blank" rel="noopener">אינסטגרם</a><a href="https://www.facebook.com/merimaor" target="_blank" rel="noopener">פייסבוק</a></p>
<p class="ftr-contact"><a href="tel:+972503854445" dir="ltr">050-385-4445</a></p></div>
<nav aria-label="האתר"><h4>האתר</h4><a href="index.html">דף הבית</a><a href="story.html">הסיפור שלי</a><a href="mishkan.html">המשכן</a><a href="events.html">אירועים ומפגשים</a><a href="contact.html">יצירת קשר</a></nav>
<nav aria-label="המרחבים"><h4>המרחבים</h4><a href="kol-hanshama.html">קול הנשמה</a><a href="livui.html">ליווי והכוונה רוחנית</a><a href="derech-haahava.html">דרך האהבה</a><a href="bechazara-leahava.html">בחזרה לאהבה</a><a href="veahavat-lach.html">ואהבת לך</a></nav>
</div><div class="wrap ftr-bot"><span>כל הזכויות שמורות למירב מאור</span><a href="privacy.html">מדיניות פרטיות</a></div></footer>
<dialog class="regdlg" id="regdlg"><form class="form" method="dialog" id="reg-form">
<button type="button" class="regx" aria-label="סגירה">×</button>
<h3 id="reg-title">הרשמה</h3>
<label>אפשרות הרשמה<select name="opt" required></select></label>
<p class="reg-price" aria-live="polite"></p>
<label>שם מלא<input name="name" required autocomplete="name"></label>
<label>טלפון<input name="phone" type="tel" required autocomplete="tel" dir="ltr"></label>
<label>אימייל<input name="email" type="email" required autocomplete="email" dir="ltr"></label>
<label class="chk"><input type="checkbox" required> קראתי ואני מסכימ/ה ל<a href="privacy.html">מדיניות הפרטיות</a></label>
<button class="btn" type="submit">המשך לתשלום</button>
<p class="form-msg" role="status"></p>
</form></dialog>
<script src="site.js?v={VER}"></script>
</body>
</html>
'''

def hero(h1, sub, imgname, imglabel, kicker=""):
    return f'''<section class="hero"><div class="wrap hero-in">
<div class="hero-txt"><p class="kicker">{kicker}</p><h1>{h1}</h1><p class="lead">{sub}</p>
<p class="cta"><a class="btn" href="contact.html">לפנייה אישית</a> <a class="btn ghost" href="events.html">למפגשים הקרובים</a></p></div>
{slot(imgname, imglabel, "4/5", "hero-img")}
</div></section>'''

def bullets(items): return "<ul class='ticks'>" + "".join(f"<li>{i}</li>" for i in items) + "</ul>"

# ---------------- REGISTRATION (per space) ----------------
# Each space has its own sign-up options and price. Fill "url" with the payment page link from the payment service
# (clearing provider). Until a url is set, the form shows "registration opens soon". Never invent prices.
import json, html as _html
REG = {
 "קול הנשמה":     [{"label": "[שם האפשרות]", "price": "", "url": ""}],
 "ליווי והכוונה רוחנית": [{"label": "[שם האפשרות]", "price": "", "url": ""}],
 "דרך האהבה":     [{"label": "[שם האפשרות]", "price": "", "url": ""}],
 "בחזרה לאהבה":   [{"label": "[שם האפשרות]", "price": "", "url": ""}],
 "ואהבת לך":      [{"label": "[שם האפשרות]", "price": "", "url": ""}],
}
def reg_block(name):
    opts = json.dumps(REG[name], ensure_ascii=False)
    return f'''<section class="sec reg" id="register"><div class="wrap narrow c"><h2>הרשמה למרחב</h2>
<p>רוצים להצטרף? אפשר להירשם ולשלם כאן, בכמה צעדים קצרים.</p>
<p class="cta"><button class="btn" type="button" data-reg="{_html.escape(name)}" data-opts="{_html.escape(opts)}">להרשמה</button></p></div></section>'''

def space_page(fn, name, tagline, intro, items, heading, extra, imgs, note="", kicker="מרחב", pre="", gallery=None, gallery_top="", h1=None):
    body = hero(h1 or name, f"{tagline}", imgs[0][0], imgs[0][1], kicker) + pre
    body += f'''<section class="sec"><div class="wrap two">
<div><h2>על המרחב</h2><p>{intro}</p><h3>{heading}</h3>{bullets(items)}{extra}</div>
{slot(imgs[1][0], imgs[1][1], "4/5")}
</div></section>
{reg_block(name)}
<section class="sec alt"><div class="wrap"><h2>גלריה</h2>
{gallery_top}<div class="grid3">{"".join(slot(f, l, "1/1") for f,l in (gallery or imgs[2:5]))}</div>
<p class="muted">מקום לתמונות ולסרטונים מהמפגשים. תמונות משתתפים יפורסמו רק בהסכמתם.</p></div></section>
<section class="sec"><div class="wrap narrow"><h2>שאלות נפוצות</h2>
<details><summary>למי זה מתאים?</summary><p>[יושלם: למי המרחב מיועד ומה לא צריך להביא איתכם.]</p></details>
<details><summary>מה קורה במפגש?</summary><p>[יושלם: תיאור מפגש טיפוסי.]</p></details>
<details><summary>איך מצטרפים?</summary><p>אפשר לפנות דרך <a href="contact.html">טופס יצירת הקשר</a> או לבחור מפגש קרוב בלוח <a href="events.html">האירועים</a>.</p></details>
{note}
</div></section>
<section class="cta-band"><div class="wrap"><h2>רוצים לשמוע עוד?</h2><p><a class="btn" href="contact.html">בואו ניפגש</a></p></div></section>'''
    return body

pages = {}

# ---------------- HOME ----------------
# Card descriptions: " | " marks a phrase; lines only break between phrases so the text reads cleanly.
gates = [("kol-hanshama.html","קול הנשמה<span class=\"spark\">✨</span><span class=\"h3-sub\">מסע של ריפוי, רוגע והתחדשות</span>","צלילים ותדרים מרפאים, | שירת נשמה חיה, | רייקי עדין ורפואות שמאניות עתיקות | יוצרים חוויה עמוקה של הרפיה, | שחרור ואיזון | הגוף, הנפש והתודעה.","gate-kol.jpg","צלילים וכלי נגינה"),
 ("livui.html","ליווי והכוונה רוחנית","ליווי בתהליכי התעוררות | ושינוי תודעתי, | להשתחרר מדפוסים ישנים | ולבחור בדרך חדשה.","gate-livui.jpg","ליווי רוחני"),
 ("veahavat-lach.html","ואהבת לך<span class=\"h3-sub\">המרחב הנשי 🌹</span>","העוטף והמחבק | שכל אישה זקוקה לו.<br>כל מה שיכול לתמוך בך | ולקרב אותך עוד קצת לעצמך.","gate-veahavat.jpg","מסע נשי"),
 ("bechazara-leahava.html","<span class=\"h3-pre\">אישאישה</span>בחזרה לאהבה<span class=\"spark\">❤️</span><span class=\"h3-sub\">ליווי ואימון זוגי | זוגיות מעשית</span>","להעמקת הקשר, | חידוש הקרבה והאינטימיות, | פיתוח תקשורת מקרבת | ורכישת כלים מעשיים | ליצירת זוגיות מיטיבה ומחוברת.","gate-bechazara.jpg","זוגיות וחיבור"),
 ("derech-haahava.html","דרך האהבה","היכרויות וחיבורים אמיתיים | בדרך ליצירת זוגיות בריאה.","gate-derech.jpg","מפגש היכרות"),
 ("mishkan.html","המשכן<span class=\"h3-sub\">ועשו לי מקדש ושכנתי בתוככם</span>","המרחב ברעננה | שבו מתרחשים רוב המפגשים והסדנאות, | המקום שממנו האישה יוצרת.","gate-mishkan.jpg","המשכן ברעננה")]
def phrases(d):
    return "<br>".join(" ".join(f'<span class="ph">{x.strip()}</span>' for x in line.split("|")) for line in d.split("<br>"))
def gate_card(h,n,d,img,lab):
    d = phrases(d)
    if h:
        return f'<a class="card" href="{h}">{slot(img, lab, "4/5")}<h3>{n}</h3><p>{d}</p><span class="more">להיכנס למרחב ←</span></a>'
    return f'<div class="card">{slot(img, lab, "4/5")}<h3>{n}</h3><p>{d}</p></div>'
cards = "".join(gate_card(*g) for g in gates)
pages["index.html"] = ("ברוכים הבאים הביתה", "מרחבי ריפוי, חיבור והיזכרות בתדר של אהבה. הבית הדיגיטלי של מירב מאור.", "index.html", f'''
<section class="vhero">
<figure class="vslot">
<video autoplay muted loop playsinline preload="auto" aria-hidden="true"><source src="images/hero-video.mp4" type="video/mp4" media="(min-width: 768px), (orientation: landscape)"><source src="images/hero-video-mobile.mp4" type="video/mp4" onerror="this.closest('video').remove()"></video>
<noscript><style>.vslot video{{opacity:1}}</style></noscript></figure>
</section>
<section class="intro"><div class="wrap narrow c"><h1>מירב מאור</h1>
<p class="lead">מרחבי ריפוי, חיבור והיזכרות בתדר של אהבה</p>
<p class="home-tag">ברוכים הבאים הביתה</p>
<p>מתחת לכל התפקידים, האמונות והסיפורים שאספנו בדרך נמצאת המהות האמיתית שלנו.</p>
<p>לצאת מהאוטומט ולהשתחרר מתבניות ישנות, להרחיב את התודעה ולבחור בחיים מתוך חופש, מודעות ואהבה.</p>
<p>אני מירב מאור, אשת רפואה שמאנית, מורת דרך רוחנית ומאמנת זוגית שמלווה תהליכים אישיים וזוגיים.</p>
<p>בעבודתי אני משלבת חוכמה שמאנית עתיקה וידע רוחני ותודעתי, רייקי וצלילים ותדרים מרפאים, קול ותנועה, יחד עם ליווי ואימון זוגי. כך נוצרים מרחבים שבהם אפשר להשתחרר מהמוכר, להתחבר לעצמנו ולהיזכר במהות האמיתית שלנו.</p>
<p class="home-close"><span class="hc-en" dir="ltr">We are here to remember</span>ברוכים הבאים הביתה 🌿</p>
<p class="cta"><a class="btn" href="#gates">בואו להכיר את המרחבים שלי</a> <a class="btn ghost" href="story.html">להכיר את הסיפור שלי</a></p></div></section>
<section class="sec" id="gates"><div class="wrap"><h2 class="c">העולמות של העשייה שלי</h2><div class="grid4">{cards}</div></div></section>
<section class="sec alt"><div class="wrap two">
{slot("mishkan-home.jpg","המרחב החדש ברעננה","4/3")}
<div><p class="kicker">המשכן</p><h2>"ועשו לי מקדש ושכנתי בתוככם"</h2>
<p>המשכן הוא המרחב ברעננה שבו מתרחשים רוב המפגשים והסדנאות, המקום שממנו האישה יוצרת.</p>
<p><a class="btn" href="mishkan.html">להכיר את המשכן</a></p></div></div></section>
<section class="sec"><div class="wrap two rev">
<div><p class="kicker">הסיפור שלי</p><h2>מגשרת בין עולמות</h2>
<p>הדרך שלי עוברת בין הגוף לרוח, בין המילים לשתיקה, בין הצליל לריפוי ובין האדם לעצמו ולאחר. אני מורת דרך רוחנית, אשת רפואה שמאנית ומאמנת זוגית. מתוך הדרך והמפגשים התגבשה בי השליחות ליצור מרחבים שבהם אנשים יכולים להקשיב, להתחבר ולהיזכר במהות שלהם.</p>
<p><a class="btn ghost" href="story.html">לסיפור המלא</a></p></div>
{slot("story-home.jpg","תמונה אישית של מירב","4/5")}</div></section>
<section class="sec alt"><div class="wrap"><h2 class="c">אירועים קרובים</h2>
<div class="grid3">
<article class="ev">{slot("event-1.jpg","תמונת אירוע","16/10")}<h3>שם האירוע</h3><p class="muted">תאריך ושעה · מיקום</p><a class="btn small" href="events.html">פרטים והרשמה</a></article>
<article class="ev">{slot("event-2.jpg","תמונת אירוע","16/10")}<h3>שם האירוע</h3><p class="muted">תאריך ושעה · מיקום</p><a class="btn small" href="events.html">פרטים והרשמה</a></article>
<article class="ev">{slot("event-3.jpg","תמונת אירוע","16/10")}<h3>שם האירוע</h3><p class="muted">תאריך ושעה · מיקום</p><a class="btn small" href="events.html">פרטים והרשמה</a></article>
</div></div></section>
<section class="cta-band"><div class="wrap"><h2>הקהילה</h2><p>הצטרפו לקהילה של אנשים שמבקשים לחיות בחיבור, להעמיק את הקשר עם עצמם ועם אחרים וליצור עוד אהבה בחיים.</p><p><a class="btn" href="contact.html">להצטרף לקהילה</a></p></div></section>
''')

# ---------------- STORY ----------------
pages["story.html"] = ("הסיפור שלי", "הסיפור של מירב מאור: אהבה היא הדרך. מורת דרך רוחנית, אשת רפואה שמאנית ומאמנת זוגית, מגשרת בין עולמות.", "story.html", f'''
<section class="story-top"><div class="wrap">
<img class="story-photo" src="images/story-top.jpg" alt="מירב מאור">
<div class="story-head c"><p class="story-hello">נעים מאוד, אני מירב מאור</p><h1>הסיפור שלי ❤️</h1><p class="lead">אהבה היא הדרך</p></div>
</div></section>
<section class="sec story-first"><div class="wrap two">
<div class="story-text">
<p>אני מאמינה שאהבה היא הרבה מעבר לרגש. היא כוח חיים, תדר ותודעה שאפשר לבחור לחיות מתוכם.</p>
<p>אהבה היא כוח שיש בו יכולת לרפא, לחבר, לפתוח את הלב ולהאיר גם את המקומות החשוכים ביותר בתוכנו.</p>
<p>היא לא רק משהו שאנחנו מחפשים מחוץ לעצמנו, אלא משהו שאנחנו יכולים לגלות, לטפח ולחיות מתוכו. היא הדרך שבה אנחנו פוגשים את עצמנו, את האחר ואת העולם.</p>
<p>האמונה הזו אינה רק תפיסת עולם עבורי. היא נולדה מתוך מסע החיים שלי. מתוך התמודדות עם כאב, אובדן, שברים, סיפורים משפחתיים ודפוסים שעוברים מדור לדור. מתוך המקומות שבהם הייתי צריכה למצוא מחדש את הבית בתוכי, לגלות את האהבה שבתוכי וללמוד להישען על הכוח הזה כדי להחלים, לצמוח ולבחור בחיים.</p>
<p>במהלך הדרך הבנתי שהחזרה לאהבה היא גם חזרה לעצמנו. אל המקום הפנימי שבו אנחנו יכולים לפגוש את כל חלקי הווייתנו בחמלה, לקבל את הסיפור שלנו וליצור מתוכו אפשרות חדשה.</p>
</div>
<div class="stack">{slot("story-1.jpg","תמונה מהדרך","4/5")}</div>
</div></section>
<section class="sec alt"><div class="wrap two">
<div class="story-text"><h2>מגשרת בין עולמות</h2>
<p>הדרך שלי עוברת בין הגוף לרוח, בין החומר לתודעה, בין המילים לשתיקה, בין הצליל לריפוי ובין האדם לעצמו ולאחר.</p>
<p><b>אני מורת דרך רוחנית, אשת רפואה שמאנית ומאמנת זוגית.</b></p>
<p>בעבודתי אני פוגשת את האדם על רבדיו השונים: הגוף, הנפש, הרוח והנשמה. אני משלבת חוכמה שמאנית עתיקה, ידע רוחני ותודעתי, עבודה עם אנרגיות של אור ואהבה, רייקי, צלילים ותדרים מרפאים, שירת נשמה ותנועה, לצד תהליכי ליווי ואימון זוגי.</p>
<p>אני נמשכת למפגש שבין עולמות, בין האנרגיה הנשית והגברית, בין השכינה לבורא, בין האור לאהבה. אני חוקרת את החיבורים שבין הסיפור האישי שלנו לסיפורים המשפחתיים והבין-דוריים, ואת האפשרות לפגוש אותם ממקום חדש של מודעות, חמלה וריפוי.</p>
<p>מתוך הדרך הזו נולדה השליחות שלי: ליצור מרחבים של ריפוי, חיבור והתחדשות. מרחבים שבהם אפשר לעצור, להקשיב, להרפות, להרגיש, להיזכר ולגלות מחדש את הכוחות הטמונים בתוכנו.</p>
<p>לאורך השנים יצרתי והנחיתי ריטריטים ומסעות של היזכרות, שבהם הזמנתי אנשים לשוב הביתה אל עצמם, לפגוש את הלב ולגלות שהאהבה שאותה חיפשו כל כך הרבה פעמים בחוץ, נמצאת גם בתוכם.</p>
</div>
<div class="stack">{slot("story-2.jpg","תמונה עם כלי נגינה","4/5")}</div>
</div></section>
<section class="sec"><div class="wrap narrow c story-close">
<p class="lead">אני מאמינה שכולנו כאן כדי להיזכר.</p>
<p>להיזכר מי אנחנו מעבר לסיפורים שסיפרנו לעצמנו, מעבר לפחדים ולדפוסים שירשנו, ולגלות מחדש את הכוח לחיות מתוך אהבה.</p>
<p class="story-final">כי אהבה היא לא רק היעד.<br>היא הדרך, היא הבחירה והיא כוח הריפוי הכי חזק שקיים ביקום.</p>
<p class="story-en" dir="ltr">We are here to remember.</p>
</div></section>
<section class="sec alt"><div class="wrap"><h2 class="c">רגעים מהדרך</h2><div class="grid3">{slot("story-hands.jpg","ידיים במעגל","1/1")}{slot("kol-sing.jpg","שירת נשמה","1/1")}{slot("derech-g1.jpg","חיבוק קבוצתי","1/1")}{slot("story-mic.jpg","מירב בטבע","1/1")}{slot("veahavat-g1.jpg","חיבוק","1/1")}{slot("gate-livui.jpg","ליד האגם","1/1")}{slot("veahavat-g2.jpg","רייקי, יד על הלב","1/1")}{slot("veahavat-g4.jpg","אם ובת","1/1")}{slot("veahavat-g6.jpg","מעגל קלפים","1/1")}</div></div></section>
<section class="cta-band"><div class="wrap"><h2>נשמח להכיר</h2><p class="cta"><a class="btn" href="contact.html">לפנייה אישית</a> <a class="btn ghost" href="events.html">למפגשים הקרובים</a></p></div></section>
''')

# ---------------- MISHKAN ----------------
pages["mishkan.html"] = ("המשכן", "המשכן: המרחב ברעננה, המקום שבו מתרחשים רוב המפגשים והסדנאות. בית למפגשים, מעגלים, סדנאות ותהליכים.", "mishkan.html", f'''
{hero("המשכן","ועשו לי מקדש ושכנתי בתוככם. המרחב ברעננה, המקום שבו מתרחשים רוב המפגשים והסדנאות, המקום ממנו האישה יוצרת.","mishkan-hero.jpg","המרחב החדש (או הדמיה)","ברעננה")}
<section class="sec"><div class="wrap two">
<div><h2>בית שמאפשר לעצור</h2><p>המשכן הוא בית למפגשים שמאפשרים לעצור את מרוץ היומיום ולהתחבר מחדש למהות. כאן מתקיימים:</p>
{bullets(["מעגלי שירה וצלילים מרפאים","מפגשי קול ותנועה","סדנאות התפתחות ורוח","מפגשים לפנויים ולפנויות","מרחבים ותהליכים לנשים","מפגשים לזוגות","טקסים, מפגשים מיוחדים ואירועים קהילתיים"])}</div>
{slot("mishkan-1.jpg","תמונה של המרחב","4/5")}</div></section>
<section class="sec alt"><div class="wrap"><h2>גלריית המרחב</h2><div class="grid3">{slot("mishkan-2.jpg","תמונה","4/3")}{slot("mishkan-3.jpg","תמונה","4/3")}{slot("mishkan-4.jpg","תמונה","4/3")}{slot("mishkan-5.jpg","תמונה","4/3")}{slot("mishkan-6.jpg","תמונה","4/3")}{slot("mishkan-7.jpg","תמונה","4/3")}</div>
<p class="muted">התמונות יתווספו לאחר שהמרחב יתגבש.</p></div></section>
<section class="sec"><div class="wrap narrow"><h2>לוח מפגשים</h2><p>המפגשים הקרובים במשכן יפורסמו ב<a href="events.html">עמוד האירועים</a>.</p>
<h2>פרטי הגעה</h2><p class="draft">[פרטי המיקום יפורסמו בהתאם להחלטה.]</p>
<h2>שאלות נפוצות</h2>
<details><summary>איפה נמצא המשכן?</summary><p>ברעננה. הכתובת המדויקת תפורסם בהמשך.</p></details>
<details><summary>איך נרשמים למפגש?</summary><p>דרך <a href="events.html">לוח האירועים</a> או <a href="contact.html">טופס ההתעניינות</a>.</p></details>
</div></section>
<section class="cta-band"><div class="wrap"><h2>מתעניינים במשכן?</h2><p><a class="btn" href="contact.html">השאירו פרטים</a></p></div></section>
''')

# ---------------- SPACES ----------------
pages["livui.html"] = ("ליווי והכוונה רוחנית", "ליווי והכוונה רוחנית: תהליכי התעוררות, שינוי תודעתי, השתחררות מדפוסים ובחירה בדרך חדשה.", "livui.html",
 space_page("", "ליווי והכוונה רוחנית", "התעוררות, שינוי תודעתי ובחירה בדרך חדשה",
 "מתחת לכל התפקידים, האמונות והסיפורים שאספנו בדרך, נמצאת המהות האמיתית שלנו. הליווי וההכוונה הרוחנית הם מרחב לתהליכי התעוררות, שינוי תודעתי, השתחררות מדפוסים ובחירה בדרך חדשה: לצאת מהאוטומט, להשתחרר מתבניות ישנות, להרחיב את התודעה ולבחור בחיים מתוך חופש, מודעות ואהבה.",
 ["תהליכי התעוררות","שינוי תודעתי","השתחררות מדפוסים ומתבניות ישנות","בחירה בדרך חדשה"], "מה כולל הליווי", '<p class="draft">[יושלם: תיאור מלא של הליווי, איך הוא מתנהל ולמי הוא מתאים.]</p>',
 [("gate-livui.jpg","מירב בטבע"),("livui-1.jpg","ליווי אישי"),("livui-2.jpg","תמונה מהטבע"),("livui-3.jpg","מפגש"),("livui-4.jpg","רגע של שקט")]))

WA = "https://wa.me/972503854445"
kol_body = f'''<section class="hero kol-hero"><div class="wrap hero-in">
<div class="hero-txt"><h1>קול הנשמה</h1><p class="lead">מסע בצלילים ובתדרים מרפאים</p>
<p class="cta"><a class="btn" href="{WA}" target="_blank" rel="noopener">לפרטים ותיאום</a></p></div>
<div class="hero-vid"><video src="images/kol-hero.mp4" poster="images/kol-hero-poster.jpg" autoplay muted loop playsinline preload="auto" onclick="this.muted=!this.muted" title="לחיצה להפעלת הקול"></video><p class="vid-hint">לחיצה על הסרטון מפעילה את הקול 🔈</p></div>
</div></section>
<section class="sec kol-after-hero"><div class="wrap two">
<div class="kol-text">
<h2>מתי הפעם האחרונה שבאמת הרשיתם לעצמכםן לעצור הכול ולנוח?</h2>
<p class="lead">בתוך כל המעמסה של חיי היום יום.</p>
<p>אני מזמינה אתכם למרחב של תרפיית צלילים ורטטים חיים, מסע של רוגע, שחרור והתחדשות 🌿</p>
<p>קערות טיבטיות, קערות קריסטל, גונגים, פעמונים וכלי נגינה נוספים, בשילוב שירת נשמה מרפאה, יוצרים מרחב המזמין את הגוף והנפש להרפות, לנוח ולהתאזן.</p>
<p>דווקא מתוך המנוחה העמוקה, הגוף מקבל הזדמנות להתחדש ולאפשר לתהליכי האיזון והריפוי הטבעיים שלו להתרחש.</p>
<p>ניתן לשלב מגע עדין של רייקי, בהתאם לרצון ולנוחות שלכםן.</p>
<p>רפואת צלילים עתיקה, בחוויה שכל אחת ואחד יכולים להתחבר אליה.</p>
<p><b>לא צריך ניסיון, רק להגיע, לשכב, להרפות ולהיות 🌿</b></p>
</div>
{slot("kol-sing.jpg", "מירב שרה", "1/1")}
</div></section>
<section class="sec"><div class="wrap"><h2 class="c">אפשרויות המפגש</h2>
<div class="kinds">
<div class="kind"><img class="kind-img" src="images/kol-personal.jpg" alt="סשן אישי, שוכבים בין הקערות" loading="lazy"><h3>סשן אישי</h3><p class="kind-sub">אחד על אחד</p><p class="kind-price">450 ₪</p><p class="kind-quote">מרחב לעצמך ✨</p><p><b>סשן אישי של צלילים ותדרים מרפאים</b></p><p>מפגש אישי המאפשר מנוחה עמוקה, שחרור והתחדשות דרך מסע בצלילים חיים, שירת נשמה מרפאה ורייקי עדין. חוויה אישית ומותאמת לצרכים שלך, לאיזון הגוף, הנפש והתודעה.</p></div>
<div class="kind"><img class="kind-img" src="images/mikdash.jpg" alt="זוג שוכב במסע צלילים, מקדש הלב" loading="lazy"><h3>סשן זוגי</h3><p class="kind-sub">מקדש הלב 🌹</p><p class="kind-price">800 ₪ לזוג</p><p class="kind-quote">להיזכר כמה קסם יש ברגע הזה שבו שני אנשים עוצרים את מרוץ החיים, מניחים את העולם בחוץ ופשוט מתמסרים לרגע של יחד 🤍</p><p>טקס זוגי לפתיחת הלב, העמקת החיבור והקרבה.</p><p>נפתח בטקס קקאו ונמשיך במסע של צלילים חיים, תדרים מרפאים, שירת נשמה ורייקי עדין.</p><p>מרחב אינטימי ומיוחד לעצור, להתקרב ולפגוש זה את זו מחדש.</p><p class="kind-note">משך המפגש: שעה וחצי עד שעתיים</p></div>
<div class="kind"><img class="kind-img" src="images/kol-1.jpg" alt="חדר מוכן לסשן קבוצתי" loading="lazy"><h3>סשן קבוצתי</h3><p class="kind-sub">קבוצות קטנות, 10 עד 15 משתתפים</p><p class="kind-price">220 ₪ לאדם</p><p>מסע צלילים משותף במעגל אינטימי, בליווי קקאו טקסי חם, שבו כל אחת ואחד מקבלים מקום להרפות, לנוח ולהתחדש.</p><div class="upcoming"><h4>הסשנים הקרובים</h4>
<div class="up-item"><p class="up-date">31/12/2026</p><p class="up-name">סוגרים שנה, קבוצת גברים ונשים</p><p class="up-time">בשעות <span dir="ltr">20:00–22:00</span></p><a class="btn" href="https://wa.me/972503854445?text=%D7%94%D7%99%D7%99%20%D7%9E%D7%99%D7%A8%D7%91%2C%20%D7%90%D7%A9%D7%9E%D7%97%20%D7%9C%D7%94%D7%99%D7%A8%D7%A9%D7%9D%20%D7%9C%D7%A1%D7%A9%D7%9F%20%D7%94%D7%A7%D7%91%D7%95%D7%A6%D7%AA%D7%99%20%D7%91-31/12/2026%20%F0%9F%A4%8D" target="_blank" rel="noopener">להרשמה למפגש</a></div>
<div class="up-item"><p class="up-date">01/01/2027</p><p class="up-name">פותחות שנה, סשן לנשים</p><p class="up-time">בשעות <span dir="ltr">9:30–11:30</span></p><a class="btn" href="https://wa.me/972503854445?text=%D7%94%D7%99%D7%99%20%D7%9E%D7%99%D7%A8%D7%91%2C%20%D7%90%D7%A9%D7%9E%D7%97%20%D7%9C%D7%94%D7%99%D7%A8%D7%A9%D7%9D%20%D7%9C%D7%A1%D7%A9%D7%9F%20%D7%A4%D7%95%D7%AA%D7%97%D7%95%D7%AA%20%D7%A9%D7%A0%D7%94%20%D7%9C%D7%A0%D7%A9%D7%99%D7%9D%20%D7%91-01/01/2027%20%F0%9F%A4%8D" target="_blank" rel="noopener">להרשמה למפגש</a></div>
</div></div>
</div></div></section>
<section class="sec alt"><div class="wrap narrow c kol-info">
<p class="kol-where">📍 רעננה</p>
<h2>מוזמנים להעניק לעצמכםן זמן של מנוחה והתחדשות</h2>
<p>לפרטים ותיאום, שלחו לי הודעה 🤍</p>
<p class="cta"><a class="btn" href="{WA}" target="_blank" rel="noopener">לשליחת הודעה בוואטסאפ</a></p>
</div></section>
<section class="sec"><div class="wrap"><h2 class="c">טעימה מהמפגשים שלנו</h2>
<div class="vgrid"><figure class="vcell"><video src="images/kol-drum.mp4" poster="images/kol-drum-poster.jpg" controls playsinline preload="metadata"></video><figcaption>תוף שמאני לניקוי וטיהור אנרגטי, לשחרור חסימות ולפתיחת הלב</figcaption></figure><figure class="vcell"><video src="images/kol-personal.mp4" poster="images/kol-personal-poster.jpg" controls playsinline preload="metadata"></video><figcaption>סשן אישי</figcaption></figure><figure class="vcell"><video src="images/kol-group.mp4" poster="images/kol-group-poster.jpg" controls playsinline preload="metadata"></video><figcaption>סשן קבוצתי</figcaption></figure></div></div></section>'''
pages["kol-hanshama.html"] = ("קול הנשמה", "קול הנשמה: מסע בצלילים ובתדרים מרפאים. תרפיית צלילים ורטטים חיים, קערות טיבטיות וקריסטל, גונגים ושירת נשמה, ברעננה.", "kol-hanshama.html", kol_body)

pages["derech-haahava.html"] = ("דרך האהבה", "דרך האהבה: מרחב להיכרויות, חיבורים ויצירת זוגיות. מפגשי היכרות, אירועים חברתיים, ליווי וסדנאות לפנויים ולפנויות.", "derech-haahava.html",
 space_page("", "דרך האהבה", "מרחב להיכרויות, חיבורים ויצירת זוגיות",
 "דרך האהבה נולדה מתוך האמונה שאהבה היא דרך, ושמפגש אנושי אמיתי יכול לפתוח דלת לחיבור עמוק ומשמעותי.</p><p>זהו מרחב המאפשר לאנשים להכיר, ליצור חיבורים חדשים ולפתוח את הלב לאפשרות של זוגיות ואהבה.",
 ["מפגשי היכרות וחיבורים לפנויים ולפנויות","אירועים חברתיים ומפגשים ליצירת היכרויות","תהליכי היכרות וליווי בדרך למציאת זוגיות","סדנאות בנושא אהבה, זוגיות ותקשורת מקרבת","מרחבים להתפתחות אישית ולהעמקת ההיכרות עם עצמנו ועם האחר","קהילה של אנשים המבקשים להכניס יותר אהבה לחייהם"], "מה כולל המרחב?", "",
 [("derech-hero.jpg","מפגש חם של אנשים"),("derech-1.jpg","חיבור וקשר"),("derech-2.jpg","סדנה"),("derech-3.jpg","מעגל"),("derech-4.jpg","קהילה")], pre='<section class="sec"><div class="wrap narrow c"><div class="reel"><video src="images/derech-video.mp4" poster="images/derech-video-poster.jpg" controls playsinline preload="metadata"></video></div></div></section>', gallery=[("derech-g%d.jpg" % i, "מהמפגשים") for i in range(1,6)]+[("derech-2.jpg","מעגל")], h1="דרך האהבה ❤️"))

pages["bechazara-leahava.html"] = ("בחזרה לאהבה", "בחזרה לאהבה: ליווי ואימון זוגי, תקשורת, אינטימיות וסדנאות לזוגות.", "bechazara-leahava.html",
 space_page("", "בחזרה לאהבה", "למצוא מחדש את הדרך זה אל זו",
 "מרחב לזוגות המבקשים להעמיק את הקשר, לפתח תקשורת מיטיבה, לחזק אינטימיות ולבנות מערכת יחסים שיש בה יותר הקשבה, בחירה וקרבה.",
 ["ליווי ואימון זוגי","תקשורת והקשבה בתוך קשר","זיהוי דפוסים שמרחיקים בין בני זוג","חיזוק הקרבה והאינטימיות","תהליכים וסדנאות לזוגות","כלים מעשיים להתנהלות זוגית מיטיבה"], "מה כולל המרחב",
 '<p class="muted">הפנייה דיסקרטית, ואפשר לתאם שיחת היכרות דרך <a href="contact.html">טופס יצירת הקשר</a>.</p>',
 [("bechazara-hero.jpg","זוג בקרבה (צילום מכבד)"),("bechazara-1.jpg","תמונה"),("bechazara-2.jpg","תמונה"),("bechazara-3.jpg","תמונה"),("bechazara-4.jpg","תמונה")]))

pages["veahavat-lach.html"] = ("ואהבת לך", "ואהבת לך, המרחב הנשי: הקורס הביתה אל האישה שאת, ריטריט נשים, מעגלי נשים, טקסים שמאניים ומסעות נשיים.", "veahavat-lach.html",
 space_page("", "ואהבת לך", "המרחב הנשי 🌹",
 "מסע ההיזכרות של הנשמה ושל הנקבה. מרחב שבו כל אישה חוזרת הביתה אל עצמה, אל הגוף, אל הלב ואל האישה שהיא. כאן נמצא כל העולם הנשי שלי: קורס, ריטריט, מעגלים, טקסים ומסעות.",
 ["<b>הביתה אל האישה שאת</b>: הקורס. מסע ההיזכרות של הנקבה",
  "<b>ריטריט אישה, פותחות שנה</b>: 01.01.27",
  "<b>ואהבת לך, מעגלי נשים</b>: לקראת לידה, יום הולדת, בת מצווה",
  "<b>טקסים שמאניים ומסעות נשיים</b>"],
 "מה יש במרחב הנשי",
 '<div class="soon"><p class="kicker">הקרוב</p><h3>חגיגת לבנה מלאה יחד</h3><p dir="ltr">Full Moon Celebration</p><p class="draft">[יושלם: תאריך, שעה ומקום]</p></div>',
 [("veahavat-hero.jpg","תמונה נשית"),("veahavat-1.jpg","מעגל נשים"),("veahavat-2.jpg","בת מצווה (מקום לסרטון)"),("veahavat-3.jpg","ריטריט"),("veahavat-4.jpg","טקס")], pre='<section class="sec"><div class="wrap narrow c"><div class="reel"><video src="images/veahavat-video.mp4" poster="images/veahavat-video-poster.jpg" controls playsinline preload="metadata"></video></div></div></section>', gallery=[("veahavat-g%d.jpg" % i, "מהמרחב הנשי") for i in range(1,8)]+[("veahavat-3.jpg","מעגל נשים"),("veahavat-4.jpg","מעגל נשים")], gallery_top='<div class="gal-video"><video src="images/veahavat-circle.mp4" poster="images/veahavat-circle-poster.jpg" controls playsinline preload="metadata"></video><p class="vid-hint">מעגל נשים</p></div>'))

# ---------------- EVENTS ----------------
spaces_filter = ["הכול","קול הנשמה","ליווי והכוונה רוחנית","המשכן","דרך האהבה","בחזרה לאהבה","ואהבת לך","ריטריטים וטקסים"]
pills = "".join(f'<button class="pill{" on" if i==0 else ""}">{s}</button>' for i,s in enumerate(spaces_filter))
evs = "".join(f'''<article class="ev">{slot(f"event-{i}.jpg","תמונת אירוע","16/10")}<p class="tag">{spaces_filter[1+(i%6)] if False else "מרחב"}</p><h3>שם האירוע</h3><p class="muted">תאריך · שעה · מיקום · מחיר</p><p>תיאור קצר של האירוע.</p><a class="btn small" href="contact.html">הרשמה / פנייה</a></article>''' for i in range(1,7))
pages["events.html"] = ("אירועים ומפגשים", "לוח האירועים והמפגשים: סדנאות, מעגלי שירה, מפגשי היכרות, תהליכים לנשים וזוגות וריטריטים.", "events.html", f'''
<section class="page-hd"><div class="wrap"><h1>אירועים ומפגשים</h1><p class="lead">כל הפעילויות הפתוחות להרשמה, במקום אחד.</p></div></section>
<section class="sec"><div class="wrap"><div class="pills">{pills}</div>
<div class="grid3">{evs}</div>
<p class="muted c">אירועים אמיתיים יתווספו כאן. כל אירוע יכלול תמונה, תאריך, מיקום, מחיר לפי הצורך, כפתור הרשמה ואפשרות לרשימת המתנה.</p></div></section>
''')

# ---------------- CONTACT ----------------
pages["contact.html"] = ("יצירת קשר", "בואו ניפגש: טופס פנייה, וואטסאפ ורשתות חברתיות.", "contact.html", f'''
<section class="page-hd"><div class="wrap"><h1>בואו ניפגש</h1><p class="lead">אשמח לשמוע ממך. השאירו פרטים ואחזור אליכם.</p></div></section>
<section class="sec"><div class="wrap two">
<form class="form" id="contact-form" method="post" action="#" data-todo="form-endpoint">
<label>שם<input name="name" required autocomplete="name"></label>
<label>דוא״ל או טלפון<input name="contact" required autocomplete="email"></label>
<label>נושא הפנייה<select name="topic"><option>קול הנשמה</option><option>ליווי והכוונה רוחנית</option><option>דרך האהבה</option><option>בחזרה לאהבה</option><option>ואהבת לך</option><option>המשכן</option><option>אחר</option></select></label>
<label>הודעה<textarea name="message" rows="5"></textarea></label>
<label class="chk"><input type="checkbox" required><span>אני מסכים/ה לשימוש בפרטיי ליצירת קשר, בהתאם ל<a href="privacy.html">מדיניות הפרטיות</a>.</span></label>
<button class="btn" type="submit">שליחה</button>
<p class="form-msg" role="status"></p>
</form>
<div>{slot("contact.jpg","תמונה חמה של מירב","4/5")}
</div></div></section>
''')

pages["privacy.html"] = ("מדיניות פרטיות", "מדיניות הפרטיות של האתר.", "privacy.html", '''
<section class="page-hd"><div class="wrap"><h1>מדיניות פרטיות</h1></div></section>
<section class="sec"><div class="wrap narrow"><p class="draft">[נוסח מדיניות הפרטיות, ביטולים ותנאי הרשמה יושלם בהתאם לאופן שבו המידע נאסף ונשמר.]</p></div></section>''')

for fn,(t,d,act,body) in pages.items():
    open(f"{OUT}/{fn}","w",encoding="utf-8").write(page(fn,t,d,body,act))
print(len(pages),"pages")
