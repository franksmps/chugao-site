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
from privacy_body import PRIVACY_BODY, PRIVACY_META
from cgs_data import (CGS_META, CGS_MODELS, CGS_SKU_KEYS, TXT as CGS_TXT,
                      LINE_KEY as CGS_LINE_KEY, cgs_line_body, cgs_sku_body)
from blog_body_zh import BLOG_BODY
from blog_topics import (TOPICS as BLOG_TOPICS, ALL_POSTS as BLOG_POSTS,
                         TOPIC_TEXT as BLOG_TOPIC_TEXT, NAV_LABEL as BLOG_NAV_LABEL,
                         format_date as blog_format_date)
from ui_chrome_i18n import (SIMPLE as UI_SIMPLE, COUNTRIES as UI_COUNTRIES,
                            SKU_SUB as UI_SKU_SUB)
from corp_page_i18n import TEXT as CORP_TEXT, MARKUP as CORP_MARKUP
from b17_i18n import TEXT as B17_TEXT, MARKUP as B17_MARKUP
from mixed_i18n import TEXT as MIXED_TEXT, C200W as MIXED_C200W, C200W_PATTERN as _C200W_RE
from mixed_i18n_extra import (CELL as MIXED_CELL, TEXT2 as MIXED_TEXT2,
                              ALLFOUR as MIXED_ALLFOUR, ALLFOUR_PATTERN as _ALLFOUR_PAT)
