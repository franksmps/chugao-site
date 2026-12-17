# -*- coding: utf-8 -*-
"""Localized <title> / meta description for the Field Notes blog.

All 11 public languages are covered (en + zh + es/pt/ru/fr/de/ar + ja/ko/it).
ja/ko/it are AI translations pending native review; zh blog-6/7/8 bodies are
translated via blog_body_zh.BLOG_BODY (per-language nested dict). Consumed by
build_i18n.build_page
via set_title_desc.
"""
BLOG_META = {
    'blog': {
        'es': {
            'title': "Notas de Campo - Guías y análisis de fuentes de alimentación LED | CHUGAO",
            'desc': "Notas de Campo de CHUGAO: guías prácticas de fuentes LED, explicaciones de grados IP, novedades de mercado y consejos de certificación para importadores e instaladores.",
        },
        'zh': {
            'title': "CHUGAO 现场笔记",
            'desc': "CHUGAO 现场笔记：来自 LED 电源工厂产线与现场的一手经验，涵盖选型方法、IP 防护等级、认证要求、调光与浪涌防护、散热与寿命，助进口商、工程商与安装方少走弯路。",
        },
        'pt': {
            'title': "Notas de Campo - Guias e análises de fontes de alimentação LED | CHUGAO",
            'desc': "Notas de Campo da CHUGAO: guias práticos de fontes LED, explicações de nível IP, novidades de mercado e dicas de certificação para importadores e instaladores.",
        },
        'ru': {
            'title': "Полевые заметки - руководства и обзоры блоков питания LED | CHUGAO",
            'desc': "Полевые заметки CHUGAO: практические руководства по блокам питания LED, разъяснение степеней защиты IP, заметки о рынке и советы по сертификации для импортёров и монтажников.",
        },
        'fr': {
            'title': "Notes de terrain - guides et analyses des alimentations LED | CHUGAO",
            'desc': "Notes de terrain CHUGAO : guides pratiques sur les alimentations LED, explications des indices IP, tendances du marché et conseils de certification pour les importateurs et installateurs.",
        },
        'de': {
            'title': "Feldbesuche - Leitfäden und Einblicke zu LED-Netzteilen | CHUGAO",
            'desc': "Feldbesuche von CHUGAO: praktische Leitfäden zu LED-Netzteilen, Erklärungen der IP-Schutzarten, Marktnotizen und Zertifizierungstipps für Importeure und Installateure.",
        },
        'ar': {
            'title': "ملاحظات ميدانية - أدلة ورؤى حول مزودات طاقة LED | CHUGAO",
            'desc': "ملاحظات ميدانية من CHUGAO: أدلة عملية حول مزودات طاقة LED، وشرح درجات الحماية IP، وملاحظات السوق ونصائح الشهادات للمستوردين والمركّبين.",
        },
        'ja': {
            'title': "現場ノート - LED 電源のガイドと解説 | CHUGAO",
            'desc': "CHUGAO 現場ノート：輸入業者・施工者向けの実践的な LED 電源ガイド、IP 等級の解説、市場情報、認証のヒント。",
        },
        'ko': {
            'title': "현장 노트 - LED 전원 가이드 및 분석 | CHUGAO",
            'desc': "CHUGAO 현장 노트: 수입업체·시공업체를 위한 실전 LED 전원 가이드, IP 등급 설명, 시장 정보, 인증 팁.",
        },
        'it': {
            'title': "Note dal Campo - guide e analisi per alimentatori LED | CHUGAO",
            'desc': "Note dal Campo CHUGAO: guide pratiche agli alimentatori LED, spiegazioni delle classi IP, note di mercato e consigli sulle certificazioni per importatori e installatori.",
        },
    },
    'blog-1': {
        'es': {
            'title': "Elija la fuente de alimentación LED adecuada en 3 pasos | Notas de Campo CHUGAO",
            'desc': "Cómo elegir la fuente LED correcta: coincidencia de potencia, grado IP según el entorno y compatibilidad de voltaje de entrada, explicado de forma sencilla.",
        },
        'zh': {
            'title': "3 步选对 LED 电源",
            'desc': "选对 LED 电源只需抓住三点：功率是否匹配、防护等级是否适合使用环境、输入电压是否兼容。本文用通俗方式讲清这三点如何影响你的项目。",
        },
        'pt': {
            'title': "Escolha a fonte de alimentação LED certa em 3 passos | Notas de Campo CHUGAO",
            'desc': "Como escolher a fonte LED correta: correspondência de potência, nível IP conforme o ambiente e compatibilidade de tensão de entrada, explicado de forma simples.",
        },
        'ru': {
            'title': "Выберите подходящий блок питания LED за 3 шага | Полевые заметки CHUGAO",
            'desc': "Как выбрать правильный блок питания LED: подбор мощности, степень IP в зависимости от условий и совместимость по входному напряжению — простыми словами.",
        },
        'fr': {
            'title': "Choisir la bonne alimentation LED en 3 étapes | Notes de terrain CHUGAO",
            'desc': "Comment choisir la bonne alimentation LED : correspondance de puissance, indice IP selon l'environnement et compatibilité de la tension d'entrée, expliqué simplement.",
        },
        'de': {
            'title': "Das richtige LED-Netzteil in 3 Schritten wählen | Feldbesuche CHUGAO",
            'desc': "So wählen Sie das richtige LED-Netzteil: Leistungsabgleich, IP-Schutzart je nach Umgebung und Kompatibilität der Eingangsspannung – einfach erklärt.",
        },
        'ar': {
            'title': "اختر مزوّد طاقة LED المناسب في 3 خطوات | ملاحظات ميدانية CHUGAO",
            'desc': "كيفية اختيار مزوّد طاقة LED الصحيح: مطابقة القدرة، ودرجة IP حسب البيئة، وتوافق جهد الدخل، موضّحًا ببساطة.",
        },
        'ja': {
            'title': "3 ステップで選ぶ正しい LED 電源 | CHUGAO 現場ノート",
            'desc': "正しい LED 電源の選び方：電力の適合、環境に応じた IP 等級、入力電圧の互換性という 3 つの要点を、プロジェクトへの影響とともにわかりやすく解説します。",
        },
        'ko': {
            'title': "3단계로 맞는 LED 전원 선택하기 | CHUGAO 현장 노트",
            'desc': "올바른 LED 전원 선택법: 출력 정합, 환경에 맞는 IP 등급, 입력 전압 호환성이라는 세 가지 핵심이 프로젝트에 미치는 영향을 알기 쉽게 설명합니다.",
        },
        'it': {
            'title': "Scegliere l'alimentatore LED giusto in 3 passi | Note dal Campo CHUGAO",
            'desc': "Come scegliere il giusto alimentatore LED: corrispondenza di potenza, classe IP per ambiente e compatibilità di tensione, spiegato in modo semplice.",
        },
    },
    'blog-2': {
        'es': {
            'title': "IP20 frente a IP65, IP67 e IP68 | Notas de Campo CHUGAO",
            'desc': "Grado IP explicado para fuentes LED: qué significan los números, dónde se usa cada grado y cómo elegir el adecuado para su proyecto.",
        },
        'zh': {
            'title': "IP20、IP43、IP67、IP68 怎么选",
            'desc': "IP 等级的两个数字各代表什么？IP20、IP43、IP67、IP68 分别能防什么、在哪些环境下会失效，以及室内、户外、地埋、潮湿等场景该如何对号入座。",
        },
        'pt': {
            'title': "IP20 vs IP65 vs IP67 vs IP68 | Notas de Campo CHUGAO",
            'desc': "Nível IP explicado para fontes LED: o que significam os números, onde cada nível é usado e como escolher o certo para o seu projeto.",
        },
        'ru': {
            'title': "IP20 против IP43, IP67 и IP68 | Полевые заметки CHUGAO",
            'desc': "Что означает степень IP для блоков питания LED: о чём говорят цифры, где применяется каждая степень и как выбрать подходящую для вашего проекта.",
        },
        'fr': {
            'title': "IP20 vs IP65 vs IP67 vs IP68 | Notes de terrain CHUGAO",
            'desc': "Indice IP expliqué pour les alimentations LED : ce que signifient les chiffres, où chaque indice est utilisé et comment choisir le bon pour votre projet.",
        },
        'de': {
            'title': "IP20 vs IP65 vs IP67 vs IP68 | Feldbesuche CHUGAO",
            'desc': "IP-Schutzart erklärt für LED-Netzteile: was die Zahlen bedeuten, wo jede Schutzart eingesetzt wird und wie Sie die richtige für Ihr Projekt auswählen.",
        },
        'ar': {
            'title': "IP20 مقابل IP43 وIP67 وIP68 | ملاحظات ميدانية CHUGAO",
            'desc': "شرح درجة IP لمزوّدات طاقة LED: ماذا تعني الأرقام، وأين تُستخدم كل درجة، وكيف تختار المناسب لمشروعك.",
        },
        'ja': {
            'title': "IP20・IP43・IP67・IP68 の違い | CHUGAO 現場ノート",
            'desc': "LED ドライバーの IP 等級解説：数字の意味、IP20・IP43・IP67・IP68 それぞれが守れる範囲と限界、屋内・屋外・埋設・湿潤など用途別の正しい選び方。",
        },
        'ko': {
            'title': "IP20·IP43·IP67·IP68 비교 | CHUGAO 현장 노트",
            'desc': "LED 구동장치의 IP 등급 설명: 숫자의 의미, IP20·IP43·IP67·IP68이 각각 보호하는 범위와 한계, 실내·옥외·매립·습윤 등 용도별 올바른 선택법.",
        },
        'it': {
            'title': "IP20 vs IP65 vs IP67 vs IP68 | Note dal Campo CHUGAO",
            'desc': "Classi IP spiegate per driver LED: cosa significano i numeri, dove si usa ogni classe e come scegliere quella giusta per il progetto.",
        },
    },
    'blog-3': {
        'es': {
            'title': "Mercado LED 2026: lo que estamos viendo | Notas de Campo CHUGAO",
            'desc': "Observaciones directas desde la fábrica: tendencias de demanda de drivers LED en 2026 — qué mercados crecen, qué especificaciones piden más los compradores y cómo se mueven los precios.",
        },
        'zh': {
            'title': "2026 LED 市场：我们看到的",
            'desc': "2026 年 LED 驱动市场，来自工厂产线而非分析师的观察：哪些市场需求在增长、买家最常追加哪些规格、原材料与运费如何影响报价，以及下单节奏的变化。",
        },
        'pt': {
            'title': "Mercado LED 2026: o que estamos a ver | Notas de Campo CHUGAO",
            'desc': "Observações diretas do chão de fábrica: tendências de procura por drivers LED em 2026 — que mercados estão a crescer, que especificações os compradores mais pedem e como os preços se movem.",
        },
        'ru': {
            'title': "Рынок LED 2026: что мы наблюдаем | Полевые заметки CHUGAO",
            'desc': "Наблюдения прямо с завода: тенденции спроса на драйверы LED в 2026 году — какие рынки растут, какие характеристики покупатели запрашивают чаще всего и как движутся цены.",
        },
        'fr': {
            'title': "Marché LED 2026 : ce que nous observons | Notes de terrain CHUGAO",
            'desc': "Observations directes de l'atelier : tendances de la demande de drivers LED en 2026 — quels marchés se développent, quelles caractéristiques les acheteurs demandent le plus et comment les prix évoluent.",
        },
        'de': {
            'title': "LED-Markt 2026: was wir beobachten | Feldbesuche CHUGAO",
            'desc': "Beobachtungen direkt aus der Fertigung: Trends der Nachfrage nach LED-Treibern 2026 — welche Märkte wachsen, welche Spezifikationen Käufer am meisten wünschen und wie sich die Preise bewegen.",
        },
        'ar': {
            'title': "سوق LED لعام 2026: ما نلاحظه | ملاحظات ميدانية CHUGAO",
            'desc': "ملاحظات مباشرة من أرض المصنع: اتجاهات الطلب على محركات LED لعام 2026 — أي الأسواق تنمو، وأي المواصفات يطلبها المشترون أكثر، وكيف تتحرك الأسعار.",
        },
        'ja': {
            'title': "LED 市場 2026：現場で見ていること | CHUGAO 現場ノート",
            'desc': "工場現場からの直接的な観察：2026 年の LED ドライバー需要トレンド——成長する市場、買い手が求める仕様、価格の動き。",
        },
        'ko': {
            'title': "LED 시장 2026: 현장에서 보는 것들 | CHUGAO 현장 노트",
            'desc': "공장 현장의 직접 관찰: 2026년 LED 구동장치 수요 동향——성장하는 시장, 구매자가 요구하는 사양, 가격 흐름.",
        },
        'it': {
            'title': "Mercato LED 2026: cosa stiamo osservando | Note dal Campo CHUGAO",
            'desc': "Osservazioni dirette dalla fabbrica: trend di domanda dei driver LED nel 2026 — quali mercati crescono, quali specifiche chiedono i buyer e come si muovono i prezzi.",
        },
    },
    'blog-4': {
        'es': {
            'title': "Certificación BIS para drivers LED: guía de importación a India | Notas de Campo CHUGAO",
            'desc': "Qué significa la certificación BIS de India para los importadores de fuentes LED. Requisitos de IS 13252 Parte 1, proceso de prueba, plazos, coste y cómo un proveedor con BIS como CHUGAO le ayuda a pasar aduanas más rápido.",
        },
        'zh': {
            'title': "LED 驱动 BIS 认证：印度进口指南",
            'desc': "印度 BIS 认证对 LED 驱动进口意味着什么：IS 13252 第 1 部分的要求、测试与注册流程、典型周期与成本，以及选择像 CHUGAO 这样的 BIS 供应商如何加快清关。",
        },
        'pt': {
            'title': "Certificação BIS para drivers LED: guia de importação para a Índia | Notas de Campo CHUGAO",
            'desc': "O que a certificação BIS da Índia significa para importadores de fontes LED. Requisitos da IS 13252 Parte 1, processo de teste, prazos, custo e como um fornecedor com BIS como a CHUGAO o ajuda a liberar a alfândega mais rápido.",
        },
        'ru': {
            'title': "Сертификация BIS для драйверов LED: руководство по импорту в Индию | Полевые заметки CHUGAO",
            'desc': "Что означает индийская сертификация BIS для импортёров блоков питания LED. Требования IS 13252 часть 1, процесс испытаний, сроки, стоимость и как поставщик с BIS, такой как CHUGAO, помогает быстрее пройти таможню.",
        },
        'fr': {
            'title': "Certification BIS pour les drivers LED : guide d'importation en Inde | Notes de terrain CHUGAO",
            'desc': "Ce que signifie la certification BIS indienne pour les importateurs d'alimentations LED. Exigences de la IS 13252 partie 1, processus de test, délais, coût et comment un fournisseur certifié BIS comme CHUGAO vous aide à dédouaner plus vite.",
        },
        'de': {
            'title': "BIS-Zertifizierung für LED-Treiber: Importleitfaden für Indien | Feldbesuche CHUGAO",
            'desc': "Was die indische BIS-Zertifizierung für Importeure von LED-Netzteilen bedeutet. Anforderungen der IS 13252 Teil 1, Prüfablauf, Zeitrahmen, Kosten und wie ein BIS-zertifizierter Lieferant wie CHUGAO Ihnen hilft, schneller durch den Zoll zu kommen.",
        },
        'ar': {
            'title': "شهادة BIS لمحركات LED: دليل استيراد إلى الهند | ملاحظات ميدانية CHUGAO",
            'desc': "ماذا تعني شهادة BIS الهندية لمستوردي مزوّدات طاقة LED. متطلبات IS 13252 الجزء 1، وعملية الاختبار، والجدول الزمني، والتكلفة، وكيف يساعدك مورّد حاصل على BIS مثل CHUGAO على تجاوز الجمارك أسرع.",
        },
        'ja': {
            'title': "LED ドライバーの BIS 認証：インド輸入ガイド | CHUGAO 現場ノート",
            'desc': "インドの BIS 認証が LED 電源輸入業者に意味するもの。IS 13252 パート 1 の要件、試験プロセス、所要期間、コスト、および CHUGAO のような BIS 認証供給元が通関を早める理由。",
        },
        'ko': {
            'title': "LED 구동장치 BIS 인증: 인도 수입 가이드 | CHUGAO 현장 노트",
            'desc': "인도 BIS 인증이 LED 전원 수입업체에게 의미하는 것. IS 13252 파트 1 요건, 시험 절차, 소요 기간, 비용, 그리고 CHUGAO 같은 BIS 인증 공급자가 통관을 앞당기는 이유.",
        },
        'it': {
            'title': "Certificazione BIS per driver LED: guida all'import in India | Note dal Campo CHUGAO",
            'desc': "Cosa significa la certificazione BIS indiana per gli importatori di alimentatori LED. Requisiti IS 13252 Parte 1, processo di test, tempi, costi e come un fornitore certificato BIS come CHUGAO accelera la dogana.",
        },
    },
    'blog-5': {
        'es': {
            'title': "Vida útil de los drivers LED: MTBF, L70 y cuánto duran realmente | Notas de Campo CHUGAO",
            'desc': "¿Qué significan 50.000 horas para un driver LED? Comprensión de MTBF, la cifra L70, los efectos de la temperatura y la vida útil real de las fuentes conmutadas LED.",
        },
        'zh': {
            'title': "LED 驱动寿命：MTBF、L70 与真实使用寿命",
            'desc': "50,000 小时到底意味着什么？拆解 MTBF 与 L70 指标、温度与电解电容对寿命的影响，以及负载与环境如何决定 LED 开关电源的真实使用寿命。",
        },
        'pt': {
            'title': "Vida útil dos drivers LED: MTBF, L70 e quanto realmente duram | Notas de Campo CHUGAO",
            'desc': "O que significam 50.000 horas para um driver LED? Compreender MTBF, a classificação L70, os efeitos da temperatura e a vida útil real das fontes comutadas LED.",
        },
        'ru': {
            'title': "Срок службы драйверов LED: MTBF, L70 и как долго они реально работают | Полевые заметки CHUGAO",
            'desc': "Что значат 50 000 часов для драйвера LED? Понимание MTBF, показателя L70, влияния температуры и реального срока службы импульсных блоков питания LED.",
        },
        'fr': {
            'title': "Durée de vie des drivers LED : MTBF, L70 et combien de temps ils durent réellement | Notes de terrain CHUGAO",
            'desc': "Que signifient 50 000 heures pour un driver LED ? Compréhension du MTBF, de la cote L70, des effets de la température et de la durée de vie réelle des alimentations à découpage LED.",
        },
        'de': {
            'title': "Lebensdauer von LED-Treibern: MTBF, L70 und wie lange sie wirklich halten | Feldbesuche CHUGAO",
            'desc': "Was bedeuten 50.000 Stunden für einen LED-Treiber? Verständnis von MTBF, L70-Wert, Temperatureffekten und der realen Lebensdauer von LED-Schaltnetzteilen.",
        },
        'ar': {
            'title': "العمر الافتراضي لمحركات LED: MTBF وL70 وكم تدوم فعليًا | ملاحظات ميدانية CHUGAO",
            'desc': "ماذا تعني 50,000 ساعة لمحرك LED؟ فهم MTBF، وتصنيف L70، وتأثيرات الحرارة، والعمر الافتراضي الحقيقي لمزوّدات طاقة LED المحوّلة.",
        },
        'ja': {
            'title': "LED ドライバーの寿命：MTBF・L70・実際のもち | CHUGAO 現場ノート",
            'desc': "50,000 時間が LED ドライバーに本当に意味するもの。MTBF、L70 の数値、温度の影響、スイッチング電源の実寿命を理解する。",
        },
        'ko': {
            'title': "LED 구동장치 수명: MTBF, L70 그리고 실제 수명 | CHUGAO 현장 노트",
            'desc': "50,000시간이 LED 구동장치에 실제로 의미하는 것. MTBF, L70 수치, 온도 영향, LED 스위칭 전원의 실제 수명 이해.",
        },
        'it': {
            'title': "Durata dei driver LED: MTBF, L70 e quanto durano davvero | Note dal Campo CHUGAO",
            'desc': "Cosa significano davvero 50.000 ore per un driver LED. Comprendere MTBF, il valore L70, gli effetti della temperatura e la reale durata degli alimentatori a commutazione LED.",
        },
    },
    'blog-6': {
        'es': {
            'title': "IP67 frente a IP43: qué driver LED necesita | CHUGAO",
            'desc': "Qué protege realmente cada grado IP, dónde falla cada uno y cómo elegir la fuente LED impermeable adecuada según instalación, coste y calor.",
        },
        'zh': {
            'title': "IP67 还是 IP43：你需要哪种防水 LED 驱动",
            'desc': "IP67 与 IP43 分别真正防什么、各自在什么情况下会失效，以及如何按安装环境、成本与散热，为户外与潮湿场景选对防水 LED 驱动。",
        },
        'pt': {
            'title': "IP67 vs IP43: qual driver LED impermeável precisa | CHUGAO",
            'desc': "O que cada grau IP realmente protege, onde cada um falha e como escolher a fonte LED impermeável certa para a sua instalação, custo e calor.",
        },
        'ru': {
            'title': "IP67 против IP43: какой драйвер LED выбрать | CHUGAO",
            'desc': "Что реально защищает каждая степень IP, где каждый вариант подводит и как выбрать влагозащищённый блок питания LED для вашего объекта.",
        },
        'fr': {
            'title': "IP67 vs IP43 : quel driver LED étanche choisir | CHUGAO",
            'desc': "Ce que protège réellement chaque indice IP, où chacun échoue et comment choisir la bonne alimentation LED étanche selon l'installation et la chaleur.",
        },
        'de': {
            'title': "IP67 vs IP43: Welchen LED-Treiber brauchen Sie? | CHUGAO",
            'desc': "Was jede IP-Schutzart wirklich schützt, wo sie versagt und wie Sie das passende wasserdichte LED-Netzteil für Ihre Installation auswählen.",
        },
        'ar': {
            'title': "IP67 مقابل IP43: أي مشغل LED مقاوم للماء تحتاج؟ | CHUGAO",
            'desc': "ماذا تحمي كل درجة IP فعليًا، وأين يفشل كل منها، وكيف تختار مزوّد طاقة LED مقاومًا للماء يناسب تركيبك وحرارته.",
        },
        'ja': {
            'title': "IP67 か IP43 か：どちらの LED ドライバーが必要？ | CHUGAO",
            'desc': "IP67 と IP43 が本当に守るもの、それぞれが破綻する場面、設置環境・コスト・放熱を踏まえた防水 LED 電源の選び方を解説します。",
        },
        'ko': {
            'title': "IP67 vs IP43: 어떤 LED 구동장치가 필요한가 | CHUGAO",
            'desc': "IP67과 IP43가 실제로 보호하는 것, 각각이 한계에 부딪히는 상황, 설치 환경·비용·발열을 고려한 방수 LED 전원 선택법을 설명합니다.",
        },
        'it': {
            'title': "IP67 vs IP43: quale driver LED ti serve | CHUGAO",
            'desc': "Cosa protegge davvero ogni classe IP, dove ciascuna cede e come scegliere l'alimentatore impermeabile giusto per la tua installazione.",
        },
    },
    'blog-7': {
        'es': {
            'title': "12V o 24V: cómo elegir la fuente LED | Guía CHUGAO",
            'desc': "Caída de tensión, longitud máxima de cable según sección y la regla simple para elegir entre 12V y 24V en tiras LED.",
        },
        'zh': {
            'title': "12V 还是 24V：LED 电源怎么选",
            'desc': "12V 还是 24V？从压降原理讲起，说明不同线径下的最大线缆长度，并给出选择 12V 与 24V LED 灯带的简单法则，帮助避免远端灯带变暗。",
        },
        'pt': {
            'title': "12V ou 24V: como escolher a fonte LED | Guia CHUGAO",
            'desc': "Queda de tensão, comprimento máximo de cabo por bitola e a regra simples para escolher entre 12V e 24V em fitas LED.",
        },
        'ru': {
            'title': "12 В или 24 В: как выбрать блок питания LED | CHUGAO",
            'desc': "Падение напряжения, максимальная длина кабеля по сечению и простое правило выбора между 12 В и 24 В для LED-лент.",
        },
        'fr': {
            'title': "12V ou 24V : comment choisir son alimentation LED | CHUGAO",
            'desc': "Chute de tension, longueur de câble maximale par section et la règle simple pour choisir entre 12V et 24V pour rubans LED.",
        },
        'de': {
            'title': "12V oder 24V: Welches LED-Netzteil? | CHUGAO Ratgeber",
            'desc': "Spannungsabfall, maximale Kabellänge je Querschnitt und die einfache Regel für die Wahl zwischen 12V und 24V bei LED-Streifen.",
        },
        'ar': {
            'title': "12 فولت أم 24 فولت: كيف تختار مزود طاقة LED | CHUGAO",
            'desc': "هبوط الجهد، وأقصى طول للكابل حسب المقطع، وقاعدة بسيطة للاختيار بين 12 و24 فولت لشرائط LED.",
        },
        'ja': {
            'title': "12V か 24V か：LED 電源の選び方 | CHUGAO ガイド",
            'desc': "12V か 24V か：電圧降下の仕組みから、線径ごとの最大ケーブル長の目安、LED ストリップで 12V と 24V を選び分ける簡単な法則までを解説します。",
        },
        'ko': {
            'title': "12V 또는 24V: LED 전원 어떻게 선택할까 | CHUGAO 가이드",
            'desc': "12V냐 24V냐: 전압 강하의 원리부터 굵기별 최대 케이블 길이 기준, LED 스트립에서 12V와 24V를 구분해 선택하는 간단한 법칙까지 정리합니다.",
        },
        'it': {
            'title': "12V o 24V: come scegliere l'alimentatore LED | Guida CHUGAO",
            'desc': "Caduta di tensione, lunghezza massima del cavo per sezione e la regola semplice per scegliere tra 12V e 24V per strisce LED.",
        },
    },
    'blog-8': {
        'es': {
            'title': "Cómo dimensionar una fuente LED: vatios y margen | CHUGAO",
            'desc': "Sume la carga real, aplique el margen del 20%, tenga en cuenta la corriente de arranque y la temperatura: ejemplos prácticos.",
        },
        'zh': {
            'title': "LED 电源功率怎么选：瓦数与余量",
            'desc': "如何为 LED 电源选对功率？容量不足会早期故障，过大会浪费成本。本文从累加真实负载、预留 20% 余量，到计入启动电流与高温降额，一步步讲清正确选型方法。",
        },
        'pt': {
            'title': "Como dimensionar uma fonte LED: watts e margem | CHUGAO",
            'desc': "Some a carga real, aplique a margem de 20%, considere a corrente de partida e a temperatura: exemplos práticos.",
        },
        'ru': {
            'title': "Как рассчитать блок питания LED: ватты и запас | CHUGAO",
            'desc': "Суммируйте реальную нагрузку, добавьте запас 20%, учтите пусковой ток и температуру: практические примеры расчёта.",
        },
        'fr': {
            'title': "Dimensionner une alimentation LED : watts et marge | CHUGAO",
            'desc': "Additionnez la charge réelle, appliquez la marge de 20 %, tenez compte de l'appel de courant et de la température : exemples concrets.",
        },
        'de': {
            'title': "LED-Netzteil dimensionieren: Watt, Reserve, Einschaltstrom",
            'desc': "Summieren Sie die reale Last, addieren Sie 20% Reserve und berücksichtigen Sie Einschaltstrom und Temperatur: Praxisbeispiele.",
        },
        'ar': {
            'title': "كيف تختار قدرة مزود طاقة LED: الواط والهامش | CHUGAO",
            'desc': "اجمع الحمل الحقيقي، وأضف هامش 20%، واحسب تيار البدء والحرارة: أمثلة عملية من المصنع.",
        },
        'ja': {
            'title': "LED 電源の容量決め：ワット数・余裕・突入電流 | CHUGAO 現場ノート",
            'desc': "容量不足は早期故障を、過大は無駄な出費を招きます。負荷の積算、20% の余裕、ブレーカーの突入電流、高温時のデレーティングという 4 ステップで正しく選定。",
        },
        'ko': {
            'title': "LED 전원 용량 정하기: 와트·여유·돌입전류 | CHUGAO 현장 노트",
            'desc': "용량 부족은 조기 고장, 과대는 낭비를 부른다. 4단계 선정법: 부하, 20% 여유, 차단기 돌입전류, 열 감율.",
        },
        'it': {
            'title': "Come dimensionare un alimentatore LED: watt, margine e inrush | Note dal Campo CHUGAO",
            'desc': "Driver sottodimensionati falliscono presto, quelli sovradimensionati sprecano denaro. Il metodo in 4 passi: carico, margine 20%, inrush sul interruttore e derating termico.",
        },
    },
    'blog-9': {
        'zh': {'title': "恒压还是恒流 LED 驱动：你的灯具需要哪种", 'desc': "恒压与恒流 LED 驱动各自驱动什么、为什么接错会烧毁灯具，以及下单前如何通过标签与参数判断该用哪种，避免常见的接线与选型错误。"},
        'es': {'title': "Driver LED de tensión constante o corriente constante: ¿cuál necesita?", 'desc': "Qué alimenta cada tipo, por qué mezclarlos destruye las luminarias y cómo leer la etiqueta antes de comprar."},
        'pt': {'title': "Driver LED de tensão constante ou corrente constante: qual você precisa?", 'desc': "O que cada tipo alimenta, por que misturá-los destrói as luminárias e como ler o rótulo antes de comprar."},
        'ru': {'title': "Драйвер LED постоянного напряжения или тока: что вам нужно?", 'desc': "Что питает каждый тип, почему их смешивание выводит светильники из строя и как прочитать маркировку до покупки."},
        'fr': {'title': "Driver LED tension constante ou courant constant : lequel choisir ?", 'desc': "Ce que alimente chaque type, pourquoi les mélanger détruit les luminaires et comment lire l'étiquette avant d'acheter."},
        'de': {'title': "LED-Treiber Konstantspannung oder Konstantstrom: Was brauchen Sie?", 'desc': "Was jeder Typ speist, warum das Mischen die Leuchten zerstört und wie Sie das Etikett vor dem Kauf lesen."},
        'ar': {'title': "مشغل LED جهد ثابت أم تيار ثابت: أيها تحتاج؟", 'desc': "ماذا يغذي كل نوع، ولماذا يؤدي خلطهما إلى تلف الإضاءة، وكيف تقرأ الملصق قبل الشراء."},
        'ja': {'title': "LED ドライバー 定電圧か定電流か：どちらが必要？", 'desc': "定電圧と定電流の LED ドライバーがそれぞれ何を駆動するのか、取り違えると器具が壊れる理由、購入前にラベルと仕様で見分ける方法を解説します。"},
        'ko': {'title': "LED 구동장치 정전압 또는 정전류: 어떤 것이 필요한가?", 'desc': "정전압과 정전류 LED 구동장치가 각각 무엇을 구동하는지, 잘못 혼용하면 조명이 고장 나는 이유, 구매 전 라벨과 사양으로 구분하는 방법을 설명합니다."},
        'it': {'title': "Driver LED a tensione o corrente costante: quale ti serve?", 'desc': "Cosa alimenta ciascun tipo, perché mescolarli distrugge le luci e come leggere l'etichetta prima di comprare."},
    },
    'blog-10': {
        'zh': {'title': "LED 驱动调光全解：0-10V、PWM、DALI 与 TRIAC", 'desc': "0-10V、PWM、DALI、TRIAC 四种调光方式各自的工作原理、适用场景与优劣，以及为什么驱动必须与调光器匹配才能避免频闪与失灵。"},
        'es': {'title': "Dimado de drivers LED explicado: 0-10V, PWM, DALI y TRIAC", 'desc': "Qué hace cada estándar (0-10V, PWM, DALI, TRIAC), cuál especificar y por qué driver y dimmer deben coincidir."},
        'pt': {'title': "Dimming de drivers LED explicado: 0-10V, PWM, DALI e TRIAC", 'desc': "O que faz cada padrão (0-10V, PWM, DALI, TRIAC), qual especificar e por que driver e dimerizador devem coincidir."},
        'ru': {'title': "Диммирование драйверов LED: 0-10V, PWM, DALI и TRIAC", 'desc': "Что делает каждый стандарт (0-10V, PWM, DALI, TRIAC), какой выбрать и почему драйвер и диммер должны совпадать."},
        'fr': {'title': "Variation des drivers LED expliquée : 0-10V, PWM, DALI et TRIAC", 'desc': "Ce que fait chaque norme (0-10V, PWM, DALI, TRIAC), laquelle spécifier et pourquoi driver et variateur doivent correspondre."},
        'de': {'title': "LED-Treiber-Dimming erklärt: 0-10V, PWM, DALI und TRIAC", 'desc': "Was jeder Standard bewirkt (0-10V, PWM, DALI, TRIAC), welchen Sie wählen und warum Treiber und Dimmer passen müssen."},
        'ar': {'title': "شرح تضبيب مشغلات LED: 0-10V وPWM وDALI وTRIAC", 'desc': "ماذا يفعل كل معيار (0-10V وPWM وDALI وTRIAC)، وأيًا تحدد، ولماذا يجب أن يتطابق المشغل مع المخفت."},
        'ja': {'title': "LED ドライバー調光の解説：0-10V・PWM・DALI・TRIAC", 'desc': "各規格（0-10V・PWM・DALI・TRIAC）の違い、どれを指定するか、ドライバーと調光器が一致する必要がある理由。"},
        'ko': {'title': "LED 구동장치 디밍 해설: 0-10V, PWM, DALI, TRIAC", 'desc': "각 규격(0-10V, PWM, DALI, TRIAC)의 차이, 무엇을 지정할지, 구동장치와 디머가 일치해야 하는 이유."},
        'it': {'title': "Dimming dei driver LED spiegato: 0-10V, PWM, DALI e TRIAC", 'desc': "Cosa fa ogni standard (0-10V, PWM, DALI, TRIAC), quale specificare e perché driver e dimmer devono combaciare."},
    },
    'blog-11': {
        'zh': {'title': "非 PFC LED 驱动电源：适用场景与选型检查", 'desc': "CHUGAO 大多数驱动是非 PFC 设计。非 PFC 驱动适合哪里、成本与体积取舍，以及下单前对 PF、纹波和谐波的检查。"},
        'es': {'title': "Drivers LED sin PFC: dónde encajan y qué comprobar", 'desc': "La mayoría de los drivers CHUGAO son diseños sin PFC. Dónde encajan, los compromisos de coste y tamaño, y qué comprobar en PF, rizado y armónicos antes de pedir."},
        'pt': {'title': "Drivers LED sem PFC: onde se encaixam e o que verificar", 'desc': "A maioria dos drivers CHUGAO são projetos sem PFC. Onde se encaixam, os compromissos de custo e tamanho, e o que verificar em PF, ripple e harmônicos antes de encomendar."},
        'ru': {'title': "LED-драйверы без PFC: где они уместны и что проверить", 'desc': "Большинство драйверов CHUGAO — конструкции без PFC. Где они уместны, компромиссы цены и размера, и что проверить по PF, пульсациям и гармоникам перед заказом."},
        'fr': {'title': "Drivers LED sans PFC : où ils conviennent et quoi vérifier", 'desc': "La plupart des drivers CHUGAO sont des conceptions sans PFC. Où ils conviennent, les compromis de coût et de taille, et quoi vérifier sur PF, ondulation et harmoniques avant de commander."},
        'de': {'title': "LED-Treiber ohne PFC: Wo sie passen und was zu prüfen ist", 'desc': "Die meisten CHUGAO-Treiber sind Ausführungen ohne PFC. Wo sie passen, die Kosten- und Größenkompromisse und was bei PF, Restwelligkeit und Oberschwingungen vor der Bestellung zu prüfen ist."},
        'ar': {'title': "مشغلات LED بدون PFC: أين تناسب وما الذي يجب التحقق منه", 'desc': "معظم مشغلات CHUGAO تصاميم بدون PFC. أين تناسب، وتنازلات التكلفة والحجم، وما يجب التحقق منه في PF والتموج والتوافقيات قبل الطلب."},
        'ja': {'title': "非PFC LEDドライバー：適する場面と確認事項", 'desc': "CHUGAOドライバーの大半は非PFC設計です。適する場面、コストとサイズのトレードオフ、注文前にPF・リップル・高調波で確認すべきこと。"},
        'ko': {'title': "비PFC LED 드라이버: 적합한 현장과 확인 사항", 'desc': "CHUGAO 드라이버 대부분은 비PFC 설계입니다. 적합한 곳, 비용과 크기의 트레이드오프, 주문 전에 PF·리플·고조파에서 확인할 것."},
        'it': {'title': "Driver LED senza PFC: dove si adattano e cosa verificare", 'desc': "La maggior parte dei driver CHUGAO sono progetti senza PFC. Dove si adattano, i compromessi di costo e dimensione, e cosa verificare su PF, ripple e armoniche prima di ordinare."},
    },
    'blog-12': {
        'zh': {'title': "LED 驱动浪涌防护：雷击与瞬变", 'desc': "浪涌从何而来、共模与差模两层防护分别是什么，以及雷区、潮湿或长距离布线现场该如何选型，确保 LED 驱动在雷击与瞬变下存活。"},
        'es': {'title': "Protección contra sobretensiones para drivers LED: rayos y transitorios", 'desc': "De dónde vienen las sobretensiones, las dos capas de protección y cómo especificar un driver que sobrevive a rayos y transitorios."},
        'pt': {'title': "Proteção contra surtos em drivers LED: raios e transientes", 'desc': "De onde vêm os surtos, as duas camadas de proteção e como especificar um driver que sobrevive a raios e transientes."},
        'ru': {'title': "Защита драйверов LED от перенапряжения: молнии и импульсы", 'desc': "Откуда приходят перенапряжения, два уровня защиты и как выбрать драйвер, переживающий молнии и импульсы."},
        'fr': {'title': "Protection contre les surtensions des drivers LED : foudre et transitoires", 'desc': "D'où viennent les surtensions, les deux couches de protection et comment spécifier un driver qui survit à la foudre et aux transitoires."},
        'de': {'title': "Überspannungsschutz für LED-Treiber: Blitz und Transienten", 'desc': "Woher Überspannungen kommen, die zwei Schutzebenen und wie Sie einen Treiber wählen, der Blitz und Transienten übersteht."},
        'ar': {'title': "حماية مشغلات LED من التيارات الاندفاعية: البرق والعواصف", 'desc': "من أين تأتي التيارات الاندفاعية، وطبقتا الحماية، وكيف تحدد مشغلًا ينجو من البرق والعواصف."},
        'ja': {'title': "LED ドライバーの雷サージ保護：雷と過渡現象", 'desc': "サージの発生源、コモンモードとディファレンシャルの 2 層の保護、雷の多い地域や屋外・長距離配線の現場で雷サージに耐える LED ドライバーの選び方。"},
        'ko': {'title': "LED 구동장치 서지 보호: 낙뢰 및 순간 과전압", 'desc': "서지의 발생 원인, 공통 모드와 차동 모드의 두 층 보호, 낙뢰가 잦은 지역이나 옥외·장거리 배선 현장에서 서지에 견디는 LED 구동장치 선정 방법."},
        'it': {'title': "Protezione da sovratensioni per driver LED: fulmini e transitori", 'desc': "Da dove arrivano le sovratensioni, i due livelli di protezione e come specificare un driver che sopravvive a fulmini e transitori."},
    },
    'blog-13': {
        'zh': {'title': "户外与恶劣环境 LED 电源怎么选", 'desc': "从 IP20 到 IP67 的防护阶梯、散热降额、调光与浪涌防护，通过一套分步决策流程，为户外与恶劣环境选出合适的 LED 电源。"},
        'es': {'title': "Cómo elegir una fuente LED para exteriores y entornos difíciles", 'desc': "La escalera de entornos de IP20 a IP67, la derating térmica, el dimado y la sobretensión en un solo flujo de decisión."},
        'pt': {'title': "Como escolher uma fonte LED para externo e ambientes agressivos", 'desc': "A escada de ambientes de IP20 a IP67, a derating térmica, o dimming e a surto num único fluxo de decisão."},
        'ru': {'title': "Выбор блока питания LED для улицы и жёстких условий", 'desc': "Лестница сред от IP20 до IP67, тепловой дерейтинг, диммирование и перенапряжение в одном алгоритме."},
        'fr': {'title': "Choisir une alimentation LED pour extérieur et environnements difficiles", 'desc': "L'échelle d'environnements de IP20 à IP67, la dérating thermique, le variateur et la surtension dans un seul flux de décision."},
        'de': {'title': "LED-Netzteil für Außen und raue Umgebungen wählen", 'desc': "Die Umgebungsleiter von IP20 bis IP67, Wärme-Derating, Dimming und Überspannung in einem Entscheidungsfluss."},
        'ar': {'title': "اختيار مزود طاقة LED للخارج والبيئات القاسية", 'desc': "سلم البيئات من IP20 إلى IP67، والتخفيض الحراري، والتضبيب، والتيارات الاندفاعية في تدفق قرار واحد."},
        'ja': {'title': "屋外・過酷環境向け LED 電源の選び方", 'desc': "IP20 から IP67 までの環境段階、熱デレーティング、調光、サージ保護を一つの判断フローにまとめ、屋外・過酷環境向け LED 電源の選び方を解説します。"},
        'ko': {'title': "옥외 및 혹독한 환경용 LED 전원 선택법", 'desc': "IP20부터 IP67까지의 환경 사다리, 열 감율, 디밍, 서지 보호를 하나의 결정 흐름으로 정리해 옥외·혹독한 환경용 LED 전원을 고르는 방법을 안내합니다."},
        'it': {'title': "Scegliere l'alimentatore LED per esterno e ambienti difficili", 'desc': "La scala ambienti da IP20 a IP67, il derating termico, il dimming e la sovratensione in un unico flusso decisionale."},
    },
    'blog-14': {
        'zh': {'title': "LED 布线线径与压降", 'desc': "5% 压降规则、12V 与 24V 的最大布线长度参考，以及三种让远端灯带不再变暗的实用办法，帮助你选对线径、避免末端变暗。"},
        'es': {'title': "Sección de cable y caída de tensión en instalaciones LED", 'desc': "La regla del 5%, tablas de longitud máxima para 12V y 24V, y tres formas de evitar tiras tenues al final."},
        'pt': {'title': "Bitola de cabo e queda de tensão em instalações LED", 'desc': "A regra de 5%, tabelas de comprimento máximo para 12V e 24V e três formas de evitar fitas fracas no final."},
        'ru': {'title': "Сечение кабеля и падение напряжения в LED-установках", 'desc': "Правило 5%, таблицы максимальной длины для 12В и 24В и три способа убрать тусклый конец ленты."},
        'fr': {'title': "Section de câble et chute de tension pour installations LED", 'desc': "La règle des 5%, tables de longueur max pour 12V et 24V et trois moyens d'éviter les bandes faibles en bout."},
        'de': {'title': "Kabelquerschnitt und Spannungsabfall bei LED-Installationen", 'desc': "Die 5%-Regel, Maximal-Längentabellen für 12V und 24V und drei Wege gegen dunkle Streifen am Ende."},
        'ar': {'title': "مقطع الكابل وهبوط الجهد في تركيبات LED", 'desc': "قاعدة 5%، جداول أقصى طول لـ 12V و24V، وثلاث طرق لمنع تعتيم الشريط في النهاية."},
        'ja': {'title': "LED 配線の線径と電圧降下", 'desc': "5% ルール（電圧降下）、12V と 24V の最大配線長の目安、遠端の LED ストリップを暗くしない 3 つの方法を解説します。"},
        'ko': {'title': "LED 설비 케이블 굵기와 전압 강하", 'desc': "5% 규칙(전압 강하), 12V·24V 최대 배선 길이 기준, 끝단 LED 스트립이 어두워지지 않게 하는 세 가지 방법을 정리했습니다."},
        'it': {'title': "Sezione cavo e caduta di tensione per installazioni LED", 'desc': "La regola del 5%, tabelle di lunghezza massima per 12V e 24V e tre modi per evitare strisce deboli in fondo."},
    },
    'blog-15': {
        'zh': {'title': "LED 驱动的热降额：高温如何削减输出与寿命", 'desc': "什么是热降额、为何标签瓦数只在额定环境温度下成立、如何读懂降额曲线，以及为高温、密闭或通风不良的环境选型 LED 驱动电源的具体方法。"},
        'es': {'title': "Derating térmico del driver LED: cómo el calor reduce potencia y vida útil", 'desc': "Qué es el derating térmico, por qué los vatios de la etiqueta solo valen a la temperatura ambiente nominal, cómo leer una curva de derating y cómo dimensionar para sitios calurosos o cerrados."},
        'pt': {'title': "Derating térmico do driver LED: como o calor reduz potência e vida útil", 'desc': "O que é o derating térmico, por que os watts da etiqueta só valem na temperatura ambiente nominal, como ler uma curva de derating e como dimensionar para locais quentes ou fechados."},
        'ru': {'title': "Тепловой дерийтинг LED-драйверов: как жара снижает мощность и срок службы", 'desc': "Что такое тепловой дерийтинг, почему ватты на этикетке верны только при номинальной температуре окружающей среды, как читать кривую дерийтинга и как подобрать драйвер для жарких или закрытых мест."},
        'fr': {'title': "Déclassement thermique du driver LED : comment la chaleur réduit puissance et durée de vie", 'desc': "Ce qu'est le déclassement thermique, pourquoi les watts sur l'étiquette ne valent qu'à la température ambiante nominale, comment lire une courbe de déclassement et comment dimensionner pour un site chaud ou fermé."},
        'de': {'title': "Thermisches Derating von LED-Treibern: Wie Hitze Leistung und Lebensdauer senkt", 'desc': "Was thermisches Derating ist, warum die Watt auf dem Etikett nur bei Nenntemperatur gelten, wie man eine Derating-Kurve liest und wie man für heiße oder geschlossene Orte dimensioniert."},
        'ar': {'title': "التخفيض الحراري لمحرك LED: كيف تقلّل الحرارة القدرة والعمر", 'desc': "ما هو التخفيض الحراري، ولماذا تنطبق الواطات على الملصق فقط عند درجة الحرارة المحيطة الاسمية، وكيف تقرأ منحنى التخفيض، وكيف تختار لمكان حار أو مغلق."},
        'ja': {'title': "LED ドライバーの熱デレーティング：熱が出力と寿命をどう削るか", 'desc': "熱デレーティングとは何か、ラベルのワット数が定格周囲温度でのみ有効な理由、デレーティング曲線の読み方、高温・密閉環境向けの選定方法。"},
        'ko': {'title': "LED 구동장치의 열 감율: 열이 출력과 수명을 줄이는 방식", 'desc': "열 감율이란 무엇이며, 라벨의 와트가 정격 주위 온도에서만 유효한 이유, 감율 곡선 읽는 법, 고온·밀폐 환경용 선정 방법."},
        'it': {'title': "Derating termico del driver LED: come il calore riduce potenza e vita utile", 'desc': "Cos'è il derating termico, perché i watt sull'etichetta valgono solo alla temperatura ambiente nominale, come leggere una curva di derating e come dimensionare per siti caldi o chiusi."},
    },
}
