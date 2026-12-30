# -*- coding: utf-8 -*-
"""CGS ultra-slim constant-voltage indoor LED driver series.

Source of truth: the 12 product photographs supplied by the factory. Every
number in CGS_MODELS is read from the label on the unit (Item No, input, DC
output voltage/current, output power, size, Ta/Tc, IP20 and EAC/CE/RoHS marks).
Commercial terms (MOQ, lead time, warranty, FOB) reuse facts already published
on the main site. Nothing is invented.
"""
import html as _html

LINE_KEY = 'products/cgs'
LINE_URL = '/products/cgs/'

CGS_MODELS = [
    dict(slug='cgs-24-12',  model='CGS-24-12',  watt=24,  volt=12, current='2A',    size='85 × 34 × 14 mm'),
    dict(slug='cgs-48-12',  model='CGS-48-12',  watt=48,  volt=12, current='4A',    size='115 × 34 × 14 mm'),
    dict(slug='cgs-72-12',  model='CGS-72-12',  watt=72,  volt=12, current='6A',    size='145 × 34 × 14 mm'),
    dict(slug='cgs-100-12', model='CGS-100-12', watt=100, volt=12, current='8.5A',  size='145 × 34 × 14 mm'),
    dict(slug='cgs-150-12', model='CGS-150-12', watt=150, volt=12, current='12.5A', size='175 × 34 × 14 mm'),
    dict(slug='cgs-200-12', model='CGS-200-12', watt=200, volt=12, current='16.6A', size='175 × 34 × 14 mm'),
    dict(slug='cgs-24-24',  model='CGS-24-24',  watt=24,  volt=24, current='1A',    size='85 × 34 × 14 mm'),
    dict(slug='cgs-48-24',  model='CGS-48-24',  watt=48,  volt=24, current='2A',    size='115 × 34 × 14 mm'),
    dict(slug='cgs-72-24',  model='CGS-72-24',  watt=72,  volt=24, current='3A',    size='145 × 34 × 14 mm'),
    dict(slug='cgs-100-24', model='CGS-100-24', watt=100, volt=24, current='4.2A',  size='145 × 34 × 14 mm'),
    dict(slug='cgs-150-24', model='CGS-150-24', watt=150, volt=24, current='6.25A', size='175 × 34 × 14 mm'),
    dict(slug='cgs-200-24', model='CGS-200-24', watt=200, volt=24, current='8.5A',  size='175 × 34 × 14 mm'),
]
for _m in CGS_MODELS:
    _m['img'] = '/images/%s.webp' % _m['slug']
    _m['jpg'] = '/images/%s.jpg' % _m['slug']
CGS_SKU_KEYS = {'products/' + m['slug']: m for m in CGS_MODELS}

