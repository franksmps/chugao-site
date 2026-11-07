#!/usr/bin/env python3
# build_i18n.py  -- CHUGAO multilingual static build
# Reads src/*.html, translates via main.js T dictionary, emits per-language
# subdirectory pages (/zh/, /es/ ...) with hreflang + absolute asset paths.
import os, re, json, subprocess, sys, time, datetime
import html as html_lib
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from i18n_subpages import apply_translations
from blog_meta import BLOG_META
from page_meta import PAGE_META, apply_heading_overrides
from blog_body_zh import BLOG_BODY
import importlib.util as _ilu
import os as _os

def _load_market_blog_bodies():
    """Wire the 6 orphaned market-language blog-body modules (es/pt/ru/fr/de/ar
    for blog-6/7/8). They are data-only files that mutate a module-global
    BLOG_BODY without ever declaring it, so we inject the shared dict and exec
    them. The translations were authored but never imported -- dead code until
    now. This finally ships native blog bodies for the 3 flagship Field Notes
    posts across all 10 non-English public languages."""
    _here = _os.path.dirname(_os.path.abspath(__file__))
    for _f in ('_blog_body_es.py', '_blog_body_pt.py', '_blog_body_ru.py',
               '_blog_body_fr.py', '_blog_body_de.py', '_blog_body_ar.py'):
        _p = _os.path.join(_here, _f)
        if not _os.path.exists(_p):
            continue
        _spec = _ilu.spec_from_file_location('blog_body_mkt_' + _f, _p)
        _mod = _ilu.module_from_spec(_spec)
        _mod.BLOG_BODY = BLOG_BODY  # same dict object; their BLOG_BODY['xx']={} lands here
        try:
            _spec.loader.exec_module(_mod)
        except Exception as _e:
            print('WARN: could not load', _f, repr(_e))

_load_market_blog_bodies()


def _load_zh_ja_ko_it_blog_bodies():
    """Extend BLOG_BODY['zh'|'ja'|'ko'|'it'] with the blog-1..5 / blog-9..14
    bodies. blog_body_zh.py already declares the four sub-dicts (holding
    blog-6/7/8), so these files MUST only assign new keys -- re-declaring
    BLOG_BODY['zh'] = {} would wipe the existing 3 posts per language."""
    _here = _os.path.dirname(_os.path.abspath(__file__))
    for _f in ('_blog_body_zh.py', '_blog_body_ja.py',
               '_blog_body_ko.py', '_blog_body_it.py'):
        _p = _os.path.join(_here, _f)
        if not _os.path.exists(_p):
            continue
        _spec = _ilu.spec_from_file_location('blog_body_cjk_' + _f, _p)
        _mod = _ilu.module_from_spec(_spec)
        _mod.BLOG_BODY = BLOG_BODY  # same dict; only NEW keys are added
        try:
            _spec.loader.exec_module(_mod)
        except Exception as _e:
            print('WARN: could not load', _f, repr(_e))

_load_zh_ja_ko_it_blog_bodies()

REPO = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(REPO, 'src')
# Prefer the managed Node runtime, but fall back to whatever `node` is on PATH
# so the build does not break when the managed version directory is renamed.
def _find_node():
    import glob
    cands = sorted(glob.glob(r"C:/Users/Admin/.workbuddy/binaries/node/versions/*/node.exe"))
    return cands[-1] if cands else 'node'


NODE = _find_node()
EXTRACT = os.path.join(REPO, 'extract_i18n.cjs')
MAIN_JS = os.path.join(REPO, 'main.js')
I18N_JSON = os.path.join(REPO, 'i18n.json')
DOMAIN = 'https://www.chugaopower.com'

BCP = {'en':'en','zh':'zh-CN','es':'es','fr':'fr','de':'de','pt':'pt','ru':'ru','ja':'ja','ko':'ko','ar':'ar','it':'it'}

# (code, ISO letters for flag, native name)
LANGS_META = [
  ('en','EN','English'),
  ('zh','CN','简体中文'),
  ('es','ES','Español'),
  ('fr','FR','Français'),
  ('de','DE','Deutsch'),
  ('pt','PT','Português'),
  ('ru','RU','Русский'),
  ('ja','JP','日本語'),
  ('ko','KR','한국어'),
  ('ar','SA','العربية'),
  ('it','IT','Italiano'),
]
LANGS = [c for c,_,_ in LANGS_META]

