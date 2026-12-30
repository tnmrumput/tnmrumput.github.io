"""Build the three language pages from _src/template.html and _src/app.js.

Run from anywhere:  python _src/build.py
Outputs: index.html (Bahasa Malaysia), en/index.html, zh/index.html,
         sitemap.xml, robots.txt, llms.txt
"""
import html, io, json, os, re

HERE = os.path.dirname(os.path.abspath(__file__))
SITE = os.path.dirname(HERE)
URL = "https://tnmrumput.github.io/"
TODAY = "2026-12-30"

LANGS = {
    "ms": {"path": "", "root": "", "htmllang": "ms", "hreflang": "ms", "og": "ms_MY",
           "title": "Tanam Rumput | Bekal & Tanam Rumput Selangor, KL, N. Sembilan",
           "desc": "Pembekal & servis tanam rumput: rumput karpet (cow grass), mutiara, Jepun & Filipina dari RM1.70 sekeping. Selangor, KL & Negeri Sembilan. WhatsApp 019-607 6000.",
           "hours": "Isnin–Sabtu, 8 pagi–6 petang", "coverage": "Selangor, KL, Negeri Sembilan",
           "footline": "Pembekal & servis tanam rumput · Selangor, Kuala Lumpur, Negeri Sembilan",
           "supply": "Bekal sahaja", "plant": "Bekal & tanam", "per": "sekeping (1 kaki × 2 kaki = 2 kaki persegi)",
           "incl": "Termasuk rumput, kerja meratakan tanah, pasir dan upah tanam."},
    "en": {"path": "en/", "root": "../", "htmllang": "en", "hreflang": "en", "og": "en_MY",
           "title": "Tanam Rumput | Grass Supply & Planting in Selangor, KL, N. Sembilan",
           "desc": "Grass supplier & planting service in Malaysia: cow grass, pearl grass, Japanese & Philippine grass from RM1.70 a piece. Selangor, KL & Negeri Sembilan. WhatsApp 019-607 6000.",
           "hours": "Mon–Sat, 8am–6pm", "coverage": "Selangor, KL, Negeri Sembilan",
           "footline": "Grass supplier & planting service · Selangor, Kuala Lumpur, Negeri Sembilan",
           "supply": "Supply only", "plant": "Supply & planting", "per": "per piece (1 ft × 2 ft = 2 sq ft)",
           "incl": "Grass, ground levelling, sand and planting included."},
    "zh": {"path": "zh/", "root": "../", "htmllang": "zh-Hans", "hreflang": "zh-Hans", "og": "zh_CN",
           "title": "Tanam Rumput | 草皮供应与种植 · 雪兰莪、吉隆坡、森美兰",
           "desc": "马来西亚草皮供应与种草服务：牛草、珍珠草、日本草、菲律宾草，每片 RM1.70 起。服务雪兰莪、吉隆坡和森美兰。WhatsApp 019-607 6000。",
           "hours": "周一至周六，上午 8 点–下午 6 点", "coverage": "雪兰莪、吉隆坡、森美兰",
           "footline": "草皮供应与种草服务 · 雪兰莪、吉隆坡、森美兰",
           "supply": "只供应草皮", "plant": "供应与种植", "per": "每片（1 尺 × 2 尺 = 2 平方尺）",
           "incl": "包含草皮、整地、铺沙和种植工钱。"},
}

GRASS = [  # en, ms, zh, supply, planted, photo
    ("Cow Grass", "Rumput Karpet", "牛草", "1.70", "3.50", "img/cow.jpg"),
    ("Pearl Grass", "Rumput Mutiara", "珍珠草", "2.60", "4.60", "img/pearl.jpg"),
    ("Japanese Grass", "Rumput Jepun", "日本草", "4.50", "6.60", "img/japanese.jpg"),
    ("Philippine Grass", "Rumput Filipina", "菲律宾草", "2.60", "4.60", "img/philippine.jpg"),
]