# Short localized UI strings. Technical tokens (model, IP20, EAC/CE/RoHS,
# 190-240Vac, Ta/Tc) stay as printed on the nameplate.
TXT = {
 'en': dict(home='Home', products='Products', series='CGS slim drivers', nav='CGS slim drivers',
   h1='CGS Ultra-Slim Constant-Voltage LED Drivers',
   intro='12V and 24V constant-voltage drivers from 24W to 200W in a 14 mm slim metal housing. 190-240Vac input, IP20, EAC/CE/RoHS marks on the label.',
   table_title='Full model and size table', param='Parameter', detail='Detail', model='Model',
   power='Output power', output='Output voltage', current='Output current', size='Housing size (L × W × H)',
   input='Input', ip='Ingress protection', thermal='Ta / Tc', cert='Certification marks', warranty='Warranty',
   moq='MOQ', moq_val='No hard MOQ', lead='Lead time', payment='Payment', apps='Typical applications',
   cert_text='The label carries EAC, CE and RoHS 2011/65/EU marks. UL is handled per model on request; matching certificate PDFs are sent before the order.',
   custom='OEM and ODM', cta='Get a quote for', more_models='Other CGS models', other_lines='Other CHUGAO lines',
   qc='QC and service', qc_text='Every unit runs a routine 2-hour aging test before packing. Stock items carry a 3-year warranty; OEM terms are written into the contract.'),
 'zh': dict(home='首页', products='产品', series='CGS 超薄驱动', nav='CGS 超薄驱动',
   h1='CGS 超薄恒压 LED 驱动电源',
   intro='12V 与 24V 恒压输出，24W 至 200W，14mm 超薄金属外壳。190-240Vac 输入，IP20，铭牌带 EAC/CE/RoHS 标志。',
   table_title='全型号与尺寸表', param='参数', detail='数值', model='型号',
   power='输出功率', output='输出电压', current='输出电流', size='外壳尺寸（长 × 宽 × 高）',
   input='输入', ip='防护等级', thermal='Ta / Tc', cert='认证标志', warranty='质保',
   moq='起订量', moq_val='常规型号无硬性要求', lead='交期', payment='付款', apps='典型应用',
   cert_text='铭牌带 EAC、CE 与 RoHS 2011/65/EU 标志。UL 按型号申请；下单前提供对应证书 PDF。',
   custom='OEM 与 ODM', cta='询价', more_models='其他 CGS 型号', other_lines='楚高其他产品线',
   qc='质检与售后', qc_text='每台出货前经 2 小时满载老化。标准品质保 3 年；OEM 条款写入合同。'),
 'es': dict(home='Inicio', products='Productos', series='Drivers CGS slim', nav='Drivers CGS',
   h1='Fuentes LED slim CGS de voltaje constante',
   intro='Salidas constantes de 12V y 24V, de 24W a 200W, en carcasa metálica slim de 14 mm. Entrada 190-240Vac, IP20, marcas EAC/CE/RoHS en la etiqueta.',
   table_title='Tabla completa de modelos y medidas', param='Parámetro', detail='Detalle', model='Modelo',
   power='Potencia de salida', output='Voltaje de salida', current='Corriente de salida', size='Medidas (L × A × H)',
   input='Entrada', ip='Grado de protección', thermal='Ta / Tc', cert='Marcas de certificación', warranty='Garantía',
   moq='Pedido mínimo', moq_val='sin mínimo fijo', lead='Plazo de entrega', payment='Pago', apps='Aplicaciones típicas',
   cert_text='La etiqueta muestra marcas EAC, CE y RoHS 2011/65/EU. UL se gestiona por modelo; los PDF de certificado se envían antes del pedido.',
   custom='OEM y ODM', cta='Solicitar presupuesto de', more_models='Otros modelos CGS', other_lines='Otras líneas de CHUGAO',
   qc='QC y servicio', qc_text='Cada unidad supera 2 horas de burn-in a plena carga antes del embalaje. Garantía de 3 años en stock; condiciones OEM por contrato.'),
 'pt': dict(home='Início', products='Produtos', series='Drivers CGS slim', nav='Drivers CGS',
   h1='Fontes LED slim CGS de tensão constante',
   intro='Saídas constantes de 12V e 24V, de 24W a 200W, em caixa metálica slim de 14 mm. Entrada 190-240Vac, IP20, marcas EAC/CE/RoHS na etiqueta.',
   table_title='Tabela completa de modelos e medidas', param='Parâmetro', detail='Detalhe', model='Modelo',
   power='Potência de saída', output='Tensão de saída', current='Corrente de saída', size='Medidas (C × L × A)',
   input='Entrada', ip='Grau de proteção', thermal='Ta / Tc', cert='Marcas de certificação', warranty='Garantia',
   moq='Quantidade mínima', moq_val='sem mínimo fixo', lead='Prazo de entrega', payment='Pagamento', apps='Aplicações típicas',
   cert_text='A etiqueta mostra marcas EAC, CE e RoHS 2011/65/EU. UL é tratado por modelo; os PDF dos certificados são enviados antes do pedido.',
   custom='OEM e ODM', cta='Pedir orçamento de', more_models='Outros modelos CGS', other_lines='Outras linhas CHUGAO',
   qc='QC e serviço', qc_text='Cada unidade passa 2 horas de burn-in com carga total antes da embalagem. Garantia de 3 anos em stock; condições OEM por contrato.'),
 'ru': dict(home='Главная', products='Продукция', series='Тонкие драйверы CGS', nav='Драйверы CGS',
   h1='Тонкие источники LED CGS стабильного напряжения',
   intro='Выход 12V и 24V, от 24 Вт до 200 Вт, тонкий металлический корпус 14 мм. Вход 190-240Vac, IP20, на этикетке марки EAC/CE/RoHS.',
   table_title='Полная таблица моделей и размеров', param='Параметр', detail='Значение', model='Модель',
   power='Выходная мощность', output='Выходное напряжение', current='Выходной ток', size='Размеры (Д × Ш × В)',
   input='Вход', ip='Степень защиты', thermal='Ta / Tc', cert='Маркировки', warranty='Гарантия',
   moq='Минимальный заказ', moq_val='без жёсткого минимума', lead='Срок поставки', payment='Оплата', apps='Типичное применение',
   cert_text='На этикетке есть марки EAC, CE и RoHS 2011/65/EU. UL оформляется по модели; PDF сертификатов отправляем до заказа.',
   custom='OEM и ODM', cta='Запросить цену на', more_models='Другие модели CGS', other_lines='Другие линейки CHUGAO',
   qc='Контроль и сервис', qc_text='Каждое устройство проходит 48-часовую приработку под полной нагрузкой. Гарантия на складские позиции 3 года; OEM по договору.'),
 'fr': dict(home='Accueil', products='Produits', series='Drivers CGS slim', nav='Drivers CGS',
   h1='Alimentations LED CGS slim à tension constante',
   intro='Sorties 12V et 24V de 24W à 200W dans un boîtier métal slim de 14 mm. Entrée 190-240Vac, IP20, marques EAC/CE/RoHS sur l étiquette.',
   table_title='Tableau complet des modèles et dimensions', param='Paramètre', detail='Valeur', model='Modèle',
   power='Puissance de sortie', output='Tension de sortie', current='Courant de sortie', size='Dimensions (L × l × H)',
   input='Entrée', ip='Indice de protection', thermal='Ta / Tc', cert='Marques de certification', warranty='Garantie',
   moq='Commande minimum', moq_val='sans minimum fixe', lead='Délai', payment='Paiement', apps='Applications typiques',
   cert_text='L étiquette porte les marques EAC, CE et RoHS 2011/65/EU. UL est traité par modèle; les PDF de certificat sont envoyés avant commande.',
   custom='OEM et ODM', cta='Demander un devis pour', more_models='Autres modèles CGS', other_lines='Autres gammes CHUGAO',
   qc='QC et service', qc_text='Chaque unité subit 2 heures de burn-in à pleine charge avant emballage. Garantie 3 ans sur stock; conditions OEM au contrat.'),
 'de': dict(home='Startseite', products='Produkte', series='CGS Slim-Treiber', nav='CGS Treiber',
   h1='CGS Ultra-Flachnetzteile mit Konstantspannung',
   intro='12V und 24V Konstantspannung, 24W bis 200W, im 14 mm flachen Metallgehäuse. 190-240Vac Eingang, IP20, EAC/CE/RoHS-Zeichen auf dem Typenschild.',
   table_title='Vollständige Modell- und Maßentabelle', param='Parameter', detail='Wert', model='Modell',
   power='Ausgangsleistung', output='Ausgangsspannung', current='Ausgangsstrom', size='Gehäusemaße (L × B × H)',
   input='Eingang', ip='Schutzgrad', thermal='Ta / Tc', cert='Zulassungszeichen', warranty='Garantie',
   moq='Mindestmenge', moq_val='kein festes Minimum', lead='Lieferzeit', payment='Zahlung', apps='Typische Anwendungen',
   cert_text='Das Typenschild zeigt EAC, CE und RoHS 2011/65/EU. UL wird modellbezogen bearbeitet; Zertifikats-PDFs gehen vor der Bestellung raus.',
   custom='OEM und ODM', cta='Angebot anfordern für', more_models='Weitere CGS-Modelle', other_lines='Weitere CHUGAO-Linien',
   qc='QC und Service', qc_text='Jedes Gerät läuft vor dem Verpacken 2 Stunden Volllast-Burn-in. 3 Jahre Garantie auf Lagerware; OEM-Bedingungen im Vertrag.'),
 'ar': dict(home='الرئيسية', products='المنتجات', series='محولات CGS الرفيعة', nav='محولات CGS',
   h1='مصادر LED الرفيعة CGS ذات الجهد الثابت',
   intro='خرج ثابت 12V و24V من 24 واط إلى 200 واط في هيكل معدني رفيع بسماكة 14 مم. دخل 190-240Vac، IP20، وعلامات EAC/CE/RoHS على الملصق.',
   table_title='جدول الطرازات والأبعاد الكامل', param='المعلمة', detail='القيمة', model='الطراز',
   power='قدرة الخرج', output='جهد الخرج', current='تيار الخرج', size='أبعاد الهيكل (ط × ع × ارتفاع)',
   input='الدخل', ip='درجة الحماية', thermal='Ta / Tc', cert='علامات الاعتماد', warranty='الضمان',
   moq='الحد الأدنى', moq_val='بدون حد أدنى ثابت', lead='مدة التسليم', payment='الدفع', apps='التطبيقات النموذجية',
   cert_text='يحمل الملصق علامات EAC وCE وRoHS 2011/65/EU. تُعتمد UL حسب الطراز، وتُرسل ملفات الشهادات قبل الطلب.',
   custom='OEM وODM', cta='اطلب سعر', more_models='طرازات CGS أخرى', other_lines='خطوط CHUGAO الأخرى',
   qc='الجودة والخدمة', qc_text='كل وحدة تختبار ساعتين تحت حمل كامل قبل التعبئة. ضمان 3 سنوات للمخزون، وشروط OEM في العقد.'),
 'ja': dict(home='ホーム', products='製品', series='CGS スリムドライバー', nav='CGS ドライバー',
   h1='CGS 超薄型・定電圧 LED ドライバー',
   intro='12V/24V 定電圧出力、24W〜200W、厚さ14mmのスリム金属筐体。入力190-240Vac、IP20、ラベルにEAC/CE/RoHS表示。',
   table_title='全機種・寸法一覧', param='項目', detail='内容', model='型番',
   power='出力電力', output='出力電圧', current='出力電流', size='筐体寸法（長 × 幅 × 高）',
   input='入力', ip='保護等級', thermal='Ta / Tc', cert='認証表示', warranty='保証',
   moq='最小ロット', moq_val='固定の最小数量なし', lead='納期', payment='支払い', apps='代表用途',
   cert_text='ラベルにEAC、CE、RoHS 2011/65/EUの表示があります。ULは機種ごとに申請し、認証PDFは発注前に送付します。',
   custom='OEM / ODM', cta='見積を依頼', more_models='他の CGS 機種', other_lines='CHUGAO の他の製品群',
   qc='品質管理とサービス', qc_text='全品を出荷前に2時間フル負荷エージングします。在庫品は3年保証、OEM条件は契約に記載します。'),
 'ko': dict(home='홈', products='제품', series='CGS 슬림 드라이버', nav='CGS 드라이버',
   h1='CGS 초슬림 정전압 LED 드라이버',
   intro='12V/24V 정전압 출력, 24W~200W, 두께 14mm 슬림 금속 케이스. 입력 190-240Vac, IP20, 라벨에 EAC/CE/RoHS 마크.',
   table_title='전체 모델 및 치수 표', param='항목', detail='값', model='모델',
   power='출력 전력', output='출력 전압', current='출력 전류', size='케이스 치수(가로 × 세로 × 높이)',
   input='입력', ip='보호 등급', thermal='Ta / Tc', cert='인증 마크', warranty='보증',
   moq='최소 주문', moq_val='고정 최소 수량 없음', lead='납기', payment='결제', apps='주요 용도',
   cert_text='라벨에 EAC, CE, RoHS 2011/65/EU 마크가 있습니다. UL은 모델별로 진행하며 인증서 PDF는 주문 전에 보냅니다.',
   custom='OEM 및 ODM', cta='견적 요청', more_models='다른 CGS 모델', other_lines='CHUGAO 다른 제품군',
   qc='품질 관리 및 서비스', qc_text='모든 제품은 포장 전 2시간 Full-load 에이징을 거칩니다. 재고품은 3년 보증, OEM 조건은 계약서에 명시합니다.'),
 'it': dict(home='Home', products='Prodotti', series='Driver CGS slim', nav='Driver CGS',
   h1='Alimentatori LED CGS slim a tensione costante',
   intro='Uscite costanti 12V e 24V da 24W a 200W in un corpo metallico slim da 14 mm. Ingresso 190-240Vac, IP20, marchi EAC/CE/RoHS sull etichetta.',
   table_title='Tabella completa modelli e dimensioni', param='Parametro', detail='Valore', model='Modello',
   power='Potenza in uscita', output='Tensione in uscita', current='Corrente in uscita', size='Dimensioni (L × P × H)',
   input='Ingresso', ip='Grado di protezione', thermal='Ta / Tc', cert='Marchi di certificazione', warranty='Garanzia',
   moq='Ordine minimo', moq_val='nessun minimo fisso', lead='Tempo di consegna', payment='Pagamento', apps='Applicazioni tipiche',
   cert_text='L etichetta riporta i marchi EAC, CE e RoHS 2011/65/EU. UL viene gestito per modello; i PDF dei certificati sono inviati prima dell ordine.',
   custom='OEM e ODM', cta='Richiedi un preventivo per', more_models='Altri modelli CGS', other_lines='Altre linee CHUGAO',
   qc='QC e servizio', qc_text='Ogni unità fa 2 ore di burn-in a pieno carico prima dell imballo. Garanzia 3 anni sui modelli a magazzino; condizioni OEM a contratto.'),
}