_C200W_RE = re.compile(_C200W_RE)
_ALLFOUR_RE = re.compile(_ALLFOUR_PAT, re.S)
_CELL_RE = re.compile(r'(<(?:th|td|h[1-6]|strong|a|span)\b[^>]*>)([^<]+)(</(?:th|td|h[1-6]|strong|a|span)>)')
_MIXED_ORDER = {lg: sorted(pack, key=len, reverse=True) for lg, pack in MIXED_TEXT.items()}
_MIXED2_ORDER = {lg: sorted(pack, key=len, reverse=True) for lg, pack in MIXED_TEXT2.items()}
_CELL_ORDER = {lg: sorted(pack, key=len, reverse=True) for lg, pack in MIXED_CELL.items()}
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
DICTS_JS = os.path.join(REPO, 'i18n_dicts.js')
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
LOCALIZED = {'index', 'about', 'certs', 'faq', 'privacy',
             'products/adapters', 'products/indoor', 'products/ip43', 'products/ip67',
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
LOCALIZED.add(CGS_LINE_KEY)
LOCALIZED.update(CGS_SKU_KEYS)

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

def inject_inline_i18n(html, T, lang):
    """Ship only the active language pack (+ en fallback) inline per page.

    main.min.js used to embed all 11 T dictionaries (90% of its bytes) on every
    page even though each visitor needs one. The build now injects just the two
    relevant packs inline, so main.min.js stays a small cacheable runtime.
    """
    def _pack(code):
        obj = json.dumps(T[code], ensure_ascii=False, separators=(',', ':')).replace('</', '<\\/')
        return 'T.' + code + '=' + obj + ';'

    chunk = 'var T=window.T||{};'
    # Only ship the en fallback when the active pack is actually missing keys.
    if lang == 'en':
        chunk += _pack('en')
    elif lang in T:
        _missing = any(k not in T[lang] for k in T['en'])
        chunk += (_pack('en') if _missing else '') + _pack(lang)
    else:
        chunk += _pack('en')
    inline = '<script>' + chunk + '</script>'
    tag = '<script src="/main.min.js?v=5" defer></script>'
    if tag not in html:
        return html
    return html.replace(tag, inline + tag, 1)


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
    _src = re.search(r'src="([^"]+)"', KNOCKET_SNIPPET).group(1)
    cfg = '<script type="application/json" id="knocket-pending">' + json.dumps({'src': _src}, ensure_ascii=False) + '</script>'
    return html[:idx] + cfg + '\n' + html[idx:]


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


# ---------- conversion layer: consent, privacy, CTA, utility ----------
CONVERSION_TEXT = {
    'en': {
        'cookie_text': 'We use cookies for anonymous analytics and live chat. Nothing third-party loads until you accept.',
        'cookie_decline': 'Decline', 'cookie_accept': 'Accept',
        'privacy_label': 'Privacy policy', 'call_label': 'Call',
        'blog_cta_h': 'Need this for your project?',
        'blog_cta_p': 'Send us your voltage, wattage, quantity and target market. We reply within 1 hour in China business hours.',
        'blog_cta_btn': 'Ask CHUGAO for a quote',
        'ds_btn': 'Print / save datasheet',
        'filter_h': 'Find a model', 'filter_all': 'All', 'filter_low': 'Under 100W',
        'filter_mid': '100-299W', 'filter_high': '300W+', 'filter_ph': 'Type a model, e.g. CGB-100W',
    },
    'zh': {
        'cookie_text': '我们使用 Cookie 进行匿名统计和在线客服。您接受前不会加载任何第三方服务。',
        'cookie_decline': '拒绝', 'cookie_accept': '接受',
        'privacy_label': '隐私政策', 'call_label': '电话',
        'blog_cta_h': '您的项目需要这款电源吗？',
        'blog_cta_p': '告诉我们电压、功率、数量和目标市场。中国工作时间 1 小时内回复。',
        'blog_cta_btn': '向楚高询价',
        'ds_btn': '打印 / 保存规格书',
        'filter_h': '查找型号', 'filter_all': '全部', 'filter_low': '100W 以下',
        'filter_mid': '100-299W', 'filter_high': '300W 以上', 'filter_ph': '输入型号，例如 CGB-100W',
    },
    'es': {
        'cookie_text': 'Usamos cookies para estadísticas anónimas y chat. No se carga ningún tercero hasta que acepte.',
        'cookie_decline': 'Rechazar', 'cookie_accept': 'Aceptar',
        'privacy_label': 'Política de privacidad', 'call_label': 'Llamar',
        'blog_cta_h': '¿Lo necesita para su proyecto?',
        'blog_cta_p': 'Envíenos voltaje, potencia, cantidad y mercado. Respondemos en 1 hora en horario de China.',
        'blog_cta_btn': 'Pedir presupuesto a CHUGAO',
        'ds_btn': 'Imprimir / guardar ficha',
        'filter_h': 'Buscar modelo', 'filter_all': 'Todos', 'filter_low': 'Menos de 100W',
        'filter_mid': '100-299W', 'filter_high': '300W+', 'filter_ph': 'Escriba un modelo, p. ej. CGB-100W',
    },
    'pt': {
        'cookie_text': 'Usamos cookies para estatísticas anónimas e chat. Nenhum terceiro é carregado até aceitar.',
        'cookie_decline': 'Recusar', 'cookie_accept': 'Aceitar',
        'privacy_label': 'Política de privacidade', 'call_label': 'Ligar',
        'blog_cta_h': 'Precisa disto para o seu projeto?',
        'blog_cta_p': 'Envie tensão, potência, quantidade e mercado. Respondemos em 1 hora no horário da China.',
        'blog_cta_btn': 'Pedir orçamento à CHUGAO',
        'ds_btn': 'Imprimir / guardar ficha',
        'filter_h': 'Encontrar modelo', 'filter_all': 'Todos', 'filter_low': 'Menos de 100W',
        'filter_mid': '100-299W', 'filter_high': '300W+', 'filter_ph': 'Escreva um modelo, ex. CGB-100W',
    },
    'ru': {
        'cookie_text': 'Мы используем cookie для анонимной статистики и чата. Сторонние сервисы загружаются только после согласия.',
        'cookie_decline': 'Отклонить', 'cookie_accept': 'Принять',
        'privacy_label': 'Политика конфиденциальности', 'call_label': 'Позвонить',
        'blog_cta_h': 'Нужно это для вашего проекта?',
        'blog_cta_p': 'Пришлите напряжение, мощность, количество и рынок. Отвечаем в течение 1 часа по Китаю.',
        'blog_cta_btn': 'Запросить цену у CHUGAO',
        'ds_btn': 'Печать / сохранить спецификацию',
        'filter_h': 'Найти модель', 'filter_all': 'Все', 'filter_low': 'До 100 Вт',
        'filter_mid': '100-299 Вт', 'filter_high': '300 Вт+', 'filter_ph': 'Введите модель, напр. CGB-100W',
    },
    'fr': {
        'cookie_text': 'Nous utilisons des cookies pour des statistiques anonymes et le chat. Aucun tiers ne se charge avant acceptation.',
        'cookie_decline': 'Refuser', 'cookie_accept': 'Accepter',
        'privacy_label': 'Politique de confidentialité', 'call_label': 'Appeler',
        'blog_cta_h': 'Vous en avez besoin pour votre projet ?',
        'blog_cta_p': 'Envoyez tension, puissance, quantité et marché. Nous répondons sous 1 heure aux heures de Chine.',
        'blog_cta_btn': 'Demander un devis à CHUGAO',
        'ds_btn': 'Imprimer / enregistrer la fiche',
        'filter_h': 'Trouver un modèle', 'filter_all': 'Tous', 'filter_low': 'Moins de 100W',
        'filter_mid': '100-299W', 'filter_high': '300W+', 'filter_ph': 'Saisissez un modèle, ex. CGB-100W',
    },
    'de': {
        'cookie_text': 'Wir verwenden Cookies für anonyme Statistiken und Chat. Drittanbieter laden erst nach Ihrer Zustimmung.',
        'cookie_decline': 'Ablehnen', 'cookie_accept': 'Akzeptieren',
        'privacy_label': 'Datenschutzerklärung', 'call_label': 'Anrufen',
        'blog_cta_h': 'Brauchen Sie das für Ihr Projekt?',
        'blog_cta_p': 'Senden Sie Spannung, Leistung, Menge und Zielmarkt. Wir antworten innerhalb 1 Stunde zu China-Zeit.',
        'blog_cta_btn': 'Angebot von CHUGAO anfragen',
        'ds_btn': 'Datenblatt drucken / speichern',
        'filter_h': 'Modell finden', 'filter_all': 'Alle', 'filter_low': 'Unter 100W',
        'filter_mid': '100-299W', 'filter_high': '300W+', 'filter_ph': 'Modell eingeben, z. B. CGB-100W',
    },
    'ar': {
        'cookie_text': 'نستخدم ملفات تعريف الارتباط للإحصاءات المجهولة والدردشة. لا يُحمّل أي طرف ثالث قبل موافقتك.',
        'cookie_decline': 'رفض', 'cookie_accept': 'قبول',
        'privacy_label': 'سياسة الخصوصية', 'call_label': 'اتصال',
        'blog_cta_h': 'هل تحتاج هذا لمشروعك؟',
        'blog_cta_p': 'أرسل الجهد والقدرة والكمية والسوق المستهدف. نرد خلال ساعة واحدة بتوقيت الصين.',
        'blog_cta_btn': 'اطلب عرض سعر من CHUGAO',
        'ds_btn': 'طباعة / حفظ ورقة المواصفات',
        'filter_h': 'ابحث عن طراز', 'filter_all': 'الكل', 'filter_low': 'أقل من 100 واط',
        'filter_mid': '100-299 واط', 'filter_high': '300 واط+', 'filter_ph': 'اكتب طرازاً، مثلاً CGB-100W',
    },
    'ja': {
        'cookie_text': '匿名統計とチャットのため Cookie を使用します。同意されるまで第三者サービスは読み込みません。',
        'cookie_decline': '拒否', 'cookie_accept': '同意する',
        'privacy_label': 'プライバシーポリシー', 'call_label': '電話',
        'blog_cta_h': 'この製品が必要ですか？',
        'blog_cta_p': '電圧、容量、数量、対象市場をお送りください。中国時間の営業時間内に1時間で返信します。',
        'blog_cta_btn': 'CHUGAO に見積を依頼',
        'ds_btn': '仕様書を印刷 / 保存',
        'filter_h': '型番を探す', 'filter_all': 'すべて', 'filter_low': '100W 未満',
        'filter_mid': '100-299W', 'filter_high': '300W 以上', 'filter_ph': '型番を入力（例：CGB-100W）',
    },
    'ko': {
        'cookie_text': '익명 통계와 채팅을 위해 쿠키를 사용합니다. 동의 전에는 제3자 서비스를 불러오지 않습니다.',
        'cookie_decline': '거부', 'cookie_accept': '동의',
        'privacy_label': '개인정보 처리방침', 'call_label': '전화',
        'blog_cta_h': '프로젝트에 이 제품이 필요하신가요?',
        'blog_cta_p': '전압, 출력, 수량, 대상 시장을 보내주세요. 중국 근무시간 내 1시간 안에 답변합니다.',
        'blog_cta_btn': 'CHUGAO에 견적 요청',
        'ds_btn': '사양서 인쇄 / 저장',
        'filter_h': '모델 찾기', 'filter_all': '전체', 'filter_low': '100W 미만',
        'filter_mid': '100-299W', 'filter_high': '300W 이상', 'filter_ph': '모델 입력, 예: CGB-100W',
    },
    'it': {
        'cookie_text': 'Usiamo cookie per statistiche anonime e chat. Nessun terzo viene caricato prima dell accordo.',
        'cookie_decline': 'Rifiuta', 'cookie_accept': 'Accetta',
        'privacy_label': 'Privacy policy', 'call_label': 'Chiama',
        'blog_cta_h': 'Serve per il tuo progetto?',
        'blog_cta_p': 'Invia tensione, potenza, quantità e mercato. Rispondiamo entro 1 ora negli orari cinesi.',
        'blog_cta_btn': 'Chiedi un preventivo a CHUGAO',
        'ds_btn': 'Stampa / salva scheda tecnica',
        'filter_h': 'Trova un modello', 'filter_all': 'Tutti', 'filter_low': 'Sotto 100W',
        'filter_mid': '100-299W', 'filter_high': '300W+', 'filter_ph': 'Digita un modello, es. CGB-100W',
    },
}


def cv(lang, key):
    return CONVERSION_TEXT.get(lang, CONVERSION_TEXT['en']).get(key, CONVERSION_TEXT['en'][key])


def strip_div_by_id(html, div_id):
    m = re.search(r'<div[^>]*\bid="' + re.escape(div_id) + r'"[^>]*>', html)
    if not m:
        return html
    start = m.start()
    pos = m.end()
    depth = 1
    while pos < len(html):
        nxt = re.search(r'<div\b|</div>', html[pos:])
        if not nxt:
            return html
        token = nxt.group(0)
        abs_pos = pos + nxt.start()
        if token == '<div':
            depth += 1
            pos = pos + nxt.end()
        else:
            depth -= 1
            pos = pos + nxt.end()
            if depth == 0:
                return html[:start] + html[pos:]
    return html


def normalize_gtag(html):
    """One consent stub per page; the GA4 manager script is loaded by the
    consent runtime only after the visitor accepts."""
    html = html.replace('<script async src="https://www.googletagmanager.com/gtag/js?id=G-NV6VNJQ8MY"></script>', '')
    marker = '<!-- Google tag (gtag.js) - GA4 -->'
    while True:
        i = html.find(marker)
        if i == -1:
            break
        s = html.find('<script>', i)
        e = html.find('</script>', s) if s != -1 else -1
        if s == -1 or e == -1:
            break
        html = html[:i] + html[e + len('</script>'):]
    if 'window.dataLayer=window.dataLayer||[]' not in html and 'window.dataLayer = window.dataLayer || []' not in html:
        stub = ('<!-- Google tag (gtag.js) - consent-gated -->\n'
                '<script>\n'
                'window.dataLayer=window.dataLayer||[];\n'
                "function gtag(){dataLayer.push(arguments);}\n"
                "gtag('consent','default',{'ad_storage':'denied','analytics_storage':'denied',"
                "'ad_user_data':'denied','ad_personalization':'denied'});\n"
                "gtag('js',new Date());\n"
                '</script>\n')
        html = re.sub(r'(</head>)', lambda m: stub + m.group(1), html, count=1)
    return html


def strip_legacy_cookie_logic(html):
    marker = '// ---- P1-6: GA4 Cookie consent banner (GDPR) ----'
    while True:
        i = html.find(marker)
        if i == -1:
            break
        e = html.find('\n})();', i)
        if e == -1:
            break
        html = html[:i] + html[e + 1:]
    return html


def inject_privacy_body(html, name, lang):
    if name != 'privacy':
        return html
    body = PRIVACY_BODY.get(lang, PRIVACY_BODY['en'])
    return html.replace('<!--PRIVACY_BODY-->', body, 1)


def set_privacy_meta(html, name, lang):
    if name != 'privacy':
        return html
    m = PRIVACY_META.get(lang, PRIVACY_META['en'])
    title = m['title'].replace('"', '&quot;')
    desc = m['desc'].replace('"', '&quot;')
    html = re.sub(r'<title>.*?</title>', lambda x: '<title>' + title + '</title>', html, count=1, flags=re.S)
    html = re.sub(r'(<meta name="description" content=")[^"]*(")', lambda x: x.group(1) + desc + x.group(2), html, count=1)
    html = re.sub(r'(<meta property="og:title" content=")[^"]*(")', lambda x: x.group(1) + title + x.group(2), html, count=1)
    html = re.sub(r'(<meta property="og:description" content=")[^"]*(")', lambda x: x.group(1) + desc + x.group(2), html, count=1)
    return html


def inject_support_links(html, lang):
    fi = html.find('</footer>')
    if fi == -1:
        return html
    cs = html.rfind('<div class="fc">', 0, fi)
    if cs == -1:
        return html
    ce = html.find('</div>', cs)
    if ce == -1 or ce > fi:
        return html
    col = html[cs:ce]
    add = ''
    if 'tel:+8618933373873' not in col:
        add += '<a href="tel:+8618933373873">+86 189 3337 3873</a>'
    if '/privacy/' not in col:
        add += '<a href="/privacy/">' + cv(lang, 'privacy_label') + '</a>'
    if not add:
        return html
    return html[:ce] + add + html[ce:]


def inject_blog_cta(html, name, lang):
    if not name.startswith('blog-') or 'article-cta' in html:
        return html
    cta = ('<section class="article-cta"><h2>' + cv(lang, 'blog_cta_h') + '</h2>'
           '<p>' + cv(lang, 'blog_cta_p') + '</p>'
           '<div class="article-cta-btns"><a class="btn-p" href="/#inquiry">'
           + cv(lang, 'blog_cta_btn') + '</a>'
           '<a class="btn-s" href="https://wa.me/8618933373873" target="_blank" rel="noopener noreferrer">WhatsApp</a>'
           '</div></section>')
    i = html.rfind('</main>')
    if i == -1:
        return html
    return html[:i] + cta + html[i:]


def inject_datasheet_button(html, name, lang):
    if not name.startswith('products/') or 'ds-print' in html:
        return html
    btn = ('<p class="ds-print"><button type="button" onclick="window.print()">'
           + cv(lang, 'ds_btn') + '</button></p>')
    i = html.rfind('</main>')
    if i == -1:
        return html
    return html[:i] + btn + html[i:]


def inject_model_filter(html, name, lang):
    if name != 'index' or 'sku-filter' in html:
        return html
    bar = ('<div class="sku-filter" id="skuFilter"><label for="skuSearch">'
           + cv(lang, 'filter_h') + '</label><input id="skuSearch" type="search" placeholder="'
           + cv(lang, 'filter_ph') + '"><div class="sku-bands">'
           '<button type="button" data-band="all" class="active">' + cv(lang, 'filter_all') + '</button>'
           '<button type="button" data-band="low">' + cv(lang, 'filter_low') + '</button>'
           '<button type="button" data-band="mid">' + cv(lang, 'filter_mid') + '</button>'
           '<button type="button" data-band="high">' + cv(lang, 'filter_high') + '</button>'
           '</div></div>')
    # Place the finder inside the products section container (.c), right above
    # the model chips it filters. Previously it was injected before <section>,
    # outside .c, so it hugged the left viewport edge and looked detached.
    marker = '<div class="pg">'
    i = html.find(marker)
    if i == -1:
        return html
    html = html[:i] + bar + html[i:]
    js = ("""<script>
(function(){
  var root=document.getElementById('skuFilter'); if(!root) return;
  var input=document.getElementById('skuSearch');
  var btns=root.querySelectorAll('[data-band]');
  var chips=Array.prototype.slice.call(document.querySelectorAll('.pml .pm'));
  var band='all';
  chips.forEach(function(a){
    var m=(a.textContent||'').match(/(\\d+)\\s*W/i);
    var w=m?parseInt(m[1],10):0;
    a.dataset.band=w<100?'low':(w<300?'mid':'high');
  });
  function apply(){
    var q=(input.value||'').trim().toLowerCase();
    chips.forEach(function(a){
      var okBand=band==='all'||a.dataset.band===band;
      var okText=!q||(a.textContent||'').toLowerCase().indexOf(q)!==-1;
      a.style.display=(okBand&&okText)?'':'none';
    });
  }
  input.addEventListener('input',apply);
  btns.forEach(function(b){b.addEventListener('click',function(){
    btns.forEach(function(x){x.classList.remove('active')});
    b.classList.add('active'); band=b.getAttribute('data-band'); apply();
  })});
})();
</script>""")
    i = html.rfind('</body>')
    if i == -1:
        return html
    return html[:i] + js + html[i:]


CONSENT_RUNTIME = """<div id="cookie-banner" class="cookie-banner" role="dialog" aria-live="polite" aria-label="Cookie consent">
  <div class="cb-inner"><p class="cb-text">__COOKIE_TEXT__</p><div class="cb-btns">
  <button id="cookie-decline" class="cb-btn cb-decline" type="button">__DECLINE__</button>
  <button id="cookie-accept" class="cb-btn cb-accept" type="button">__ACCEPT__</button>
  </div></div>
</div>
<script>
(function(){
  var KEY='chugao_cookie_consent', applied=false;
  function read(){try{return localStorage.getItem(KEY)}catch(e){return null}}
  function save(v){try{localStorage.setItem(KEY,v)}catch(e){}}
  function banner(){return document.getElementById('cookie-banner')}
  function show(){var b=banner();if(b)b.classList.add('show')}
  function hide(){var b=banner();if(b)b.classList.remove('show')}
  function loadThirdParty(){
    if(!document.getElementById('ga4-manager')){
      var s=document.createElement('script'); s.id='ga4-manager'; s.async=true;
      s.src='https://www.googletagmanager.com/gtag/js?id=G-NV6VNJQ8MY';
      document.head.appendChild(s);
    }
    var k=document.getElementById('knocket-pending');
    if(k&&!document.getElementById('knocket-live')){
      var q=document.createElement('script'); q.id='knocket-live'; q.async=true;
      try{q.src=JSON.parse(k.textContent||'{}').src||''}catch(e){q.src=''}
      if(q.src) document.body.appendChild(q);
    }
  }
  function grant(){
    if(applied)return; applied=true;
    if(typeof window.gtag==='function'){
      window.gtag('consent','update',{'ad_storage':'granted','analytics_storage':'granted',
        'ad_user_data':'granted','ad_personalization':'granted'});
      window.gtag('config','G-NV6VNJQ8MY');
    }
    loadThirdParty();
  }
  document.addEventListener('DOMContentLoaded',function(){
    var c=read();
    if(c==='accepted'){grant();hide()}
    else if(c==='declined'){hide()}
    else show();
    var a=document.getElementById('cookie-accept'), d=document.getElementById('cookie-decline');
    if(a)a.addEventListener('click',function(){save('accepted');grant();hide()});
    if(d)d.addEventListener('click',function(){save('declined');hide()});
  });
})();
</script>
"""



def inject_cgs_body(html, name, lang):
    if name == CGS_LINE_KEY:
        body = cgs_line_body(lang)
    elif name in CGS_SKU_KEYS:
        body = cgs_sku_body(CGS_SKU_KEYS[name], lang)
    else:
        return html
    return re.sub(r'<main id="main".*?</main>', lambda m: body, html, count=1, flags=re.S)


def inject_cgs_footer(html, lang):
    fi = html.find('</footer>')
    if fi == -1:
        return html
    fs = html.rfind('<footer', 0, fi)
    cs = html.find('<div class="fc">', fs)
    if cs == -1 or cs > fi:
        return html
    ce = html.find('</div>', cs)
    col = html[cs:ce]
    if '/products/cgs/' in col:
        return html
    label = CGS_TXT.get(lang, CGS_TXT['en'])['nav']
    return html[:ce] + '<a href="/products/cgs/">' + label + '</a>' + html[ce:]


def inject_cgs_home_promo(html, name, lang):
    """Put a visible CGS feature block in the main content of home/products.

    The old guard checked for '/products/cgs/', but inject_cgs_footer() already
    adds that link to every footer, so the feature was silently skipped.
    Guard on a unique element id instead.
    """
    if name not in ('index', 'products') or 'id="cgs-feature"' in html:
        return html
    t = CGS_TXT.get(lang, CGS_TXT['en'])
    picks = [CGS_MODELS[i] for i in (0, 1, 2, 6, 7, 8)]
    cards = ''
    for m in picks:
        s = m['slug']
        cards += (
            '<a class="bc" href="/products/' + s + '/"><div class="bi">'
            '<picture><source type="image/avif" srcset="/images/' + s + '-sm.avif 600w, /images/' + s + '-md.avif 1200w" sizes="(max-width:768px) 100vw, 33vw">'
            '<source type="image/webp" srcset="/images/' + s + '-sm.webp 600w, /images/' + s + '-md.webp 1200w" sizes="(max-width:768px) 100vw, 33vw">'
            '<img src="' + m['jpg'] + '" alt="' + m['model'] + ' slim LED driver" loading="lazy" style="width:100%;height:100%;object-fit:contain"></picture>'
            '</div><div class="bn"><h3>' + m['model'] + '</h3><p>' + str(m['watt']) + 'W · DC '
            + str(m['volt']) + 'V · ' + m['current'] + '</p></div></a>')
    feature = (
        '<section class="sec" id="cgs-feature"><div class="c">'
        '<h2 class="st tc">NEW · ' + t['nav'] + '</h2>'
        '<p class="ss">' + t['intro'] + '</p>'
        '<div class="bg cgs-grid">' + cards + '</div>'
        '<p style="text-align:center;margin-top:24px"><a class="btn-p" href="/products/cgs/">'
        + t['more_models'] + ' &rarr;</a></p>'
        '</div></section>')
    marker = '<section id="products"' if name == 'index' else '<div class="prod-grid"'
    i = html.find(marker)
    if i == -1:
        return html
    return html[:i] + feature + html[i:]

def inject_consent_runtime(html, lang):
    html = strip_div_by_id(html, 'cookie-banner')
    runtime = (CONSENT_RUNTIME
               .replace('__COOKIE_TEXT__', cv(lang, 'cookie_text'))
               .replace('__DECLINE__', cv(lang, 'cookie_decline'))
               .replace('__ACCEPT__', cv(lang, 'cookie_accept')))
    i = html.rfind('</body>')
    if i == -1:
        return html
    return html[:i] + runtime + html[i:]

def out_path(page_base, lang):
    if page_base == '/':
        return 'index.html' if lang == 'en' else f'{lang}/index.html'
    base = page_base[1:]
    if lang == 'en':
        return os.path.join(base, 'index.html')
    return os.path.join(lang, base, 'index.html')

# ---------- blog listing (P1-3 topic grouping) ----------
def _blog_post_title(slug, lang):
    """Localized card title: the article's own <h1> when a native body exists,
    otherwise the BLOG_META title with its trailing '| ...' suffix removed."""
    body = BLOG_BODY.get(lang, {}).get(slug)
    if body:
        m = re.search(r'<h1[^>]*>(.*?)</h1>', body, flags=re.S)
        if m:
            t = html_lib.unescape(re.sub(r'<[^>]+>', '', m.group(1))).strip()
            if t:
                return t
    t = BLOG_META.get(slug, {}).get(lang, {}).get('title', '')
    return re.sub(r'\s*\|[^|]*$', '', t).strip()


def _blog_post_desc(slug, lang):
    return BLOG_META.get(slug, {}).get(lang, {}).get('desc', '')


def localize_blog_listing(html, lang):
    """Fill the data-tagged slots of src/blog.html for a non-English language.

    src/blog.html holds the English markup and tags every translatable slot
    with data-bl-h1 / data-bl-sub / data-topic / data-post. Card titles reuse
    the localized <h1> already stored in BLOG_BODY and card excerpts reuse
    BLOG_META[slug][lang]['desc'], so this needs no new translation strings.
    """
    if lang == 'en' or 'class="bl-topics"' not in html:
        return html

    def esc(s):
        return html_lib.escape(s, quote=False)

    def sub_tag(pattern, text, src):
        return re.sub(pattern, lambda m: m.group(1) + text + m.group(2), src,
                      count=1, flags=re.S)

    bm = BLOG_META.get('blog', {}).get(lang, {})
    # BLOG_META['blog'][lang]['title'] is the SEO title ("<short name> -
    # <tagline> | CHUGAO"). The English <h1> is just the short name, so trim
    # both the pipe suffix and the tagline to keep the heading consistent.
    h1 = re.sub(r'\s*\|[^|]*$', '', bm.get('title', '') or '').strip()
    h1 = re.sub(r'\s+[-–—]\s+.*$', '', h1).strip()
    if h1:
        html = sub_tag(r'(<h1\b[^>]*\bdata-bl-h1\b[^>]*>).*?(</h1>)', esc(h1), html)
    if bm.get('desc'):
        html = sub_tag(r'(<p\b[^>]*\bdata-bl-sub\b[^>]*>).*?(</p>)', esc(bm['desc']), html)

    label = BLOG_NAV_LABEL.get(lang)
    if label:
        html = re.sub(r'(<nav\b[^>]*\bclass="bl-topics"[^>]*\baria-label=")[^"]*(")',
                      lambda m: m.group(1) + html_lib.escape(label) + m.group(2),
                      html, count=1)

    pack = BLOG_TOPIC_TEXT.get(lang, {})
    for tid, _posts in BLOG_TOPICS:
        name, desc = pack.get(tid, ('', ''))
        if name:
            html = sub_tag(r'(<a\b[^>]*\bdata-topic="%s"[^>]*>).*?(</a>)' % tid, esc(name), html)
            html = sub_tag(r'(<h2\b[^>]*\bdata-topic="%s"[^>]*>).*?(</h2>)' % tid, esc(name), html)
        if desc:
            html = sub_tag(r'(<p\b[^>]*\bdata-topic="%s"[^>]*>).*?(</p>)' % tid, esc(desc), html)

    for slug in BLOG_POSTS:
        m = re.search(r'<a\b[^>]*\bdata-post="%s"[^>]*>.*?</a>' % re.escape(slug),
                      html, flags=re.S)
        if not m:
            continue
        block = m.group(0)
        tm = re.search(r'<time\b[^>]*\bdatetime="(\d{4})-(\d{2})', block)
        if tm:
            iso = '%s-%s-01' % (tm.group(1), tm.group(2))
            block = sub_tag(r'(<time\b[^>]*>).*?(</time>)',
                            esc(blog_format_date(iso, lang)), block)
        title = _blog_post_title(slug, lang)
        if title:
            block = sub_tag(r'(<h3\b[^>]*\bclass="bl-title"[^>]*>).*?(</h3>)', esc(title), block)
        desc = _blog_post_desc(slug, lang)
        if desc:
            block = sub_tag(r'(<p\b[^>]*\bclass="bl-excerpt"[^>]*>).*?(</p>)', esc(desc), block)
        html = html[:m.start()] + block + html[m.end():]

    # ItemList structured data: swap the English item names for localized ones.
    def itemlist(m):
        try:
            obj = json.loads(m.group(2))
        except ValueError:
            return m.group(0)
        for it in obj.get('itemListElement', []):
            um = re.search(r'/(blog-\d+)/$', it.get('url', ''))
            if um:
                t = _blog_post_title(um.group(1), lang)
                if t:
                    it['name'] = t
        return (m.group(1)
                + json.dumps(obj, ensure_ascii=False, separators=(',', ':'))
                + m.group(3))

    return re.sub(
        r'(<script type="application/ld\+json">)'
        r'(\{"@context":"https://schema\.org","@type":"ItemList".*?)'
        r'(</script>)', itemlist, html, count=1, flags=re.S)


# ---------- internal link localization ----------
# Static files that live at the domain root and must never get a language
# prefix. Everything else that starts with '/' is a page.
_ASSET_EXT = {
    'pdf', 'png', 'jpg', 'jpeg', 'webp', 'avif', 'svg', 'gif', 'ico', 'bmp',
    'css', 'js', 'mjs', 'map', 'json', 'xml', 'txt', 'csv',
    'zip', 'gz', 'doc', 'docx', 'xls', 'xlsx', 'ppt', 'pptx',
    'mp4', 'webm', 'mp3', 'woff', 'woff2', 'ttf', 'otf', 'eot',
}


def _is_asset_path(path):
    seg = path.rsplit('/', 1)[-1]
    return '.' in seg and seg.rsplit('.', 1)[-1].lower() in _ASSET_EXT


def _fix_url(u, lang):
    """Language-prefix a same-site page URL.

    rewrite_urls() only turns relative URLs into root-absolute ones and leaves
    '/'-prefixed values untouched, so every non-English page used to link to
    the English version of its target. This returns the corrected URL, or None
    when the value must be left alone (external URL, asset, fragment, or an
    already-localized path).

    Also repairs gen_pages' offers.url, which bakes the src filename in and
    produced 'https://www.chugaopower.com/products/adapters.html/'.
    """
    if u.startswith(DOMAIN):
        head, path = DOMAIN, u[len(DOMAIN):]
    elif u.startswith('/') and not u.startswith('//'):
        head, path = '', u
    else:
        return None
    m = re.search(r'[?#]', path)
    core, frag = (path[:m.start()], path[m.start():]) if m else (path, '')
    if not core or _is_asset_path(core):
        return None
    changed = False
    if core.endswith('.html/'):
        core, changed = core[:-len('.html/')] + '/', True
    elif core.endswith('.html'):
        return None                      # root redirect stubs have no localized twin
    if lang != 'en':
        if core == '/' + lang or core.startswith('/' + lang + '/'):
            return None
        core, changed = ('/' + lang + '/') if core == '/' else ('/' + lang + core), True
    return (head + core + frag) if changed else None


def localize_internal_links(html, lang):
    """Prefix root-relative <a href> page links with the language directory.

    Runs after rewrite_urls() and before inject_switcher(), so the language
    switcher (which builds its own per-language hrefs) is never touched.
    """
    def fix(m):
        new = _fix_url(m.group(2), lang)
        return m.group(0) if new is None else m.group(1) + new + m.group(3)
    return re.sub(r'(<a\b[^>]*?\bhref=")([^"]*)(")', fix, html, flags=re.S)


def localize_jsonld_urls(html, lang):
    """Same treatment for the "url" / "item" values inside JSON-LD blocks.

    Textual on purpose: re-serializing would rewrite the separators of every
    schema block on the site.
    """
    def fix(m):
        new = _fix_url(m.group(2), lang)
        return m.group(0) if new is None else m.group(1) + new + m.group(3)

    def block(m):
        body = re.sub(r'("(?:url|item)"\s*:\s*")([^"]*)(")', fix, m.group(2))
        return m.group(1) + body + m.group(3)

    return re.sub(r'(<script type="application/ld\+json"[^>]*>)(.*?)(</script>)',
                  block, html, flags=re.S)


def localize_corp_pages(html, lang):
    """Translate the remaining long-form text on about/certs/faq/oem-odm.

    Must run AFTER apply_translations(): SUBTR contains short substrings that
    would otherwise fire inside these long sentences and block a full match.
    Keys are exact English strings; HTML is already unescaped at this point.
    """
    if lang == 'en':
        return html
    text_pack = CORP_TEXT.get(lang, {})
    for en, tr in text_pack.items():
        if en in html:
            html = html.replace(en, tr)
    markup_pack = CORP_MARKUP.get(lang, {})
    for en, tr in markup_pack.items():
        if en in html:
            html = html.replace(en, tr)
    return html


_TAG_SPLIT_RE = re.compile(r'(<[^>]+>)')
_SKIP_OPEN_RE = re.compile(r'<(script|style|title|textarea)\b', re.I)
_SKIP_CLOSE_RE = re.compile(r'</(script|style|title|textarea)\b', re.I)
_ALT_RE = re.compile(r'(\balt=")([^"]*)(")')
_FLAG_RE = re.compile(
    r'(<span class="fb-f" title=")([^"]+)(" aria-label=")([^"]+)(">.*?<span class="fb-n">)([^<]+)(</span></span>)',
    re.S)
_SKU_SUB_RE = re.compile(
    r'(<p\b[^>]*class="ss"[^>]*>)(\d+)W constant-voltage LED driver · DC (\d+)V\s+([^·<]+?) ·\s*([^<]+)(</p>)',
    re.S)
_SIMPLE_RE = {}

def _simple_pattern(lang, simple):
    """One compiled alternation per language instead of 30+ replace() calls on
    every text node of every page (this used to be the build's hottest loop)."""
    if lang not in _SIMPLE_RE:
        keys = sorted(simple, key=len, reverse=True)
        _SIMPLE_RE[lang] = re.compile('|'.join(re.escape(k) for k in keys)) if keys else None
    return _SIMPLE_RE[lang]

def localize_b17_copy(html, lang):
    """Translate the 57 B17 English copy segments that arrived after SUBTR.

    Must run after apply_translations() (which unescapes &mdash;) and
    localize_corp_pages(). MARKUP entries replace whole <li><strong>...</li>
    blocks; TEXT entries are exact plain-string replacements.
    """
    if lang == 'en':
        return html
    for en, tr in B17_TEXT.get(lang, {}).items():
        if en in html:
            html = html.replace(en, tr)
    for en, tr in B17_MARKUP.get(lang, {}).items():
        if en in html:
            html = html.replace(en, tr)
    return html


def localize_mixed_residual(html, lang):
    """Close the last 15 residual mixed-language segments (headings, table cells,
    FAQ questions, CTA buttons, privacy H1/breadcrumb, product copy).

    Runs after apply_translations() (entities unescaped), B17 and UI chrome so
    the exact English strings are still intact. Also covers JSON-LD mirrors.
    """
    if lang == 'en':
        return html
    if 'The C-200W delivers' in html:
        tr = MIXED_C200W.get(lang)
        if tr:
            html = _C200W_RE.sub(tr, html)
    pack = MIXED_TEXT.get(lang)
    if pack:
        for en in _MIXED_ORDER.get(lang, ()):
            if en in html:
                html = html.replace(en, pack[en])
    pack2 = MIXED_TEXT2.get(lang)
    if pack2:
        for en in _MIXED2_ORDER.get(lang, ()):
            if en in html:
                html = html.replace(en, pack2[en])
    if 'All four:' in html:
        tpl = MIXED_ALLFOUR.get(lang)
        if tpl:
            def _allfour(m):
                return tpl.format(a1=m.group(1), a2=m.group(2), a3=m.group(3),
                                  a4=m.group(5), b=m.group(8))
            html = _ALLFOUR_RE.sub(_allfour, html)
    cells = MIXED_CELL.get(lang)
    if cells:
        order = _CELL_ORDER.get(lang, ())
        def _cell(m):
            txt = m.group(2).strip()
            if txt in cells:
                return m.group(1) + cells[txt] + m.group(3)
            return m.group(0)
        html = _CELL_RE.sub(_cell, html)
    return html


def localize_ui_chrome(html, lang):
    """Localize the remaining fixed homepage / product-page strings.

    These strings are deliberately NOT in SUBTR: its unguarded substring pass
    would rewrite words such as "China" inside descriptions and JSON-LD. Here
    the replacement is scoped to text nodes (SIMPLE), the flag-bar markup
    (COUNTRIES), and the SKU subtitle paragraph (SKU_SUB).
    """
    if lang == 'en':
        return html

    simple = UI_SIMPLE.get(lang, {})
    if simple:
        pat = _simple_pattern(lang, simple)
        parts = _TAG_SPLIT_RE.split(html)
        skipping = False
        for i in range(1, len(parts), 2):
            tag = parts[i]
            if _SKIP_OPEN_RE.match(tag):
                skipping = True
                continue
            if _SKIP_CLOSE_RE.match(tag):
                skipping = False
                continue
            if skipping or i + 1 >= len(parts):
                continue
            if pat:
                parts[i + 1] = pat.sub(
                    lambda m: html_lib.escape(simple[m.group(0)], quote=False),
                    parts[i + 1])

        # Same strings also occur as image alt text (e.g. the CGS product
        # cross-links). Replace only exact alt values; no other attributes.
        def fix_alt(m):
            loc = simple.get(m.group(2))
            if not loc:
                return m.group(0)
            return m.group(1) + html_lib.escape(loc, quote=True) + m.group(3)

        for i in range(1, len(parts), 2):
            if 'alt=' in parts[i]:
                parts[i] = _ALT_RE.sub(fix_alt, parts[i])
        html = ''.join(parts)

    cmap = UI_COUNTRIES.get(lang, {})
    if cmap:
        def fix_flag(m):
            en = m.group(2)
            loc = cmap.get(en)
            if not loc or loc == en:
                return m.group(0)
            attr = html_lib.escape(loc, quote=True)
            return (m.group(1) + attr + m.group(3) + attr +
                    m.group(5) + html_lib.escape(loc, quote=False) + m.group(7))

        html = _FLAG_RE.sub(fix_flag, html)

    tpl = UI_SKU_SUB.get(lang)
    if tpl:
        def fix_sub(m):
            try:
                loc = tpl.format(w=m.group(2), v=m.group(3),
                                 c=m.group(4).strip(), s=m.group(5).strip())
            except (KeyError, ValueError):
                return m.group(0)
            return m.group(1) + html_lib.escape(loc, quote=False) + m.group(6)

        html = _SKU_SUB_RE.sub(fix_sub, html)

    return html


def build_page(rel_html, T, META):
    name = rel_html[:-5]                 # strip .html
    url = '/' if name == 'index' else '/' + name
    page_url = url if url.endswith('/') else url + '/'
    src_path = os.path.join(SRC, rel_html)
    with open(src_path, encoding='utf-8') as f:
        raw = f.read()
    raw = normalize_gtag(raw)
    name = rel_html[:-5]
    fan_out = name in LOCALIZED
    target_langs = LANGS if fan_out else ['en']
    alts = {}
    files = {}
    for lang in target_langs:
        html = translate(raw, T, lang)
        html = apply_translations(html, lang)
        html = localize_corp_pages(html, lang)
        html = localize_b17_copy(html, lang)
        html = strip_legacy_cookie_logic(html)
        html = inject_privacy_body(html, name, lang)
        html = set_privacy_meta(html, name, lang)
        html = inject_support_links(html, lang)
        html = inject_cgs_footer(html, lang)
        html = inject_cgs_home_promo(html, name, lang)
        html = inject_datasheet_button(html, name, lang)
        html = inject_model_filter(html, name, lang)
        html = apply_heading_overrides(html, name, lang)
        html = localize_blog_listing(html, lang)
        # Native-translated article bodies for the 3 newest Field Notes posts
        # (blog-6/7/8). Their English source is fanned out to every language,
        # but zh/ja/ko/it get a natively-translated body. Swap the whole
        # <main> block per language (ja/ko/it are AI translations, pending
        # native review). es/pt/ru/fr/de/ar get native bodies too (authored
        # earlier but never wired in). en keeps the English body.
        if name in BLOG_BODY.get(lang, {}):
            html = re.sub(r'<main class="article">.*?</main>',
                          BLOG_BODY[lang][name], html, count=1, flags=re.S)
        html = inject_cgs_body(html, name, lang)
        html = inject_blog_cta(html, name, lang)
        html = localize_ui_chrome(html, lang)
        html = localize_mixed_residual(html, lang)
        html = set_html_lang(html, BCP[lang])
        if name == 'index':
            html = set_title_desc(html, META, lang)
        elif name in BLOG_META and lang in BLOG_META[name]:
            # P1-3: localize blog <title>/description for the 6 full SUBTR langs
            # (es/pt/ru/fr/de/ar). en + zh/ja/ko/it keep the English template text.
            html = set_title_desc(html, BLOG_META[name], lang)
        elif name in CGS_META and lang in CGS_META[name]:
            html = set_title_desc(html, CGS_META[name], lang)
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
        html = localize_internal_links(html, lang)
        html = localize_jsonld_urls(html, lang)
        html = inject_switcher(html, lang, page_url)
        html = set_rss_link(html, lang)
        # Breadcrumb only. Product / FAQPage schema already come from gen_pages.py
        # and are localized in place by apply_translations; emitting them again
        # here would create duplicate, conflicting schema.
        # Product index: expose the four lines as an ItemList (the blog index
        # already has one). Names come from the localized card headings, so no
        # new translation strings are needed.
        if name == 'products':
            _lines = [html_lib.unescape(re.sub(r'<[^>]+>', '', h)).strip()
                      for h in re.findall(r'<h3[^>]*>(.*?)</h3>', html, flags=re.S)
                      if 'data-i18n' not in h][:4]
            if _lines:
                _base = DOMAIN + ('' if lang == 'en' else '/' + lang)
                html = inject_jsonld(html, {
                    "@context": "https://schema.org", "@type": "ItemList",
                    "inLanguage": BCP[lang], "name": "CHUGAO product lines",
                    "numberOfItems": len(_lines),
                    "itemListElement": [
                        {"@type": "ListItem", "position": _i + 1,
                         "name": _n,
                         "url": _base + _p + '/'}
                        for _i, (_n, _p) in enumerate(zip(
                            _lines, ['/products/adapters', '/products/indoor',
                                     '/products/ip67', '/products/ip43']))
                    ],
                }, 'jsonld-itemlist')

        h1 = get_h1_text(html)
        if name != 'index' and h1:
            # Localize the baked-in Article "headline" to the page's <h1> (which
            # the per-language BLOG_BODY swap above already localized).
            html = set_jsonld_headline(html, h1)
            html = inject_jsonld(html, build_breadcrumb(lang, page_url, h1), 'jsonld-breadcrumb')
        html = trim_meta(html)
        html = wrap_spec_tables(html)
        html = inject_knocket(html, name)
        html = inject_consent_runtime(html, lang)
        html = inject_inline_i18n(html, T, lang)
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
        r = subprocess.run([NODE, EXTRACT, MAIN_JS, DICTS_JS, I18N_JSON], capture_output=True, text=True)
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
