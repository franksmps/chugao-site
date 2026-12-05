# -*- coding: utf-8 -*-
"""Localised privacy notice bodies for /privacy/ (11 languages).

Only facts already published elsewhere on the site are stated here: the
company name/address, the inquiry fields, the three third parties actually
used (Formspree, Google Analytics, Tencent TRTC Knocket), and the published
contact address. No retention period, legal basis, or certification claim is
invented -- those require the owner's confirmation.

The English version is authoritative; translations are provided for the
convenience of buyers. build_i18n swaps the whole <main id="main"> block.
"""

def _body(intro, sections, note, contact):
    parts = ['<main id="main" class="privacy-main">',
             '<div class="c"><h1>Privacy &amp; data policy</h1>',
             '<p class="privacy-lead">%s</p>' % intro]
    for h, p in sections:
        parts.append('<h2>%s</h2><p>%s</p>' % (h, p))
    parts.append('<p class="privacy-note">%s</p>' % note)
    parts.append('<p class="privacy-contact">%s</p>' % contact)
    parts.append('</div></main>')
    return '\n'.join(parts)

EN = _body(
    'This notice explains what information CHUGAO collects on this website and how it is used. It applies to chugaopower.com and all language versions.',
    [
        ('Who we are',
         'Zhongshan Chugao Electronic Technology Co., Ltd., No. 96 Caoxing West Road, Guzhen, Zhongshan, Guangdong, China. We manufacture LED switching power supplies.'),
        ('What you send us',
         'Only when you submit the inquiry form: your name, email, phone, company, product line, quantity, and your message. Model numbers may be included automatically when you arrive from a product page.'),
        ('Why we use it',
         'To answer your inquiry, prepare a quotation, and arrange samples or shipment. We do not use it for advertising lists, and we do not sell it.'),
        ('Who else receives it',
         'The inquiry is delivered through Formspree (form delivery service). With your consent, Google Analytics records anonymous traffic statistics, and the Knocket live chat by Tencent TRTC loads a chat widget. Each of these is a third party with its own data handling.'),
        ('Cookies and consent',
         'Analytics and the chat widget load only after you accept cookies. You can decline, and the site still works - you can reach us by email or WhatsApp. The consent choice is stored in your browser.'),
        ('Your choices',
         'You can ask us to correct or delete the details you sent, or withdraw consent, by writing to the address below. We will confirm what we hold before acting.'),
    ],
    'The English version of this notice is authoritative. If a translation differs, refer to the English text.',
    'Questions: info@chugaopower.com or sales@chugaopower.com. WhatsApp +86 189 3337 3873.'
)

ZH = _body(
    '本说明介绍楚高在本网站收集哪些信息以及如何使用，适用于 chugaopower.com 及全部语言版本。',
    [
        ('我们是谁', '中山市楚高电子科技有限公司，广东省中山市古镇镇曹兴西路 96 号。我们生产 LED 开关电源。'),
        ('您提交的信息', '仅在您提交询盘表单时：姓名、邮箱、电话、公司、产品线、数量及留言。从产品页进入时可能自动附带型号。'),
        ('使用目的', '用于回复询盘、准备报价、安排样品或发货。不用于广告名单，也不出售。'),
        ('谁会收到', '询盘通过 Formspree（表单投递服务）送达。经您同意后，Google Analytics 记录匿名流量统计，腾讯 TRTC 的 Knocket 加载在线客服组件。三者均为第三方，各自按其规则处理数据。'),
        ('Cookie 与同意', '统计与客服组件仅在您接受 Cookie 后加载。您可以拒绝，网站仍可正常使用，也可通过邮件或 WhatsApp 联系我们。同意状态保存在您的浏览器中。'),
        ('您的权利', '可来信要求更正、删除您提交的信息，或撤回同意。我们会先确认所持信息再处理。'),
    ],
    '本说明以英文版本为准；译文如有差异，请以英文文本为准。',
    '咨询：info@chugaopower.com 或 sales@chugaopower.com，WhatsApp +86 189 3337 3873。'
)

