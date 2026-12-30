# -*- coding: utf-8 -*-
"""A-class corporate page translations (about / certs / faq / oem-odm).

71 English sentences that survived into every language folder. Two shapes:
  TEXT   -- plain substring, merged into SUBTR ahead of the existing pack
  MARKUP -- <li><strong>label</strong> body</li>, needs the full tag to match
ja/ko/it are machine drafts pending native review.
"""

# 62 plain-text segments; keys are exact English substrings in the source HTML.
TEXT = {
    "zh": {
    "Tell us the model, quantity and destination market - certificate PDFs come with the quote.": "告知型号、数量和目的市场——证书 PDF 随报价一起发送。",
    "CE, RoHS, UL and BIS PDFs go out with the quote, not after production.": "CE、RoHS、UL 和 BIS 的 PDF 随报价发出，而不是生产后补交。",
        "24V is the safer default for anything longer than a few metres: at the same power it halves the current, so you lose less voltage over the cable and can run longer strips. 12V is fine for short runs, channel letters, and small fixtures already wired for 12V. Tell us the run length and we will size it for you.": "超过几米的长度建议默认选 24V：同等功率下电流减半，线缆压降更小，灯带可以跑得更长。12V 适合短距离、发光字和原本就是 12V 布线的小型灯具。告诉我实际长度，我们帮您计算功率。",
        "30,000 hours for adapters and IP43 units, 50,000 hours for indoor and IP67 units, both rated at full load in a 25C ambient. Real life depends mainly on case temperature: every 10C reduction roughly doubles capacitor life, so leave room for ventilation.": "适配器与 IP43 机型 30,000 小时，室内与 IP67 机型 50,000 小时，均以 25°C 环境满载测得。实际寿命主要取决于外壳温度：温度每降低 10°C，电容寿命大约翻倍，因此请预留散热空间。",
        "AC/DC adapters for LED strips and modules. Wall-mount and desktop. DC 12/24/36/48V. CE, UL on request.": "适用于 LED 灯带与模组的 AC/DC 适配器。壁挂式与桌面式可选，DC 12/24/36/48V，标配 CE，UL 可按需申请。",
        "Anything missing is quoted separately, with cost and weeks attached.": "缺少的项目单独报价，并注明费用与所需周数。",
        "Applied per model once you confirm model and quantity": "按机型办理，确认型号与数量后启动",
        "Around 120,000 units per month across four lines, with roughly 60% of that allocated to stock models. High-wattage IP43 units take more line time, so confirm capacity with sales if you are planning a container-level repeat order.": "四条产线月产能约 12 万台，其中约 60% 用于现货型号。大功率 IP43 机型占用产线时间更长，若计划整柜返单，请先与销售确认排产。",
        "Available on request using the CE technical file": "可基于 CE 技术文件按需提供",
        "BIS registration for the India market is available on request for selected models. Tell us the target models and we confirm cost and lead time. Plan this early: registration is best run in parallel with production rather than after it, otherwise the goods sit at the port waiting for a number.": "部分型号可按需办理印度市场 BIS 注册。告知目标型号后我们确认费用与周期。请尽早规划：注册最好与生产同步进行，否则货物会滞港等待编号。",
        "Batch burn-in and QC records, on request": "批次老化与质检记录，可按需提供",
        "CB Scheme test report, local registration": "CB 体系测试报告，配合当地注册",
        "CB report available; we support your local registration": "可提供 CB 报告，并支持您的当地注册",
        "CE (Low Voltage + EMC directives), RoHS": "CE（低电压 + EMC 指令）、RoHS",
        "CE and RoHS test reports plus Declaration of Conformity": "CE 与 RoHS 测试报告及符合性声明",
        "CE marking and RoHS compliance are standard on every unit, at no extra cost. Our LED drivers are assessed against the EU directives that apply to lighting power supplies - the Low Voltage Directive and the EMC Directive - and RoHS confirms that restricted substances stay below the allowed limits. REACH statements are available for buyers who need them. The test report and the Declaration of Conformity are sent as PDFs with your quote, so your compliance team can file them before the goods ship.": "每台产品标配 CE 认证与 RoHS 合规，不额外收费。我们的 LED 驱动按适用于照明电源的欧盟指令——低电压指令与 EMC 指令——进行评估，RoHS 确认限用物质低于允许限值。有需要的买家可提供 REACH 声明。测试报告与符合性声明会随报价以 PDF 发送，方便您的合规团队在出货前归档。",
        "CHUGAO builds custom LED drivers and AC/DC adapters to your specification — not just a logo on a stock unit. Send us the electrical and mechanical drawing and our engineering team returns a quote, a sample lead time, and the certification plan for your target market. We already build private-label drivers for brands in Germany, Brazil and Saudi Arabia.": "楚高按您的规格定制 LED 驱动与 AC/DC 适配器，而不只是在现货产品上贴标。提供电气与结构图纸后，工程团队会在中国工作时间内给出报价、样品周期及目标市场认证方案。我们已为德国、巴西和沙特阿拉伯的品牌提供贴牌驱动。",
        "CHUGAO engineers it from your requirement": "楚高按您的需求做工程开发",
        "Can I order a sample before a bulk order?": "批量下单前可以先订样品吗？",
        "Can you arrange UL for the North American market?": "北美市场的 UL 可以帮忙办理吗？",
        "Can you match a competitor's driver I already use?": "能对齐我正在用的竞品驱动吗？",
        "Can you print my logo on the driver and the packaging?": "能在驱动和包装上印我的 logo 吗？",
        "Certificates follow the destination market: CE and RoHS for Europe, UL for North America, BIS for India, and CB / ENEC where required. Every shipment leaves with a commercial invoice, packing list, certificate of origin, and the model-specific test reports, with original documents sent together with the goods.": "证书按目的市场配置：欧洲 CE 与 RoHS，北美 UL，印度 BIS，需要时提供 CB / ENEC。每批货随附商业发票、装箱单、原产地证及对应型号测试报告，正本随货发出。",
        "Constant voltage (12V/24V/36V/48V) powers LED strips, modules, and signage that have their own resistors or regulators. Constant current (e.g. 350mA-1500mA) powers bare high-power LEDs such as downlights, floodlights, and street lights without on-board regulation. If you are unsure, send a photo of the LED label and we will match it.": "恒压（12V/24V/36V/48V）用于自带电阻或驱动的灯带、模组与标识。恒流（如 350mA-1500mA）用于无板载驱动的大功率裸灯珠，例如筒灯、投光灯和路灯。不确定时拍一张 LED 标签照片给我们，我们帮您匹配。",
        "Constant voltage or constant current - which do I need?": "恒压还是恒流——我需要哪种？",
        "Do you accept third-party inspection or a factory audit?": "接受第三方验货或工厂审核吗？",
        "Do you keep stock in Europe or the United States?": "在欧洲或美国有库存吗？",
        "Every CHUGAO model ships with the documentation your market requires, and certificate PDFs are sent before you place an order - not after. That way you can clear customs, register the product, and satisfy your own customers' compliance checks without a delay at the port.": "每款楚高产品都随货提供目标市场所需文件，证书 PDF 在下单前发送——而不是事后补交。这样您可以顺利清关、完成产品注册，并满足客户的合规审查，避免货物滞港。",
        "FOB Shenzhen or FOB Zhongshan, your choice. We pack in export cartons of 20-25 kg, palletise on request, and prepare the commercial invoice, packing list, and certificate of origin with every shipment.": "FOB 深圳或 FOB 中山，由您选择。采用 20-25 kg 出口纸箱包装，可按需打托盘，每批货准备商业发票、装箱单和原产地证。",
        "Fan-less indoor LED drivers with non-PFC. For ceiling and panel lights. Triac / 0-10V dimming on selected models.": "无风扇室内 LED 驱动，非 PFC，适用于吸顶灯与面板灯。部分型号支持 TRIAC / 0-10V 调光。",
        "Four lines, one factory. Each runs on the same SMT and potting lines and is tested to the same 2-hour full-load burn-in before it ships. Open a line for full specs, popular models, and the certificate options for your market.": "四条产品线，同一个工厂。共用 SMT 与灌胶产线，出货前均经过同样的 2 小时满载老化测试。点开产品线可查看完整规格、热门型号及对应市场的认证选项。",
        "How to plan your certification timeline": "如何规划认证时间表",
        "No. Everything ships from our Zhongshan factory, which is why factory-direct pricing works. Stock models leave within 3-7 days, and sea freight to Northern Europe or the US West Coast typically takes 25-35 days. Air and rail options are available for urgent orders.": "没有。所有货物均从中山工厂发出，因此才能做到工厂直供价。现货型号 3-7 天内发货，海运至北欧或美国西岸通常 25-35 天。急单可选择空运或铁路运输。",
        "OEM production after sample approval. Stock ships in 3-7 days.": "样品确认后进行 OEM 生产。现货 3-7 天发货。",
        "On request for selected models, handled per model": "部分型号可按需提供，逐案处理",
        "Original documents ship with the goods.": "正本文件随货发出。",
        "Per model for custom OEM/ODM. Standard models have no hard MOQ; small trial orders welcome.": "定制 OEM/ODM 按型号计算，常规型号无硬性起订量，小批量试单欢迎。",
        "Private-label drivers already shipping across Europe, the Middle East, the Americas and SE Asia.": "贴牌驱动已销往欧洲、中东、美洲及东南亚。",
        "Rainproof drivers for semi-outdoor signage cabinets. Higher wattage, airflow cooling.": "半户外标识灯箱用防雨驱动，功率更高，风道散热。",
        "Sealed drivers for wet and outdoor use. -30 to +60°C. Signs, facades, fountains.": "潮湿及户外环境用全密封驱动，-30 至 +60°C，适用于标识、外墙和喷泉。",
        "Selected indoor and IP67 models support 0-10V, PWM, and TRIAC (phase-cut) dimming from 100W upward. Dimming is not available on the smallest adapters. Tell us which dimmer or control system you use and we will confirm compatibility before you order.": "部分室内与 IP67 型号从 100W 起支持 0-10V、PWM 和 TRIAC（切相）调光。最小功率的适配器不支持调光。告知您使用的调光器或控制系统，我们在下单前确认兼容性。",
        "Send the model, quantity, and photos or a short video of the failure. After we confirm it, replacements ship with your next order or immediately if the quantity is small. Failures caused by lightning, water ingress beyond the rated IP level, or incorrect wiring are not covered.": "提供型号、数量及故障照片或短视频。确认后，更换件随下一批订单发出；数量少时立即补发。雷击、超出额定 IP 等级的进水或接线错误导致的故障不在保修范围内。",
        "Standard on every model, Declaration of Conformity issued": "所有型号标配，出具符合性声明",
        "Tell us the destination market and the model you plan to import.": "告知目的市场及计划进口的型号。",
        "The practical rule: build certification into the order timeline from day one. A certificate applied after production is a shipment that waits.": "经验法则：从一开始就把认证纳入订单时间表。生产后才申请认证，货物只能等着。",
        "Tooling charged on the first order, free on repeat orders over 2,000 pcs.": "模具费在首单收取，返单超过 2,000 台后免收。",
        "UL file reference or BIS registration where applicable": "适用时提供 UL 档案号或 BIS 注册",
        "UL listing is handled per model, because the file is tied to a specific construction and component list. It takes 4-6 weeks from application, and the fee is charged per file rather than per unit. We usually start the application after you confirm the model and quantity, and we send the file reference as soon as it is issued so you can clear customs and list the product with your distributor. Class 2 output is available on selected adapter models - tell us if your installation requires it.": "UL 认证按型号办理，因为档案与具体结构和元件清单绑定。申请需 4-6 周，费用按档案而非按台收取。通常在您确认型号与数量后启动，档案号一出我们就发给您，方便清关和经销商上架。部分适配器型号可提供 Class 2 输出——如您的安装需要，请告知。",
        "Usually yes. Send the existing model number or its label photo and we will quote an equivalent with the same output voltage, current, and dimensions. Where the enclosure differs we confirm a mechanical drawing before you commit.": "通常可以。提供现有型号或标签照片，我们按相同输出电压、电流和尺寸报价替代方案。若外壳不同，会在您确认前提供结构图。",
        "We confirm which of your requirements are already covered as standard.": "我们确认您的哪些要求已由标配覆盖。",
        "We return a quote, sample lead time and the certification plan for your market within 1 hour in China business hours.": "我们在中国工作时间 1 小时内回复报价、样品周期及目标市场认证方案。",
        "What is standard and what is on request, by market:": "按市场区分标配与按需项目：",
        "What is the expected service life of your drivers?": "驱动的预期使用寿命是多久？",
        "What is the warranty claim process?": "保修索赔流程是什么？",
        "What is your monthly production capacity?": "月产能是多少？",
        "Where your market is not in the table above, the usual route is a CB Scheme test report from an accredited lab, which most national schemes accept as the technical basis for local registration. We supply the report, the circuit diagrams, the component list, and labelled samples so your local agent can complete the filing.": "若您的市场不在上表中，通常走认可实验室的 CB 体系测试报告，多数国家认证机构接受其作为本地注册的技术依据。我们提供报告、电路图、元件清单及贴标样品，方便当地代理完成申报。",
        "Yes, on OEM orders from 500 pcs. We silkscreen or laser-mark the housing, print your label artwork with your part number and barcodes, and pack in your printed cartons. Send the artwork as AI or PDF and we return a layout proof before tooling.": "可以，OEM 订单 500 台起。我们在外壳丝印或激光雕刻，印制含您料号和条码的标签，并用您的定制彩盒包装。图稿请用 AI 或 PDF 发送，开模前我们回传排版样稿。",
        "Yes, per model. UL listing takes 4-6 weeks from application and is charged per file. We usually start it after you confirm the model and quantity, and we send the file reference as soon as it is issued so you can clear customs.": "可以，按型号办理。UL 申请需 4-6 周，按档案收费。通常在您确认型号与数量后启动，档案号一出即发给您用于清关。",
        "Yes. Buyers are welcome to send SGS, TUV, Intertek, or their own QA team for pre-shipment inspection, and we host factory audits by appointment. We supply the burn-in records and test reports for the batch being inspected.": "可以。欢迎买家委派 SGS、TUV、Intertek 或自有 QA 团队进行出货前验货，我们也接受预约工厂审核。我们提供被检批次的老化记录与测试报告。",
        "Yes. Samples ship in about 5 days and are charged at unit price plus shipping. The sample fee is refunded against your first bulk order. Most buyers test one or two units on their own fixtures before committing.": "可以。样品约 5 天发出，按单价加运费收取，样机费在首批量单中返还。多数买家先在自己的灯具上测试一两台再决定。",
        "You need a driver built to a performance brief": "您需要按性能要求定制的驱动",
        "You receive certificate PDFs before you place the order.": "证书 PDF 在您下单前即发送。",
        "or send the spec and we will route it.": "或发来规格，我们为您匹配对应产品线。",
        ". Constant-current versions from 100W upward are available for high-power fixture work. Not sure where your product fits?": "。100W 以上的恒流版本可用于大功率灯具项目。不确定哪款适合您的产品？",
    },
}