META_TPL = {
 'en': dict(line_t='CGS Slim LED Driver 24-200W | CHUGAO OEM ODM',
   line_d='China CGS ultra-slim constant-voltage LED drivers, 12V/24V, 24-200W, 14mm housing, IP20, EAC/CE/RoHS. No hard MOQ, 3-year warranty.',
   sku_t='{model} {watt}W {volt}V Slim LED Driver | CHUGAO',
   sku_d='{model}: {watt}W constant-voltage LED driver, DC {volt}V {current}, 190-240Vac, IP20, {size}. EAC/CE/RoHS, no hard MOQ, 3-year warranty.'),
 'zh': dict(line_t='CGS 超薄 LED 驱动 24-200W | 楚高 OEM ODM',
   line_d='中国 CGS 超薄恒压 LED 驱动，12V/24V，24-200W，14mm 外壳，IP20，EAC/CE/RoHS。常规型号无硬性起订量，3 年质保。',
   sku_t='{model} {watt}W {volt}V 超薄 LED 驱动 | 楚高',
   sku_d='{model}：{watt}W 恒压驱动，DC {volt}V {current}，190-240Vac，IP20，{size}。EAC/CE/RoHS，常规型号无硬性起订量，3 年质保。'),
 'es': dict(line_t='Driver LED slim CGS 24-200W | CHUGAO OEM ODM',
   line_d='Fabricante chino de fuentes CGS slim de voltaje constante, 12V/24V, 24-200W, carcasa 14mm, IP20, EAC/CE/RoHS. No hard MOQ, garantía 3 años.',
   sku_t='{model} Driver LED slim {watt}W {volt}V | CHUGAO',
   sku_d='{model}: fuente de voltaje constante {watt}W, DC {volt}V {current}, 190-240Vac, IP20, {size}. EAC/CE/RoHS, No hard MOQ, garantía 3 años.'),
 'pt': dict(line_t='Driver LED slim CGS 24-200W | CHUGAO OEM ODM',
   line_d='Fabricante chinês de fontes CGS slim de tensão constante, 12V/24V, 24-200W, caixa 14mm, IP20, EAC/CE/RoHS. No hard MOQ, garantia 3 anos.',
   sku_t='{model} Driver LED slim {watt}W {volt}V | CHUGAO',
   sku_d='{model}: fonte de tensão constante {watt}W, DC {volt}V {current}, 190-240Vac, IP20, {size}. EAC/CE/RoHS, No hard MOQ, garantia 3 anos.'),
 'ru': dict(line_t='Тонкий LED-драйвер CGS 24-200 Вт | CHUGAO OEM ODM',
   line_d='Китайский производитель тонких драйверов CGS стабильного напряжения, 12/24 В, 24-200 Вт, корпус 14 мм, IP20, EAC/CE/RoHS. No hard MOQ, гарантия 3 года.',
   sku_t='{model} Тонкий LED-драйвер {watt} Вт {volt} В | CHUGAO',
   sku_d='{model}: драйвер {watt} Вт стабильного напряжения, DC {volt} В {current}, 190-240Vac, IP20, {size}. EAC/CE/RoHS, No hard MOQ, гарантия 3 года.'),
 'fr': dict(line_t='Driver LED slim CGS 24-200W | CHUGAO OEM ODM',
   line_d='Fabricant chinois de drivers CGS slim à tension constante, 12V/24V, 24-200W, boîtier 14mm, IP20, EAC/CE/RoHS. Commande min. 50, garantie 3 ans.',
   sku_t='{model} Driver LED slim {watt}W {volt}V | CHUGAO',
   sku_d='{model}: alimentation {watt}W à tension constante, DC {volt}V {current}, 190-240Vac, IP20, {size}. EAC/CE/RoHS, sans minimum fixe, garantie 3 ans.'),
 'de': dict(line_t='CGS Slim-LED-Treiber 24-200W | CHUGAO OEM ODM',
   line_d='Chinesischer Hersteller von CGS Slim-Netzteilen mit Konstantspannung, 12V/24V, 24-200W, 14mm Gehäuse, IP20, EAC/CE/RoHS. No hard MOQ, 3 Jahre Garantie.',
   sku_t='{model} Slim-LED-Treiber {watt}W {volt}V | CHUGAO',
   sku_d='{model}: Konstantspannungs-Netzteil {watt}W, DC {volt}V {current}, 190-240Vac, IP20, {size}. EAC/CE/RoHS, No hard MOQ, 3 Jahre Garantie.'),
 'ar': dict(line_t='محول LED رفيع CGS 24-200 واط | CHUGAO OEM ODM',
   line_d='مصنع صيني لمحولات CGS الرفيعة ذات الجهد الثابت، 12/24V، 24-200 واط، هيكل 14مم، IP20، EAC/CE/RoHS. حد أدنى 50، ضمان 3 سنوات.',
   sku_t='{model} محول LED رفيع {watt} واط {volt}V | CHUGAO',
   sku_d='{model}: محول {watt} واط جهد ثابت، DC {volt}V {current}، 190-240Vac، IP20، {size}. EAC/CE/RoHS، بدون حد أدنى ثابت، ضمان 3 سنوات.'),
 'ja': dict(line_t='CGS スリム LED ドライバー 24-200W | CHUGAO OEM ODM',
   line_d='中国製 CGS 超薄型定電圧LEDドライバー、12V/24V、24-200W、14mm筐体、IP20、EAC/CE/RoHS。固定の最小数量なし、3年保証。',
   sku_t='{model} スリム LED ドライバー {watt}W {volt}V | CHUGAO',
   sku_d='{model}：{watt}W 定電圧ドライバー、DC {volt}V {current}、190-240Vac、IP20、{size}。EAC/CE/RoHS、固定の最小数量なし、3年保証。'),
 'ko': dict(line_t='CGS 슬림 LED 드라이버 24-200W | CHUGAO OEM ODM',
   line_d='중국산 CGS 초슬림 정전압 LED 드라이버, 12V/24V, 24-200W, 14mm 케이스, IP20, EAC/CE/RoHS. 최소 50대, 3년 보증.',
   sku_t='{model} 슬림 LED 드라이버 {watt}W {volt}V | CHUGAO',
   sku_d='{model}: {watt}W 정전압 드라이버, DC {volt}V {current}, 190-240Vac, IP20, {size}. EAC/CE/RoHS, 최소 50대, 3년 보증.'),
 'it': dict(line_t='Driver LED slim CGS 24-200W | CHUGAO OEM ODM',
   line_d='Produttore cinese di driver CGS slim a tensione costante, 12V/24V, 24-200W, corpo 14mm, IP20, EAC/CE/RoHS. No hard MOQ, garanzia 3 anni.',
   sku_t='{model} Driver LED slim {watt}W {volt}V | CHUGAO',
   sku_d='{model}: alimentatore {watt}W a tensione costante, DC {volt}V {current}, 190-240Vac, IP20, {size}. EAC/CE/RoHS, No hard MOQ, garanzia 3 anni.'),
}