# Chinese text, keyed by the English text in the template (HTML as written there).
ZH = {
    "Grass types": "草种", "Planting service": "种草服务", "Calculator": "计算器", "Services": "服务",
    "FAQ": "常见问题", "Quote Me": "索取报价",
    "Turf supplier &amp; installer": "草皮供应与种植",
    "Fresh turf, straight to <em>your yard</em>.": "新鲜草皮，直送<em>您的庭院</em>。",
    "We supply and lay live turf for homes, gardens, fields and commercial projects. Cut fresh on the day of delivery.": "我们为住家、花园、草场和商业项目供应并种植活草皮。送货当天新鲜切割。",
    "Estimate my area &amp; cost": "估算面积与价格", "See grass types": "查看草种",
    "grass varieties in stock": "种草皮现货供应", "from cutting to delivery": "从切割到送货",
    "live turf, never old stock": "活草皮，绝非旧货",
    "Catalogue": "草种目录", "Pick the grass that suits your site": "挑选适合您场地的草",
    "Every yard is different. Tell us about your sunlight, foot traffic and budget and we'll recommend the right match.": "每个庭院都不一样。告诉我们日照情况、踩踏频率和预算，我们会为您推荐最合适的草。",
    "We supply it, we plant it, you just water it": "我们供应，我们种植，您只需浇水",
    "The prices below cover both the grass and the planting work. Our crew levels the ground, spreads sand and plants the turf tight and tidy.": "以下价格已包含草皮和种植工钱。我们的团队会整平土地、铺沙，并把草皮铺得紧密整齐。",
    "How much turf do you need?": "您需要多少草皮？",
    "Enter your area's measurements. We add 5% for trimming and edges, then you can send the estimate straight to WhatsApp.": "输入场地尺寸。我们会多加 5% 作为裁切和边角用量，然后您可以把估价直接发到 WhatsApp。",
    "Odd-shaped area? Send us a photo and we'll measure on site for free.": "场地形状不规则？发照片给我们，我们可免费上门测量。",
    "Grass type": "草种", "Length": "长度", "Width": "宽度", "Unit": "单位", "Installation": "种植",
    "Feet (ft)": "尺 (ft)", "Metres (m)": "米 (m)",
    "Supply only": "只供应草皮", "Supply &amp; install": "供应与种植",
    "Area (+5%)": "面积（+5%）", "Pieces (1 × 2 ft)": "片数（1 × 2 尺）", "Price per piece": "每片价格",
    "Estimate": "估价", "Send estimate on WhatsApp": "把估价发到 WhatsApp",
    "Estimate only. Final price depends on location, site access and quantity.": "仅供参考。最终价格视地点、场地进出条件和数量而定。",
    "More than dropping off grass": "不只是送草皮",
    "Turf supply": "草皮供应",
    "Fresh turf slabs delivered to your site, from a single home lawn to wholesale orders.": "新鲜草皮直接送到您的场地，无论是一个住家庭院还是批发订单。",
    "We clear the site, level the ground, spread sand and lay the turf tight and tidy.": "我们清理场地、整平土地、铺沙，并把草皮铺得紧密整齐。",
    "Ground preparation": "整地准备",
    "Topsoil, river sand and levelling work so your new lawn roots quickly.": "提供表土、河沙和整平工程，让新草皮更快扎根。",
    "Maintenance": "草地保养",
    "Scheduled mowing, fertilising and weed treatment for homes and commercial premises.": "为住家和商业场所提供定期剪草、施肥和除杂草服务。",
    "How it works": "订购流程", "From first message to green lawn": "从第一条信息到绿油油的草地",
    "Send your measurements": "发送尺寸",
    "WhatsApp us the size or a few photos of your area.": "用 WhatsApp 把场地尺寸或几张照片发给我们。",
    "Get a quote": "获取报价",
    "We confirm the grass type, quantity and delivery date.": "我们确认草种、数量和送货日期。",
    "Cut &amp; deliver": "切割与送货",
    "Turf is cut fresh and trucked to you the same day.": "草皮新鲜切割，当天用罗里送到。",
    "Lay &amp; water": "种植与浇水",
    "Our crew installs it, or you lay it yourself with our care guide.": "由我们的团队种植，或您按照我们的护理指南自己铺种。",
    "Questions we hear a lot": "常见问题解答",
    "How often should I water new turf?": "新草皮要多久浇一次水？",
    "Twice a day, morning and evening, for the first two weeks. After that once a day is enough, and you can skip it when it rains.": "头两个星期每天浇两次，早晚各一次。之后每天一次就够了，下雨天可以不浇。",
    "Which grass copes with shade?": "哪种草比较耐阴？",
    "Pearl grass and cow grass tolerate shade best. Japanese and Philippine grass need full sun to stay dense.": "珍珠草和牛草最耐阴。日本草和菲律宾草需要充足日照才能保持浓密。",
    "When can I walk on it?": "什么时候可以踩上去？",
    "Keep off it for two to three weeks so the roots can knit into the soil.": "头两到三个星期尽量不要踩踏，让草根有时间扎进土里。",
    "Is there a minimum order?": "有最低订购量吗？",
    "Yes, the minimum depends on your delivery location. Message us and we'll confirm.": "有，最低订购量视送货地点而定。WhatsApp 我们确认即可。",
    "Can I lay it myself?": "我可以自己铺吗？",
    "Absolutely. Every supply-only order comes with a short ground-prep and laying guide.": "当然可以。每份只供应草皮的订单都会附上简单的整地与铺种指南。",
    "Ready for a greener yard?": "准备好拥有更绿的庭院了吗？",
    "Send us your measurements and we'll reply with a quote the same day.": "把尺寸发给我们，我们会在当天回复报价。",
    "WhatsApp us": "WhatsApp 联系我们",
    "Phone": "电话", "Email": "电邮", "Hours": "营业时间", "Coverage": "服务地区",
    "Fresh turf. Tidy work.": "新鲜草皮，做工整齐。",
    "Photo credits (cropped):": "图片来源（经裁剪）：",
}