ES = _body(
    'Este aviso explica qué información recoge CHUGAO en este sitio web y cómo la utiliza. Se aplica a chugaopower.com y a todas las versiones de idioma.',
    [
        ('Quiénes somos', 'Zhongshan Chugao Electronic Technology Co., Ltd., No. 96 Caoxing West Road, Guzhen, Zhongshan, Guangdong, China. Fabricamos fuentes de alimentación conmutadas para LED.'),
        ('Qué nos envía', 'Solo al enviar el formulario de consulta: nombre, correo, teléfono, empresa, línea de producto, cantidad y mensaje. Si llega desde una ficha de producto, puede incluirse el modelo automáticamente.'),
        ('Para qué lo usamos', 'Para responder a su consulta, preparar un presupuesto y gestionar muestras o envíos. No lo usamos para listas publicitarias ni lo vendemos.'),
        ('Quién más lo recibe', 'La consulta se entrega mediante Formspree (servicio de entrega de formularios). Con su consentimiento, Google Analytics registra estadísticas de tráfico anónimas y Knocket, de Tencent TRTC, carga el chat. Cada uno es un tercero con su propia gestión de datos.'),
        ('Cookies y consentimiento', 'Las analíticas y el chat se cargan solo tras aceptar las cookies. Puede rechazarlas: el sitio sigue funcionando y puede escribirnos por correo o WhatsApp. La elección se guarda en su navegador.'),
        ('Sus opciones', 'Puede pedirnos que corrijamos o eliminemos los datos enviados, o retirar el consentimiento, escribiendo a la dirección indicada abajo. Confirmaremos qué datos conservamos antes de actuar.'),
    ],
    'La versión en inglés de este aviso es la autorizada. Si una traducción difiere, consulte el texto en inglés.',
    'Contacto: info@chugaopower.com o sales@chugaopower.com. WhatsApp +86 189 3337 3873.'
)

FR = _body(
    'Cet avis explique quelles informations CHUGAO collecte sur ce site et comment elles sont utilisées. Il s\'applique à chugaopower.com et à toutes les versions linguistiques.',
    [
        ('Qui nous sommes', 'Zhongshan Chugao Electronic Technology Co., Ltd., No. 96 Caoxing West Road, Guzhen, Zhongshan, Guangdong, Chine. Nous fabriquons des alimentations à découpage pour LED.'),
        ('Ce que vous nous transmettez', 'Uniquement lors de l\'envoi du formulaire : nom, e-mail, téléphone, société, gamme de produits, quantité et message. Le modèle peut être ajouté automatiquement si vous venez d\'une fiche produit.'),
        ('Pourquoi nous l\'utilisons', 'Pour répondre à votre demande, préparer un devis et organiser échantillons ou expédition. Nous ne l\'utilisons pas pour des listes publicitaires et ne le vendons pas.'),
        ('Qui d\'autre le reçoit', 'La demande est transmise via Formspree (service de livraison de formulaires). Avec votre consentement, Google Analytics enregistre des statistiques de trafic anonymes et Knocket (Tencent TRTC) charge le chat. Chacun est un tiers avec sa propre gestion des données.'),
        ('Cookies et consentement', 'Les statistiques et le chat ne se chargent qu\'après acceptation des cookies. Vous pouvez refuser : le site reste utilisable et vous pouvez nous écrire par e-mail ou WhatsApp. Le choix est conservé dans votre navigateur.'),
        ('Vos choix', 'Vous pouvez demander la correction ou la suppression des informations transmises, ou retirer votre consentement, en écrivant à l\'adresse ci-dessous. Nous confirmerons les données détenues avant d\'agir.'),
    ],
    'La version anglaise de cet avis fait foi. En cas de divergence, référez-vous au texte anglais.',
    'Contact : info@chugaopower.com ou sales@chugaopower.com. WhatsApp +86 189 3337 3873.'
)