CGS_META = {
    LINE_KEY: {lang: {'title': v['line_t'], 'desc': v['line_d']} for lang, v in META_TPL.items()}
}
for _lang, _v in META_TPL.items():
    for _m in CGS_MODELS:
        CGS_META.setdefault('products/' + _m['slug'], {})[_lang] = {
            'title': _v['sku_t'].format(**_m),
            'desc': _v['sku_d'].format(**_m),
        }


def _e(value):
    return _html.escape(str(value), quote=True)


def _picture(m, cls=''):
    s = _m_slug = m['slug']
    return (
        '<picture class="' + cls + '">'
        '<source type="image/avif" srcset="/images/' + s + '-sm.avif 600w, /images/' + s + '-md.avif 1200w" sizes="(max-width:768px) 100vw, 50vw">'
        '<source type="image/webp" srcset="/images/' + s + '-sm.webp 600w, /images/' + s + '-md.webp 1200w" sizes="(max-width:768px) 100vw, 50vw">'
        '<img src="' + m['jpg'] + '" alt="' + _e(m['model']) + ' slim constant-voltage LED driver" loading="lazy" style="width:100%;height:100%;object-fit:contain">'
        '</picture>')


def _crumb(t, mid):
    return ('<nav class="bc-nav"><a href="/">' + _e(t['home']) + '</a> &rsaquo; '
            '<a href="/products/">' + _e(t['products']) + '</a> &rsaquo; '
            '<a href="' + LINE_URL + '">' + _e(t['series']) + '</a> &rsaquo; <span>' + _e(mid) + '</span></nav>')


