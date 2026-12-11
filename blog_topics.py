# -*- coding: utf-8 -*-
"""Topic grouping + per-language chrome for the /blog/ listing page (P1-3).

`src/blog.html` carries the English markup. Every element that needs a
translation is tagged with a data attribute:

    <nav class="bl-topics" aria-label="Browse by topic">
    <a href="#sel" data-topic="sel">Selection &amp; sizing</a>
    <section class="bl-sec" id="sel">
    <h2 data-topic="sel">Selection &amp; sizing</h2>
    <p class="bl-sec-d" data-topic="sel">...</p>
    <a href="/blog-1/" class="bl-card" data-post="blog-1">
      <time class="bl-date" datetime="2026-03-01">Mar 2026</time>
      <h3 class="bl-title">...</h3>
      <p class="bl-excerpt">...</p>

`build_i18n.localize_blog_listing()` rewrites those slots from the data below.
Card titles come from the localized <h1> already stored in BLOG_BODY (so the
listing always matches the article page heading); card excerpts come from
BLOG_META[slug][lang]['desc']. Neither needs new translation work.

Groups are sized in multiples of 3 because the listing renders a 3-column grid
on desktop -- 3 / 3 / 6 / 3 avoids the orphaned last card that a 2-column or
auto-fill layout produces. Posts are newest-first inside each group.
"""

# (topic id, post slugs newest-first)
TOPICS = [
    ('sel', ('blog-8', 'blog-7', 'blog-1')),
    ('ctl', ('blog-11', 'blog-10', 'blog-9')),
    ('env', ('blog-15', 'blog-14', 'blog-13', 'blog-12', 'blog-6', 'blog-2')),
    ('mkt', ('blog-4', 'blog-5', 'blog-3')),
]

ALL_POSTS = [p for _tid, posts in TOPICS for p in posts]

# lang -> topic id -> (name, description)
TOPIC_TEXT = {
    'zh': {
        'sel': ('选型与匹配', '按负载选对驱动：电压、功率、余量与启动电流。'),
        'ctl': ('驱动类型与控制', '恒压与恒流、调光协议、功率因数与频闪。'),
        'env': ('环境与安装', 'IP 防护等级、浪涌防护、线缆长度与散热——安装现场对驱动的要求。'),
        'mkt': ('寿命与市场准入', '驱动的真实寿命，以及影响订单的认证要求与市场动态。'),
    },
    'ja': {
        'sel': ('選定と容量計算', '負荷に合わせたドライバ選び：電圧・電力・余裕・突入電流。'),
        'ctl': ('ドライバ方式と制御', '定電圧と定電流、調光方式、力率とフリッカー。'),
        'env': ('設置環境と施工', 'IP等級、サージ保護、配線長と放熱——設置現場がドライバに求める条件。'),
        'mkt': ('寿命と市場参入', 'ドライバの実際の寿命と、受注に影響する認証要件・市場動向。'),
    },
    'ko': {
        'sel': ('선정 및 용량 계산', '부하에 맞는 드라이버 선택: 전압, 출력, 여유율, 돌입전류.'),
        'ctl': ('드라이버 방식과 제어', '정전압과 정전류, 조광 방식, 역률과 플리커.'),
        'env': ('설치 환경과 시공', 'IP 등급, 서지 보호, 배선 길이와 방열 — 설치 현장이 드라이버에 요구하는 조건.'),
        'mkt': ('수명과 시장 진입', '드라이버의 실제 수명과 주문에 영향을 주는 인증 요건·시장 동향.'),
    },
    'es': {
        'sel': ('Selección y dimensionado', 'Elija el driver adecuado para la carga: tensión, potencia, margen y corriente de arranque.'),
        'ctl': ('Tipos de driver y control', 'Tensión constante frente a corriente constante, protocolos de atenuación, factor de potencia y parpadeo.'),
        'env': ('Entorno e instalación', 'Grados IP, protección contra sobretensiones, tiradas de cable y calor: lo que la obra exige al driver.'),
        'mkt': ('Vida útil y acceso al mercado', 'Cuánto duran realmente los drivers, y los requisitos de certificación y las notas de mercado que afectan a su pedido.'),
    },
    'pt': {
        'sel': ('Seleção e dimensionamento', 'Escolha o driver certo para a carga: tensão, potência, margem e corrente de partida.'),
        'ctl': ('Tipos de driver e controlo', 'Tensão constante vs corrente constante, protocolos de dimerização, fator de potência e cintilação.'),
        'env': ('Ambiente e instalação', 'Graus IP, proteção contra surtos, comprimento de cabo e calor — o que a obra exige do driver.'),
        'mkt': ('Vida útil e acesso ao mercado', 'Quanto duram realmente os drivers, e os requisitos de certificação e notas de mercado que afetam o seu pedido.'),
    },
    'ru': {
        'sel': ('Выбор и расчёт мощности', 'Подбор драйвера под нагрузку: напряжение, мощность, запас и пусковой ток.'),
        'ctl': ('Типы драйверов и управление', 'Стабилизация по напряжению и току, протоколы диммирования, коэффициент мощности и мерцание.'),
        'env': ('Среда и монтаж', 'Степени IP, защита от импульсных перенапряжений, длина кабеля и нагрев — что объект требует от драйвера.'),
        'mkt': ('Срок службы и доступ на рынок', 'Сколько реально служат драйверы, и какие требования сертификации и рыночные факторы влияют на ваш заказ.'),
    },
    'fr': {
        'sel': ('Choix et dimensionnement', 'Choisir le driver adapté à la charge : tension, puissance, marge et courant d\'appel.'),
        'ctl': ('Types de driver et pilotage', 'Tension constante ou courant constant, protocoles de gradation, facteur de puissance et scintillement.'),
        'env': ('Environnement et pose', 'Indices IP, protection contre les surtensions, longueurs de câble et chaleur — ce que le chantier exige du driver.'),
        'mkt': ('Durée de vie et accès au marché', 'Durée de vie réelle des drivers, et les exigences de certification et tendances de marché qui influent sur votre commande.'),
    },
    'de': {
        'sel': ('Auswahl und Dimensionierung', 'Den passenden Treiber zur Last wählen: Spannung, Leistung, Reserve und Einschaltstrom.'),
        'ctl': ('Treibertypen und Steuerung', 'Konstantspannung vs. Konstantstrom, Dimmprotokolle, Leistungsfaktor und Flimmern.'),
        'env': ('Umgebung und Installation', 'IP-Schutzarten, Überspannungsschutz, Leitungslängen und Wärme — was die Baustelle vom Treiber verlangt.'),
        'mkt': ('Lebensdauer und Marktzugang', 'Wie lange Treiber wirklich halten, und welche Zertifizierungsanforderungen und Marktthemen Ihre Bestellung beeinflussen.'),
    },
    'ar': {
        'sel': ('الاختيار وتحديد القدرة', 'اختر المحرك المناسب للحمل: الجهد والقدرة والهامش وتيار البدء.'),
        'ctl': ('أنواع المحركات والتحكم', 'الجهد الثابت مقابل التيار الثابت، وبروتوكولات التعتيم، ومعامل القدرة والوميض.'),
        'env': ('البيئة والتركيب', 'درجات الحماية IP، والحماية من النبضات العابرة، وأطوال الكابلات والحرارة — ما يفرضه الموقع على المحرك.'),
        'mkt': ('العمر الافتراضي والوصول إلى السوق', 'كم تدوم المحركات فعليًا، وما متطلبات الشهادات وملاحظات السوق التي تؤثر على طلبك.'),
    },
    'it': {
        'sel': ('Scelta e dimensionamento', 'Scegliere il driver giusto per il carico: tensione, potenza, margine e corrente di spunto.'),
        'ctl': ('Tipi di driver e controllo', 'Tensione costante vs corrente costante, protocolli di dimmerazione, fattore di potenza e sfarfallio.'),
        'env': ('Ambiente e installazione', 'Gradi IP, protezione da sovratensioni, tratte di cavo e calore: ciò che il cantiere richiede al driver.'),
        'mkt': ('Durata e accesso al mercato', 'Quanto durano davvero i driver, e i requisiti di certificazione e le note di mercato che incidono sul vostro ordine.'),
    },
}

