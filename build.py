# -*- coding: utf-8 -*-
"""
DexoGallery sayt generatori.

Ishlatish:   python build.py
Qachon:      gallery.txt ga yangi rasm qo'shganingizda yoki content.py ni o'zgartirganingizda.

Yaratadi:  index.html, privacy.html, about.html, contact.html, blog.html,
           a/*.html (maqolalar), p/*.html (har bir rasm sahifasi),
           sitemap.xml, pages_i18n.js (barcha tillardagi matnlar)

gallery.txt da ixtiyoriy maydon:   desc: Bu rasm haqida o'zingiz yozgan 2-3 jumlali tavsif
(desc bo'lsa, rasm sahifasida shu matn chiqadi — AdSense uchun yaxshiroq.)
"""
import os, re, json, html
from content import T, ART, ARTICLES

# ====================== SOZLAMALAR (shularni o'zgartiring) ======================
SITE_URL = "https://gallery.dexo.dpdns.org"     # oxirida / bo'lmasin
EMAIL = "xakimovazizbek7777@gmail.com"                # <-- HAQIQIY emailingizni yozing
ADSENSE_CLIENT = ""                              # tasdiqlangach: "ca-pub-XXXXXXXXXXXXXXXX"
# ================================================================================

ROOT = os.path.dirname(os.path.abspath(__file__))
EN = T["en"]
esc = html.escape


def E(s):
    return s.replace("{E}", '<a href="mailto:%s">%s</a>' % (EMAIL, EMAIL))


def write(path, text):
    full = os.path.join(ROOT, path)
    os.makedirs(os.path.dirname(full), exist_ok=True)
    with open(full, "w", encoding="utf-8") as f:
        f.write(text)


# ---------------------------- gallery.txt ----------------------------
def load_items():
    text = open(os.path.join(ROOT, "gallery.txt"), encoding="utf-8-sig").read().replace("\r", "")
    items, seen = [], set()
    for block in re.split(r"\n\s*\n", text):
        d = {}
        for line in block.split("\n"):
            if ":" not in line:
                continue
            k, v = line.split(":", 1)
            d[k.strip().lower()] = v.strip()
        if not d.get("photo"):
            continue
        fname = d["photo"].split("?")[0].rsplit("/", 1)[-1]
        pid = re.sub(r"\.[^.]+$", "", fname)
        if pid in seen:
            print("  ! takroriy fayl nomi o'tkazib yuborildi:", fname)
            continue
        seen.add(pid)
        d["id"] = pid
        nm = (d.get("name") or pid).strip()
        d["title"] = nm[:1].upper() + nm[1:]
        tags, used = [], set()
        for x in d.get("prompt", "").split(","):
            x = x.strip()
            if x and x.lower() not in used:
                used.add(x.lower())
                tags.append(x)
        d["tags"] = tags[:12]
        items.append(d)
    return items


# ---------------------------- umumiy bo'laklar ----------------------------
ADS_HEAD = ('<script async src="https://pagead2.googlesyndication.com/pagead/js/adsbygoogle.js?client=%s" '
            'crossorigin="anonymous"></script>' % ADSENSE_CLIENT) if ADSENSE_CLIENT else ""

SVG_HOME = '<svg viewBox="0 0 24 24" fill="currentColor"><path d="M12 3.2 2.5 10.6a1 1 0 0 0 .6 1.8H4V20a1 1 0 0 0 1 1h4.5a1 1 0 0 0 1-1v-4.8h3v4.8a1 1 0 0 0 1 1H19a1 1 0 0 0 1-1v-7.6h.9a1 1 0 0 0 .6-1.8L12 3.2Z"/></svg>'
SVG_SEARCH = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"><circle cx="11" cy="11" r="7"/><path d="m21 21-4.3-4.3"/></svg>'
SVG_SAVED = '<svg viewBox="0 0 24 24" fill="currentColor"><path d="M6 3a1 1 0 0 0-1 1v17l7-4.5 7 4.5V4a1 1 0 0 0-1-1H6Z"/></svg>'


def head(title, desc, path, pre, og_image=None, extra_head=""):
    canon = SITE_URL + "/" + path
    og = '<meta property="og:image" content="%s">' % esc(og_image, True) if og_image else ""
    return f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0, viewport-fit=cover">
<title>{esc(title)}</title>
<meta name="description" content="{esc(desc, True)}">
<link rel="canonical" href="{canon}">
<meta property="og:title" content="{esc(title, True)}">
<meta property="og:description" content="{esc(desc, True)}">
<meta property="og:url" content="{canon}">
<meta property="og:type" content="website">
{og}
<link rel="stylesheet" href="{pre}index.css">
<link rel="stylesheet" href="{pre}pages.css">
{extra_head}
{ADS_HEAD}
</head>
'''


def topbar(pre):
    return f'''  <header class="topbar">
    <a class="logo" href="{pre}index.html">Dexo<em>Gallery</em></a>
    <div id="langPicker"></div>
  </header>