# 9 <li><strong> segments: key is the full English <li>, value is the full translated <li>.
MARKUP = {
    "zh": {
        "<li><strong>Branding:</strong> silkscreen or laser marking on the housing, your label artwork and barcodes, printed cartons.</li>": "<li><strong>品牌标识：</strong>外壳丝印或激光雕刻，您的标签图稿与条码，定制彩盒。</li>",
        "<li><strong>Certification plan.</strong> CE/RoHS as standard; UL per model for North America; BIS for India on request. Reports ship with the batch.</li>": "<li><strong>认证方案。</strong>CE/RoHS 标配；北美按型号办理 UL；印度 BIS 可按需申请。报告随货发出。</li>",
        "<li><strong>Control:</strong> 0-10V, PWM, DALI or TRIAC dimming; wide input range for global markets.</li>": "<li><strong>控制方式：</strong>0-10V、PWM、DALI 或 TRIAC 调光；宽输入电压适配全球市场。</li>",
        "<li><strong>Electrical:</strong> output voltage (12V/24V/36V/48V), current, constant voltage or constant current, non-PFC, flicker-free ripple.</li>": "<li><strong>电气参数：</strong>输出电压（12V/24V/36V/48V）、电流、恒压或恒流、非 PFC、无频闪纹波。</li>",
        "<li><strong>Interface:</strong> connector type, cable length and gauge, DC plug or terminal block.</li>": "<li><strong>接口：</strong>接头类型、线长与线径、DC 插头或端子台。</li>",
        "<li><strong>Mass production.</strong> 2-hour full-load burn-in on every unit, then export cartons with commercial invoice, packing list and certificate of origin.</li>": "<li><strong>量产。</strong>每台经过 2 小时满载老化，然后装入出口纸箱，随附商业发票、装箱单和原产地证。</li>",
        "<li><strong>Mechanical:</strong> enclosure size and shape, vented or fully potted, mounting feet or tabs.</li>": "<li><strong>结构：</strong>外壳尺寸与形状、散热孔或全灌胶、安装脚或固定片。</li>",
        "<li><strong>Sample & verify.</strong> Prototypes are built and tested on the same routine as mass production, so what you approve is what ships.</li>": "<li><strong>打样与验证。</strong>样品按与量产相同的流程制作和测试，您确认的方案就是最终出货的方案。</li>",
        "<li><strong>Send the spec.</strong> A datasheet, drawing or even a competitor model number — we will quote an equivalent.</li>": "<li><strong>发来规格。</strong>规格书、图纸，甚至竞品型号都行——我们报同等级方案。</li>",
    },
}

# Merge the nine per-language modules into the canonical tables above.
for _lg in ('es', 'pt', 'de', 'fr', 'ru', 'ar', 'ja', 'ko', 'it'):
    _m = __import__('corp_i18n_' + _lg)
    TEXT[_lg] = _m.TEXT
    MARKUP[_lg] = _m.MARKUP