DE = _body(
    'Dieser Hinweis erläutert, welche Informationen CHUGAO auf dieser Website erhebt und wie sie verwendet werden. Er gilt für chugaopower.com und alle Sprachversionen.',
    [
        ('Wer wir sind', 'Zhongshan Chugao Electronic Technology Co., Ltd., No. 96 Caoxing West Road, Guzhen, Zhongshan, Guangdong, China. Wir fertigen LED-Schaltnetzteile.'),
        ('Was Sie uns senden', 'Nur beim Absenden des Anfrageformulars: Name, E-Mail, Telefon, Firma, Produktlinie, Menge und Ihre Nachricht. Beim Aufruf über eine Produktseite kann die Modellnummer automatisch ergänzt werden.'),
        ('Wofür wir es nutzen', 'Zur Beantwortung Ihrer Anfrage, zur Angebotserstellung sowie für Muster oder Versand. Wir nutzen die Daten nicht für Werbelisten und verkaufen sie nicht.'),
        ('Wer sie sonst erhält', 'Die Anfrage wird über Formspree (Formularzustellung) übermittelt. Mit Ihrer Zustimmung zeichnet Google Analytics anonyme Zugriffsstatistiken auf und Knocket von Tencent TRTC lädt den Chat. Alle drei sind Drittanbieter mit eigener Datenverarbeitung.'),
        ('Cookies und Zustimmung', 'Statistik und Chat werden erst nach Ihrer Zustimmung geladen. Sie können ablehnen - die Website funktioniert weiter, und Sie erreichen uns per E-Mail oder WhatsApp. Die Auswahl wird in Ihrem Browser gespeichert.'),
        ('Ihre Möglichkeiten', 'Sie können die Berichtigung oder Löschung Ihrer Angaben oder den Widerruf der Zustimmung per E-Mail verlangen. Vorher bestätigen wir, welche Daten wir haben.'),
    ],
    'Die englische Fassung dieses Hinweises ist maßgeblich. Bei Abweichungen gilt der englische Text.',
    'Kontakt: info@chugaopower.com oder sales@chugaopower.com. WhatsApp +86 189 3337 3873.'
)

PT = _body(
    'Este aviso explica que informação a CHUGAO recolhe neste site e como a utiliza. Aplica-se a chugaopower.com e a todas as versões de idioma.',
    [
        ('Quem somos', 'Zhongshan Chugao Electronic Technology Co., Ltd., No. 96 Caoxing West Road, Guzhen, Zhongshan, Guangdong, China. Fabricamos fontes de alimentação comutadas para LED.'),
        ('O que nos envia', 'Apenas ao submeter o formulário: nome, e-mail, telefone, empresa, linha de produto, quantidade e mensagem. Ao chegar de uma página de produto, o modelo pode ser incluído automaticamente.'),
        ('Para que a usamos', 'Para responder ao pedido, preparar uma cotação e organizar amostras ou envio. Não a usamos em listas publicitárias nem a vendemos.'),
        ('Quem mais a recebe', 'O pedido é entregue através do Formspree (serviço de entrega de formulários). Com o seu consentimento, o Google Analytics regista estatísticas de tráfego anónimas e o Knocket da Tencent TRTC carrega o chat. Cada um é um terceiro com a sua própria gestão de dados.'),
        ('Cookies e consentimento', 'As estatísticas e o chat só carregam após aceitar os cookies. Pode recusar: o site continua a funcionar e pode contactar-nos por e-mail ou WhatsApp. A escolha fica guardada no navegador.'),
        ('As suas opções', 'Pode pedir a correção ou eliminação dos dados enviados, ou retirar o consentimento, escrevendo para o endereço abaixo. Confirmaremos os dados antes de agir.'),
    ],
    'A versão em inglês deste aviso é a autorizada. Em caso de divergência, consulte o texto em inglês.',
    'Contacto: info@chugaopower.com ou sales@chugaopower.com. WhatsApp +86 189 3337 3873.'
)