# aria-label on the topic jump nav
NAV_LABEL = {
    'zh': '按主题浏览',
    'ja': 'トピックから探す',
    'ko': '주제별 보기',
    'es': 'Explorar por tema',
    'pt': 'Explorar por tema',
    'ru': 'Просмотр по темам',
    'fr': 'Parcourir par thème',
    'de': 'Themenübersicht',
    'ar': 'تصفّح حسب الموضوع',
    'it': 'Sfoglia per argomento',
}

# Month abbreviations + the format used to print "<month> <year>".
MONTHS = {
    'zh': ['1月', '2月', '3月', '4月', '5月', '6月', '7月', '8月', '9月', '10月', '11月', '12月'],
    'ja': ['1月', '2月', '3月', '4月', '5月', '6月', '7月', '8月', '9月', '10月', '11月', '12月'],
    'ko': ['1월', '2월', '3월', '4월', '5월', '6월', '7월', '8월', '9월', '10월', '11월', '12월'],
    'es': ['ene', 'feb', 'mar', 'abr', 'may', 'jun', 'jul', 'ago', 'sep', 'oct', 'nov', 'dic'],
    'pt': ['jan', 'fev', 'mar', 'abr', 'mai', 'jun', 'jul', 'ago', 'set', 'out', 'nov', 'dez'],
    'ru': ['янв', 'фев', 'мар', 'апр', 'май', 'июн', 'июл', 'авг', 'сен', 'окт', 'ноя', 'дек'],
    'fr': ['janv.', 'févr.', 'mars', 'avr.', 'mai', 'juin', 'juil.', 'août', 'sept.', 'oct.', 'nov.', 'déc.'],
    'de': ['Jan', 'Feb', 'Mär', 'Apr', 'Mai', 'Jun', 'Jul', 'Aug', 'Sep', 'Okt', 'Nov', 'Dez'],
    'ar': ['يناير', 'فبراير', 'مارس', 'أبريل', 'مايو', 'يونيو', 'يوليو', 'أغسطس', 'سبتمبر', 'أكتوبر', 'نوفمبر', 'ديسمبر'],
    'it': ['gen', 'feb', 'mar', 'apr', 'mag', 'giu', 'lug', 'ago', 'set', 'ott', 'nov', 'dic'],
}

# Languages that put the year first and glue it to the month with no space.
YEAR_FIRST = {'zh': '{y}年{m}', 'ja': '{y}年{m}', 'ko': '{y}년 {m}'}


def format_date(iso, lang):
    """'2026-03-01' -> localized 'Mar 2026' / '2026年3月'."""
    year, month = iso[:4], int(iso[5:7])
    name = MONTHS[lang][month - 1]
    fmt = YEAR_FIRST.get(lang, '{m} {y}')
    return fmt.format(y=year, m=name)