# Publicly advertised languages. All 11 are now public per owner request
# (2026-09-07 follow-up): English + zh + the 6 SUBTR market languages (es/pt/
# ru/fr/de/ar) + ja/ko/it. Every language's inner-page body is translated in
# SUBTR (186 entries each); ja/ko/it are AI translations pending native review
# but are surfaced like the others. Revert to a subset by editing this list.
PUBLIC_LANGS = ['en', 'zh', 'es', 'pt', 'ru', 'fr', 'de', 'ar', 'ja', 'ko', 'it']
PUBLIC_LANGS_META = [m for m in LANGS_META if m[0] in PUBLIC_LANGS]

# OGP wants language_TERRITORY (en_US), not the bare codes hreflang uses.
OG_LOCALE = {'en':'en_US','zh':'zh_CN','es':'es_ES','fr':'fr_FR','de':'de_DE',
             'pt':'pt_BR','ru':'ru_RU','ja':'ja_JP','ko':'ko_KR','ar':'ar_AE','it':'it_IT'}

# Breadcrumb root label. This is the ONLY string authored here: every other
# structured-data value is reused from existing, already-reviewed translations.
CRUMB_HOME = {'en':'Home','zh':'首页','es':'Inicio','fr':'Accueil','de':'Startseite',
              'pt':'Início','ru':'Главная','ja':'ホーム','ko':'홈','ar':'الرئيسية','it':'Home'}

# Source pages that fan out to ALL languages (full localization available).
# Content is English-only until T keys are translated, but fanning out keeps the
# language switcher links valid (no 404) across the whole site.
LOCALIZED = {'index', 'about', 'certs', 'faq',
             'products/adapters', 'products/indoor', 'products/ip65', 'products/ip67',
             # Individual SKU spec pages (first 16 hero models) -- fan out so the
             # language switcher stays valid and long-tail model queries index.
             'products/cgm-12w', 'products/cgm-24w', 'products/cgm-36w', 'products/cgm-60w',
             'products/c-100w', 'products/c-200w', 'products/cgc-100w', 'products/cgc-200w',
             'products/cgc-400w', 'products/cgb-200w',
             'products/cgf-24w', 'products/cgf-100w', 'products/cgf-200w', 'products/cgf-400w',
             'products/fyg-400w', 'products/fyg-600w',
             # Remaining homepage-listed models (round 2) -- link every product-card
             # model name on the homepage to its own spec page.
             'products/cgm-6w', 'products/cgm-48w', 'products/cgm-72w',
             'products/c-60w', 'products/cgc-48w', 'products/cgb-100w', 'products/cgb-400w',
             'products/cgf-36w', 'products/cgf-60w', 'products/cgf-150w', 'products/cgf-300w',
             'blog', 'blog-1', 'blog-2', 'blog-3', 'blog-4', 'blog-5',
             'blog-6', 'blog-7', 'blog-8',
             'blog-9', 'blog-10', 'blog-11', 'blog-12', 'blog-13', 'blog-14', 'blog-15',
             'products', 'oem-odm'}

def flag(letters):
    base = 0x1F1E6
    return ''.join(chr(base + ord(c) - ord('A')) for c in letters)

# ---------- URL helpers ----------
def abs_url(u):
    if not u:
        return u
    if u.startswith(('http://','https://','//','/','#','?','mailto:','tel:','data:','javascript:')):
        return u
    if u.startswith('./'):
        u = u[2:]
    if u.startswith('../'):
        u = u[3:]
    return '/' + u.lstrip('/')

def abs_srcset(v):
    out = []
    for part in v.split(','):
        part = part.strip()
        toks = part.split()
        if toks:
            toks[0] = abs_url(toks[0])
        out.append(' '.join(toks))
    return ', '.join(out)

# ---------- transforms ----------
def translate(html, T, lang):
    t = T.get(lang, T['en'])
    def repl(m):
        tag, attrs, inner = m.group(1), m.group(2), m.group(3)
        km = re.search(r'data-i18n="([^"]+)"', attrs)
        if not km:
            return m.group(0)
        key = km.group(1)
        val = t.get(key)
        if val is None:
            val = T['en'].get(key, inner)
        return f'<{tag}{attrs}>{val}</{tag}>'
    return re.sub(r'<([a-zA-Z0-9]+)([^>]*?data-i18n="[^"]*"[^>]*)>(.*?)</\1>', repl, html, flags=re.S)