RU = _body(
    'Это уведомление объясняет, какие данные CHUGAO собирает на этом сайте и как их использует. Оно относится к chugaopower.com и всем языковым версиям.',
    [
        ('Кто мы', 'Zhongshan Chugao Electronic Technology Co., Ltd., No. 96 Caoxing West Road, Guzhen, Zhongshan, Guangdong, China. Мы производим импульсные источники питания для LED.'),
        ('Что вы отправляете', 'Только при отправке формы запроса: имя, e-mail, телефон, компания, линейка продуктов, количество и сообщение. При переходе со страницы товара модель может добавляться автоматически.'),
        ('Зачем они нужны', 'Чтобы ответить на запрос, подготовить коммерческое предложение и организовать образцы или отгрузку. Мы не используем данные для рекламных списков и не продаём их.'),
        ('Кто ещё их получает', 'Запрос доставляется через Formspree (сервис доставки форм). С вашего согласия Google Analytics ведёт анонимную статистику посещений, а Knocket от Tencent TRTC загружает чат. Это сторонние сервисы со своими правилами обработки данных.'),
        ('Файлы cookie и согласие', 'Статистика и чат загружаются только после принятия cookie. Вы можете отказаться - сайт продолжит работать, а связаться с нами можно по почте или WhatsApp. Выбор сохраняется в браузере.'),
        ('Ваши возможности', 'Вы можете попросить исправить или удалить отправленные данные либо отозвать согласие, написав нам. Сначала мы подтвердим, какие данные храним.'),
    ],
    'Авторитетной является английская версия уведомления. При расхождениях следует руководствоваться английским текстом.',
    'Контакты: info@chugaopower.com или sales@chugaopower.com. WhatsApp +86 189 3337 3873.'
)

JA = _body(
    '本通知は、CHUGAO が本サイトで収集する情報とその利用目的を説明するものです。chugaopower.com および全言語版に適用されます。',
    [
        ('事業者情報', '中山市楚高電子科技有限公司（中国広東省中山市古鎮鎮曹興西路 96 号）。LED スイッチング電源を製造しています。'),
        ('送信される情報', 'お問い合わせフォームを送信した場合のみ：氏名、メール、電話、会社名、製品ライン、数量、メッセージ。製品ページから移動した場合は型番が自動で含まれることがあります。'),
        ('利用目的', 'お問い合わせへの返信、見積の作成、サンプルや出荷の手配のためです。広告リストには使用せず、販売も行いません。'),
        ('第三者', 'お問い合わせは Formspree（フォーム配送サービス）経由で届きます。同意いただいた場合、Google Analytics が匿名のアクセス統計を記録し、Tencent TRTC の Knocket がチャットを読み込みます。いずれも独自のデータ処理を行う第三者です。'),
        ('Cookie と同意', '統計とチャットは Cookie の同意後にのみ読み込まれます。拒否してもサイトは利用でき、メールまたは WhatsApp でご連絡いただけます。同意の選択はブラウザに保存されます。'),
        ('お客様の選択', '送信された情報の訂正・削除、または同意の撤回を下記宛にご請求いただけます。対応前に保有データを確認いたします。'),
    ],
    '本通知は英文版を正本とします。訳文に差異がある場合は英文をご参照ください。',
    'お問い合わせ：info@chugaopower.com または sales@chugaopower.com、WhatsApp +86 189 3337 3873。'
)