esc = lambda t: html.escape(t, quote=True)
read = lambda p: io.open(p, encoding="utf-8").read()


def write(rel, text):
    path = os.path.join(SITE, rel)
    os.makedirs(os.path.dirname(path), exist_ok=True)
    io.open(path, "w", encoding="utf-8", newline="\n").write(text)


def localise(tpl, lang):
    """Replace every element carrying data-bm with its text in `lang`."""
    missing = []

    def sub(m):
        tag, before, bm, after, inner = m.groups()
        if lang == "en":
            text = inner
        elif lang == "ms":
            text = html.unescape(bm).replace("&", "&amp;")
        else:
            text = ZH.get(inner)
            if text is None:
                missing.append(inner)
                text = inner
        return f"<{tag}{before}{after}>{text}</{tag}>"

    out = re.sub(r'<(\w+)([^<>]*?) data-bm="([^"]*)"([^<>]*)>(.*?)</\1>', sub, tpl, flags=re.S)
    if missing:
        raise SystemExit("Missing Chinese text for:\n  " + "\n  ".join(missing))
    assert "data-bm" not in out
    return out


def static_cards(lang, kind):
    L, i = LANGS[lang], {"en": 0, "ms": 1, "zh": 2}[lang]
    rows = []
    for g in GRASS:
        name = g[i]
        alt = " · ".join(n for k, n in enumerate(g[:3]) if k != i)
        if kind == "supply":
            rows.append(f'<article class="card"><div class="card-body"><h3>{name} · {alt}</h3><p>{esc(L["supply"])}: RM {g[3]} {L["per"]}</p></div></article>')
        else:
            rows.append(f'<article class="card"><div class="card-body"><h3>{esc(L["plant"])}: {name} · {alt}</h3><p>RM {g[4]} {L["per"]}. {L["incl"]}</p></div></article>')
    return "\n        " + "\n        ".join(rows) + "\n      "


def seo_head(lang, page):
    L = LANGS[lang]
    offers = []
    for en, ms, zh, sup, ins, img in GRASS:
        offers.append({"@type": "Offer", "name": f"{en} ({ms}, {zh}) – supply only / bekal sahaja", "price": sup, "priceCurrency": "MYR",
                       "description": "Per piece, 1 ft x 2 ft (2 sq ft)",
                       "itemOffered": {"@type": "Product", "name": f"{en} ({ms}, {zh})", "image": URL + img}})
        offers.append({"@type": "Offer", "name": f"{en} ({ms}, {zh}) – supply & planting / bekal & tanam", "price": ins, "priceCurrency": "MYR",
                       "description": "Per piece, 1 ft x 2 ft (2 sq ft), grass and planting included",
                       "itemOffered": {"@type": "Service", "name": f"{en} planting service (tanam {ms.lower()}, {zh}种植)"}})
    faq = re.findall(r"<details><summary>(.*?)</summary><p>(.*?)</p></details>", page)
    assert len(faq) == 5, len(faq)
    plain = lambda t: html.unescape(re.sub("<[^>]+>", "", t))
    ld = [
        {"@context": "https://schema.org", "@type": "LocalBusiness", "@id": URL + "#business", "name": "Tanam Rumput",
         "alternateName": ["Tanam Rumput Malaysia", "TNM Rumput"], "url": URL, "image": URL + "img/hero.jpg",
         "description": LANGS["en"]["desc"], "telephone": "+60196076000", "email": "tnmrumput@gmail.com",
         "priceRange": "RM1.70 – RM6.60 per piece", "currenciesAccepted": "MYR", "knowsLanguage": ["ms", "en", "zh"],
         "areaServed": [{"@type": "AdministrativeArea", "name": "Selangor"}, {"@type": "City", "name": "Kuala Lumpur"},
                        {"@type": "AdministrativeArea", "name": "Negeri Sembilan"}],
         "address": {"@type": "PostalAddress", "addressCountry": "MY"},
         "contactPoint": {"@type": "ContactPoint", "telephone": "+60196076000", "contactType": "sales",
                          "availableLanguage": ["Malay", "English", "Chinese"], "url": "https://wa.me/60196076000"},
         "hasOfferCatalog": {"@type": "OfferCatalog", "name": "Grass supply and planting", "itemListElement": offers}},
        {"@context": "https://schema.org", "@type": "FAQPage", "inLanguage": L["htmllang"],
         "mainEntity": [{"@type": "Question", "name": plain(q), "acceptedAnswer": {"@type": "Answer", "text": plain(a)}} for q, a in faq]},
    ]
    alts = "\n".join(f'<link rel="alternate" hreflang="{v["hreflang"]}" href="{URL}{v["path"]}">' for v in LANGS.values())
    ogalts = "\n".join(f'<meta property="og:locale:alternate" content="{v["og"]}">' for k, v in LANGS.items() if k != lang)
    return f'''<title>{esc(L["title"])}</title>
<meta name="description" content="{esc(L["desc"])}">
<link rel="canonical" href="{URL}{L["path"]}">
{alts}
<link rel="alternate" hreflang="x-default" href="{URL}">
<meta name="robots" content="index, follow, max-image-preview:large">
<meta property="og:type" content="website">
<meta property="og:site_name" content="Tanam Rumput">
<meta property="og:title" content="{esc(L["title"])}">
<meta property="og:description" content="{esc(L["desc"])}">
<meta property="og:url" content="{URL}{L["path"]}">
<meta property="og:image" content="{URL}img/hero.jpg">
<meta property="og:locale" content="{L["og"]}">
{ogalts}
<meta name="twitter:card" content="summary_large_image">
<meta name="geo.region" content="MY">
<meta name="geo.placename" content="Selangor, Kuala Lumpur, Negeri Sembilan">
<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>'''