RTL_LANGS = {"ar", "fa", "he", "ur", "yi", "dv"}

def set_html_lang(html, bcp):
    lang_code = bcp.split("-")[0].lower()
    dir_attr = ' dir="rtl"' if lang_code in RTL_LANGS else ""
    return re.sub(r'<html[^>]*>', f'<html lang="{bcp}"{dir_attr}>', html, count=1)

def esc_attr(s):
    return s.replace('&', '&amp;').replace('"', '&quot;')

def set_title_desc(html, META, lang):
    meta = META.get(lang, META.get('en', {}))
    if meta.get('title'):
        title = meta['title']
        html = re.sub(r'<title>[^<]*</title>', f'<title>{title}</title>', html, count=1)
        html = re.sub(r'<meta property="og:title" content="[^"]*"',
                      f'<meta property="og:title" content="{esc_attr(title)}"', html, count=1)
        html = re.sub(r'<meta name="twitter:title" content="[^"]*"',
                      f'<meta name="twitter:title" content="{esc_attr(title)}"', html, count=1)
    if meta.get('desc'):
        d = meta['desc']
        html = re.sub(r'<meta name="description" content="[^"]*"',
                      f'<meta name="description" content="{esc_attr(d)}"', html, count=1)
        html = re.sub(r'<meta property="og:description" content="[^"]*"',
                      f'<meta property="og:description" content="{esc_attr(d)}"', html, count=1)
        html = re.sub(r'<meta name="twitter:description" content="[^"]*"',
                      f'<meta name="twitter:description" content="{esc_attr(d)}"', html, count=1)
    return html

# ---------- TDK length normalization (SEO safety net) ----------
def _trim_title(t, limit=62):
    """Trim an over-long <title> to <=limit chars, preferring a clean cut:
    drop a trailing brand/suffix separator, then cut at the last clause delimiter."""
    t = (t or '').strip()
    if len(t) <= limit:
        return t
    for sep in (' | ', ' — ', ' - '):
        if sep in t:
            left = t.rsplit(sep, 1)[0]
            if len(left) >= 30 and len(left) <= limit:
                return left
    head = t[:limit]
    for d in (': ', ' — ', ' – ', ', ', '. ', '; '):
        i = head.rfind(d)
        if i >= 30:
            return head[:i].rstrip(' -|—,:;')
    cut = head.rsplit(' ', 1)[0]
    return cut.rstrip(' -|—,')

def _trim_desc(d, limit=160):
    d = (d or '').strip()
    if len(d) <= limit:
        return d
    cut = d[:limit].rsplit(' ', 1)[0]
    return cut.rstrip(' -|—,')

def trim_meta(html):
    """Enforce title<=62 and description<=160 on every emitted page so Google
    never truncates our SERP snippets. Applied uniformly across all languages
    and survives future rebuilds."""
    m = re.search(r'<title>([^<]*)</title>', html)
    if m:
        t = _trim_title(m.group(1))
        html = re.sub(r'<title>[^<]*</title>', f'<title>{t}</title>', html, count=1)
        html = re.sub(r'<meta property="og:title" content="[^"]*"',
                      f'<meta property="og:title" content="{esc_attr(t)}"', html)
        html = re.sub(r'<meta name="twitter:title" content="[^"]*"',
                      f'<meta name="twitter:title" content="{esc_attr(t)}"', html)
    m2 = re.search(r'<meta name="description" content="([^"]*)"', html)
    if m2:
        d = _trim_desc(m2.group(1))
        html = re.sub(r'<meta name="description" content="[^"]*"',
                      f'<meta name="description" content="{esc_attr(d)}"', html, count=1)
        html = re.sub(r'<meta property="og:description" content="[^"]*"',
                      f'<meta property="og:description" content="{esc_attr(d)}"', html)
        html = re.sub(r'<meta name="twitter:description" content="[^"]*"',
                      f'<meta name="twitter:description" content="{esc_attr(d)}"', html)
    return html

def set_jsonld_lang(html, bcp):
    # json.dumps emits '"inLanguage": "en"' (with a space); tolerate both forms.
    return re.sub(r'("inLanguage"\s*:\s*)"en"', rf'\1"{bcp}"', html)