'''


def footer(pre):
    return f'''  <footer class="site-footer">
    <nav>
      <a href="{pre}privacy.html" data-i18n="f_privacy">{EN["f_privacy"]}</a>
      <a href="{pre}about.html" data-i18n="f_about">{EN["f_about"]}</a>
      <a href="{pre}contact.html" data-i18n="f_contact">{EN["f_contact"]}</a>
      <a href="{pre}blog.html" data-i18n="f_blog">{EN["f_blog"]}</a>
    </nav>
    <p>© 2026 DexoGallery</p>
  </footer>
'''


def bottom_nav(pre, active=""):
    def a(href, label_key, label, svg, key):
        cls = "nav-btn active" if key == active else "nav-btn"
        return f'    <a href="{pre}{href}" class="{cls}" data-i18n-aria="{label_key}" aria-label="{label}">{svg}</a>\n'
    return ('  <nav class="bottom-nav">\n'
            + a("index.html", "nav_home", "Home", SVG_HOME, "home")
            + a("search.html", "nav_search", "Search", SVG_SEARCH, "search")
            + a("saved.html", "nav_saved", "Saved", SVG_SAVED, "saved")
            + '  </nav>\n')


def scripts(pre, extra=""):
    return (f'<script src="{pre}i18n.js"></script>\n<script src="{pre}pages_i18n.js"></script>\n{extra}</body>\n</html>\n')


TOAST = '  <div id="toast" class="toast"></div>\n\n'


# ---------------------------- sahifalar ----------------------------
def text_page(path, key, desc):
    title = EN[key + "_title"]
    out = head(title + " — DexoGallery", desc, path, "")
    out += f'<body data-title-key="{key}_title" data-title-suffix=" — DexoGallery">\n\n' + topbar("")
    out += f'''  <main class="page">
    <h1 data-i18n="{key}_title">{esc(title)}</h1>
    <div data-i18n-html="{key}_html">{E(EN[key + "_html"])}</div>
  </main>

'''
    out += footer("") + bottom_nav("") + TOAST + scripts("")
    write(path, out)


def blog_page():
    out = head(EN["blog_title"] + " — DexoGallery", EN["blog_intro"], "blog.html", "")
    out += '<body data-title-key="blog_title" data-title-suffix=" — DexoGallery">\n\n' + topbar("")
    lis = ""
    for i, slug in enumerate(ARTICLES, 1):
        lis += f'      <li><a href="a/{slug}.html" data-i18n="art{i}_title">{esc(ART["en"]["art%d_title" % i])}</a></li>\n'
    out += f'''  <main class="page">
    <h1 data-i18n="blog_title">{esc(EN["blog_title"])}</h1>
    <p data-i18n="blog_intro">{esc(EN["blog_intro"])}</p>
    <ul class="alist">
{lis}    </ul>
  </main>

'''
    out += footer("") + bottom_nav("") + TOAST + scripts("")
    write("blog.html", out)


def article_pages():
    for i, slug in enumerate(ARTICLES, 1):
        title = ART["en"]["art%d_title" % i]
        body = ART["en"]["art%d_html" % i]
        first = re.sub(r"<[^>]+>", "", body.split("</p>")[0])
        path = "a/%s.html" % slug
        out = head(title + " — DexoGallery", first[:200], path, "../")
        out += f'<body data-title-key="art{i}_title" data-title-suffix=" — DexoGallery">\n\n' + topbar("../")
        out += f'''  <main class="page">
    <a class="back" href="../blog.html" data-i18n="f_blog">{EN["f_blog"]}</a>
    <h1 data-i18n="art{i}_title">{esc(title)}</h1>
    <div data-i18n-html="art{i}_html">{body}</div>
  </main>