def build():
    tpl, app = read(os.path.join(HERE, "template.html")), read(os.path.join(HERE, "app.js"))
    for lang, L in LANGS.items():
        page = localise(tpl, lang)
        page = page.replace("<!--GRASS_STATIC-->", static_cards(lang, "supply")).replace("<!--SERVICE_STATIC-->", static_cards(lang, "service"))
        page = page.replace("__HOURS__", L["hours"]).replace("__COVERAGE__", L["coverage"]).replace("__FOOTLINE__", esc(L["footline"]))
        page = page.replace("__HTMLLANG__", L["htmllang"]).replace("__ROOT__", L["root"])
        for k in LANGS:
            page = page.replace(f"__ON_{k}__", ' class="on" aria-current="page"' if k == lang else "")
        page = page.replace("__HOME__", L["root"] or "./")
        page = page.replace("/*APP*/", app.replace("__LANG__", lang).replace("__ROOT__", L["root"]))
        page = page.replace("<!--SEO-->", seo_head(lang, page))
        left = re.findall(r"__[A-Z_a-z]+__|<!--[A-Z_]+-->", page)
        assert not left, left
        write(L["path"] + "index.html", page)
        print("built", L["path"] + "index.html", len(page))

    urls = "".join(
        f'  <url><loc>{URL}{L["path"]}</loc><lastmod>{TODAY}</lastmod>'
        + "".join(f'<xhtml:link rel="alternate" hreflang="{v["hreflang"]}" href="{URL}{v["path"]}"/>' for v in LANGS.values())
        + "</url>\n" for L in LANGS.values())
    write("sitemap.xml", '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">\n' + urls + "</urlset>\n")
    write("robots.txt", f"User-agent: *\nAllow: /\n\nSitemap: {URL}sitemap.xml\n")
    table = "\n".join(f"| {en} ({ms}, {zh}) | RM {s} | RM {p} |" for en, ms, zh, s, p, _ in GRASS)
    write("llms.txt", f"""# Tanam Rumput

> Tanam Rumput is a grass (turf) supplier and planting service in Malaysia, serving Selangor, Kuala Lumpur and Negeri Sembilan. Customers browse the website and order or ask for a quote on WhatsApp. (Pembekal rumput dan servis tanam rumput. 马来西亚草皮供应与种草服务。)

- Website (Bahasa Malaysia): {URL}
- Website (English): {URL}en/
- Website (中文): {URL}zh/
- WhatsApp / phone: +60 19-607 6000 (https://wa.me/60196076000)
- Email: tnmrumput@gmail.com
- Languages: Bahasa Malaysia, English, Chinese

## Prices (RM per piece; 1 piece = 1 ft x 2 ft = 2 sq ft)

| Grass | Supply only (bekal sahaja) | Supply & planting (bekal & tanam) |
|---|---|---|
{table}

Prices are estimates; the final price depends on location, site access and quantity.

## Services

- Turf supply and delivery
- Grass planting (ground levelling, sand, planting)
- Ground preparation (topsoil, river sand, levelling)
- Lawn maintenance (mowing, fertilising, weed control)
""")


if __name__ == "__main__":
    build()