def set_jsonld_headline(html, headline):
    """Re-point the Article JSON-LD 'headline' at the page's localized <h1>.

    The blog generator bakes the Article schema into src/ with an English
    'headline' (its p['h1']); nothing localized it, so localized pages kept an
    English rich-result headline. Only the Article schema carries a 'headline'
    key (BreadcrumbList uses 'name'), so a single targeted substitution is safe.
    The replacement is passed via a lambda so backslashes in the JSON-escaped
    string are never re-interpreted as regex escapes.
    """
    if not headline:
        return html
    rep = json.dumps(headline, ensure_ascii=False)
    return re.sub(r'("headline"\s*:\s*)"(?:[^"\\]|\\.)*"',
                  lambda m: m.group(1) + rep, html, count=1)

def strip_old_hreflang(html):
    html = re.sub(r'<link rel="alternate" hreflang="[^"]*" href="[^"]*"\s*/?>\n?', '', html)
    html = re.sub(r'<link rel="canonical" href="[^"]*"\s*/?>\n?', '', html)
    return html

def inject_hreflang(html, page_url, langs):
    links = []
    for l in langs:
        href = DOMAIN + (page_url if l == 'en' else '/' + l + page_url)
        links.append(f'  <link rel="alternate" hreflang="{l}" href="{href}" />')
    links.append(f'  <link rel="alternate" hreflang="x-default" href="{DOMAIN + page_url}" />')
    return re.sub(r'(</title>)', r'\1\n' + '\n'.join(links), html, count=1)

def inject_canonical(html, page_url, lang):
    url = page_url if lang == 'en' else '/' + lang + page_url
    canon = f'  <link rel="canonical" href="{DOMAIN + url}" />'
    return re.sub(r'(</title>)', r'\1\n' + canon, html, count=1)

def inject_og_locale(html, lang):
    loc = OG_LOCALE.get(lang, BCP[lang].replace('-', '_'))
    tags = [f'  <meta property="og:locale" content="{loc}" />']
    for l in PUBLIC_LANGS:
        if l == lang:
            continue
        alt = OG_LOCALE.get(l, BCP[l].replace('-', '_'))
        tags.append(f'  <meta property="og:locale:alternate" content="{alt}" />')
    return re.sub(r'(</title>)', r'\1\n' + '\n'.join(tags), html, count=1)

# ---------- og:url / twitter:image ----------
def get_og_image(html):
    m = re.search(r'<meta property="og:image" content="([^"]*)"', html)
    return m.group(1) if m else DOMAIN + '/images/factory.jpg'

def inject_og_url(html, page_url, lang):
    full = DOMAIN + (page_url if lang == 'en' else '/' + lang + page_url)
    tag = f'  <meta property="og:url" content="{full}" />'
    # NOTE: the match must swallow the closing '>' -- the replacement tag ends
    # with '/>'. Matching only up to the quote used to leak the original '>'
    # as a bare text node, which forced the browser to close <head> early and
    # render the trailing og:image metas (plus the stray '>') at the top of
    # <body> on every page.
    if re.search(r'<meta property="og:url" content="[^"]*"\s*/?>', html):
        return re.sub(r'<meta property="og:url" content="[^"]*"\s*/?>', tag.strip(), html, count=1)
    return re.sub(r'(</title>)', r'\1\n' + tag, html, count=1)

def inject_twitter_image(html, og_image):
    tag = f'  <meta name="twitter:image" content="{og_image}" />'
    if re.search(r'<meta name="twitter:image" content="[^"]*"\s*/?>', html):
        html = re.sub(r'<meta name="twitter:image" content="[^"]*"\s*/?>', tag.strip(), html, count=1)
    else:
        html = re.sub(r'(</title>)', r'\1\n' + tag, html, count=1)
    if 'name="twitter:card"' not in html:
        html = re.sub(r'(</title>)', r'\1\n  <meta name="twitter:card" content="summary_large_image" />', html, count=1)
    return html