def _spec_rows(t, rows):
    return ''.join('<tr><td>' + _e(k) + '</td><td>' + _e(v) + '</td></tr>' for k, v in rows)


def _cta(t, model):
    return ('<p style="margin-top:32px"><a class="btn-p" href="/#inquiry?product=indoor&amp;model='
            + _e(model) + '">' + _e(t['cta']) + ' ' + _e(model) + '</a></p>')


def cgs_line_body(lang):
    t = TXT.get(lang, TXT['en'])
    cards = ''.join(
        '<a class="bc" href="/products/' + m['slug'] + '/"><div class="bi">' + _picture(m)
        + '</div><div class="bn"><h3>' + _e(m['model']) + '</h3><p>' + str(m['watt']) + 'W · DC '
        + str(m['volt']) + 'V · ' + _e(m['current']) + '</p></div></a>' for m in CGS_MODELS)
    table = ''.join(
        '<tr><td><a href="/products/' + m['slug'] + '/">' + _e(m['model']) + '</a></td><td>'
        + str(m['watt']) + 'W</td><td>DC ' + str(m['volt']) + 'V</td><td>' + _e(m['current'])
        + '</td><td>' + _e(m['size']) + '</td></tr>' for m in CGS_MODELS)
    return '''<main id="main" class="cgs-main"><section class="sec sa"><div class="c">
''' + _crumb(t, t['series']) + '''
<h1>''' + _e(t['h1']) + '''</h1>
<p class="ss" style="margin:0 auto 44px">''' + _e(t['intro']) + '''</p>
<div class="bg cgs-grid" style="margin-bottom:52px">''' + cards + '''</div>
<h2>''' + _e(t['table_title']) + '''</h2>
<div class="table-scroll" tabindex="0"><table class="spec-table">
<tr><th>''' + _e(t['model']) + '''</th><th>''' + _e(t['power']) + '''</th><th>''' + _e(t['output']) + '''</th><th>''' + _e(t['current']) + '''</th><th>''' + _e(t['size']) + '''</th></tr>
''' + table + '''</table></div>
<h2>''' + _e(t['custom']) + '''</h2>
<p>''' + _e(t['cert_text']) + '''</p>
<div class="quote-card" style="padding:20px 24px;margin-top:18px"><ul style="list-style:none;padding-left:0;margin:0">
<li><strong>''' + _e(t['input']) + ''':</strong> 190-240Vac 50/60Hz</li>
<li><strong>''' + _e(t['ip']) + ''':</strong> IP20 · Ta 40°C / Tc 75°C</li>
<li><strong>''' + _e(t['moq']) + ''':</strong> ''' + _e(t['moq_val']) + ''' · 500 pcs OEM</li>
<li><strong>''' + _e(t['lead']) + ''':</strong> 3-7 days stock · 25-30 days OEM</li>
<li><strong>''' + _e(t['payment']) + ''':</strong> 30% T/T deposit, 70% before shipment</li>
<li><strong>''' + _e(t['warranty']) + ''':</strong> 3 years stock</li>
</ul></div>
<h2>''' + _e(t['qc']) + '''</h2>
<p>''' + _e(t['qc_text']) + '''</p>
''' + _cta(t, 'CGS series') + '''
<p><a href="/products/indoor/">Indoor LED Drivers (6-1000W)</a> &nbsp;·&nbsp; <a href="/blog-8/">How to size an LED power supply</a></p>
</div></section></main>'''