'''
        out += footer("../") + bottom_nav("../") + TOAST + scripts("../")
        write(path, out)


def desc_for(it):
    tags = ", ".join(it["tags"][:6])
    return EN["img_desc_tpl"].replace("{name}", it["title"]).replace("{tags}", tags), tags


def picture_pages(items):
    n = len(items)
    for idx, it in enumerate(items):
        path = "p/%s.html" % it["id"]
        custom = it.get("desc", "").strip()
        if custom:
            desc_html = "<p>%s</p>" % esc(custom)
            meta_desc = custom[:200]
        else:
            d, tags = desc_for(it)
            desc_html = '<p data-i18n="img_desc_tpl" data-name="%s" data-tags="%s">%s</p>' % (
                esc(it["title"], True), esc(tags, True), esc(d))
            meta_desc = d[:200]
        item_json = esc(json.dumps({"name": it.get("name", ""), "prompt": it.get("prompt", ""),
                                    "photo": it["photo"]}, ensure_ascii=False), True)
        chips = "".join("<li>%s</li>" % esc(t) for t in it["tags"])
        rel = ""
        for k in range(1, 7):
            o = items[(idx + k) % n]
            if o is it:
                continue
            rel += f'      <li><a href="{o["id"]}.html"><img src="{esc(o["photo"], True)}" alt="{esc(o["title"], True)}" loading="lazy">{esc(o["title"])}</a></li>\n'
        out = head(f'{it["title"]} — Free Wallpaper | DexoGallery', meta_desc, path, "../",
                   og_image=it["photo"],
                   extra_head='<script src="https://telegram.org/js/telegram-web-app.js"></script>')
        out += "<body>\n\n" + topbar("../")
        out += f'''  <main class="page" id="pic" data-item="{item_json}">
    <a class="back" href="../index.html" data-i18n="img_back">{EN["img_back"]}</a>
    <h1>{esc(it["title"])}</h1>
    <img class="hero" src="{esc(it["photo"], True)}" alt="{esc(it["title"], True)}">
    <div class="actions">
      <button id="dlBtn" class="btn" type="button" data-i18n="img_download">{EN["img_download"]}</button>
      <button id="savePin" class="btn ghost" type="button" data-i18n="menu_save_pin">Save pin</button>
    </div>
    {desc_html}
    <h2 data-i18n="img_tags_h">{EN["img_tags_h"]}</h2>
    <ul class="chips">{chips}</ul>
    <h2 data-i18n="img_related_h">{EN["img_related_h"]}</h2>
    <ul class="related">
{rel}    </ul>
  </main>

'''
        out += footer("../") + bottom_nav("../") + TOAST + scripts("../", '<script src="../page.js"></script>\n')
        write(path, out)


def home_page(items):
    out = head("DexoGallery — Free HD & 4K Wallpapers and Beautiful Pictures",
               "DexoGallery is a free gallery of HD and 4K wallpapers and beautiful pictures: nature, cities, cars, animals, food and art. Browse, save and download.",
               "", "", extra_head='<script src="https://telegram.org/js/telegram-web-app.js"></script>')
    out += "<body>\n\n" + topbar("")
    links = "".join('      <li><a href="p/%s.html">%s</a></li>\n' % (it["id"], esc(it["title"])) for it in items)
    out += f'''  <section class="intro">
    <h1 data-i18n="home_h1">{esc(EN["home_h1"])}</h1>
    <p data-i18n="home_lead">{esc(EN["home_lead"])}</p>
  </section>

  <main id="feed" class="masonry"></main>

  <p id="emptyState" class="empty-state" data-i18n="home_empty" hidden>No pictures yet.</p>

  <section class="page home-about">
    <h2 data-i18n="home_about_h">{esc(EN["home_about_h"])}</h2>
    <div data-i18n-html="home_about">{EN["home_about"]}</div>
    <h2 data-i18n="home_all_h">{esc(EN["home_all_h"])}</h2>
    <ul class="plist">
{links}    </ul>
  </section>

'''
    out += footer("") + bottom_nav("", "home") + TOAST + scripts("", '<script src="index.js"></script>\n')
    write("index.html", out)


def sitemap(items):
    urls = ["", "blog.html", "about.html", "contact.html", "privacy.html"]
    urls += ["a/%s.html" % s for s in ARTICLES] + ["p/%s.html" % it["id"] for it in items]
    body = "".join("  <url><loc>%s/%s</loc></url>\n" % (SITE_URL, u) for u in urls)
    write("sitemap.xml", '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + body + "</urlset>\n")


def i18n_js():
    out = ["/* AVTOMATIK: build.py yaratadi — qo'lda tahrirlamang (content.py ni o'zgartiring) */"]
    for code, d in T.items():
        dd = dict(d)
        dd.update(ART.get(code, {}))
        dd = {k: E(v) for k, v in dd.items()}
        out.append("Object.assign(TRANSLATIONS[%s], %s);" % (json.dumps(code), json.dumps(dd, ensure_ascii=False)))
    write("pages_i18n.js", "\n".join(out) + "\n")


if __name__ == "__main__":
    items = load_items()
    home_page(items)
    text_page("privacy.html", "privacy", "DexoGallery privacy policy: what data we collect, cookies, advertising and your choices.")
    text_page("about.html", "about", "About DexoGallery, a free gallery of high-quality wallpapers and pictures.")
    text_page("contact.html", "contact", "Contact DexoGallery for questions, suggestions, partnerships or copyright notices.")
    blog_page()
    article_pages()
    picture_pages(items)
    sitemap(items)
    i18n_js()
    print("Tayyor: %d ta rasm sahifasi, %d ta maqola." % (len(items), len(ARTICLES)))