def set_rss_link(html, lang):
    """Point the blog feed <link rel=alternate type=rss+xml> at this language's
    per-language feed (feed.xml for en, feed-{lang}.xml otherwise) and localize
    its title attribute. Pages without an RSS link are returned unchanged."""
    if 'application/rss+xml' not in html:
        return html
    href = DOMAIN + ('/feed.xml' if lang == 'en' else '/feed-%s.xml' % lang)
    bm = BLOG_META.get('blog', {}).get(lang, {})
    title = re.sub(r'\s*\|\s*CHUGAO.*$', '', bm.get('title', '') or '').strip() or 'CHUGAO Field Notes'

    def repl(m):
        tag = re.sub(r'href="[^"]*"', 'href="%s"' % href, m.group(0))
        if 'title=' in tag:
            tag = re.sub(r'title="[^"]*"', 'title="%s"' % title.replace('"', '&quot;'), tag)
        return tag
    return re.sub(r'<link[^>]*type="application/rss\+xml"[^>]*>', repl, html)

# ---------- structured data ----------
def get_h1_text(html):
    m = re.search(r'<h1[^>]*>(.*?)</h1>', html, flags=re.S)
    if not m:
        return None
    return html_lib.unescape(re.sub(r'<[^>]+>', '', m.group(1))).strip()

def inject_jsonld(html, obj, ident):
    payload = json.dumps(obj, ensure_ascii=False, separators=(',', ':'))
    block = f'<script type="application/ld+json" id="{ident}">\n{payload}\n</script>'
    return re.sub(r'(</head>)', lambda m: block + '\n' + m.group(1), html, count=1)

def build_breadcrumb(lang, page_url, h1):
    base = DOMAIN + ('' if lang == 'en' else '/' + lang)
    return {
        "@context": "https://schema.org",
        "@type": "BreadcrumbList",
        "inLanguage": BCP[lang],
        "itemListElement": [
            {"@type": "ListItem", "position": 1,
             "name": CRUMB_HOME.get(lang, 'Home'), "item": base + '/'},
            {"@type": "ListItem", "position": 2, "name": h1, "item": base + page_url},
        ],
    }

def rewrite_urls(html):
    def fix(m):
        attr, q, val = m.group(1), m.group(2), m.group(3)
        return f'{attr}{q}{abs_url(val)}{q}'
    html = re.sub(r'(\b(?:src|href|poster|data-src)=)("|\')([^"\']*)\2', fix, html)
    def fixss(m):
        attr, q, val = m.group(1), m.group(2), m.group(3)
        return f'{attr}{q}{abs_srcset(val)}{q}'
    html = re.sub(r'(\bsrcset=)("|\')([^"\']*)\2', fixss, html)
    return html

def inject_switcher(html, lang, page_url='/'):
    # Anchor fallback: each language item carries a real href so navigation works
    # even if main.min.js fails to execute. goLang() still enhances (preserves hash).
    def href_for(l):
        return page_url if l == 'en' else '/' + l + page_url
    dd = ''.join(
        f'<a class="lang-item{" active" if l==lang else ""}" id="lang-{l}" '
        f'href="{href_for(l)}" onclick="goLang(\'{l}\')">'
        f'<span class="lang-flag">{flag(letters)}</span>'
        f'<span class="lang-name">{native}</span></a>'
        for (l, letters, native) in PUBLIC_LANGS_META)
    mob = ''.join(
        f'<a href="{href_for(l)}" onclick="goLang(\'{l}\');closeMobileMenu()" id="ml-{l}"'
        f'{" class=\"active\"" if l==lang else ""}>{l.upper()}</a>'
        for (l, letters, native) in PUBLIC_LANGS_META)
    html = html.replace('<!--LANG_DROPDOWN-->', dd)
    html = html.replace('<!--LANG_MOBILE-->', mob)
    html = re.sub(r'<span id="current-lang">[^<]*</span>',
                  f'<span id="current-lang">{lang.upper()}</span>', html)
    return html

# ---------- Knocket live-chat widget ----------
# Tencent TRTC free Live Chat. Injected at EMIT time, never written into src/
# templates, so a rebuild is idempotent and every language page gets exactly
# one copy just before </body>. Placed after apply_translations / rewrite_urls /
# trim_meta so the SUBTR substring replacements and URL rewrites cannot touch
# the widget URL. Theme, welcome text and online status are hot-updated from
# the Knocket console (console.trtc.io) -- no code change needed later.
KNOCKET_SNIPPET = ('<script src="https://trtc.io/knocket-sdk/sdk.js'
                   '?identifier=0ecd469fe07dfba919&v=1794034303758" async></script>')