KO = _body(
    '본 고지는 CHUGAO가 본 웹사이트에서 수집하는 정보와 이용 목적을 설명합니다. chugaopower.com 및 모든 언어 버전에 적용됩니다.',
    [
        ('회사 정보', 'Zhongshan Chugao Electronic Technology Co., Ltd.(중국 광둥성 중산시 구전진 차오싱시로 96번). LED 스위칭 전원을 제조합니다.'),
        ('전송되는 정보', '문의 양식을 제출할 때만: 이름, 이메일, 전화, 회사, 제품 라인, 수량, 메시지. 제품 페이지에서 이동한 경우 모델명이 자동 포함될 수 있습니다.'),
        ('이용 목적', '문의 회신, 견적 작성, 샘플 또는 출하 준비를 위해서입니다. 광고 목록에 사용하거나 판매하지 않습니다.'),
        ('제3자', '문의는 Formspree(양식 전달 서비스)를 통해 전달됩니다. 동의하신 경우 Google Analytics가 익명 트래픽 통계를 기록하고 Tencent TRTC의 Knocket이 채팅을 불러옵니다. 각각 자체 데이터 처리 정책을 가진 제3자입니다.'),
        ('쿠키 및 동의', '통계와 채팅은 쿠키 동의 후에만 로드됩니다. 거부해도 사이트는 정상 작동하며 이메일이나 WhatsApp으로 연락하실 수 있습니다. 동의 선택은 브라우저에 저장됩니다.'),
        ('고객의 선택', '아래 주소로 보낸 정보의 정정·삭제 또는 동의 철회를 요청하실 수 있습니다. 처리 전 보유 데이터를 확인해 드립니다.'),
    ],
    '본 고지는 영문판을 정본으로 합니다. 번역문에 차이가 있으면 영문을 참조해 주십시오.',
    '문의: info@chugaopower.com 또는 sales@chugaopower.com, WhatsApp +86 189 3337 3873.'
)

AR = _body(
    'يوضح هذا الإشعار المعلومات التي تجمعها CHUGAO على هذا الموقع وكيفية استخدامها، وينطبق على chugaopower.com وجميع النسخ اللغوية.',
    [
        ('من نحن', 'Zhongshan Chugao Electronic Technology Co., Ltd.، رقم 96 طريق Caoxing West، Guzhen، Zhongshan، Guangdong، الصين. نصنّع مصادر الطاقة التبديلية لـ LED.'),
        ('ما ترسله إلينا', 'فقط عند إرسال نموذج الاستفسار: الاسم والبريد الإلكتروني والهاتف والشركة وخط المنتج والكمية والرسالة. قد يُضاف رقم الطراز تلقائياً عند الوصول من صفحة منتج.'),
        ('لماذا نستخدمها', 'للرد على استفسارك وإعداد عرض السعر وترتيب العينات أو الشحن. لا نستخدمها في قوائم إعلانية ولا نبيعها.'),
        ('من يتلقاها أيضاً', 'يُسلَّم الاستفسار عبر Formspree (خدمة تسليم النماذج). وبعد موافقتك، يسجّل Google Analytics إحصاءات زيارات مجهولة وتحمّل Knocket من Tencent TRTC نافذة الدردشة. كل منها طرف ثالث له معالجته الخاصة للبيانات.'),
        ('ملفات تعريف الارتباط والموافقة', 'لا تُحمَّل الإحصاءات والدردشة إلا بعد قبول ملفات تعريف الارتباط. يمكنك الرفض ويبقى الموقع يعمل، ويمكنك مراسلتنا بالبريد أو WhatsApp. يُحفظ اختيارك في متصفحك.'),
        ('خياراتك', 'يمكنك طلب تصحيح البيانات التي أرسلتها أو حذفها، أو سحب الموافقة، بالكتابة إلى العنوان أدناه. سنؤكد ما نحتفظ به قبل التنفيذ.'),
    ],
    'النسخة الإنجليزية من هذا الإشعار هي المعتمدة. عند اختلاف الترجمة يُرجى الرجوع إلى النص الإنجليزي.',
    'للاستفسار: info@chugaopower.com أو sales@chugaopower.com، واتساب +86 189 3337 3873.'
)