def cgs_sku_body(m, lang):
    t = TXT.get(lang, TXT['en'])
    sib = [x for x in CGS_MODELS if x['slug'] != m['slug']]
    sib_links = ''.join('<li><a href="/products/' + x['slug'] + '/">' + _e(x['model']) + '</a> — '
                        + str(x['watt']) + 'W / DC ' + str(x['volt']) + 'V</li>' for x in sib)
    rows = [
        (t['power'], str(m['watt']) + 'W (Max)'), (t['model'], m['model']),
        (t['output'], 'DC ' + str(m['volt']) + 'V'), (t['current'], m['current']),
        (t['size'], m['size']), (t['input'], '190-240Vac 50/60Hz'),
        (t['ip'], 'IP20'), (t['thermal'], 'Ta 40°C / Tc 75°C'),
        (t['cert'], 'EAC / CE / RoHS 2011/65/EU'), (t['warranty'], '3 years stock'),
    ]
    return '''<main id="main" class="cgs-main"><section class="sec sa"><div class="c">
''' + _crumb(t, m['model']) + '''
<h1>''' + _e(m['model']) + ''' — ''' + _e(t['series']) + '''</h1>
<p class="ss" style="margin:0 auto 36px">''' + str(m['watt']) + '''W constant-voltage LED driver · DC ''' + str(m['volt']) + '''V ''' + _e(m['current']) + ''' · ''' + _e(m['size']) + '''</p>
<div class="ag" style="margin-bottom:44px">
<div class="at"><h2>''' + _e(t['apps']) + '''</h2>
<p>''' + _e(t['intro']) + '''</p></div>
<div class="aimg">''' + _picture(m) + '''</div>
</div>
<h2>''' + _e(t['table_title']) + '''</h2>
<div class="table-scroll" tabindex="0"><table class="spec-table">
<tr><th>''' + _e(t['param']) + '''</th><th>''' + _e(t['detail']) + '''</th></tr>
''' + _spec_rows(t, rows) + '''</table></div>
<h2>''' + _e(t['custom']) + '''</h2>
<p>''' + _e(t['cert_text']) + '''</p>
<h2>''' + _e(t['qc']) + '''</h2>
<p>''' + _e(t['qc_text']) + ''' · ''' + _e(t['moq']) + ''': ''' + _e(t['moq_val']) + ''' · ''' + _e(t['lead']) + ''' 3-7 days · ''' + _e(t['payment']) + ''' 30/70 T/T</p>
<h2>''' + _e(t['more_models']) + '''</h2>
<ul class="sib-list">''' + sib_links + '''</ul>
''' + _cta(t, m['model']) + '''
<p><a href="''' + LINE_URL + '''">''' + _e(t['series']) + '''</a> &nbsp;·&nbsp; <a href="/products/">''' + _e(t['products']) + '''</a></p>
</div></section></main>'''