# The SDK bundle is 3.09 MB. Long-form Field Notes articles are read-only
# content with a low chat-intent, and each of the 15 posts fans out to 11
# languages (165 URLs). Skipping them removes ~500 MB of aggregate mobile
# transfer while keeping the widget on every commercial page (home, products,
# SKUs, about, certs, faq, oem-odm, contact, 404, blog index).
KNOCKET_SKIP_PREFIXES = ('blog-',)

def inject_knocket(html, name=''):
    """Add the Knocket widget once, immediately before </body>, except on
    long-form blog articles where the 3 MB bundle is not worth the cost."""
    if any(name.startswith(p) for p in KNOCKET_SKIP_PREFIXES):
        return html
    if 'knocket-sdk' in html:          # idempotent guard
        return html
    idx = html.rfind('</body>')
    if idx == -1:
        return html
    return html[:idx] + KNOCKET_SNIPPET + '\n' + html[idx:]


def wrap_spec_tables(html):
    """Wrap every .spec-table in a horizontally scrollable region.

    Done at EMIT time (not in gen_pages.py / src templates) so all 34 templates
    are covered by one change and SUBTR's tag-scoped keys such as
    '<td>3 Years</td>' stay byte-identical. Runs after apply_translations.
    """
    if 'class="table-scroll"' in html:   # idempotent guard
        return html
    def _wrap(m):
        table = m.group(0)
        # Homepage already ships its own inline overflow wrapper; don't nest.
        pre = html[max(0, m.start() - 120):m.start()]
        if 'overflow-x:auto' in pre or 'table-wrap' in pre:
            return table
        return ('<div class="table-scroll" tabindex="0">\n'
                + table + '\n</div>')
    return re.sub(r'<table class="spec-table">.*?</table>', _wrap, html,
                  flags=re.S)


def out_path(page_base, lang):
    if page_base == '/':
        return 'index.html' if lang == 'en' else f'{lang}/index.html'
    base = page_base[1:]
    if lang == 'en':
        return os.path.join(base, 'index.html')
    return os.path.join(lang, base, 'index.html')

def build_page(rel_html, T, META):
    name = rel_html[:-5]                 # strip .html
    url = '/' if name == 'index' else '/' + name
    page_url = url if url.endswith('/') else url + '/'
    src_path = os.path.join(SRC, rel_html)
    with open(src_path, encoding='utf-8') as f:
        raw = f.read()
    name = rel_html[:-5]
    fan_out = name in LOCALIZED
    target_langs = LANGS if fan_out else ['en']
    alts = {}
    files = {}
    for lang in target_langs:
        html = translate(raw, T, lang)
        html = apply_translations(html, lang)
        html = apply_heading_overrides(html, name, lang)
        # Native-translated article bodies for the 3 newest Field Notes posts
        # (blog-6/7/8). Their English source is fanned out to every language,
        # but zh/ja/ko/it get a natively-translated body. Swap the whole
        # <main> block per language (ja/ko/it are AI translations, pending
        # native review). es/pt/ru/fr/de/ar get native bodies too (authored
        # earlier but never wired in). en keeps the English body.
        if name in BLOG_BODY.get(lang, {}):
            html = re.sub(r'<main class="article">.*?</main>',
                          BLOG_BODY[lang][name], html, count=1, flags=re.S)
        html = set_html_lang(html, BCP[lang])
        if name == 'index':
            html = set_title_desc(html, META, lang)
        elif name in BLOG_META and lang in BLOG_META[name]:
            # P1-3: localize blog <title>/description for the 6 full SUBTR langs
            # (es/pt/ru/fr/de/ar). en + zh/ja/ko/it keep the English template text.
            html = set_title_desc(html, BLOG_META[name], lang)
        elif name in PAGE_META and lang in PAGE_META[name]:
            # Buyer-intent TDK for the 4 product-line pages (en + 6 market langs).
            html = set_title_desc(html, PAGE_META[name], lang)
        html = set_jsonld_lang(html, BCP[lang])
        html = strip_old_hreflang(html)
        html = inject_hreflang(html, page_url, PUBLIC_LANGS)
        html = inject_canonical(html, page_url, lang)
        html = inject_og_locale(html, lang)
        html = inject_og_url(html, page_url, lang)
        html = inject_twitter_image(html, get_og_image(html))
        html = rewrite_urls(html)
        html = inject_switcher(html, lang, page_url)
        html = set_rss_link(html, lang)
        # Breadcrumb only. Product / FAQPage schema already come from gen_pages.py
        # and are localized in place by apply_translations; emitting them again
        # here would create duplicate, conflicting schema.
        h1 = get_h1_text(html)
        if name != 'index' and h1:
            # Localize the baked-in Article "headline" to the page's <h1> (which
            # the per-language BLOG_BODY swap above already localized).
            html = set_jsonld_headline(html, h1)
            html = inject_jsonld(html, build_breadcrumb(lang, page_url, h1), 'jsonld-breadcrumb')
        html = trim_meta(html)
        html = wrap_spec_tables(html)
        html = inject_knocket(html, name)
        out_rel = out_path(url, lang)
        out_abs = os.path.join(REPO, out_rel)
        os.makedirs(os.path.dirname(out_abs), exist_ok=True)
        with open(out_abs, 'w', encoding='utf-8') as f:
            f.write(html)
        alts[lang] = DOMAIN + (page_url if lang == 'en' else '/' + lang + page_url)
        files[lang] = out_rel
    return {'canonical': DOMAIN + page_url, 'alts': alts, 'page': page_url,
            'fan_out': fan_out, 'files': files}