IT = _body(
    'Questa informativa spiega quali dati CHUGAO raccoglie su questo sito e come li utilizza. Si applica a chugaopower.com e a tutte le versioni linguistiche.',
    [
        ('Chi siamo', 'Zhongshan Chugao Electronic Technology Co., Ltd., No. 96 Caoxing West Road, Guzhen, Zhongshan, Guangdong, Cina. Produciamo alimentatori switching per LED.'),
        ('Cosa ci invii', 'Solo inviando il modulo di richiesta: nome, e-mail, telefono, azienda, linea di prodotto, quantità e messaggio. Se arrivi da una scheda prodotto, il modello può essere incluso automaticamente.'),
        ('Perché li usiamo', 'Per rispondere alla richiesta, preparare un preventivo e organizzare campioni o spedizione. Non li usiamo per liste pubblicitarie e non li vendiamo.'),
        ('Chi altro li riceve', 'La richiesta è consegnata tramite Formspree (servizio di consegna moduli). Con il tuo consenso, Google Analytics registra statistiche di traffico anonime e Knocket di Tencent TRTC carica la chat. Ciascuno è una terza parte con propria gestione dei dati.'),
        ('Cookie e consenso', 'Statistiche e chat si caricano solo dopo l\'accettazione dei cookie. Puoi rifiutare: il sito funziona comunque e puoi scriverci via e-mail o WhatsApp. La scelta è salvata nel browser.'),
        ('Le tue opzioni', 'Puoi chiedere la rettifica o la cancellazione dei dati inviati, o revocare il consenso, scrivendo all\'indirizzo sotto. Confermeremo i dati detenuti prima di procedere.'),
    ],
    'La versione inglese di questa informativa è quella autorevole. In caso di difformità, fare riferimento al testo inglese.',
    'Contatti: info@chugaopower.com o sales@chugaopower.com. WhatsApp +86 189 3337 3873.'
)

PRIVACY_BODY = {
    'en': EN, 'zh': ZH, 'es': ES, 'fr': FR, 'de': DE, 'pt': PT,
    'ru': RU, 'ja': JA, 'ko': KO, 'ar': AR, 'it': IT,
}


PRIVACY_META = {
    'en': {'title': 'Privacy & data policy | CHUGAO LED power supplies',
           'desc': 'How CHUGAO handles inquiry, analytics and live-chat data on chugaopower.com, and how to contact us about your information.'},
    'zh': {'title': '隐私与数据政策 | 楚高 LED 电源',
           'desc': '说明楚高如何处理 chugaopower.com 上的询盘、统计与在线客服数据，以及如何联系更正或删除。'},
    'es': {'title': 'Política de privacidad | CHUGAO LED',
           'desc': 'Cómo CHUGAO trata los datos de consultas, analítica y chat en chugaopower.com y cómo contactarnos.'},
    'pt': {'title': 'Política de privacidade | CHUGAO LED',
           'desc': 'Como a CHUGAO trata dados de pedidos, estatísticas e chat em chugaopower.com e como nos contactar.'},
    'ru': {'title': 'Политика конфиденциальности | CHUGAO LED',
           'desc': 'Как CHUGAO обрабатывает данные запросов, аналитики и чата на chugaopower.com и как с нами связаться.'},
    'fr': {'title': 'Politique de confidentialité | CHUGAO LED',
           'desc': 'Comment CHUGAO traite les données de demande, de statistiques et de chat sur chugaopower.com et comment nous contacter.'},
    'de': {'title': 'Datenschutzerklärung | CHUGAO LED',
           'desc': 'Wie CHUGAO Anfrage-, Analyse- und Chat-Daten auf chugaopower.com verarbeitet und wie Sie uns kontaktieren.'},
    'ar': {'title': 'سياسة الخصوصية | CHUGAO LED',
           'desc': 'كيف تعالج CHUGAO بيانات الاستفسار والتحليلات والدردشة على chugaopower.com وكيفية التواصل معنا.'},
    'ja': {'title': 'プライバシーポリシー | CHUGAO LED',
           'desc': 'chugaopower.com でのお問い合わせ・解析・チャットデータの取り扱いと連絡方法を説明します。'},
    'ko': {'title': '개인정보 처리방침 | CHUGAO LED',
           'desc': 'chugaopower.com에서 문의, 분석, 채팅 데이터를如何处理하는지 및 문의 방법을 설명합니다.'},
    'it': {'title': 'Informativa privacy | CHUGAO LED',
           'desc': 'Come CHUGAO tratta i dati delle richieste, delle statistiche e della chat su chugaopower.com e come contattarci.'},
}