def lastmod_for(rel):
    """W3C date from the generated file's mtime; falls back to build time."""
    ts = None
    if rel:
        try:
            ts = os.path.getmtime(os.path.join(REPO, rel))
        except OSError:
            ts = None
    if ts is None:
        ts = time.time()
    return datetime.datetime.fromtimestamp(ts).strftime('%Y-%m-%d')

def priority_for(page):
    """Relative crawl priority by page type (0.0-1.0)."""
    if page == '/':
        return '1.0'
    if page.startswith('/products/'):
        return '0.9'
    if page in ('/about/', '/certs/', '/faq/'):
        return '0.7'
    if page == '/blog/':
        return '0.6'
    if page.startswith('/blog-'):
        return '0.5'
    return '0.5'

def build_sitemap(entries):
    out = []
    out.append('<?xml version="1.0" encoding="UTF-8"?>')
    out.append('<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" '
               'xmlns:xhtml="http://www.w3.org/1999/xhtml">')
    for e in entries:
        files = e.get('files', {})
        if e['fan_out']:
            # Emit one <url> per language, each carrying the full hreflang set.
            for l in PUBLIC_LANGS:
                if l not in e['alts']:
                    continue
                out.append('  <url>')
                out.append(f'    <loc>{e["alts"][l]}</loc>')
                out.append(f'    <lastmod>{lastmod_for(files.get(l, ""))}</lastmod>')
                out.append(f'    <priority>{priority_for(e["page"])}</priority>')
                for la in PUBLIC_LANGS:
                    if la in e['alts']:
                        out.append(f'    <xhtml:link rel="alternate" hreflang="{la}" href="{e["alts"][la]}" />')
                out.append(f'    <xhtml:link rel="alternate" hreflang="x-default" href="{e["alts"]["en"]}" />')
                out.append('  </url>')
        else:
            out.append('  <url>')
            out.append(f'    <loc>{e["canonical"]}</loc>')
            out.append(f'    <lastmod>{lastmod_for(files.get("en", ""))}</lastmod>')
            out.append(f'    <priority>{priority_for(e["page"])}</priority>')
            out.append('  </url>')
    out.append('</urlset>')
    with open(os.path.join(REPO, 'sitemap.xml'), 'w', encoding='utf-8') as f:
        f.write('\n'.join(out) + '\n')

def main():
    if not os.path.exists(I18N_JSON):
        r = subprocess.run([NODE, EXTRACT, MAIN_JS, I18N_JSON], capture_output=True, text=True)
        if r.returncode != 0:
            print(r.stderr); sys.exit(1)
    with open(I18N_JSON, encoding='utf-8') as f:
        data = json.load(f)
    T, META = data['T'], data['META']

    entries = []
    for root, _, files in os.walk(SRC):
        for fn in sorted(files):
            if not fn.endswith('.html'):
                continue
            rel = os.path.relpath(os.path.join(root, fn), SRC).replace('\\', '/')
            print('building', rel)
            entries.append(build_page(rel, T, META))
    build_sitemap(entries)
    print(f'Done. {len(entries)} page templates -> {sum(len(e["alts"]) for e in entries)} URLs in sitemap.xml')

if __name__ == '__main__':
    main()
