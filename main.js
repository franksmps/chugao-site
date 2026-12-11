/* CHUGAO Power - main.js
 * Changelog:
 *  2026-06-06  11-language pack (en/zh/es/fr/de/pt/ru/ja/ko/ar/it), 159 keys each
 *  2026-06-06  Factory voice rewrite: no AI filler, specific numbers, honest "no"s
 *  2026-06-06  Shipping & Logistics section (sh_* 10 keys)
 *  2026-06-06  FAQ JSON-LD schema synced with current copy
 */

var KEYS = [
  "n_h","n_a","n_p","n_s","n_w","n_b","n_f","n_c",
  "h_badge","h_title","h_sub","h_btn_p","h_btn_q",
  "s_y","s_y_l","s_c","s_c_l","s_m","s_m_l","h_img_cap",
  "t_ce","t_ul","t_rohs","t_iso","t_bis","t_moq","t_ship",
  "fbl_t",
  "a_title","a_p1","a_p2","a_p3",
  "f_fac","f_fac_d","f_qc","f_qc_d","f_log","f_log_d","f_sup","f_sup_d",
  "p_title","p_sub",
  "p1_n","p1_d","p2_n","p2_d","p3_n","p3_d","p4_n","p4_d","p_cta",
  "sp_title","sp_sub",
  "sp_h1","sp_h2","sp_h3","sp_h4","sp_h5","sp_h6","sp_h7",
  "sp_h8",,"sp_h9","sp_h10","sp_h11",
  "sp_r1_n","sp_r2_n","sp_r3_n","sp_r4_n",
  "sp_cta",
  "w_title","w_sub",
  "w1_t","w1_d","w2_t","w2_d","w3_t","w3_d","w4_t","w4_d","w5_t","w5_d","w6_t","w6_d",
  "b_title","b_sub",
  "b1_t","b1_d","b2_t","b2_d","b3_t","b3_d",
  "b4_t","b6_t","b6_d","b7_t","b7_d","b8_t","b8_d",
  "faq_title","faq_sub",
  "faq1_q","faq1_a","faq2_q","faq2_a","faq3_q","faq3_a","faq4_q","faq4_a","faq5_q","faq5_a","faq6_q","faq6_a",
  "cta_title","cta_sub","cta_btn_c","cta_btn_w","cta_btn_e",
  "inq_title","inq_sub","inq_ok",
  "inq_name","inq_email","inq_phone","inq_company",
  "inq_product","inq_sel","inq_opt1","inq_opt2","inq_opt3","inq_opt4","inq_opt5",
  "inq_qty","inq_msg","inq_submit",
  "inq_emailto","inq_via","inq_copy","inq_note",
  "inq_why","inq_w1","inq_w2","inq_w3","inq_w4","inq_w5","inq_fast","inq_fast_d","inq_wa",
  "co_title","co_addr_t","co_phone_t","co_wa_t","co_wa_a","co_email_t","co_hours_t","co_hours_d",
  "f_desc","f_prod","f_p1","f_p2","f_p3","f_p4",
  "f_comp","f_c1","f_c2","f_c3","f_c4",
  "f_supp","f_s1","f_s2","f_s3","f_s4",
  "f_slogan",
  "sh_title","sh_sub","sh1_t","sh1_d","sh2_t","sh2_d","sh3_t","sh3_d","sh4_t","sh4_d"
];

var T = {};

T.en = {
    nav_cgs: "CGS slim drivers", nav_all: "All products",
  inq_consent:"I agree to the privacy policy and consent to being contacted about this inquiry. *", f_privacy:"Privacy policy", inq_consent_needed:"Please tick the privacy consent box before sending.", inq_fallback:"Submission channel unavailable. Your message has been copied - send it via WhatsApp or paste it into an email.",
  n_h:"Home",n_a:"About",n_p:"Products",n_s:"Specs",n_w:"Why Us",n_b:"News",n_f:"FAQ",n_c:"Contact",
  h_badge:"Zhongshan factory since 2008",
  h_title:"LED switching power supplies, made in China",
  h_sub:"Adapters 5-200W, indoor 50-400W, IP67 10-400W, IP65 100-600W. Factory price. CE / RoHS on all. UL on request.",
  h_btn_p:"See products",h_btn_q:"Get a quote",
  s_y:"18",s_y_l:"years in business",s_c:"42",s_c_l:"countries shipped to",s_m:"68",s_m_l:"active SKUs",
  h_img_cap:"CHUGAO LED power supplies, made in Zhongshan, China",
  t_ce:"CE",t_ul:"UL on request",t_rohs:"RoHS",t_iso:"ISO 9001",t_bis:"BIS (India)",t_moq:"50 pcs MOQ",t_ship:"FOB Shenzhen / Zhongshan",
  a_title:"About CHUGAO",
  a_p1:"Zhongshan Chugao Electronic Technology Co., Ltd. We make LED switching power supplies in a 6,000m\u00b2 factory in Guzhen, Zhongshan. 38 people on the floor, 8 in sales.",
  a_p2:"Four product lines: adapters, indoor drivers, IP67 waterproof, IP65 rainproof. Sold to 42 countries. Most orders go to lighting distributors and sign makers in the EU, US, and Middle East.",
  a_p3:"Every unit runs 48 hours of burn-in before it ships. Bad units do not leave the building. We do OEM and ODM.",
  f_fac:"Factory",f_fac_d:"6,000m\u00b2, Guzhen, Zhongshan",f_qc:"QC",f_qc_d:"48h burn-in on every unit",f_log:"Lead time",f_log_d:"Stock: 3-7 days. OEM: 25-30 days.",f_sup:"Sales",f_sup_d:"8 people, 6 languages, 1-hour reply",
  p_title:"Products",p_sub:"Four lines. Same factory. Same QC.",
  p1_n:"Adapters",p1_d:"5W-200W. AC 100-240V in, DC 12/24/36/48V out. For LED strips and modules. Wall-mount and desktop.",
  p2_n:"Indoor drivers",p2_d:"50W-400W. Built-in PFC. Fan-less. For ceiling lights and panel lights.",
  p3_n:"Waterproof (IP67)",p3_d:"10W-400W. Sealed silicone potting. Salt-spray tested. For outdoor strips, fountains, marine.",
  p4_n:"Rainproof (IP65)",p4_d:"100W-600W. Metal case, mesh vents. For signage, billboard, semi-outdoor.",
  p_cta:"Inquire",
  sp_title:"Specs",sp_sub:"Numbers, not adjectives.",
  sp_h1:"Line",sp_h2:"Power",sp_h3:"Input",sp_h4:"Output",sp_h5:"IP",sp_h6:"Efficiency",sp_h7:"Warranty",
  sp_r1_n:"Adapters",sp_r2_n:"Indoor",sp_r3_n:"IP67",sp_r4_n:"IP65",
  sp_cta:"Ask for full datasheet",
  w_title:"Why CHUGAO",w_sub:"Plain reasons. No marketing speak.",
  w1_t:"Factory price",w1_d:"No middleman. Send your quantity, we send a price in 1 hour.",
  w2_t:"CE / RoHS on every unit",w2_d:"UL is per model and takes 4-6 weeks. We start the application once you confirm the order.",
  w3_t:"OEM and ODM",w3_d:"8 engineers. We have built custom drivers for clients in Germany, Brazil, and Saudi. Min 500 pcs for custom tooling.",
  w4_t:"Stock ships fast",w4_d:"Most items in stock. We ship the same week you pay. OEM takes 25-30 days.",
  w5_t:"We do not subcontract",w5_d:"Every unit made in our Zhongshan factory. We know who built it.",
  w6_t:"8 sales, 6 languages",w6_d:"English, Spanish, French, Russian, Arabic, Chinese. We reply within 1 hour during China business hours (GMT+8).",
  b_title:"Field notes",b_sub:"What we see on the line and in the field.",
  b1_t:"Pick the right LED power supply in 3 steps",
  b1_d:"Wattage. IP rating. Input voltage. That is the short list.",
  b2_t:"IP20 vs IP65 vs IP67 vs IP68",
  b2_d:"What the numbers mean and where each one breaks down.",
  b3_t:"2026 LED market: what we are seeing",
  b3_d:"Notes from the factory floor, not analyst reports.",
  sp_h8:"Lifespan",sp_h9:"Protection",sp_h10:"Dimming",sp_h11:"Temp",
  fbl_t:"Exported to 42 countries",
  b4_t:"BIS certification for LED drivers: India import guide",
  b4_d:"What BIS means for your order, timeline, and cost when shipping to India.",
  b5_t:"LED driver lifespan: MTBF, L70, and real-world life",
  b5_d:"50,000 hours does not mean what you think. Heat, load, and environment explained.",
  b6_t:"IP67 vs IP65: which waterproof LED driver do you need",b6_d:"What each IP rating really protects, where it fails, and how to pick the right waterproof driver.",b7_t:"12V vs 24V: which LED driver voltage to choose",b7_d:"Voltage drop, max cable length by wire gauge, and the simple rule for 12V vs 24V strips.",b8_t:"How to size an LED power supply: watts and headroom",b8_d:"Add up real load, apply a 20% margin, account for inrush and heat: worked examples.",
  faq_title:"FAQ",faq_sub:"Real answers from the sales desk.",
  faq1_q:"What is the minimum order?",
  faq1_a:"50 pieces per model for stock items. 500 pieces for custom OEM. We do not do 1-piece orders.",
  faq2_q:"What certifications do you have?",
  faq2_a:"CE and RoHS on every model. UL is per model and costs extra. We send you the certificate PDFs before you order. BIS certification for the India market is available on request.",
  faq3_q:"What is the warranty?",
  faq3_a:"3 years on stock items. OEM warranty is in the contract. Warranty does not cover lightning, water damage, or wrong wiring.",
  faq4_q:"Do you do OEM?",
  faq4_a:"Yes. Min 500 pcs. Send us your spec sheet. We charge for tooling on first order, free on repeat orders over 2,000 pcs.",
  faq5_q:"Payment terms?",
  faq5_a:"New customers: 30% T/T deposit, 70% before shipment. After 3 orders we can talk about L/C. We do not accept credit card for bulk orders.",
  faq6_q:"Lead time?",
  faq6_a:"Stock: 3-7 days. OEM: 25-30 days. Sample: 5 days, charged + shipping, refunded on bulk order.",
  cta_title:"Send a quote request",cta_sub:"Send specs, quantity, destination port. We reply in 1 hour.",
  cta_btn_c:"Send inquiry",cta_btn_w:"WhatsApp us",cta_btn_e:"Email us",
  inq_title:"Inquiry form",inq_sub:"7 fields. We reply within 1 hour during GMT+8 business hours (Mon-Sat 8:00-18:00).",
  inq_ok:"Sent. We reply within 1 hour during business hours.",
  inq_name:"Your name *",inq_email:"Email *",inq_phone:"Phone / WhatsApp",inq_company:"Company",
  inq_product:"Product *",inq_sel:"Pick a line",
  inq_opt1:"Adapters (5W-200W)",inq_opt2:"Indoor drivers (50W-400W)",inq_opt3:"IP67 waterproof (10W-400W)",inq_opt4:"IP65 rainproof (100W-600W)",inq_opt5:"Custom OEM",
  inq_qty:"Quantity (e.g. 500 pcs)",inq_msg:"Specs, target price, delivery date *",inq_submit:"Send",inq_sending:"Sending...",inq_mailto_note:"Email draft opened. Please press Send in your mail app, or use WhatsApp for instant contact.",
  inq_emailto:"Sent to",inq_via:"— we reply within 1 hour.",inq_copy:"No email app? Click to copy.",inq_note:"We do not share your info. Used only for the quote.",
  inq_why:"What you get back",
  inq_w1:"Price within 1 hour",inq_w2:"Spec sheet PDF",inq_w3:"Lead time for your quantity",inq_w4:"Sample cost (refund on bulk)",inq_w5:"Shipping options to your port",
  inq_fast:"Faster than email?",inq_fast_d:"WhatsApp us directly.",inq_wa:"WhatsApp",
  co_title:"Contact",co_addr_t:"Address",co_phone_t:"Phone",co_wa_t:"WhatsApp",co_wa_a:"Message us",co_email_t:"Email",co_hours_t:"Hours",co_hours_d:"Mon-Sat 8:00-18:00 (GMT+8). Outside hours: leave a message, we reply next morning.",
  f_desc:"CHUGAO makes LED power supplies in Zhongshan, China. Factory direct.",
  f_prod:"Products",f_p1:"Adapters",f_p2:"Indoor drivers",f_p3:"IP67",f_p4:"IP65",
  f_comp:"Company",f_c1:"About",f_c2:"Why us",f_c3:"News",f_c4:"FAQ",
  f_supp:"Support",f_s1:"Contact",f_s2:"Email",f_s3:"WhatsApp",f_s4:"Request datasheets",
  f_slogan:"One stop whole series LED power supply manufacturer",
  sh_title:"Shipping & logistics",sh_sub:"Where we ship, and what to expect.",
  sh1_t:"FOB Shenzhen / Zhongshan",sh1_d:"Two port options. We pack in export cartons, 20-25 kg per carton. Pallets on request.",
  sh2_t:"Stock ships in 3-7 days",sh2_d:"Most adapter and indoor SKUs are in stock. We confirm availability the same day you ask.",
  sh3_t:"Where we ship",sh3_d:"EU, US, Middle East, SE Asia, South America. We do not ship to a few regions. Ask if unsure.",
  sh4_t:"Customs documents included",sh4_d:"Commercial invoice, packing list, certificate of origin, CE/RoHS test reports. Originals ship with the goods.",
  // --- added: quote-guide / certs / inquiry i18n (49 keys) ---
  qg_title:"Choose the right power supply faster",
  qg_sub:"For a precise quote, start from the application, then confirm voltage, wattage, IP rating, quantity, and destination market.",
  qg_k1:"LED strip / modules",
  qg_t1:"Adapter or indoor driver",
  qg_d1:"Best for indoor signs, shelves, cabinet lighting, and short LED strip runs.",
  qg_l1a:"Confirm DC 12V / 24V / 36V / 48V",
  qg_l1b:"Add 20-30% power margin",
  qg_l1c:"Ask for plug type and label artwork",
  qg_k2:"Outdoor projects",
  qg_t2:"IP67 waterproof line",
  qg_d2:"Best for exposed strips, fountains, facade lighting, and wet installation areas.",
  qg_l2a:"Confirm cable length and connector",
  qg_l2b:"Confirm salt-spray or high-humidity use",
  qg_l2c:"Ask for CE / RoHS PDF by model",
  qg_k3:"Signage / billboard",
  qg_t3:"IP65 rainproof line",
  qg_d3:"Best for semi-outdoor signage cabinets where airflow and higher wattage matter.",
  qg_l3a:"Confirm 12V / 24V output",
  qg_l3b:"Confirm cabinet ventilation",
  qg_l3c:"Confirm carton weight and pallet need",
  qg_k4:"OEM / distributor",
  qg_t4:"Custom label or housing",
  qg_d4:"Best when you need your logo, fixed SKU list, market files, or packaging control.",
  qg_l4a:"MOQ starts from 500 pcs",
  qg_l4b:"Send target label and spec sheet",
  qg_l4c:"Lead time usually 25-30 days",
  qg_tip_h:"Quote tip:",
  qg_tip_t:"send output voltage, wattage, quantity, destination port, and target market in one message.",
  qg_tip_a:"Use the inquiry form",
  ct_title:"Certificates & QC proof before order",
  ct_sub:"Buyers should not have to guess. Tell us the model and target market, and we send the matching files before you confirm the order.",
  ct_c1h:"CE / RoHS PDFs",
  ct_c1d:"Certificate and report files are matched by model and application, not sent as generic screenshots.",
  ct_c2h:"48-hour burn-in record",
  ct_c2d:"Every unit is tested before shipment. Failed units do not leave the factory floor.",
  ct_c3h:"Datasheet & label artwork",
  ct_c3d:"We confirm input, output, protection, case size, label text, and plug or cable details.",
  ct_c4h:"Shipping documents",
  ct_c4d:"Commercial invoice, packing list, certificate of origin, and cartons or pallets are confirmed before loading.",
  ct_need_h:"Need UL?",
  ct_need_d:"UL is handled per model. Send your market and quantity first; we confirm cost and schedule before application.",
  ct_btn:"Request matching files",
  inq_tmpl_h:"Best message format",
  inq_tmpl_p:"Copy this into the message field for a faster answer:",
  inq_tmpl_l1:"Output voltage and wattage",
  inq_tmpl_l2:"Quantity and sample need",
  inq_tmpl_l3:"Indoor, rainproof, or waterproof use",
  inq_tmpl_l4:"Destination port and target market",
  inq_tmpl_l5:"Certificate or label requirements",
  inq_w6:"Certificate PDFs for your target market",
};

T.zh = {
    nav_cgs: "CGS 超薄驱动", nav_all: "全部产品",
  inq_consent:"我已阅读隐私政策，并同意就本次询盘与我联系。*", f_privacy:"隐私政策", inq_consent_needed:"请先勾选隐私同意后再发送。", inq_fallback:"提交通道暂不可用，内容已复制，请通过 WhatsApp 发送或粘贴到邮件中。",
  n_h:"首页",n_a:"关于",n_p:"产品",n_s:"规格",n_w:"优势",n_b:"资讯",n_f:"常见问题",n_c:"联系",
  h_badge:"中山工厂,2008 年起",
  h_title:"LED 开关电源,中山制造",
  h_sub:"适配器 5-200W、室内 50-400W、IP67 防水 10-400W、IP65 防雨 100-600W。工厂直供,CE/RoHS 全有,UL 按需申请。",
  h_btn_p:"看产品",h_btn_q:"询价",
  s_y:"18",s_y_l:"年",s_c:"42",s_c_l:"个出口国家",s_m:"68",s_m_l:"个在产型号",
  h_img_cap:"楚高 LED 电源 — 中国中山制造",
  t_ce:"CE",t_ul:"UL 按需",t_rohs:"RoHS",t_iso:"ISO 9001",t_bis:"BIS（印度）",t_moq:"50 件起订",t_ship:"深圳/中山港 FOB",
  a_title:"关于楚高",
  a_p1:"中山市楚高电子科技有限公司。中山古镇 6000m² 工厂,做 LED 开关电源。车间 38 人,销售 8 人。",
  a_p2:"四条产品线:适配器、室内、IP67 防水、IP65 防雨。出口 42 个国家,主要客户在欧洲、美国、中东的灯具经销商和标识厂。",
  a_p3:"每台机器出厂前跑 48 小时老化,不合格不发。做 OEM 和 ODM。",
  f_fac:"工厂",f_fac_d:"6000m²,中山古镇",f_qc:"质检",f_qc_d:"每台 48h 老化",f_log:"交期",f_log_d:"现货 3-7 天,OEM 25-30 天",f_sup:"销售",f_sup_d:"8 人,6 种语言,1 小时内回",
  p_title:"产品",p_sub:"四条线,一个工厂,一套质检。",
  p1_n:"适配器",p1_d:"5W-200W。AC 100-240V 输入,DC 12/24/36/48V 输出。LED 灯带、模组用。插墙式和桌面式。",
  p2_n:"室内电源",p2_d:"50W-400W。内置 PFC,无风扇。吸顶灯、面板灯用。",
  p3_n:"防水电源(IP67)",p3_d:"10W-400W。硅胶全灌封,盐雾测试过。户外灯带、喷泉、船舶用。",
  p4_n:"防雨电源(IP65)",p4_d:"100W-600W。金属壳,网孔散热。标识、灯箱、半户外用。",
  p_cta:"询价",
  sp_title:"规格",sp_sub:"只列数据,不说形容词。",
  sp_h1:"系列",sp_h2:"功率",sp_h3:"输入",sp_h4:"输出",sp_h5:"IP",sp_h6:"效率",sp_h7:"质保",
  sp_r1_n:"适配器",sp_r2_n:"室内",sp_r3_n:"IP67",sp_r4_n:"IP65",
  sp_cta:"要完整规格书",
  w_title:"为什么是楚高",w_sub:"说人话,不绕弯。",
  w1_t:"工厂价",w1_d:"没有中间商。发我数量,1 小时内回报价。",
  w2_t:"CE/RoHS 每台都有",w2_d:"UL 按型号申请,4-6 周。下单后我们启动申请。",
  w3_t:"做 OEM 和 ODM",w3_d:"8 个工程师。德国、巴西、沙特客户都开过定制款。定制起订 500 件。",
  w4_t:"现货发得快",w4_d:"大部分现货。款到当周发。OEM 25-30 天。",
  w5_t:"不外包",w5_d:"所有产品都是中山工厂自己生产,谁做的我们自己清楚。",
  w6_t:"8 个销售,6 种语言",w6_d:"英、西、法、俄、阿、中。中国工作时间(GMT+8)1 小时内回。",
  b_title:"车间笔记",b_sub:"我们看到的现场情况。",
  b1_t:"3 步选对 LED 电源",
  b1_d:"功率、IP 防护、输入电压。就这三件事。",
  b2_t:"IP20 和 IP65、IP67、IP68 的区别",
  b2_d:"数字啥意思,各自在哪儿会出问题。",
  b3_t:"2026 年 LED 市场,工厂视角",
  b3_d:"车间里看到的,不是分析师报告。",
  sp_h8:"寿命",sp_h9:"保护",sp_h10:"调光",sp_h11:"温度",
  fbl_t:"出口至 42 个国家",
  b4_t:"LED 驱动器 BIS 认证：印度进口指南",
  b4_d:"发货到印度时，BIS 对您的订单、周期和费用意味着什么。",
  b5_t:"LED 驱动器寿命：MTBF、L70 与实际使用寿命",
  b5_d:"50,000 小时的含义并非你想的那样。热量、负载与环境解析。",
  b6_t:"IP67 还是 IP65：你需要哪种防水 LED 驱动",b6_d:"每种 IP 等级真正防护什么、各自的失效点，以及如何按安装环境、成本与散热选对防水驱动。",b7_t:"12V 还是 24V：LED 驱动电压怎么选",b7_d:"压降、不同线径下的最大线缆长度，以及 12V 与 24V LED 灯带选择的简单法则。",b8_t:"如何选 LED 电源功率：瓦数与余量",b8_d:"累加真实负载、预留 20% 余量、考虑启动电流与温度：附实操算例。",
  faq_title:"常见问题",faq_sub:"销售部直接回答。",
  faq1_q:"起订量多少?",
  faq1_a:"现货 50 件/型号。定制 OEM 500 件起。1 件的不接。",
  faq2_q:"有什么认证?",
  faq2_a:"所有型号 CE 和 RoHS。UL 按型号申请,额外收钱。证书 PDF 下单前可发。 印度市场 BIS 认证可申请办理。",
  faq3_q:"质保多久?",
  faq3_a:"现货 3 年。OEM 质保写合同。雷击、进水、接错线不保。",
  faq4_q:"做 OEM 吗?",
  faq4_a:"做。500 件起。把规格书发过来。首单收开模费,复单 2000 件以上免开模费。",
  faq5_q:"付款方式?",
  faq5_a:"新客户 30% 定金,70% 发货前付清。合作 3 单后可谈 L/C。大单不收信用卡。",
  faq6_q:"交期多久?",
  faq6_a:"现货 3-7 天。OEM 25-30 天。样品 5 天,收样品费 + 运费,大单退回。",
  cta_title:"发询价",cta_sub:"发规格、数量、目的港。1 小时内回。",
  cta_btn_c:"发询价单",cta_btn_w:"WhatsApp",cta_btn_e:"发邮件",
  inq_title:"询价单",inq_sub:"7 个字段。GMT+8 工作时间（周一至周六 8:00-18:00）1 小时内回复。",
  inq_ok:"已发,工作时间 1 小时内回。",
  inq_name:"您的姓名 *",inq_email:"邮箱 *",inq_phone:"电话 / WhatsApp",inq_company:"公司名",
  inq_product:"产品 *",inq_sel:"选产品线",
  inq_opt1:"适配器(5W-200W)",inq_opt2:"室内电源(50W-400W)",inq_opt3:"IP67 防水(10W-400W)",inq_opt4:"IP65 防雨(100W-600W)",inq_opt5:"定制 OEM",
  inq_qty:"数量(例:500 件)",inq_msg:"规格、目标价、交期 *",inq_submit:"发送",inq_sending:"提交中...",inq_mailto_note:"已打开邮件草稿，请在邮件应用中点击发送，或用 WhatsApp 即时联系。",
  inq_emailto:"发送至",inq_via:"— 我们 1 小时内回复。",inq_copy:"没装邮件 App?点此复制。",inq_note:"信息不外传,只用于报价。",
  inq_why:"会收到什么",
  inq_w1:"1 小时内报价格",inq_w2:"规格书 PDF",inq_w3:"你这款数量的交期",inq_w4:"样品费(大单退)",inq_w5:"到港物流方案",
  inq_fast:"比邮件快?",inq_fast_d:"直接 WhatsApp 我们。",inq_wa:"WhatsApp",
  co_title:"联系",co_addr_t:"地址",co_phone_t:"电话",co_wa_t:"WhatsApp",co_wa_a:"留言",co_email_t:"邮箱",co_hours_t:"工作时间",co_hours_d:"周一至周六 8:00-18:00(GMT+8)。非工作时间留言,第二天上午回。",
  f_desc:"楚高,中山 LED 电源工厂。厂家直供。",
  f_prod:"产品",f_p1:"适配器",f_p2:"室内电源",f_p3:"IP67",f_p4:"IP65",
  f_comp:"公司",f_c1:"关于",f_c2:"优势",f_c3:"资讯",f_c4:"常见问题",
  f_supp:"支持",f_s1:"联系",f_s2:"邮件",f_s3:"WhatsApp",f_s4:"索取规格书",
  f_slogan:"一站式全系列开关电源制造商",

  sh_title:"物流与运输",
  sh_sub:"发哪里，怎么发。",
  sh1_t:"深圳/中山港 FOB",
  sh1_d:"两个港口可选。出口纸箱包装，每箱 20-25 公斤。需要托盘提前说。",
  sh2_t:"现货 3-7 天发货",
  sh2_d:"大部分适配器和室内款有现货。当天问当天回复。",
  sh3_t:"可发地区",
  sh3_d:"欧、美、中东、东南亚、南美。少数地区不发。不确定就问。",
  sh4_t:"随附清关文件",
  sh4_d:"商业发票、装箱单、原产地证、CE/RoHS 测试报告。正本随货走。",
  // --- added: quote-guide / certs / inquiry i18n (49 keys) ---
  qg_title:"更快选对电源",
  qg_sub:"要拿到精准报价，先从应用场景出发，再确认电压、功率、防护等级、数量和目标市场。",
  qg_k1:"LED 灯带 / 模组",
  qg_t1:"适配器或室内驱动",
  qg_d1:"适用于室内招牌、货架、柜体照明及短距离灯带。",
  qg_l1a:"确认 DC 12V / 24V / 36V / 48V",
  qg_l1b:"预留 20-30% 功率余量",
  qg_l1c:"确认插头类型与标签设计",
  qg_k2:"户外项目",
  qg_t2:"IP67 防水系列",
  qg_d2:"适用于裸露灯带、喷泉、建筑立面及潮湿安装环境。",
  qg_l2a:"确认线长与接头",
  qg_l2b:"确认盐雾或高湿环境使用",
  qg_l2c:"按型号索取 CE / RoHS 证书 PDF",
  qg_k3:"招牌 / 广告牌",
  qg_t3:"IP65 防雨系列",
  qg_d3:"适用于半户外招牌箱体，需要通风与更高功率的场景。",
  qg_l3a:"确认 12V / 24V 输出",
  qg_l3b:"确认箱体通风",
  qg_l3c:"确认纸箱重量与托盘需求",
  qg_k4:"OEM / 经销商",
  qg_t4:"定制标签或外壳",
  qg_d4:"当你需要自己的 logo、固定 SKU 清单、市场资料或包装管控时最合适。",
  qg_l4a:"最小起订量 500 件起",
  qg_l4b:"发送目标标签与规格表",
  qg_l4c:"交期通常 25-30 天",
  qg_tip_h:"报价小贴士：",
  qg_tip_t:"请在一句话里写清输出电压、功率、数量、目的港和目标市场。",
  qg_tip_a:"使用询价表单",
  ct_title:"下单前提供证书与 QC 证明",
  ct_sub:"买家不必靠猜。告诉我们型号和目标市场，我们会在您确认订单前发送对应文件。",
  ct_c1h:"CE / RoHS 证书 PDF",
  ct_c1d:"证书与报告按型号和应用匹配，不会发通用截图。",
  ct_c2h:"48 小时老化记录",
  ct_c2d:"每台出货前都经过测试，不良品不会离开车间。",
  ct_c3h:"规格书与标签设计",
  ct_c3d:"我们确认输入、输出、保护、外壳尺寸、标签文字以及插头或线材细节。",
  ct_c4h:"出货单据",
  ct_c4d:"商业发票、装箱单、原产地证、纸箱或托盘在装柜前确认。",
  ct_need_h:"需要 UL？",
  ct_need_d:"UL 按型号处理。先发来您的市场与数量，我们在申请前确认费用与时间。",
  ct_btn:"索取对应文件",
  inq_tmpl_h:"最佳留言格式",
  inq_tmpl_p:"复制以下内容到留言框，回复更快：",
  inq_tmpl_l1:"输出电压与功率",
  inq_tmpl_l2:"数量与样品需求",
  inq_tmpl_l3:"室内、防雨或防水用途",
  inq_tmpl_l4:"目的港与目标市场",
  inq_tmpl_l5:"证书或标签要求",
  inq_w6:"面向您目标市场的证书 PDF",
};

T.es = {
    nav_cgs: "Drivers CGS", nav_all: "Todos los productos",
  inq_consent:"Acepto la política de privacidad y consiento que me contacten sobre esta consulta. *", f_privacy:"Política de privacidad", inq_consent_needed:"Marque la casilla de consentimiento antes de enviar.", inq_fallback:"El canal de envío no está disponible. El mensaje se ha copiado: envíelo por WhatsApp o péguelo en un correo.",
  n_h:"Inicio",
  n_a:"Sobre nosotros",
  n_p:"Productos",
  n_s:"Especificaciones",
  n_w:"Por qué nosotros",
  n_b:"Noticias",
  n_f:"Preguntas",
  n_c:"Contacto",
  h_badge:"Fábrica en Zhongshan desde 2008",
  h_title:"Fuentes de alimentación LED, hechas en China",
  h_sub:"Adaptadores 5-200W, interior 50-400W, IP67 10-400W, IP65 100-600W. Precio de fábrica. CE / RoHS en todos. UL bajo pedido.",
  h_btn_p:"Ver productos",
  h_btn_q:"Pedir cotización",
  s_y:"18",
  s_y_l:"años en el negocio",
  s_c:"42",
  s_c_l:"países exportados",
  s_m:"68",
  s_m_l:"modelos en producción",
  h_img_cap:"Fuentes de alimentación LED CHUGAO, fabricadas en Zhongshan, China",
  t_ce:"CE",
  t_ul:"UL bajo pedido",
  t_rohs:"RoHS",
  t_iso:"ISO 9001",t_bis:"BIS (India)",
  t_moq:"MOQ 50 piezas",
  t_ship:"FOB Shenzhen / Zhongshan",
  a_title:"Sobre CHUGAO",
  a_p1:"Zhongshan Chugao Electronic Technology Co., Ltd. Fabricamos fuentes LED en una fábrica de 6.000m2 en Guzhen, Zhongshan. 38 personas en planta, 8 en ventas.",
  a_p2:"Cuatro líneas: adaptadores, drivers interior, IP67 impermeable, IP65 anti-lluvia. Ventas en 42 países. La mayoría son distribuidores de iluminación y fabricantes de rótulos en la UE, EE.UU. y Medio Oriente.",
  a_p3:"Cada unidad pasa 48 horas de burn-in antes de enviar. Las unidades malas no salen. Hacemos OEM y ODM.",
  f_fac:"Fábrica",
  f_fac_d:"6.000m2, Guzhen, Zhongshan",
  f_qc:"QC",
  f_qc_d:"48h burn-in en cada unidad",
  f_log:"Plazo",
  f_log_d:"Stock: 3-7 días. OEM: 25-30 días.",
  f_sup:"Ventas",
  f_sup_d:"8 personas, 6 idiomas, respuesta en 1 hora",
  p_title:"Productos",
  p_sub:"Cuatro líneas. Misma fábrica. Mismo QC.",
  p1_n:"Adaptadores",
  p1_d:"5W-200W. AC 100-240V entrada, DC 12/24/36/48V salida. Para tiras y módulos LED. De pared y de mesa.",
  p2_n:"Drivers interior",
  p2_d:"50W-400W. PFC integrado. Sin ventilador. Para plafones y paneles.",
  p3_n:"Impermeable (IP67)",
  p3_d:"10W-400W. Encapsulado en silicona. Test de niebla salina. Para tiras exteriores, fuentes, marina.",
  p4_n:"Anti-lluvia (IP65)",
  p4_d:"100W-600W. Caja metálica, ventilas de malla. Para rótulos, vallas, semi-exterior.",
  p_cta:"Consultar",
  sp_title:"Especificaciones",
  sp_sub:"Números, no adjetivos.",
  sp_h1:"Línea",
  sp_h2:"Potencia",
  sp_h3:"Entrada",
  sp_h4:"Salida",
  sp_h5:"IP",
  sp_h6:"Eficiencia",
  sp_h7:"Garantía",
  sp_r1_n:"Adaptadores",
  sp_r2_n:"Interior",
  sp_r3_n:"IP67",
  sp_r4_n:"IP65",
  sp_cta:"Pedir datasheet completo",
  w_title:"Por qué CHUGAO",
  w_sub:"Razones simples. Sin lenguaje de marketing.",
  w1_t:"Precio de fábrica",
  w1_d:"Sin intermediarios. Envía tu cantidad, enviamos precio en 1 hora.",
  w2_t:"CE / RoHS en cada unidad",
  w2_d:"UL es por modelo, tarda 4-6 semanas. Empezamos la solicitud al confirmar el pedido.",
  w3_t:"OEM y ODM",
  w3_d:"8 ingenieros. Hemos hecho drivers a medida para clientes en Alemania, Brasil y Arabia Saudí. Mínimo 500 piezas para utillaje.",
  w4_t:"Stock se envía rápido",
  w4_d:"La mayoría en stock. Enviamos la misma semana que pagas. OEM tarda 25-30 días.",
  w5_t:"No subcontratamos",
  w5_d:"Cada unidad hecha en nuestra fábrica de Zhongshan. Sabemos quién lo fabricó.",
  w6_t:"8 ventas, 6 idiomas",
  w6_d:"Inglés, español, francés, ruso, árabe, chino. Respondemos en 1 hora en horario laboral chino (GMT+8).",
  b_title:"Notas de campo",
  b_sub:"Lo que vemos en la línea y en el campo.",
  b1_t:"Elige la fuente LED en 3 pasos",
  b1_d:"Potencia. IP. Tensión de entrada. Esa es la lista corta.",
  b2_t:"IP20 vs IP65 vs IP67 vs IP68",
  b2_d:"Qué significan los números y dónde falla cada uno.",
  b3_t:"Mercado LED 2026: lo que vemos",
  b3_d:"Notas del taller, no informes de analistas.",
  sp_h8:"Vida útil",sp_h9:"Protección",sp_h10:"Regulación",sp_h11:"Temp.",
  fbl_t:"Exportado a 42 países",
  b4_t:"Certificación BIS para drivers LED: guía de importación India",
  b4_d:"Lo que significa BIS para su pedido, cronograma y costo al enviar a India.",
  b5_t:"Vida útil del driver LED: MTBF, L70 y vida real",
  b5_d:"50.000 horas no significan lo que crees. Calor, carga y ambiente explicados.",
  b6_t:"IP67 frente a IP65: qué driver LED necesita",b6_d:"Qué protege realmente cada grado IP, dónde falla cada uno y cómo elegir la fuente LED impermeable adecuada según instalación, coste y calor.",b7_t:"12V o 24V: cómo elegir la fuente LED",b7_d:"Caída de tensión, longitud máxima de cable según sección y la regla simple para elegir entre 12V y 24V en tiras LED.",b8_t:"Cómo dimensionar una fuente LED: vatios y margen",b8_d:"Sume la carga real, aplique el margen del 20%, tenga en cuenta la corriente de arranque y la temperatura: ejemplos prácticos.",
  faq_title:"Preguntas",
  faq_sub:"Respuestas reales del departamento de ventas.",
  faq1_q:"Cuál es el pedido mínimo?",
  faq1_a:"50 piezas por modelo en stock. 500 piezas para OEM. No hacemos pedidos de 1 pieza.",
  faq2_q:"Qué certificaciones tienen?",
  faq2_a:"CE y RoHS en cada modelo. UL es por modelo y cuesta extra. Enviamos los PDFs de certificados antes de tu pedido. La certificación BIS para el mercado de India está disponible bajo pedido.",
  faq3_q:"Cuál es la garantía?",
  faq3_a:"3 años en stock. Garantía OEM va en el contrato. La garantía no cubre rayos, daños por agua o cableado incorrecto.",
  faq4_q:"Hacen OEM?",
  faq4_a:"Sí. Mínimo 500 piezas. Envíanos tu ficha técnica. Cobramos utillaje en el primer pedido, gratis en pedidos repetidos de más de 2.000 piezas.",
  faq5_q:"Condiciones de pago?",
  faq5_a:"Nuevos clientes: 30% T/T de anticipo, 70% antes del envío. Tras 3 pedidos hablamos de L/C. No aceptamos tarjeta para pedidos grandes.",
  faq6_q:"Plazo de entrega?",
  faq6_a:"Stock: 3-7 días. OEM: 25-30 días. Muestra: 5 días, con coste + envío, reembolsable en pedido grande.",
  cta_title:"Enviar solicitud de cotización",
  cta_sub:"Envía specs, cantidad, puerto de destino. Respondemos en 1 hora.",
  cta_btn_c:"Enviar consulta",
  cta_btn_w:"WhatsApp",
  cta_btn_e:"Envíanos un email",
  inq_title:"Formulario de consulta",
  inq_sub:"7 campos. Respondemos en 1 hora durante el horario laboral GMT+8 (lun-sáb 8:00-18:00).",
  inq_ok:"Enviado. Respondemos en 1 hora en horario laboral.",
  inq_name:"Tu nombre *",
  inq_email:"Email *",
  inq_phone:"Teléfono / WhatsApp",
  inq_company:"Empresa",
  inq_product:"Producto *",
  inq_sel:"Elige una línea",
  inq_opt1:"Adaptadores (5W-200W)",
  inq_opt2:"Drivers interior (50W-400W)",
  inq_opt3:"IP67 impermeable (10W-400W)",
  inq_opt4:"IP65 anti-lluvia (100W-600W)",
  inq_opt5:"OEM personalizado",
  inq_qty:"Cantidad (ej. 500 piezas)",
  inq_msg:"Specs, precio objetivo, fecha de entrega *",
  inq_submit:"Enviar",
  inq_emailto:"Enviado a",
  inq_via:"— respondemos en 1 hora.",
  inq_copy:"¿Sin app de correo? Pulsa para copiar.",
  inq_note:"No compartimos tu información. Solo para la cotización.",
  inq_why:"Qué recibes",
  inq_w1:"Precio en 1 hora",
  inq_w2:"PDF de especificaciones",
  inq_w3:"Plazo para tu cantidad",
  inq_w4:"Coste de muestra (reembolsable en volumen)",
  inq_w5:"Opciones de envío a tu puerto",
  inq_fast:"¿Más rápido que el email?",
  inq_fast_d:"Escríbenos por WhatsApp.",
  inq_wa:"WhatsApp",
  co_title:"Contacto",
  co_addr_t:"Dirección",
  co_phone_t:"Teléfono",
  co_wa_t:"WhatsApp",
  co_wa_a:"Escríbenos",
  co_email_t:"Email",
  co_hours_t:"Horario",
  co_hours_d:"Lun-Sáb 8:00-18:00 (GMT+8). Fuera de horario: deja un mensaje, respondemos a la mañana siguiente.",
  f_desc:"CHUGAO fabrica fuentes LED en Zhongshan, China. Directo de fábrica.",
  f_prod:"Productos",
  f_p1:"Adaptadores",
  f_p2:"Drivers interior",
  f_p3:"IP67",
  f_p4:"IP65",
  f_comp:"Empresa",
  f_c1:"Sobre",
  f_c2:"Por qué",
  f_c3:"Noticias",
  f_c4:"FAQ",
  f_supp:"Soporte",
  f_s1:"Contacto",
  f_s2:"Email",
  f_s3:"WhatsApp",
  f_s4:"Solicitar fichas técnicas",
  f_slogan:"Fabricante integral de fuentes LED de toda la gama",

  sh_title:"Envío y logística",
  sh_sub:"A dónde enviamos y qué esperar.",
  sh1_t:"FOB Shenzhen / Zhongshan",
  sh1_d:"Dos opciones de puerto. Empacamos en cajas de exportación, 20-25 kg por caja. Palets bajo pedido.",
  sh2_t:"Stock se envía en 3-7 días",
  sh2_d:"La mayoría de adaptadores e interior están en stock. Confirmamos disponibilidad el mismo día.",
  sh3_t:"A dónde enviamos",
  sh3_d:"UE, EE.UU., Medio Oriente, Sudeste Asiático, Sudamérica. No enviamos a algunas regiones. Pregunte si tiene duda.",
  sh4_t:"Documentos aduaneros incluidos",
  sh4_d:"Factura comercial, lista de empaque, certificado de origen, informes CE/RoHS. Originales van con la carga.",
};

T.fr = {
    nav_cgs: "Drivers CGS", nav_all: "Tous les produits",
  inq_consent:"J'accepte la politique de confidentialité et consens à être contacté au sujet de cette demande. *", f_privacy:"Politique de confidentialité", inq_consent_needed:"Veuillez cocher la case de consentement avant d'envoyer.", inq_fallback:"Canal d'envoi indisponible. Votre message a été copié : envoyez-le via WhatsApp ou collez-le dans un e-mail.",
  n_h:"Accueil",
  n_a:"À propos",
  n_p:"Produits",
  n_s:"Spécifications",
  n_w:"Pourquoi nous",
  n_b:"Actualités",
  n_f:"FAQ",
  n_c:"Contact",
  h_badge:"Usine à Zhongshan depuis 2008",
  h_title:"Alimentations LED, fabriquées en Chine",
  h_sub:"Adaptateurs 5-200W, intérieur 50-400W, IP67 10-400W, IP65 100-600W. Prix usine. CE / RoHS sur tous. UL sur demande.",
  h_btn_p:"Voir les produits",
  h_btn_q:"Demander un devis",
  s_y:"18",
  s_y_l:"années d'activité",
  s_c:"42",
  s_c_l:"pays exportés",
  s_m:"68",
  s_m_l:"modèles en production",
  h_img_cap:"Alimentations LED CHUGAO, fabriquées à Zhongshan, Chine",
  t_ce:"CE",
  t_ul:"UL sur demande",
  t_rohs:"RoHS",
  t_iso:"ISO 9001",t_bis:"BIS (Inde)",
  t_moq:"MOQ 50 pièces",
  t_ship:"FOB Shenzhen / Zhongshan",
  a_title:"À propos de CHUGAO",
  a_p1:"Zhongshan Chugao Electronic Technology Co., Ltd. Nous fabriquons des alimentations LED dans une usine de 6 000m2 à Guzhen, Zhongshan. 38 personnes en atelier, 8 à la vente.",
  a_p2:"Quatre lignes : adaptateurs, drivers intérieur, IP67 étanche, IP65 anti-pluie. Vendu dans 42 pays. Surtout des distributeurs d'éclairage et fabricants d'enseignes en UE, US, Moyen-Orient.",
  a_p3:"Chaque unité passe 48 heures de burn-in avant expédition. Les unités défectueuses ne sortent pas. Nous faisons OEM et ODM.",
  f_fac:"Usine",
  f_fac_d:"6 000m2, Guzhen, Zhongshan",
  f_qc:"QC",
  f_qc_d:"48h de burn-in sur chaque unité",
  f_log:"Délai",
  f_log_d:"Stock : 3-7 jours. OEM : 25-30 jours.",
  f_sup:"Ventes",
  f_sup_d:"8 personnes, 6 langues, réponse en 1 heure",
  p_title:"Produits",
  p_sub:"Quatre lignes. Même usine. Même QC.",
  p1_n:"Adaptateurs",
  p1_d:"5W-200W. AC 100-240V entrée, DC 12/24/36/48V sortie. Pour bandes et modules LED. Mural et bureau.",
  p2_n:"Drivers intérieur",
  p2_d:"50W-400W. PFC intégré. Sans ventilateur. Pour plafonniers et panneaux.",
  p3_n:"Étanche (IP67)",
  p3_d:"10W-400W. Potting silicone scellé. Test brouillard salin. Pour bandes extérieures, fontaines, marine.",
  p4_n:"Anti-pluie (IP65)",
  p4_d:"100W-600W. Boîtier métal, grilles d'aération. Pour enseignes, panneaux, semi-extérieur.",
  p_cta:"Demander",
  sp_title:"Spécifications",
  sp_sub:"Des chiffres, pas d'adjectifs.",
  sp_h1:"Ligne",
  sp_h2:"Puissance",
  sp_h3:"Entrée",
  sp_h4:"Sortie",
  sp_h5:"IP",
  sp_h6:"Efficacité",
  sp_h7:"Garantie",
  sp_r1_n:"Adaptateurs",
  sp_r2_n:"Intérieur",
  sp_r3_n:"IP67",
  sp_r4_n:"IP65",
  sp_cta:"Demander la fiche technique",
  w_title:"Pourquoi CHUGAO",
  w_sub:"Raisons simples. Pas de langage marketing.",
  w1_t:"Prix d'usine",
  w1_d:"Pas d'intermédiaire. Envoyez la quantité, on envoie un prix en 1 heure.",
  w2_t:"CE / RoHS sur chaque unité",
  w2_d:"UL est par modèle, 4-6 semaines. On lance la demande quand vous confirmez.",
  w3_t:"OEM et ODM",
  w3_d:"8 ingénieurs. Drivers personnalisés pour clients en Allemagne, Brésil, Arabie Saoudite. Min 500 pièces pour l'outillage.",
  w4_t:"Le stock part vite",
  w4_d:"La plupart en stock. Expédié la semaine du paiement. OEM : 25-30 jours.",
  w5_t:"Pas de sous-traitance",
  w5_d:"Chaque unité est faite dans notre usine à Zhongshan. On sait qui l'a montée.",
  w6_t:"8 commerciaux, 6 langues",
  w6_d:"Anglais, espagnol, français, russe, arabe, chinois. Réponse en 1 heure aux heures de bureau chinoises (GMT+8).",
  b_title:"Notes de terrain",
  b_sub:"Ce qu'on voit en atelier et sur le terrain.",
  b1_t:"Choisir la bonne alimentation LED en 3 étapes",
  b1_d:"Puissance. IP. Tension d'entrée. C'est la liste courte.",
  b2_t:"IP20 vs IP65 vs IP67 vs IP68",
  b2_d:"Ce que veulent dire les chiffres et où chacun pèche.",
  b3_t:"Marché LED 2026 : ce qu'on voit",
  b3_d:"Notes d'atelier, pas de rapports d'analystes.",
  sp_h8:"Durée de vie",sp_h9:"Protection",sp_h10:"Gradation",sp_h11:"Temp.",
  fbl_t:"Exporté dans 42 pays",
  b4_t:"Certification BIS pour drivers LED: guide d'importation Inde",
  b4_d:"Ce que signifie BIS pour votre commande, délais et coût vers l'Inde.",
  b5_t:"Durée de vie du driver LED : MTBF, L70 et durée réelle",
  b5_d:"50 000 heures ne veulent pas dire ce que vous pensez. Chaleur, charge et environnement expliqués.",
  b6_t:"IP67 vs IP65 : quel driver LED étanche choisir",b6_d:"Ce que protège réellement chaque indice IP, où chacun échoue et comment choisir la bonne alimentation LED étanche selon l'installation et la chaleur.",b7_t:"12V ou 24V : comment choisir son alimentation LED",b7_d:"Chute de tension, longueur de câble maximale par section et la règle simple pour choisir entre 12V et 24V pour rubans LED.",b8_t:"Dimensionner une alimentation LED : watts et marge",b8_d:"Additionnez la charge réelle, appliquez la marge de 20 %, tenez compte de l'appel de courant et de la température : exemples concrets.",
  faq_title:"FAQ",
  faq_sub:"Vraies réponses du service commercial.",
  faq1_q:"Quelle est la commande minimum ?",
  faq1_a:"50 pièces par modèle en stock. 500 pièces pour l'OEM. Pas de commande à l'unité.",
  faq2_q:"Quelles certifications avez-vous ?",
  faq2_a:"CE et RoHS sur chaque modèle. UL par modèle, coût supplémentaire. On envoie les PDF avant votre commande. La certification BIS pour le marché indien est disponible sur demande.",
  faq3_q:"Quelle est la garantie ?",
  faq3_a:"3 ans sur le stock. Garantie OEM dans le contrat. La garantie ne couvre pas la foudre, dégâts d'eau ou mauvais câblage.",
  faq4_q:"Vous faites de l'OEM ?",
  faq4_a:"Oui. Min 500 pièces. Envoyez la spec. Outillage facturé à la première commande, gratuit à partir de 2 000 pièces en commande recurrente.",
  faq5_q:"Conditions de paiement ?",
  faq5_a:"Nouveaux clients : 30% d'acompte T/T, 70% avant expédition. Après 3 commandes, on peut parler L/C. Pas de carte bancaire pour les grosses commandes.",
  faq6_q:"Quel est le délai ?",
  faq6_a:"Stock : 3-7 jours. OEM : 25-30 jours. Échantillon : 5 jours, facturé + port, remboursé sur commande en volume.",
  cta_title:"Envoyer une demande de devis",
  cta_sub:"Envoyez specs, quantité, port de destination. Réponse en 1 heure.",
  cta_btn_c:"Envoyer la demande",
  cta_btn_w:"WhatsApp",
  cta_btn_e:"Envoyez-nous un email",
  inq_title:"Formulaire de demande",
  inq_sub:"7 champs. Réponse en 1 heure pendant les heures de bureau GMT+8 (lun-sam 8:00-18:00).",
  inq_ok:"Envoyé. Réponse en 1 heure aux heures de bureau.",
  inq_name:"Votre nom *",
  inq_email:"Email *",
  inq_phone:"Téléphone / WhatsApp",
  inq_company:"Société",
  inq_product:"Produit *",
  inq_sel:"Choisir une ligne",
  inq_opt1:"Adaptateurs (5W-200W)",
  inq_opt2:"Drivers intérieur (50W-400W)",
  inq_opt3:"IP67 étanche (10W-400W)",
  inq_opt4:"IP65 anti-pluie (100W-600W)",
  inq_opt5:"OEM personnalisé",
  inq_qty:"Quantité (ex. 500 pièces)",
  inq_msg:"Specs, prix cible, date de livraison *",
  inq_submit:"Envoyer",
  inq_emailto:"Envoyé à",
  inq_via:"— nous répondons sous 1 heure.",
  inq_copy:"Pas d'app e-mail ? Cliquez pour copier.",
  inq_note:"On ne partage pas vos infos. Uniquement pour le devis.",
  inq_why:"Ce que vous obtenez",
  inq_w1:"Prix en 1 heure",
  inq_w2:"Fiche technique PDF",
  inq_w3:"Délai pour votre quantité",
  inq_w4:"Coût échantillon (remboursé en volume)",
  inq_w5:"Options d'expédition vers votre port",
  inq_fast:"Plus rapide que l'e-mail ?",
  inq_fast_d:"Écrivez-nous sur WhatsApp.",
  inq_wa:"WhatsApp",
  co_title:"Contact",
  co_addr_t:"Adresse",
  co_phone_t:"Téléphone",
  co_wa_t:"WhatsApp",
  co_wa_a:"Écrivez-nous",
  co_email_t:"Email",
  co_hours_t:"Horaires",
  co_hours_d:"Lun-Sam 8:00-18:00 (GMT+8). En dehors : laissez un message, réponse le lendemain matin.",
  f_desc:"CHUGAO fabrique des alimentations LED à Zhongshan, Chine. Direct usine.",
  f_prod:"Produits",
  f_p1:"Adaptateurs",
  f_p2:"Drivers intérieur",
  f_p3:"IP67",
  f_p4:"IP65",
  f_comp:"Société",
  f_c1:"À propos",
  f_c2:"Pourquoi",
  f_c3:"Actualités",
  f_c4:"FAQ",
  f_supp:"Support",
  f_s1:"Contact",
  f_s2:"Email",
  f_s3:"WhatsApp",
  f_s4:"Demander les fiches techniques",
  f_slogan:"Fabricant complet d'alimentations LED toute gamme",

  sh_title:"Expédition et logistique",
  sh_sub:"Où nous expédions, et à quoi s'attendre.",
  sh1_t:"FOB Shenzhen / Zhongshan",
  sh1_d:"Deux options de port. Cartons d'export, 20-25 kg par carton. Palettes sur demande.",
  sh2_t:"Stock expédié en 3-7 jours",
  sh2_d:"La plupart des adaptateurs et intérieur en stock. Disponibilité confirmée le jour même.",
  sh3_t:"Où nous expédions",
  sh3_d:"UE, US, Moyen-Orient, Asie du Sud-Est, Amérique du Sud. Pas d'expédition vers certaines régions. Demandez en cas de doute.",
  sh4_t:"Documents douaniers inclus",
  sh4_d:"Facture commerciale, liste de colisage, certificat d'origine, rapports CE/RoHS. Originaux avec le colis.",
};

T.de = {
    nav_cgs: "CGS-Treiber", nav_all: "Alle Produkte",
  inq_consent:"Ich stimme der Datenschutzerklärung zu und willige ein, zu dieser Anfrage kontaktiert zu werden. *", f_privacy:"Datenschutzerklärung", inq_consent_needed:"Bitte aktivieren Sie das Zustimmungsfeld vor dem Senden.", inq_fallback:"Übertragungskanal nicht verfügbar. Ihre Nachricht wurde kopiert – senden Sie sie per WhatsApp oder fügen Sie sie in eine E-Mail ein.",
  n_h:"Start",
  n_a:"Über uns",
  n_p:"Produkte",
  n_s:"Spezifikationen",
  n_w:"Warum wir",
  n_b:"Neuigkeiten",
  n_f:"FAQ",
  n_c:"Kontakt",
  h_badge:"Fabrik in Zhongshan seit 2008",
  h_title:"LED-Schaltnetzteile, made in China",
  h_sub:"Adapter 5-200W, Innenraum 50-400W, IP67 10-400W, IP65 100-600W. Werkspreis. CE / RoHS bei allen. UL auf Anfrage.",
  h_btn_p:"Produkte ansehen",
  h_btn_q:"Angebot anfordern",
  s_y:"18",
  s_y_l:"Jahre im Geschäft",
  s_c:"42",
  s_c_l:"Exportländer",
  s_m:"68",
  s_m_l:"aktive Modelle",
  h_img_cap:"CHUGAO LED-Netzteile, hergestellt in Zhongshan, China",
  t_ce:"CE",
  t_ul:"UL auf Anfrage",
  t_rohs:"RoHS",
  t_iso:"ISO 9001",t_bis:"BIS (Indien)",
  t_moq:"MOQ 50 Stück",
  t_ship:"FOB Shenzhen / Zhongshan",
  a_title:"Über CHUGAO",
  a_p1:"Zhongshan Chugao Electronic Technology Co., Ltd. Wir fertigen LED-Schaltnetzteile in einer 6.000m2 Fabrik in Guzhen, Zhongshan. 38 in der Produktion, 8 im Vertrieb.",
  a_p2:"Vier Linien: Adapter, Innentreiber, IP67 wasserdicht, IP65 regenfest. Verkauf in 42 Länder. Meist Leuchtenhändler und Schilderhersteller in EU, USA, Naher Osten.",
  a_p3:"Jede Einheit läuft 48 Stunden Burn-in vor dem Versand. Defekte verlassen das Werk nicht. Wir machen OEM und ODM.",
  f_fac:"Fabrik",
  f_fac_d:"6.000m2, Guzhen, Zhongshan",
  f_qc:"QS",
  f_qc_d:"48h Burn-in pro Einheit",
  f_log:"Lieferzeit",
  f_log_d:"Lager: 3-7 Tage. OEM: 25-30 Tage.",
  f_sup:"Vertrieb",
  f_sup_d:"8 Personen, 6 Sprachen, Antwort in 1 Stunde",
  p_title:"Produkte",
  p_sub:"Vier Linien. Gleiche Fabrik. Gleiche QS.",
  p1_n:"Adapter",
  p1_d:"5W-200W. AC 100-240V Eingang, DC 12/24/36/48V Ausgang. Für LED-Streifen und Module. Wand- und Tischgerät.",
  p2_n:"Innentreiber",
  p2_d:"50W-400W. Eingebautes PFC. Lüfterlos. Für Decken- und Panel-Leuchten.",
  p3_n:"Wasserdicht (IP67)",
  p3_d:"10W-400W. Silikonverguss. Salzsprühtest. Für Außenstreifen, Brunnen, Marine.",
  p4_n:"Regenfest (IP65)",
  p4_d:"100W-600W. Metallgehäuse, Lüftungsschlitze. Für Schilder, Plakate, Halbaußen.",
  p_cta:"Anfragen",
  sp_title:"Spezifikationen",
  sp_sub:"Zahlen, keine Adjektive.",
  sp_h1:"Linie",
  sp_h2:"Leistung",
  sp_h3:"Eingang",
  sp_h4:"Ausgang",
  sp_h5:"IP",
  sp_h6:"Wirkungsgrad",
  sp_h7:"Garantie",
  sp_r1_n:"Adapter",
  sp_r2_n:"Innen",
  sp_r3_n:"IP67",
  sp_r4_n:"IP65",
  sp_cta:"Datenblatt anfordern",
  w_title:"Warum CHUGAO",
  w_sub:"Einfache Gründe. Keine Marketingsprache.",
  w1_t:"Werkspreis",
  w1_d:"Kein Zwischenhändler. Senden Sie die Menge, wir senden einen Preis in 1 Stunde.",
  w2_t:"CE / RoHS an jeder Einheit",
  w2_d:"UL pro Modell, dauert 4-6 Wochen. Wir starten den Antrag nach Auftragsbestätigung.",
  w3_t:"OEM und ODM",
  w3_d:"8 Ingenieure. Wir haben kundenspezifische Treiber für Kunden in Deutschland, Brasilien und Saudi-Arabien gebaut. Mindestens 500 Stück für Werkzeugbau.",
  w4_t:"Lagerware schnell versandt",
  w4_d:"Meist auf Lager. Versand in derselben Woche nach Zahlung. OEM: 25-30 Tage.",
  w5_t:"Keine Vergabe an Subunternehmer",
  w5_d:"Jede Einheit in unserer Zhongshan-Fabrik gefertigt. Wir wissen, wer sie gebaut hat.",
  w6_t:"8 Vertrieb, 6 Sprachen",
  w6_d:"Englisch, Spanisch, Französisch, Russisch, Arabisch, Chinesisch. Antwort innerhalb 1 Stunde in chinesischer Arbeitszeit (GMT+8).",
  b_title:"Praxisnotizen",
  b_sub:"Was wir in der Produktion und im Feld sehen.",
  b1_t:"LED-Netzteil in 3 Schritten wählen",
  b1_d:"Leistung. IP. Eingangsspannung. Das ist die kurze Liste.",
  b2_t:"IP20 vs IP65 vs IP67 vs IP68",
  b2_d:"Was die Zahlen bedeuten und wo jede versagt.",
  b3_t:"LED-Markt 2026: Was wir sehen",
  b3_d:"Notizen aus der Produktion, keine Analystenberichte.",
  sp_h8:"Lebensdauer",sp_h9:"Schutz",sp_h10:"Dimmbarkeit",sp_h11:"Temp.",
  fbl_t:"In 42 Länder exportiert",
  b4_t:"BIS-Zertifizierung für LED-Treiber: Indien-Importleitfaden",
  b4_d:"Was BIS für Ihre Bestellung, Zeitplan und Kosten bei Versand nach Indien bedeutet.",
  b5_t:"LED-Treiber Lebensdauer: MTBF, L70 und reale Nutzungsdauer",
  b5_d:"50.000 Stunden bedeuten nicht das, was Sie denken. Wärme, Last und Umgebung erklärt.",
  b6_t:"IP67 vs IP65: Welchen LED-Treiber brauchen Sie?",b6_d:"Was jede IP-Schutzart wirklich schützt, wo sie versagt und wie Sie das passende wasserdichte LED-Netzteil für Ihre Installation auswählen.",b7_t:"12V oder 24V: Welches LED-Netzteil?",b7_d:"Spannungsabfall, maximale Kabellänge je Querschnitt und die einfache Regel für die Wahl zwischen 12V und 24V bei LED-Streifen.",b8_t:"LED-Netzteil dimensionieren: Watt, Reserve, Einschaltstrom",b8_d:"Summieren Sie die reale Last, addieren Sie 20% Reserve und berücksichtigen Sie Einschaltstrom und Temperatur: Praxisbeispiele.",
  faq_title:"FAQ",
  faq_sub:"Echte Antworten aus dem Vertrieb.",
  faq1_q:"Was ist die Mindestbestellmenge?",
  faq1_a:"50 Stück pro Modell bei Lagerware. 500 Stück für kundenspezifische OEM. Keine Einzelstückbestellungen.",
  faq2_q:"Welche Zertifizierungen haben Sie?",
  faq2_a:"CE und RoHS an jedem Modell. UL pro Modell, Aufpreis. Wir senden die Zertifikats-PDFs vor Ihrer Bestellung. Die BIS-Zertifizierung für den indischen Markt ist auf Anfrage erhältlich.",
  faq3_q:"Was ist die Garantie?",
  faq3_a:"3 Jahre auf Lagerware. OEM-Garantie im Vertrag. Garantie deckt keine Blitze, Wasserschäden oder Fehlverdrahtung.",
  faq4_q:"Machen Sie OEM?",
  faq4_a:"Ja. Mindestens 500 Stück. Senden Sie das Datenblatt. Werkzeugkosten beim ersten Auftrag, kostenlos bei Folgeaufträgen über 2.000 Stück.",
  faq5_q:"Zahlungsbedingungen?",
  faq5_a:"Neukunden: 30% T/T Anzahlung, 70% vor Versand. Nach 3 Bestellungen können wir über L/C sprechen. Keine Kreditkarte bei Großaufträgen.",
  faq6_q:"Wie lang ist die Lieferzeit?",
  faq6_a:"Lager: 3-7 Tage. OEM: 25-30 Tage. Muster: 5 Tage, berechnet + Versand, Erstattung bei Großauftrag.",
  cta_title:"Anfrage senden",
  cta_sub:"Senden Sie Specs, Menge, Zielhafen. Wir antworten in 1 Stunde.",
  cta_btn_c:"Anfrage senden",
  cta_btn_w:"WhatsApp",
  cta_btn_e:"E-Mail senden",
  inq_title:"Anfrageformular",
  inq_sub:"7 Felder. Antwort innerhalb 1 Stunde während der Geschäftszeiten GMT+8 (Mo-Sa 8:00-18:00).",
  inq_ok:"Gesendet. Antwort innerhalb 1 Stunde während der Geschäftszeiten.",
  inq_name:"Ihr Name *",
  inq_email:"E-Mail *",
  inq_phone:"Telefon / WhatsApp",
  inq_company:"Firma",
  inq_product:"Produkt *",
  inq_sel:"Linie wählen",
  inq_opt1:"Adapter (5W-200W)",
  inq_opt2:"Innentreiber (50W-400W)",
  inq_opt3:"IP67 wasserdicht (10W-400W)",
  inq_opt4:"IP65 regenfest (100W-600W)",
  inq_opt5:"Kundenspezifische OEM",
  inq_qty:"Menge (z.B. 500 Stück)",
  inq_msg:"Specs, Zielpreis, Liefertermin *",
  inq_submit:"Senden",
  inq_emailto:"Gesendet an",
  inq_via:"— wir antworten innerhalb 1 Stunde.",
  inq_copy:"Keine E-Mail-App? Klicken zum Kopieren.",
  inq_note:"Wir teilen Ihre Daten nicht. Nur für das Angebot.",
  inq_why:"Was Sie zurückbekommen",
  inq_w1:"Preis in 1 Stunde",
  inq_w2:"Datenblatt-PDF",
  inq_w3:"Lieferzeit für Ihre Menge",
  inq_w4:"Musterkosten (Rückerstattung bei Großauftrag)",
  inq_w5:"Versandoptionen zu Ihrem Hafen",
  inq_fast:"Schneller als E-Mail?",
  inq_fast_d:"Schreiben Sie uns auf WhatsApp.",
  inq_wa:"WhatsApp",
  co_title:"Kontakt",
  co_addr_t:"Adresse",
  co_phone_t:"Telefon",
  co_wa_t:"WhatsApp",
  co_wa_a:"Schreiben Sie uns",
  co_email_t:"E-Mail",
  co_hours_t:"Öffnungszeiten",
  co_hours_d:"Mo-Sa 8:00-18:00 (GMT+8). Außerhalb: Nachricht hinterlassen, Antwort am nächsten Morgen.",
  f_desc:"CHUGAO fertigt LED-Netzteile in Zhongshan, China. Direkt ab Werk.",
  f_prod:"Produkte",
  f_p1:"Adapter",
  f_p2:"Innentreiber",
  f_p3:"IP67",
  f_p4:"IP65",
  f_comp:"Firma",
  f_c1:"Über",
  f_c2:"Warum",
  f_c3:"Neuigkeiten",
  f_c4:"FAQ",
  f_supp:"Support",
  f_s1:"Kontakt",
  f_s2:"E-Mail",
  f_s3:"WhatsApp",
  f_s4:"Datenblätter anfragen",
  f_slogan:"Kompletter Hersteller für die gesamte LED-Netzteil-Palette",

  sh_title:"Versand & Logistik",
  sh_sub:"Wohin wir versenden und was Sie erwartet.",
  sh1_t:"FOB Shenzhen / Zhongshan",
  sh1_d:"Zwei Hafenoptionen. Exportkartons, 20-25 kg pro Karton. Paletten auf Anfrage.",
  sh2_t:"Lager in 3-7 Tagen",
  sh2_d:"Die meisten Adapter und Innenraum-SKUs auf Lager. Verfügbarkeit wird am selben Tag bestätigt.",
  sh3_t:"Wohin wir versenden",
  sh3_d:"EU, USA, Naher Osten, Südostasien, Südamerika. Nicht in alle Regionen. Fragen Sie im Zweifelsfall.",
  sh4_t:"Zolldokumente enthalten",
  sh4_d:"Handelsrechnung, Packliste, Ursprungszeugnis, CE/RoHS-Prüfberichte. Originale werden mitgeliefert.",
};

T.pt = {
    nav_cgs: "Drivers CGS", nav_all: "Todos os produtos",
  inq_consent:"Concordo com a política de privacidade e consinto em ser contactado sobre este pedido. *", f_privacy:"Política de privacidade", inq_consent_needed:"Assinale a caixa de consentimento antes de enviar.", inq_fallback:"Canal de envio indisponível. A mensagem foi copiada: envie por WhatsApp ou cole num e-mail.",
  n_h:"Início",
  n_a:"Sobre",
  n_p:"Produtos",
  n_s:"Especificações",
  n_w:"Por que nós",
  n_b:"Notícias",
  n_f:"FAQ",
  n_c:"Contato",
  h_badge:"Fábrica em Zhongshan desde 2008",
  h_title:"Fontes LED, feitas na China",
  h_sub:"Adaptadores 5-200W, interno 50-400W, IP67 10-400W, IP65 100-600W. Preço de fábrica. CE / RoHS em todos. UL sob pedido.",
  h_btn_p:"Ver produtos",
  h_btn_q:"Pedir orçamento",
  s_y:"18",
  s_y_l:"anos no mercado",
  s_c:"42",
  s_c_l:"países exportados",
  s_m:"68",
  s_m_l:"modelos em produção",
  h_img_cap:"Fontes de alimentação LED CHUGAO, fabricadas em Zhongshan, China",
  t_ce:"CE",
  t_ul:"UL sob pedido",
  t_rohs:"RoHS",
  t_iso:"ISO 9001",t_bis:"BIS (Índia)",
  t_moq:"MOQ 50 peças",
  t_ship:"FOB Shenzhen / Zhongshan",
  a_title:"Sobre a CHUGAO",
  a_p1:"Zhongshan Chugao Electronic Technology Co., Ltd. Fabricamos fontes LED em uma fábrica de 6.000m2 em Guzhen, Zhongshan. 38 pessoas na produção, 8 em vendas.",
  a_p2:"Quatro linhas: adaptadores, drivers internos, IP67 à prova d'água, IP65 anti-chuva. Vendas em 42 países. Maioria para distribuidores de iluminação e fabricantes de letreiros na UE, EUA e Oriente Médio.",
  a_p3:"Cada unidade roda 48 horas de burn-in antes do envio. Unidades ruins não saem. Fazemos OEM e ODM.",
  f_fac:"Fábrica",
  f_fac_d:"6.000m2, Guzhen, Zhongshan",
  f_qc:"QC",
  f_qc_d:"48h burn-in em cada unidade",
  f_log:"Prazo",
  f_log_d:"Estoque: 3-7 dias. OEM: 25-30 dias.",
  f_sup:"Vendas",
  f_sup_d:"8 pessoas, 6 idiomas, resposta em 1 hora",
  p_title:"Produtos",
  p_sub:"Quatro linhas. Mesma fábrica. Mesmo QC.",
  p1_n:"Adaptadores",
  p1_d:"5W-200W. AC 100-240V entrada, DC 12/24/36/48V saída. Para fitas e módulos LED. Parede e mesa.",
  p2_n:"Drivers internos",
  p2_d:"50W-400W. PFC integrado. Sem ventoinha. Para plafons e painéis.",
  p3_n:"À prova d'água (IP67)",
  p3_d:"10W-400W. Encapsulamento silicone. Teste névoa salina. Para fitas externas, fontes, marinha.",
  p4_n:"Anti-chuva (IP65)",
  p4_d:"100W-600W. Carcaça metálica, ventilação em tela. Para letreiros, outdoors, semi-externo.",
  p_cta:"Consultar",
  sp_title:"Especificações",
  sp_sub:"Números, não adjetivos.",
  sp_h1:"Linha",
  sp_h2:"Potência",
  sp_h3:"Entrada",
  sp_h4:"Saída",
  sp_h5:"IP",
  sp_h6:"Eficiência",
  sp_h7:"Garantia",
  sp_r1_n:"Adaptadores",
  sp_r2_n:"Interno",
  sp_r3_n:"IP67",
  sp_r4_n:"IP65",
  sp_cta:"Pedir ficha técnica",
  w_title:"Por que CHUGAO",
  w_sub:"Razões simples. Sem linguagem de marketing.",
  w1_t:"Preço de fábrica",
  w1_d:"Sem intermediário. Envie a quantidade, enviamos preço em 1 hora.",
  w2_t:"CE / RoHS em cada unidade",
  w2_d:"UL é por modelo, leva 4-6 semanas. Iniciamos a aplicação ao confirmar o pedido.",
  w3_t:"OEM e ODM",
  w3_d:"8 engenheiros. Drivers custom para clientes na Alemanha, Brasil e Arábia Saudita. Mínimo 500 peças para tooling.",
  w4_t:"Estoque envia rápido",
  w4_d:"Maioria em estoque. Enviamos na mesma semana do pagamento. OEM: 25-30 dias.",
  w5_t:"Não terceirizamos",
  w5_d:"Cada unidade feita em nossa fábrica de Zhongshan. Sabemos quem montou.",
  w6_t:"8 vendas, 6 idiomas",
  w6_d:"Inglês, espanhol, francês, russo, árabe, chinês. Respondemos em 1 hora no horário comercial chinês (GMT+8).",
  b_title:"Notas de campo",
  b_sub:"O que vemos na linha e no campo.",
  b1_t:"Escolha a fonte LED em 3 passos",
  b1_d:"Potência. IP. Tensão de entrada. Essa é a lista curta.",
  b2_t:"IP20 vs IP65 vs IP67 vs IP68",
  b2_d:"O que os números significam e onde cada um falha.",
  b3_t:"Mercado LED 2026: o que vemos",
  b3_d:"Notas do chão de fábrica, não relatórios de analistas.",
  sp_h8:"Vida útil",sp_h9:"Proteção",sp_h10:"Dimmer",sp_h11:"Temp.",
  fbl_t:"Exportado para 42 países",
  b4_t:"Certificação BIS para drivers LED: guia de importação Índia",
  b4_d:"O que o BIS significa para seu pedido, prazo e custo ao enviar para a Índia.",
  b5_t:"Vida útil do driver LED: MTBF, L70 e vida real",
  b5_d:"50.000 horas não significam o que você pensa. Calor, carga e ambiente explicados.",
  b6_t:"IP67 vs IP65: qual driver LED impermeável precisa",b6_d:"O que cada grau IP realmente protege, onde cada um falha e como escolher a fonte LED impermeável certa para a sua instalação, custo e calor.",b7_t:"12V ou 24V: como escolher a fonte LED",b7_d:"Queda de tensão, comprimento máximo de cabo por bitola e a regra simples para escolher entre 12V e 24V em fitas LED.",b8_t:"Como dimensionar uma fonte LED: watts e margem",b8_d:"Some a carga real, aplique a margem de 20%, considere a corrente de partida e a temperatura: exemplos práticos.",
  faq_title:"FAQ",
  faq_sub:"Respostas reais do departamento de vendas.",
  faq1_q:"Qual é o pedido mínimo?",
  faq1_a:"50 peças por modelo em estoque. 500 peças para OEM. Não aceitamos pedido de 1 peça.",
  faq2_q:"Quais certificações vocês têm?",
  faq2_a:"CE e RoHS em cada modelo. UL é por modelo e tem custo extra. Enviamos os PDFs antes do seu pedido. A certificação BIS para o mercado da Índia está disponível sob pedido.",
  faq3_q:"Qual é a garantia?",
  faq3_a:"3 anos em estoque. Garantia OEM está no contrato. Não cobre raios, danos por água ou fiação errada.",
  faq4_q:"Vocês fazem OEM?",
  faq4_a:"Sim. Mínimo 500 peças. Envie a ficha técnica. Cobramos tooling no primeiro pedido, grátis em pedidos repetidos acima de 2.000 peças.",
  faq5_q:"Condições de pagamento?",
  faq5_a:"Novos clientes: 30% T/T antecipado, 70% antes do envio. Após 3 pedidos podemos falar de L/C. Não aceitamos cartão para pedidos grandes.",
  faq6_q:"Qual é o prazo?",
  faq6_a:"Estoque: 3-7 dias. OEM: 25-30 dias. Amostra: 5 dias, cobrada + frete, reembolsada em pedido grande.",
  cta_title:"Enviar pedido de orçamento",
  cta_sub:"Envie specs, quantidade, porto de destino. Respondemos em 1 hora.",
  cta_btn_c:"Enviar consulta",
  cta_btn_w:"WhatsApp",
  cta_btn_e:"Envie um e-mail",
  inq_title:"Formulário de consulta",
  inq_sub:"7 campos. Respondemos em 1 hora durante o horário comercial GMT+8 (seg-sáb 8:00-18:00).",
  inq_ok:"Enviado. Respondemos em 1 hora no horário comercial.",
  inq_name:"Seu nome *",
  inq_email:"E-mail *",
  inq_phone:"Telefone / WhatsApp",
  inq_company:"Empresa",
  inq_product:"Produto *",
  inq_sel:"Escolha uma linha",
  inq_opt1:"Adaptadores (5W-200W)",
  inq_opt2:"Drivers internos (50W-400W)",
  inq_opt3:"IP67 à prova d'água (10W-400W)",
  inq_opt4:"IP65 anti-chuva (100W-600W)",
  inq_opt5:"OEM personalizado",
  inq_qty:"Quantidade (ex. 500 peças)",
  inq_msg:"Specs, preço-alvo, data de entrega *",
  inq_submit:"Enviar",
  inq_emailto:"Enviado para",
  inq_via:"— respondemos em 1 hora.",
  inq_copy:"Sem app de e-mail? Clique para copiar.",
  inq_note:"Não compartilhamos seus dados. Apenas para o orçamento.",
  inq_why:"O que você recebe",
  inq_w1:"Preço em 1 hora",
  inq_w2:"PDF de especificações",
  inq_w3:"Prazo para sua quantidade",
  inq_w4:"Custo da amostra (reembolsável em volume)",
  inq_w5:"Opções de envio ao seu porto",
  inq_fast:"Mais rápido que e-mail?",
  inq_fast_d:"Escreva no WhatsApp.",
  inq_wa:"WhatsApp",
  co_title:"Contato",
  co_addr_t:"Endereço",
  co_phone_t:"Telefone",
  co_wa_t:"WhatsApp",
  co_wa_a:"Escreva",
  co_email_t:"E-mail",
  co_hours_t:"Horário",
  co_hours_d:"Seg-Sáb 8:00-18:00 (GMT+8). Fora do horário: deixe mensagem, respondemos na manhã seguinte.",
  f_desc:"CHUGAO fabrica fontes LED em Zhongshan, China. Direto da fábrica.",
  f_prod:"Produtos",
  f_p1:"Adaptadores",
  f_p2:"Drivers internos",
  f_p3:"IP67",
  f_p4:"IP65",
  f_comp:"Empresa",
  f_c1:"Sobre",
  f_c2:"Por que",
  f_c3:"Notícias",
  f_c4:"FAQ",
  f_supp:"Suporte",
  f_s1:"Contato",
  f_s2:"E-mail",
  f_s3:"WhatsApp",
  f_s4:"Solicitar fichas técnicas",
  f_slogan:"Fabricante completo de fontes LED de toda a série",

  sh_title:"Envio e logística",
  sh_sub:"Para onde enviamos e o que esperar.",
  sh1_t:"FOB Shenzhen / Zhongshan",
  sh1_d:"Duas opções de porto. Caixas de exportação, 20-25 kg por caixa. Paletes sob pedido.",
  sh2_t:"Estoque enviado em 3-7 dias",
  sh2_d:"Maioria dos adaptadores e internos em estoque. Confirmamos disponibilidade no mesmo dia.",
  sh3_t:"Para onde enviamos",
  sh3_d:"UE, EUA, Oriente Médio, Sudeste Asiático, América do Sul. Não enviamos para algumas regiões. Pergunte se tiver dúvida.",
  sh4_t:"Documentos alfandegários incluídos",
  sh4_d:"Fatura comercial, lista de embalagem, certificado de origem, relatórios CE/RoHS. Originais vão com a carga.",
};

T.ru = {
    nav_cgs: "Драйверы CGS", nav_all: "Все продукты",
  inq_consent:"Я согласен с политикой конфиденциальности и даю согласие на связь по этому запросу. *", f_privacy:"Политика конфиденциальности", inq_consent_needed:"Перед отправкой отметьте поле согласия.", inq_fallback:"Канал отправки недоступен. Сообщение скопировано — отправьте через WhatsApp или вставьте в письмо.",
  n_h:"Главная",
  n_a:"О нас",
  n_p:"Продукция",
  n_s:"Характеристики",
  n_w:"Почему мы",
  n_b:"Новости",
  n_f:"Вопросы",
  n_c:"Контакты",
  h_badge:"Фабрика в Чжуншань с 2008",
  h_title:"LED-источники питания, сделано в Китае",
  h_sub:"Адаптеры 5-200 Вт, внутренние 50-400 Вт, IP67 10-400 Вт, IP65 100-600 Вт. Заводская цена. CE / RoHS на все. UL по запросу.",
  h_btn_p:"Смотреть продукцию",
  h_btn_q:"Запросить цену",
  s_y:"18",
  s_y_l:"лет в бизнесе",
  s_c:"42",
  s_c_l:"стран экспорта",
  s_m:"68",
  s_m_l:"активных SKU",
  h_img_cap:"LED-источники питания CHUGAO, произведено в Чжуншане, Китай",
  t_ce:"CE",
  t_ul:"UL по запросу",
  t_rohs:"RoHS",
  t_iso:"ISO 9001",t_bis:"BIS (Индия)",
  t_moq:"MOQ 50 шт",
  t_ship:"FOB Шэньчжэнь / Чжуншань",
  a_title:"О CHUGAO",
  a_p1:"Zhongshan Chugao Electronic Technology Co., Ltd. Производим LED-источники питания на фабрике 6 000 м² в Гучжэнь, Чжуншань. 38 в цеху, 8 в продажах.",
  a_p2:"Четыре линейки: адаптеры, внутренние, IP67 влагозащита, IP65 дождезащита. Продажи в 42 страны. В основном дистрибьюторы света и производители вывесок в ЕС, США, на Ближнем Востоке.",
  a_p3:"Каждый блок проходит 48 часов прожига перед отгрузкой. Бракованные не уходят. Делаем OEM и ODM.",
  f_fac:"Фабрика",
  f_fac_d:"6 000 м², Гучжэнь, Чжуншань",
  f_qc:"ОТК",
  f_qc_d:"48 ч прожига на каждом блоке",
  f_log:"Срок",
  f_log_d:"Склад: 3-7 дней. OEM: 25-30 дней.",
  f_sup:"Продажи",
  f_sup_d:"8 человек, 6 языков, ответ за 1 час",
  p_title:"Продукция",
  p_sub:"Четыре линейки. Одна фабрика. Один ОТК.",
  p1_n:"Адаптеры",
  p1_d:"5-200 Вт. AC 100-240 В вход, DC 12/24/36/48 В выход. Для LED-лент и модулей. Настенные и настольные.",
  p2_n:"Внутренние драйверы",
  p2_d:"50-400 Вт. Встроенный PFC. Без вентилятора. Для потолочных и панельных светильников.",
  p3_n:"Влагозащита (IP67)",
  p3_d:"10-400 Вт. Герметизация силиконом. Испытание соляным туманом. Для наружных лент, фонтанов, морского.",
  p4_n:"Дождезащита (IP65)",
  p4_d:"100-600 Вт. Металлический корпус, сетчатые вентиляционные отверстия. Для вывесок, билбордов, полу-наружного.",
  p_cta:"Запросить",
  sp_title:"Характеристики",
  sp_sub:"Цифры, а не прилагательные.",
  sp_h1:"Линейка",
  sp_h2:"Мощность",
  sp_h3:"Вход",
  sp_h4:"Выход",
  sp_h5:"IP",
  sp_h6:"КПД",
  sp_h7:"Гарантия",
  sp_r1_n:"Адаптеры",
  sp_r2_n:"Внутренние",
  sp_r3_n:"IP67",
  sp_r4_n:"IP65",
  sp_cta:"Запросить полный даташит",
  w_title:"Почему CHUGAO",
  w_sub:"Простые причины. Без маркетинга.",
  w1_t:"Заводская цена",
  w1_d:"Без посредников. Отправьте количество, отправим цену за 1 час.",
  w2_t:"CE / RoHS на каждом блоке",
  w2_d:"UL — на каждую модель, 4-6 недель. Запускаем заявку после подтверждения заказа.",
  w3_t:"OEM и ODM",
  w3_d:"8 инженеров. Делали драйверы на заказ для клиентов в Германии, Бразилии, Саудовской Аравии. Мин. 500 шт. для оснастки.",
  w4_t:"Склад — быстрая отгрузка",
  w4_d:"Большинство — склад. Отгрузка в ту же неделю после оплаты. OEM: 25-30 дней.",
  w5_t:"Не отдаём на аутсорс",
  w5_d:"Каждый блок сделан на нашей фабрике в Чжуншань. Знаем, кто собирал.",
  w6_t:"8 продаж, 6 языков",
  w6_d:"Английский, испанский, французский, русский, арабский, китайский. Отвечаем за 1 час в рабочее время КНР (GMT+8).",
  b_title:"Заметки с производства",
  b_sub:"Что видим в цеху и в поле.",
  b1_t:"Выбрать LED-источник за 3 шага",
  b1_d:"Мощность. IP. Входное напряжение. Это короткий список.",
  b2_t:"IP20 vs IP65 vs IP67 vs IP68",
  b2_d:"Что значат цифры и где каждая подводит.",
  b3_t:"Рынок LED 2026: что мы видим",
  b3_d:"Заметки из цеха, а не отчёты аналитиков.",
  sp_h8:"Срок службы",sp_h9:"Защита",sp_h10:"Диммирование",sp_h11:"Темп.",
  fbl_t:"Поставки в 42 страны",
  b4_t:"Сертификация BIS для драйверов LED: руководство по импорту в Индию",
  b4_d:"Что означает BIS для вашего заказа, сроков и стоимости при отправке в Индию.",
  b5_t:"Срок службы драйвера LED: MTBF, L70 и реальный срок службы",
  b5_d:"50 000 часов означают не то, что вы думаете. Тепло, нагрузка и окружающая среда.",
  b6_t:"IP67 против IP65: какой драйвер LED выбрать",b6_d:"Что реально защищает каждая степень IP, где каждый вариант подводит и как выбрать влагозащищённый блок питания LED для вашего объекта.",b7_t:"12 В или 24 В: как выбрать блок питания LED",b7_d:"Падение напряжения, максимальная длина кабеля по сечению и простое правило выбора между 12 В и 24 В для LED-лент.",b8_t:"Как рассчитать блок питания LED: ватты и запас",b8_d:"Суммируйте реальную нагрузку, добавьте запас 20%, учтите пусковой ток и температуру: практические примеры расчёта.",
  faq_title:"Вопросы",
  faq_sub:"Реальные ответы отдела продаж.",
  faq1_q:"Какой минимальный заказ?",
  faq1_a:"50 шт. на модель со склада. 500 шт. для OEM. Заказы на 1 штуку не принимаем.",
  faq2_q:"Какие сертификаты есть?",
  faq2_a:"CE и RoHS на каждую модель. UL — на каждую модель, за доплату. PDF сертификатов отправляем до заказа. Сертификация BIS для индийского рынка доступна по запросу.",
  faq3_q:"Какая гарантия?",
  faq3_a:"3 года на склад. OEM-гарантия в договоре. Не покрывает молнии, воду, неправильный монтаж.",
  faq4_q:"Делаете OEM?",
  faq4_a:"Да. Мин. 500 шт. Пришлите ТЗ. Оснастка платная на первом заказе, бесплатно на повторных от 2 000 шт.",
  faq5_q:"Условия оплаты?",
  faq5_a:"Новые клиенты: 30% T/T аванс, 70% перед отгрузкой. После 3 заказов можно обсудить L/C. Карты на крупные заказы не принимаем.",
  faq6_q:"Какой срок?",
  faq6_a:"Склад: 3-7 дней. OEM: 25-30 дней. Образец: 5 дней, оплата + доставка, возврат при крупном заказе.",
  cta_title:"Отправить запрос",
  cta_sub:"Пришлите ТЗ, количество, порт назначения. Ответим за 1 час.",
  cta_btn_c:"Отправить запрос",
  cta_btn_w:"WhatsApp",
  cta_btn_e:"Напишите нам",
  inq_title:"Форма запроса",
  inq_sub:"7 полей. Ответ в течение 1 часа в рабочее время GMT+8 (пн-сб 8:00-18:00).",
  inq_ok:"Отправлено. Ответим за 1 час в рабочее время.",
  inq_name:"Ваше имя *",
  inq_email:"Email *",
  inq_phone:"Телефон / WhatsApp",
  inq_company:"Компания",
  inq_product:"Продукт *",
  inq_sel:"Выберите линейку",
  inq_opt1:"Адаптеры (5-200 Вт)",
  inq_opt2:"Внутренние (50-400 Вт)",
  inq_opt3:"IP67 влагозащита (10-400 Вт)",
  inq_opt4:"IP65 дождезащита (100-600 Вт)",
  inq_opt5:"OEM на заказ",
  inq_qty:"Количество (напр. 500 шт.)",
  inq_msg:"ТЗ, целевая цена, срок *",
  inq_submit:"Отправить",
  inq_emailto:"Отправлено на",
  inq_via:"— отвечаем в течение 1 часа.",
  inq_copy:"Нет почтового клиента? Нажмите чтобы скопировать.",
  inq_note:"Не передаём ваши данные. Только для расчёта.",
  inq_why:"Что получите",
  inq_w1:"Цена за 1 час",
  inq_w2:"PDF даташита",
  inq_w3:"Срок для вашего количества",
  inq_w4:"Стоимость образца (возврат при крупном заказе)",
  inq_w5:"Варианты доставки в ваш порт",
  inq_fast:"Быстрее, чем email?",
  inq_fast_d:"Напишите в WhatsApp.",
  inq_wa:"WhatsApp",
  co_title:"Контакты",
  co_addr_t:"Адрес",
  co_phone_t:"Телефон",
  co_wa_t:"WhatsApp",
  co_wa_a:"Напишите",
  co_email_t:"Email",
  co_hours_t:"Часы работы",
  co_hours_d:"Пн-Сб 8:00-18:00 (GMT+8). Вне часов: оставьте сообщение, ответим утром.",
  f_desc:"CHUGAO производит LED-источники в Чжуншань, Китай. Напрямую с завода.",
  f_prod:"Продукция",
  f_p1:"Адаптеры",
  f_p2:"Внутренние",
  f_p3:"IP67",
  f_p4:"IP65",
  f_comp:"Компания",
  f_c1:"О нас",
  f_c2:"Почему",
  f_c3:"Новости",
  f_c4:"FAQ",
  f_supp:"Поддержка",
  f_s1:"Контакты",
  f_s2:"Email",
  f_s3:"WhatsApp",
  f_s4:"Запросить даташиты",
  f_slogan:"Производитель полного спектра источников питания для светодиодов",

  sh_title:"Доставка и логистика",
  sh_sub:"Куда отправляем и чего ожидать.",
  sh1_t:"FOB Шэньчжэнь / Чжуншань",
  sh1_d:"Два порта. Экспортные коробки, 20-25 кг каждая. Паллеты по запросу.",
  sh2_t:"Склад — 3-7 дней",
  sh2_d:"Большинство адаптеров и внутренних в наличии. Наличие подтверждаем в тот же день.",
  sh3_t:"Куда отправляем",
  sh3_d:"ЕС, США, Ближний Восток, Юго-Восточная Азия, Южная Америка. В некоторые регионы не отправляем. Спрашивайте.",
  sh4_t:"Документы для таможни",
  sh4_d:"Счёт-фактура, упаковочный лист, сертификат происхождения, отчёты CE/RoHS. Оригиналы с грузом.",
};

T.ja = {
    nav_cgs: "CGS ドライバー", nav_all: "すべての製品",
  inq_consent:"プライバシーポリシーに同意し、このお問い合わせに関する連絡に同意します。*", f_privacy:"プライバシーポリシー", inq_consent_needed:"送信前に同意チェックボックスを選択してください。", inq_fallback:"送信チャネルが利用できません。内容をコピーしましたので、WhatsApp で送るかメールに貼り付けてください。",
  n_h:"ホーム",
  n_a:"会社概要",
  n_p:"製品",
  n_s:"仕様",
  n_w:"選ばれる理由",
  n_b:"ニュース",
  n_f:"よくある質問",
  n_c:"お問い合わせ",
  h_badge:"中山に 2008 年から工場",
  h_title:"LED スイッチング電源、中国製",
  h_sub:"アダプター 5-200W、室内 50-400W、IP67 10-400W、IP65 100-600W。工場価格。全品 CE / RoHS。UL はご要望に応じて。",
  h_btn_p:"製品を見る",
  h_btn_q:"見積もりを依頼",
  s_y:"18",
  s_y_l:"業歴",
  s_c:"42",
  s_c_l:"輸出先国",
  s_m:"68",
  s_m_l:"稼働 SKU",
  h_img_cap:"CHUGAO LED電源 — 中国中山製",
  t_ce:"CE",
  t_ul:"UL 要望対応",
  t_rohs:"RoHS",
  t_iso:"ISO 9001",t_bis:"BIS（インド）",
  t_moq:"最小 50 個",
  t_ship:"FOB 深セン / 中山",
  a_title:"CHUGAO について",
  a_p1:"中山楚高電子科技有限公司。中山古鎮の 6,000m² 工場で LED スイッチング電源を製造。生産 38 名、営業 8 名。",
  a_p2:"製品 4 系統: アダプター、室内用、IP67 防水、IP65 防雨。42 か国へ販売。主なお客様は EU・米国・中東の照明販売店・看板メーカー。",
  a_p3:"出荷前に全台 48 時間バーンイン。不良品は工場から出しません。OEM と ODM 対応。",
  f_fac:"工場",
  f_fac_d:"6,000m²、中山古鎮",
  f_qc:"品質管理",
  f_qc_d:"全台 48 時間バーンイン",
  f_log:"リードタイム",
  f_log_d:"在庫: 3-7 日。OEM: 25-30 日。",
  f_sup:"営業",
  f_sup_d:"8 名、6 言語、1 時間以内に返信",
  p_title:"製品",
  p_sub:"4 系統。同じ工場。同じ品質管理。",
  p1_n:"アダプター",
  p1_d:"5W-200W。AC 100-240V 入力、DC 12/24/36/48V 出力。LED ストリップ・モジュール用。壁挿しと据え置き。",
  p2_n:"室内用ドライバー",
  p2_d:"50W-400W。PFC 内蔵。ファンレス。天井灯・パネル灯用。",
  p3_n:"防水 (IP67)",
  p3_d:"10W-400W。シリコン充填密封。塩水噴霧試験済み。屋外ストリップ・噴水・マリン用。",
  p4_n:"防雨 (IP65)",
  p4_d:"100W-600W。金属ケース、メッシュベント。看板・ビルボード・半屋外用。",
  p_cta:"問い合わせ",
  sp_title:"仕様",
  sp_sub:"数字のみ、修飾語なし。",
  sp_h1:"シリーズ",
  sp_h2:"電力",
  sp_h3:"入力",
  sp_h4:"出力",
  sp_h5:"IP",
  sp_h6:"効率",
  sp_h7:"保証",
  sp_r1_n:"アダプター",
  sp_r2_n:"室内",
  sp_r3_n:"IP67",
  sp_r4_n:"IP65",
  sp_cta:"完全データシートを依頼",
  w_title:"なぜ CHUGAO",
  w_sub:"正直な理由のみ。マーケティング語なし。",
  w1_t:"工場価格",
  w1_d:"中間業者なし。数量を送っていただければ、1 時間以内に価格を送信します。",
  w2_t:"全台 CE / RoHS",
  w2_d:"UL は型番ごとに 4-6 週間。注文確定後に申請開始。",
  w3_t:"OEM と ODM",
  w3_d:"エンジニア 8 名。ドイツ・ブラジル・サウジ向けにカスタム品を製作。カスタム治具は最小 500 個。",
  w4_t:"在庫品は即発送",
  w4_d:"大部分は在庫あり。入金した当週に発送。OEM は 25-30 日。",
  w5_t:"外注なし",
  w5_d:"全台中山自社工場生産。誰が作ったか分かります。",
  w6_t:"営業 8 名、6 言語",
  w6_d:"英語、スペイン語、フランス語、ロシア語、アラビア語、中国語。中国営業時間 (GMT+8) 1 時間以内に返信。",
  b_title:"現場ノート",
  b_sub:"現場で見ていること。",
  b1_t:"3 ステップで LED 電源を選ぶ",
  b1_d:"電力。IP。入力電圧。これだけ。",
  b2_t:"IP20 vs IP65 vs IP67 vs IP68",
  b2_d:"数字の意味と、どこで壊れるか。",
  b3_t:"2026 年 LED 市場: 現場から",
  b3_d:"現場からのメモ。アナリスト報告ではありません。",
  sp_h8:"寿命",sp_h9:"保護",sp_h10:"調光",sp_h11:"温度",
  fbl_t:"42カ国に輸出",
  b4_t:"LEDドライバーBIS認定：インド輸入ガイド",
  b4_d:"インドへ発送する際、BISが注文・スケジュール・コストに何を意味するか。",
  b5_t:"LEDドライバーの寿命：MTBF、L70、実際の使用期間",
  b5_d:"50,000時間はあなたが思っている意味ではありません。熱、負荷、環境の解説。",
  b6_t:"IP67 と IP65：どちらの防水 LED ドライバーが必要？",b6_d:"各 IP 等級が本当に守るもの、弱点の出る場所、設置・コスト・熱から正しい防水ドライバーを選ぶ方法。",b7_t:"12V か 24V か：LED ドライバーの電圧の選び方",b7_d:"電圧降下、電線太さごとの最大配線長、LED テープの 12V と 24V を選ぶ簡単なルール。",b8_t:"LED 電源の容量の決め方：ワット数と余裕",b8_d:"実負荷を合算し 20% の余裕を持たせ、突入電流と温度を考慮：実例付き。",
  faq_title:"よくある質問",
  faq_sub:"営業部からの本当の答え。",
  faq1_q:"最小発注数量は?",
  faq1_a:"在庫品は 1 モデル 50 個。カスタム OEM は 500 個。1 個発注は対応不可。",
  faq2_q:"どのような認証がありますか?",
  faq2_a:"全モデル CE と RoHS。UL は型番ごと、別途料金。発注前に証明書 PDF をお送りします。 インド向けの BIS 認証はご要望に応じて対応可能です。",
  faq3_q:"保証は?",
  faq3_a:"在庫品は 3 年。OEM は契約書記載。保証対象外: 雷、水没、誤配線。",
  faq4_q:"OEM は対応していますか?",
  faq4_a:"対応します。最小 500 個。仕様書をお送りください。初回は治具費、再注文 2,000 個以上で治具費無料。",
  faq5_q:"支払い条件は?",
  faq5_a:"新規: T/T 30% 前払い、70% 出荷前。3 回取引後 L/C 要談可。大口注文はクレジットカード不可。",
  faq6_q:"リードタイムは?",
  faq6_a:"在庫: 3-7 日。OEM: 25-30 日。サンプル: 5 日、代金 + 送料、大口注文で返金。",
  cta_title:"見積もり依頼を送信",
  cta_sub:"仕様、数量、仕向港をお送りください。1 時間以内に返信。",
  cta_btn_c:"問い合わせを送信",
  cta_btn_w:"WhatsApp",
  cta_btn_e:"メールする",
  inq_title:"問い合わせフォーム",
  inq_sub:"7 項目。GMT+8 営業時間（月〜土 8:00-18:00）内に 1 時間で返信します。",
  inq_ok:"送信しました。営業時間内に 1 時間以内に返信します。",
  inq_name:"お名前 *",
  inq_email:"メール *",
  inq_phone:"電話 / WhatsApp",
  inq_company:"会社名",
  inq_product:"製品 *",
  inq_sel:"シリーズを選択",
  inq_opt1:"アダプター (5W-200W)",
  inq_opt2:"室内用 (50W-400W)",
  inq_opt3:"IP67 防水 (10W-400W)",
  inq_opt4:"IP65 防雨 (100W-600W)",
  inq_opt5:"カスタム OEM",
  inq_qty:"数量 (例:500 個)",
  inq_msg:"仕様、目標価格、希望納期 *",
  inq_submit:"送信",
  inq_emailto:"送信先",
  inq_via:"— 1時間以内に返信します。",
  inq_copy:"メールアプリなし?クリックでコピー。",
  inq_note:"情報は第三者と共有しません。見積もり目的のみ。",
  inq_why:"返信内容",
  inq_w1:"1 時間以内に価格",
  inq_w2:"仕様書 PDF",
  inq_w3:"数量別の納期",
  inq_w4:"サンプル代金 (大口で返金)",
  inq_w5:"港までの輸送オプション",
  inq_fast:"メールより速い?",
  inq_fast_d:"WhatsApp で直接ご連絡ください。",
  inq_wa:"WhatsApp",
  co_title:"お問い合わせ",
  co_addr_t:"住所",
  co_phone_t:"電話",
  co_wa_t:"WhatsApp",
  co_wa_a:"メッセージ",
  co_email_t:"メール",
  co_hours_t:"営業時間",
  co_hours_d:"月-土 8:00-18:00 (GMT+8)。時間外: メッセージを残してください、翌朝返信。",
  f_desc:"CHUGAO は中国中山で LED 電源を製造。工場直売。",
  f_prod:"製品",
  f_p1:"アダプター",
  f_p2:"室内用",
  f_p3:"IP67",
  f_p4:"IP65",
  f_comp:"会社",
  f_c1:"概要",
  f_c2:"なぜ",
  f_c3:"ニュース",
  f_c4:"FAQ",
  f_supp:"サポート",
  f_s1:"お問い合わせ",
  f_s2:"メール",
  f_s3:"WhatsApp",
  f_s4:"データシートを依頼",
  f_slogan:"全シリーズLED電源のワンストップメーカー",

  sh_title:"物流・お届け",
  sh_sub:"お届け先と、お届けまでの流れ。",
  sh1_t:"深セン/中山港 FOB",
  sh1_d:"港は 2 港から選べます。輸出段ボール梱包、1 箱 20-25kg。パレットは事前依頼で。",
  sh2_t:"在庫品は 3-7 日で発送",
  sh2_d:"アダプター・室内用は多くが在庫あり。在庫確認は当日回答。",
  sh3_t:"お届け可能地域",
  sh3_d:"EU、米国、中東、東南アジア、南米。一部地域は不可。不明時はお問い合わせください。",
  sh4_t:"通関書類同封",
  sh4_d:"商業送り状、梱包リスト、原産地証明書、CE/RoHS 試験成績書。原本を同送します。",
};

T.ko = {
    nav_cgs: "CGS 드라이버", nav_all: "모든 제품",
  inq_consent:"개인정보 처리방침에 동의하며 본 문의 관련 연락에 동의합니다. *", f_privacy:"개인정보 처리방침", inq_consent_needed:"보내기 전에 동의 확인란을 선택해 주세요.", inq_fallback:"전송 채널을 사용할 수 없습니다. 내용이 복사되었습니다. WhatsApp으로 보내거나 이메일에 붙여넣어 주세요.",
  n_h:"홈",
  n_a:"회사 소개",
  n_p:"제품",
  n_s:"사양",
  n_w:"왜 우리인가",
  n_b:"뉴스",
  n_f:"자주 묻는 질문",
  n_c:"문의",
  h_badge:"중산 공장 2008 년 개업",
  h_title:"LED 스위칭 전원 공급 장치, 중국산",
  h_sub:"어댑터 5-200W, 실내 50-400W, IP67 10-400W, IP65 100-600W. 공장 가격. 전 제품 CE / RoHS. UL 요청 시.",
  h_btn_p:"제품 보기",
  h_btn_q:"견적 요청",
  s_y:"18",
  s_y_l:"업력",
  s_c:"42",
  s_c_l:"수출국",
  s_m:"68",
  s_m_l:"운영 SKU",
  h_img_cap:"CHUGAO LED 전원공급장치 — 중국 중산 제조",
  t_ce:"CE",
  t_ul:"UL 요청 시",
  t_rohs:"RoHS",
  t_iso:"ISO 9001",t_bis:"BIS (인도)",
  t_moq:"최소 50 개",
  t_ship:"FOB 선전 / 중산",
  a_title:"CHUGAO 소개",
  a_p1:"중산 추가오 일렉트로닉 테크널러지. 중산 구전 6,000m² 공장에서 LED 스위칭 전원 공급 장치 생산. 생산직 38 명, 영업 8 명.",
  a_p2:"제품 4 종: 어댑터, 실내, IP67 방수, IP65 방우. 42 개국 판매. 대부분 EU, 미국, 중동의 조명 유통업자 및 간판 제조업체.",
  a_p3:"출하 전 전 제품 48 시간 번인 테스트. 불량품은 공장에서 나가지 않습니다. OEM 및 ODM 가능.",
  f_fac:"공장",
  f_fac_d:"6,000m², 구전, 중산",
  f_qc:"품질 관리",
  f_qc_d:"전 제품 48 시간 번인",
  f_log:"리드 타임",
  f_log_d:"재고: 3-7 일. OEM: 25-30 일.",
  f_sup:"영업",
  f_sup_d:"8 명, 6 개 언어, 1 시간 내 답변",
  p_title:"제품",
  p_sub:"4 종. 같은 공장. 같은 품질 관리.",
  p1_n:"어댑터",
  p1_d:"5W-200W. AC 100-240V 입력, DC 12/24/36/48V 출력. LED 스트립 및 모듈용. 벽부착 및 데스크톱.",
  p2_n:"실내 드라이버",
  p2_d:"50W-400W. PFC 내장. 팬 없음. 천장등 및 패널등용.",
  p3_n:"방수 (IP67)",
  p3_d:"10W-400W. 실리콘 충진 밀봉. 염수 분무 테스트 완료. 실외 스트립, 분수, 해양용.",
  p4_n:"방우 (IP65)",
  p4_d:"100W-600W. 금속 케이스, 메시 통풍구. 간판, 빌보드, 반실외용.",
  p_cta:"문의하기",
  sp_title:"사양",
  sp_sub:"숫자만, 수식어 없이.",
  sp_h1:"라인",
  sp_h2:"출력",
  sp_h3:"입력",
  sp_h4:"출력",
  sp_h5:"IP",
  sp_h6:"효율",
  sp_h7:"보증",
  sp_r1_n:"어댑터",
  sp_r2_n:"실내",
  sp_r3_n:"IP67",
  sp_r4_n:"IP65",
  sp_cta:"전체 데이터시트 요청",
  w_title:"왜 CHUGAO 인가",
  w_sub:"솔직한 이유만. 마케팅 용어 없음.",
  w1_t:"공장 가격",
  w1_d:"중간 도매 없음. 수량을 보내주시면 1 시간 내 가격을 보내드립니다.",
  w2_t:"전 제품 CE / RoHS",
  w2_d:"UL은 모델별로 4-6 주 소요. 주문 확정 시 신청 시작.",
  w3_t:"OEM 및 ODM",
  w3_d:"엔지니어 8 명. 독일, 브라질, 사우디 고객을 위한 맞춤 드라이버 제작. 금형 최소 500 개.",
  w4_t:"재고는 빠르게 발송",
  w4_d:"대부분 재고 있음. 입금 당주 발송. OEM 25-30 일.",
  w5_t:"외주 없음",
  w5_d:"전 제품 중산 자사 공장 생산. 누가 만들었는지 압니다.",
  w6_t:"영업 8 명, 6 개 언어",
  w6_d:"영어, 스페인어, 프랑스어, 러시아어, 아랍어, 중국어. 중국 영업 시간 (GMT+8) 내 1 시간 답변.",
  b_title:"현장 노트",
  b_sub:"현장에서 본 것들.",
  b1_t:"3 단계로 LED 전원 공급 장치 선택",
  b1_d:"출력. IP. 입력 전압. 이것만.",
  b2_t:"IP20 vs IP65 vs IP67 vs IP68",
  b2_d:"숫자의 의미와 어디서 고장 나는지.",
  b3_t:"2026 LED 시장: 우리가 보는 것",
  b3_d:"공장 현장 메모. 애널리스트 보고가 아님.",
  sp_h8:"수명",sp_h9:"보호",sp_h10:"디밍",sp_h11:"온도",
  fbl_t:"42개국 수출",
  b4_t:"LED 드라이버 BIS 인증: 인도 수입 가이드",
  b4_d:"인도로 배송 시 BIS가 주문, 일정 및 비용에 미치는 영향.",
  b5_t:"LED 드라이버 수명: MTBF, L70 및 실제 사용 수명",
  b5_d:"50,000시간이 생각하는 것과 다릅니다. 열, 부하, 환경 설명.",
  b6_t:"IP67 vs IP65: 어떤 방수 LED 구동기가 필요한가요?",b6_d:"각 IP 등급이 실제로 보호하는 것, 취약점, 설치·비용·발열에 맞는 방수 구동기 선택법.",b7_t:"12V 또는 24V: LED 구동기 전압 선택법",b7_d:"전압 강하, 굵기에 따른 최대 케이블 길이, LED 스트립 12V/24V 선택 규칙.",b8_t:"LED 전원 용량 정하기: 와트와 여유",b8_d:"실제 부하를 합산하고 20% 여유를 더하며 돌입전류와 온도를 고려: 실제 예시.",
  faq_title:"자주 묻는 질문",
  faq_sub:"영업부의 진짜 답변.",
  faq1_q:"최소 주문 수량은?",
  faq1_a:"재고 1 모델 50 개. 맞춤 OEM 500 개. 1 개 주문은 받지 않습니다.",
  faq2_q:"어떤 인증이 있나요?",
  faq2_a:"전 모델 CE 및 RoHS. UL은 모델별 추가 비용. 주문 전 인증서 PDF 발송. 인도 시장용 BIS 인증은 요청 시 이용 가능합니다.",
  faq3_q:"보증은?",
  faq3_a:"재고 3 년. OEM 보증은 계약서 명시. 보증 제외: 번개, 수해, 잘못된 배선.",
  faq4_q:"OEM 가능합니까?",
  faq4_a:"합니다. 최소 500 개. 사양서 보내주세요. 첫 주문 금형비 유료, 재주문 2,000 개 이상 무료.",
  faq5_q:"결제 조건은?",
  faq5_a:"신규: T/T 30% 선불, 70% 출하 전. 3 회 거래 후 L/C 가능. 대량 주문 신용카드 불가.",
  faq6_q:"리드 타임은?",
  faq6_a:"재고: 3-7 일. OEM: 25-30 일. 샘플: 5 일, 비용 + 배송비, 대량 주문 시 환불.",
  cta_title:"견적 요청 보내기",
  cta_sub:"사양, 수량, 목적항 보내주세요. 1 시간 내 답변.",
  cta_btn_c:"문의 보내기",
  cta_btn_w:"WhatsApp",
  cta_btn_e:"이메일 보내기",
  inq_title:"문의 양식",
  inq_sub:"7개 항목. GMT+8 영업시간(월~토 8:00-18:00) 내 1시간 이내 회신합니다.",
  inq_ok:"보냈습니다. 영업 시간 내 1 시간 안에 답변드립니다.",
  inq_name:"이름 *",
  inq_email:"이메일 *",
  inq_phone:"전화 / WhatsApp",
  inq_company:"회사",
  inq_product:"제품 *",
  inq_sel:"라인 선택",
  inq_opt1:"어댑터 (5W-200W)",
  inq_opt2:"실내 (50W-400W)",
  inq_opt3:"IP67 방수 (10W-400W)",
  inq_opt4:"IP65 방우 (100W-600W)",
  inq_opt5:"맞춤 OEM",
  inq_qty:"수량 (예: 500 개)",
  inq_msg:"사양, 목표 가격, 납기 *",
  inq_submit:"보내기",
  inq_emailto:"보낼 곳",
  inq_via:"— 1시간 이내에 답변드립니다.",
  inq_copy:"이메일 앱 없음? 클릭하여 복사.",
  inq_note:"정보를 공유하지 않습니다. 견적 목적만.",
  inq_why:"받는 답변",
  inq_w1:"1 시간 내 가격",
  inq_w2:"사양서 PDF",
  inq_w3:"수량별 납기",
  inq_w4:"샘플 비용 (대량 주문 시 환불)",
  inq_w5:"항구까지 운송 옵션",
  inq_fast:"이메일보다 빠름?",
  inq_fast_d:"WhatsApp 으로 직접 연락주세요.",
  inq_wa:"WhatsApp",
  co_title:"문의",
  co_addr_t:"주소",
  co_phone_t:"전화",
  co_wa_t:"WhatsApp",
  co_wa_a:"메시지",
  co_email_t:"이메일",
  co_hours_t:"영업 시간",
  co_hours_d:"월-토 8:00-18:00 (GMT+8). 영업 시간 외: 메시지 남겨주세요, 다음 아침 답변.",
  f_desc:"CHUGAO 는 중국 중산에서 LED 전원 공급 장치를 제조. 공장 직송.",
  f_prod:"제품",
  f_p1:"어댑터",
  f_p2:"실내",
  f_p3:"IP67",
  f_p4:"IP65",
  f_comp:"회사",
  f_c1:"소개",
  f_c2:"왜",
  f_c3:"뉴스",
  f_c4:"FAQ",
  f_supp:"지원",
  f_s1:"문의",
  f_s2:"이메일",
  f_s3:"WhatsApp",
  f_s4:"데이터시트 요청",
  f_slogan:"전 시리즈 LED 전원 공급 장치 원스톱 제조사",

  sh_title:"배송 및 물류",
  sh_sub:"배송 가능 지역과 절차.",
  sh1_t:"선전/중산 FOB",
  sh1_d:"항구 2 개 선택 가능. 수출 골판지, 1 박스 20-25kg. 팔레트 요청 시.",
  sh2_t:"재고 3-7 일 발송",
  sh2_d:"대부분 어댑터와 실내 제품 재고 있음. 재고 확인은 당일 답변.",
  sh3_t:"배송 가능 지역",
  sh3_d:"EU, 미국, 중동, 동남아시아, 남미. 일부 지역 불가. 불확실 시 문의.",
  sh4_t:"통관 서류 동봉",
  sh4_d:"상업 송장, 포장 명세서, 원산지 증명서, CE/RoHS 시험 성적서. 원본 동봉.",
};

T.ar = {
    nav_cgs: "مشغلات CGS", nav_all: "جميع المنتجات",
  inq_consent:"أوافق على سياسة الخصوصية وأسمح بالتواصل معي بخصوص هذا الاستفسار. *", f_privacy:"سياسة الخصوصية", inq_consent_needed:"يرجى تحديد مربع الموافقة قبل الإرسال.", inq_fallback:"قناة الإرسال غير متاحة. تم نسخ الرسالة، أرسلها عبر WhatsApp أو الصقها في بريد إلكتروني.",
  n_h:"الرئيسية",
  n_a:"من نحن",
  n_p:"المنتجات",
  n_s:"المواصفات",
  n_w:"لماذا نحن",
  n_b:"أخبار",
  n_f:"الأسئلة",
  n_c:"اتصل بنا",
  h_badge:"مصنع في تشونغشان منذ 2008",
  h_title:"إمدادات الطاقة LED، صُنع في الصين",
  h_sub:"محولات 5-200 واط، داخلي 50-400 واط، IP67 10-400 واط، IP65 100-600 واط. سعر المصنع. CE / RoHS للجميع. UL عند الطلب.",
  h_btn_p:"عرض المنتجات",
  h_btn_q:"طلب عرض سعر",
  s_y:"18",
  s_y_l:"سنوات في العمل",
  s_c:"42",
  s_c_l:"دول تم التصدير إليها",
  s_m:"68",
  s_m_l:"منتجات نشطة",
  h_img_cap:"مزودات طاقة LED من CHUGAO — صنعت في Zhongshan، الصين",
  t_ce:"CE",
  t_ul:"UL عند الطلب",
  t_rohs:"RoHS",
  t_iso:"ISO 9001",t_bis:"BIS (الهند)",
  t_moq:"الحد الأدنى 50 قطعة",
  t_ship:"FOB شنتشن / تشونغشان",
  a_title:"عن CHUGAO",
  a_p1:"تشونغشان تشوغاو للإلكترونيات. نصنع إمدادات الطاقة LED في مصنع 6,000 م² في غوزن، تشونغشان. 38 عاملا في الإنتاج، 8 في المبيعات.",
  a_p2:"أربعة خطوط: محولات، داخلي، IP67 مقاوم للماء، IP65 مقاوم للمطر. يباع في 42 دولة. معظم الطلبات من موزعي الإضاءة وصنّاع اللافتات في الاتحاد الأوروبي والولايات المتحدة والشرق الأوسط.",
  a_p3:"كل وحدة تخضع لـ 48 ساعة اختبار تشغيل قبل الشحن. الوحدات المعيبة لا تغادر المصنع. نقوم بـ OEM و ODM.",
  f_fac:"المصنع",
  f_fac_d:"6,000 م²، غوزن، تشونغشان",
  f_qc:"مراقبة الجودة",
  f_qc_d:"48 ساعة تشغيل لكل وحدة",
  f_log:"مدة التسليم",
  f_log_d:"المخزون: 3-7 أيام. OEM: 25-30 يومًا.",
  f_sup:"المبيعات",
  f_sup_d:"8 أشخاص، 6 لغات، رد خلال ساعة",
  p_title:"المنتجات",
  p_sub:"أربعة خطوط. نفس المصنع. نفس مراقبة الجودة.",
  p1_n:"المحولات",
  p1_d:"5-200 واط. دخل AC 100-240 فولت، خرج DC 12/24/36/48 فولت. لشرائط ووحدات LED. حائطي ومكتبي.",
  p2_n:"برامج تشغيل داخلية",
  p2_d:"50-400 واط. PFC مدمج. بدون مروحة. للإضاءة السقفية واللوحية.",
  p3_n:"مقاوم للماء (IP67)",
  p3_d:"10-400 واط. مملوء بسليكون مغلق. اختبار رذاذ ملحي. للشرائط الخارجية والنوافير والبحرية.",
  p4_n:"مقاوم للمطر (IP65)",
  p4_d:"100-600 واط. علبة معدنية، فتحات تهوية شبكية. للافتات واللوحات الإعلانية ونصف الخارجي.",
  p_cta:"استفسار",
  sp_title:"المواصفات",
  sp_sub:"أرقام، لا صفات.",
  sp_h1:"الخط",
  sp_h2:"الطاقة",
  sp_h3:"الدخل",
  sp_h4:"الخرج",
  sp_h5:"IP",
  sp_h6:"الكفاءة",
  sp_h7:"الضمان",
  sp_r1_n:"المحولات",
  sp_r2_n:"داخلي",
  sp_r3_n:"IP67",
  sp_r4_n:"IP65",
  sp_cta:"طلب ورقة البيانات الكاملة",
  w_title:"لماذا CHUGAO",
  w_sub:"أسباب واضحة. بدون لغة تسويقية.",
  w1_t:"سعر المصنع",
  w1_d:"لا وسطاء. أرسل الكمية، نرسل السعر خلال ساعة.",
  w2_t:"CE / RoHS لكل وحدة",
  w2_d:"UL لكل طراز ويستغرق 4-6 أسابيع. نبدأ الطلب عند تأكيد الطلب.",
  w3_t:"OEM و ODM",
  w3_d:"8 مهندسين. صنعنا برامج تشغيل مخصصة لعملاء في ألمانيا والبرازيل والسعودية. الحد الأدنى 500 قطعة للقوالب.",
  w4_t:"المخزون يشحن بسرعة",
  w4_d:"معظمها في المخزون. نشحن في نفس أسبوع الدفع. OEM 25-30 يومًا.",
  w5_t:"لا نتعاقد من الباطن",
  w5_d:"كل وحدة تُصنع في مصنعنا في تشونغشان. نعرف من صنعها.",
  w6_t:"8 مبيعات، 6 لغات",
  w6_d:"الإنجليزية والإسبانية والفرنسية والروسية والعربية والصينية. نرد خلال ساعة في ساعات العمل الصينية (GMT+8).",
  b_title:"ملاحظات ميدانية",
  b_sub:"ما نراه في المصنع وفي الميدان.",
  b1_t:"اختر إمداد الطاقة LED في 3 خطوات",
  b1_d:"الطاقة. IP. جهد الدخل. هذه القائمة المختصرة.",
  b2_t:"IP20 مقابل IP65 مقابل IP67 مقابل IP68",
  b2_d:"ماذا تعني الأرقام وأين يفشل كل منها.",
  b3_t:"سوق LED 2026: ما نراه",
  b3_d:"ملاحظات من أرض المصنع، وليست تقارير محللين.",
  sp_h8:"العمر الافتراضي",sp_h9:"الحماية",sp_h10:"التعتيم",sp_h11:"الحرارة",
  fbl_t:"تصدير إلى 42 دولة",
  b4_t:"شهادة BIS لمحركات LED: دليل استيراد الهند",
  b4_d:"ما يعنيه BIS لطلبك والجدول الزمني والتكلفة عند الشحن إلى الهند.",
  b5_t:"عمر محرك LED: MTBF، L70 والعمر الفعلي",
  b5_d:"50,000 ساعة لا تعني ما تعتقد. الحرارة والحمل والبيئة موضحة.",
  b6_t:"IP67 مقابل IP65: أي مشغل LED مقاوم للماء تحتاج؟",b6_d:"ماذا تحمي كل درجة IP فعليًا، وأين يفشل كل منها، وكيف تختار مزوّد طاقة LED مقاومًا للماء يناسب تركيبك وحرارته.",b7_t:"12 فولت أم 24 فولت: كيف تختار مزود طاقة LED",b7_d:"هبوط الجهد، وأقصى طول للكابل حسب المقطع، وقاعدة بسيطة للاختيار بين 12 و24 فولت لشرائط LED.",b8_t:"كيف تختار قدرة مزود طاقة LED: الواط والهامش",b8_d:"اجمع الحمل الحقيقي، وأضف هامش 20%، واحسب تيار البدء والحرارة: أمثلة عملية من المصنع.",
  faq_title:"الأسئلة",
  faq_sub:"إجابات حقيقية من قسم المبيعات.",
  faq1_q:"ما الحد الأدنى للطلب؟",
  faq1_a:"50 قطعة لكل طراز من المخزون. 500 قطعة لـ OEM. لا نقبل طلب قطعة واحدة.",
  faq2_q:"ما الشهادات التي لديكم؟",
  faq2_a:"CE و RoHS لكل طراز. UL لكل طراز بتكلفة إضافية. نرسل شهادات PDF قبل طلبك. شهادة BIS للسوق الهندي متاحة عند الطلب.",
  faq3_q:"ما الضمان؟",
  faq3_a:"3 سنوات على المخزون. ضمان OEM في العقد. لا يغطي البرق أو أضرار المياه أو التمديدات الخاطئة.",
  faq4_q:"هل تقومون بـ OEM؟",
  faq4_a:"نعم. الحد الأدنى 500 قطعة. أرسل ورقة المواصفات. نفرض رسوم القوالب على الطلب الأول، مجانًا للطلبات المتكررة فوق 2,000 قطعة.",
  faq5_q:"شروط الدفع؟",
  faq5_a:"العملاء الجدد: 30% T/T مقدما، 70% قبل الشحن. بعد 3 طلبات يمكن مناقشة L/C. لا نقبل بطاقة الائتمان للطلبات الكبيرة.",
  faq6_q:"مدة التسليم؟",
  faq6_a:"المخزون: 3-7 أيام. OEM: 25-30 يومًا. العينة: 5 أيام، تُحسب + الشحن، تُسترد عند الطلب الكبير.",
  cta_title:"إرسال طلب عرض سعر",
  cta_sub:"أرسل المواصفات والكمية وميناء الوصول. نرد خلال ساعة.",
  cta_btn_c:"إرسال استفسار",
  cta_btn_w:"WhatsApp",
  cta_btn_e:"أرسل بريدًا",
  inq_title:"نموذج الاستفسار",
  inq_sub:"7 حقول. نرد خلال ساعة واحدة خلال ساعات العمل بتوقيت GMT+8 (الاثنين-السبت 8:00-18:00).",
  inq_ok:"أُرسل. نرد خلال ساعة في ساعات العمل.",
  inq_name:"الاسم *",
  inq_email:"البريد *",
  inq_phone:"الهاتف / WhatsApp",
  inq_company:"الشركة",
  inq_product:"المنتج *",
  inq_sel:"اختر خطًا",
  inq_opt1:"المحولات (5-200 واط)",
  inq_opt2:"داخلي (50-400 واط)",
  inq_opt3:"IP67 مقاوم للماء (10-400 واط)",
  inq_opt4:"IP65 مقاوم للمطر (100-600 واط)",
  inq_opt5:"OEM مخصص",
  inq_qty:"الكمية (مثال: 500 قطعة)",
  inq_msg:"المواصفات، السعر المستهدف، تاريخ التسليم *",
  inq_submit:"إرسال",
  inq_emailto:"أُرسل إلى",
  inq_via:"— نرد خلال ساعة واحدة.",
  inq_copy:"لا يوجد تطبيق بريد؟ انقر للنسخ.",
  inq_note:"لا نشارك معلوماتك. تُستخدم فقط للعرض.",
  inq_why:"ما ستحصل عليه",
  inq_w1:"السعر خلال ساعة",
  inq_w2:"ورقة المواصفات PDF",
  inq_w3:"مدة التسليم لطلبك",
  inq_w4:"تكلفة العينة (تُسترد عند الطلب الكبير)",
  inq_w5:"خيارات الشحن إلى مينائك",
  inq_fast:"أسرع من البريد؟",
  inq_fast_d:"راسلنا على WhatsApp مباشرة.",
  inq_wa:"WhatsApp",
  co_title:"اتصل بنا",
  co_addr_t:"العنوان",
  co_phone_t:"الهاتف",
  co_wa_t:"WhatsApp",
  co_wa_a:"راسلنا",
  co_email_t:"البريد",
  co_hours_t:"ساعات العمل",
  co_hours_d:"الإثنين-السبت 8:00-18:00 (GMT+8). خارج الدوام: اترك رسالة، نرد صباح اليوم التالي.",
  f_desc:"CHUGAO تصنع إمدادات الطاقة LED في تشونغشان، الصين. مباشرة من المصنع.",
  f_prod:"المنتجات",
  f_p1:"المحولات",
  f_p2:"داخلي",
  f_p3:"IP67",
  f_p4:"IP65",
  f_comp:"الشركة",
  f_c1:"من نحن",
  f_c2:"لماذا",
  f_c3:"أخبار",
  f_c4:"FAQ",
  f_supp:"الدعم",
  f_s1:"اتصل بنا",
  f_s2:"البريد",
  f_s3:"WhatsApp",
  f_s4:"اطلب أوراق البيانات",
  f_slogan:"شركة تصنيع متكاملة لمصادر طاقة LED بجميع السلاسل",

  sh_title:"الشحن واللوجستيات",
  sh_sub:"إلى أين نشحن وماذا تتوقع.",
  sh1_t:"FOB شنتشن / تشونغشان",
  sh1_d:"خيارا ميناء. كرتون تصدير، 20-25 كجم للكرتون. منصات حسب الطلب.",
  sh2_t:"المخزون يشحن في 3-7 أيام",
  sh2_d:"معظم المحولات والداخلية في المخزون. نؤكد التوفر في نفس اليوم.",
  sh3_t:"إلى أين نشحن",
  sh3_d:"الاتحاد الأوروبي، الولايات المتحدة، الشرق الأوسط، جنوب شرق آسيا، أمريكا الجنوبية. لا نشحن لبعض المناطق. اسأل إذا لم تكن متأكدًا.",
  sh4_t:"وثائق الجمارك مشمولة",
  sh4_d:"فاتورة تجارية، قائمة تعبئة، شهادة منشأ، تقارير اختبار CE/RoHS. الأصول ترسل مع الشحنة.",
};

T.it = {
    nav_cgs: "Driver CGS", nav_all: "Tutti i prodotti",
  inq_consent:"Accetto la privacy policy e acconsento a essere contattato in merito a questa richiesta. *", f_privacy:"Privacy policy", inq_consent_needed:"Seleziona la casella di consenso prima di inviare.", inq_fallback:"Canale di invio non disponibile. Il messaggio è stato copiato: invialo via WhatsApp o incollalo in un'e-mail.",
  n_h:"Home",
  n_a:"Chi siamo",
  n_p:"Prodotti",
  n_s:"Specifiche",
  n_w:"Perché noi",
  n_b:"Notizie",
  n_f:"FAQ",
  n_c:"Contatti",
  h_badge:"Stabilimento a Zhongshan dal 2008",
  h_title:"Alimentatori LED, prodotti in Cina",
  h_sub:"Adattatori 5-200W, interni 50-400W, IP67 10-400W, IP65 100-600W. Prezzo di fabbrica. CE / RoHS su tutti. UL su richiesta.",
  h_btn_p:"Vedi prodotti",
  h_btn_q:"Richiedi preventivo",
  s_y:"18",
  s_y_l:"anni di attività",
  s_c:"42",
  s_c_l:"paesi esportati",
  s_m:"68",
  s_m_l:"SKU attivi",
  h_img_cap:"Alimentatori LED CHUGAO, prodotti a Zhongshan, Cina",
  t_ce:"CE",
  t_ul:"UL su richiesta",
  t_rohs:"RoHS",
  t_iso:"ISO 9001",t_bis:"BIS (India)",
  t_moq:"MOQ 50 pezzi",
  t_ship:"FOB Shenzhen / Zhongshan",
  a_title:"Su CHUGAO",
  a_p1:"Zhongshan Chugao Electronic Technology Co., Ltd. Produciamo alimentatori LED in uno stabilimento di 6.000m2 a Guzhen, Zhongshan. 38 operai, 8 commerciali.",
  a_p2:"Quattro linee: adattatori, driver interni, IP67 impermeabili, IP65 antipioggia. Vendita in 42 paesi. Soprattutto distributori di illuminazione e produttori di insegne in UE, USA, Medio Oriente.",
  a_p3:"Ogni unità fa 48 ore di burn-in prima della spedizione. I pezzi difettosi non escono dalla fabbrica. Facciamo OEM e ODM.",
  f_fac:"Stabilimento",
  f_fac_d:"6.000m2, Guzhen, Zhongshan",
  f_qc:"QC",
  f_qc_d:"48h burn-in su ogni unità",
  f_log:"Tempi",
  f_log_d:"Stock: 3-7 giorni. OEM: 25-30 giorni.",
  f_sup:"Vendite",
  f_sup_d:"8 persone, 6 lingue, risposta in 1 ora",
  p_title:"Prodotti",
  p_sub:"Quattro linee. Stesso stabilimento. Stesso QC.",
  p1_n:"Adattatori",
  p1_d:"5W-200W. AC 100-240V ingresso, DC 12/24/36/48V uscita. Per strisce e moduli LED. Da parete e da tavolo.",
  p2_n:"Driver interni",
  p2_d:"50W-400W. PFC integrato. Senza ventola. Per plafoniere e pannelli.",
  p3_n:"Impermeabile (IP67)",
  p3_d:"10W-400W. Incapsulamento silicone. Test nebbia salina. Per strisce esterne, fontane, marino.",
  p4_n:"Antipioggia (IP65)",
  p4_d:"100W-600W. Cassa metallica, prese d'aria a rete. Per insegne, cartelloni, semi-esterno.",
  p_cta:"Richiedi",
  sp_title:"Specifiche",
  sp_sub:"Numeri, non aggettivi.",
  sp_h1:"Linea",
  sp_h2:"Potenza",
  sp_h3:"Ingresso",
  sp_h4:"Uscita",
  sp_h5:"IP",
  sp_h6:"Efficienza",
  sp_h7:"Garanzia",
  sp_r1_n:"Adattatori",
  sp_r2_n:"Interni",
  sp_r3_n:"IP67",
  sp_r4_n:"IP65",
  sp_cta:"Richiedi scheda tecnica",
  w_title:"Perché CHUGAO",
  w_sub:"Motivi semplici. Niente linguaggio di marketing.",
  w1_t:"Prezzo di fabbrica",
  w1_d:"Niente intermediari. Inviate la quantità, inviamo il prezzo in 1 ora.",
  w2_t:"CE / RoHS su ogni unità",
  w2_d:"UL è per modello, 4-6 settimane. Avviamo la richiesta alla conferma dell'ordine.",
  w3_t:"OEM e ODM",
  w3_d:"8 ingegneri. Driver personalizzati per clienti in Germania, Brasile, Arabia Saudita. Min 500 pezzi per stampi.",
  w4_t:"Stock spedizione veloce",
  w4_d:"La maggior parte in stock. Spedizione la stessa settimana del pagamento. OEM: 25-30 giorni.",
  w5_t:"Niente subappalto",
  w5_d:"Ogni unità è fatta nel nostro stabilimento di Zhongshan. Sappiamo chi l'ha costruita.",
  w6_t:"8 commerciali, 6 lingue",
  w6_d:"Inglese, spagnolo, francese, russo, arabo, cinese. Risposta in 1 ora durante l'orario di lavoro cinese (GMT+8).",
  b_title:"Note di campo",
  b_sub:"Cosa vediamo in officina e sul campo.",
  b1_t:"Scegli l'alimentatore LED in 3 passi",
  b1_d:"Potenza. IP. Tensione di ingresso. Questa è la lista breve.",
  b2_t:"IP20 vs IP65 vs IP67 vs IP68",
  b2_d:"Cosa significano i numeri e dove ognuno si rompe.",
  b3_t:"Mercato LED 2026: cosa vediamo",
  b3_d:"Note dal reparto, non report di analisti.",
  sp_h8:"Durata vita",sp_h9:"Protezione",sp_h10:"Dimmer",sp_h11:"Temp.",
  fbl_t:"Esportato in 42 paesi",
  b4_t:"Certificazione BIS per driver LED: guida importazione India",
  b4_d:"Cosa significa BIS per il tuo ordine, tempi e costi di spedizione verso l'India.",
  b5_t:"Durata vita driver LED: MTBF, L70 e durata reale",
  b5_d:"50.000 ore non significano quello che pensi. Spiegati calore, carico e ambiente.",
  b6_t:"IP67 vs IP65: quale driver LED impermeabile ti serve",b6_d:"Cosa protegge davvero ogni grado IP, dove ciascuno fallisce e come scegliere l'alimentatore LED impermeabile giusto per il tuo impianto e il calore.",b7_t:"12V o 24V: come scegliere l'alimentatore LED",b7_d:"Caduta di tensione, lunghezza massima del cavo per sezione e la regola semplice per scegliere tra 12V e 24V nei LED strip.",b8_t:"Come dimensionare un'alimentazione LED: watt e margine",b8_d:"Somma il carico reale, applica un margine del 20%, considera corrente di spunto e temperatura: esempi pratici.",
  faq_title:"FAQ",
  faq_sub:"Risposte verei dall'ufficio vendite.",
  faq1_q:"Qual è l'ordine minimo?",
  faq1_a:"50 pezzi per modello in stock. 500 pezzi per OEM personalizzato. Non accettiamo ordini da 1 pezzo.",
  faq2_q:"Quali certificazioni avete?",
  faq2_a:"CE e RoHS su ogni modello. UL è per modello, costo extra. Inviamo i PDF dei certificati prima dell'ordine. La certificazione BIS per il mercato indiano è disponibile su richiesta.",
  faq3_q:"Qual è la garanzia?",
  faq3_a:"3 anni sullo stock. Garanzia OEM nel contratto. Non copre fulmini, danni d'acqua, cablaggio errato.",
  faq4_q:"Fate OEM?",
  faq4_a:"Sì. Minimo 500 pezzi. Inviate la scheda tecnica. Stampi a pagamento sul primo ordine, gratuiti sui successivi sopra 2.000 pezzi.",
  faq5_q:"Termini di pagamento?",
  faq5_a:"Nuovi clienti: 30% T/T in acconto, 70% prima della spedizione. Dopo 3 ordini possiamo parlare di L/C. Niente carta di credito per ordini grandi.",
  faq6_q:"Quali sono i tempi?",
  faq6_a:"Stock: 3-7 giorni. OEM: 25-30 giorni. Campione: 5 giorni, fatturato + spedizione, rimborsato sull'ordine grande.",
  cta_title:"Invia richiesta preventivo",
  cta_sub:"Inviate specifiche, quantità, porto di destinazione. Risposta in 1 ora.",
  cta_btn_c:"Invia richiesta",
  cta_btn_w:"WhatsApp",
  cta_btn_e:"Invia email",
  inq_title:"Modulo richiesta",
  inq_sub:"7 campi. Rispondiamo entro 1 ora durante l'orario lavorativo GMT+8 (lun-sab 8:00-18:00).",
  inq_ok:"Inviato. Risposta in 1 ora durante l'orario di lavoro.",
  inq_name:"Il tuo nome *",
  inq_email:"Email *",
  inq_phone:"Telefono / WhatsApp",
  inq_company:"Azienda",
  inq_product:"Prodotto *",
  inq_sel:"Scegli una linea",
  inq_opt1:"Adattatori (5W-200W)",
  inq_opt2:"Driver interni (50W-400W)",
  inq_opt3:"IP67 impermeabile (10W-400W)",
  inq_opt4:"IP65 antipioggia (100W-600W)",
  inq_opt5:"OEM personalizzato",
  inq_qty:"Quantità (es. 500 pezzi)",
  inq_msg:"Specifiche, prezzo target, data di consegna *",
  inq_submit:"Invia",
  inq_emailto:"Inviato a",
  inq_via:"— rispondiamo entro 1 ora.",
  inq_copy:"Niente app email? Clicca per copiare.",
  inq_note:"Non condividiamo i tuoi dati. Solo per il preventivo.",
  inq_why:"Cosa ricevi",
  inq_w1:"Prezzo in 1 ora",
  inq_w2:"Scheda tecnica PDF",
  inq_w3:"Tempi per la tua quantità",
  inq_w4:"Costo campione (rimborso su ordine grande)",
  inq_w5:"Opzioni di spedizione al tuo porto",
  inq_fast:"Più veloce dell'email?",
  inq_fast_d:"Scrivici su WhatsApp.",
  inq_wa:"WhatsApp",
  co_title:"Contatti",
  co_addr_t:"Indirizzo",
  co_phone_t:"Telefono",
  co_wa_t:"WhatsApp",
  co_wa_a:"Scrivici",
  co_email_t:"Email",
  co_hours_t:"Orari",
  co_hours_d:"Lun-Sab 8:00-18:00 (GMT+8). Fuori orario: lascia un messaggio, rispondiamo la mattina dopo.",
  f_desc:"CHUGAO produce alimentatori LED a Zhongshan, Cina. Diretto dalla fabbrica.",
  f_prod:"Prodotti",
  f_p1:"Adattatori",
  f_p2:"Driver interni",
  f_p3:"IP67",
  f_p4:"IP65",
  f_comp:"Azienda",
  f_c1:"Chi siamo",
  f_c2:"Perché",
  f_c3:"Notizie",
  f_c4:"FAQ",
  f_supp:"Supporto",
  f_s1:"Contatti",
  f_s2:"Email",
  f_s3:"WhatsApp",
  f_s4:"Richiedi schede tecniche",
  f_slogan:"Produttore unico di tutta la gamma di alimentatori LED",

  sh_title:"Spedizione e logistica",
  sh_sub:"Dove spediamo e cosa aspettarsi.",
  sh1_t:"FOB Shenzhen / Zhongshan",
  sh1_d:"Due opzioni porto. Cartoni export, 20-25 kg per cartone. Bancali su richiesta.",
  sh2_t:"Stock spedito in 3-7 giorni",
  sh2_d:"La maggior parte di adattatori e driver interni in stock. Disponibilità confermata in giornata.",
  sh3_t:"Dove spediamo",
  sh3_d:"UE, USA, Medio Oriente, Sud-Est asiatico, Sud America. Non spediamo in alcune regioni. Chiedete se dubbio.",
  sh4_t:"Documenti doganali inclusi",
  sh4_d:"Fattura commerciale, packing list, certificato d'origine, rapporti CE/RoHS. Originali spediti con la merce.",
};

// ==================== Core switcher ====================
var SUPPORTED = ["en","zh","es","fr","de","pt","ru","ja","ko","ar","it"];
var DEBUG = false; // set true to enable console logs
var INQUIRY_EMAIL = "info@chugaopower.com";
var FORMSPREE_ENDPOINT = "https://formspree.io/f/xqerewbv";
var currentLang = "en";

function tr(key, fallback) {
  var pack = T[currentLang] || T.en;
  return (pack && pack[key]) || (T.en && T.en[key]) || fallback || "";
}

// Per-language document title + meta description for the HOMEPAGE (SEO, P0-3).
// Tier-1 buyer-intent wording: manufacturer / factory / OEM ODM / 50 pcs MOQ /
// 48h burn-in / 3-year warranty. Applied to language-root paths only — see
// setLang(), which must NOT overwrite the per-page TDK of product/blog pages.
var META = {
  en:{title:"LED Power Supply Manufacturer China | OEM ODM, MOQ 50",desc:"LED power supply manufacturer in China. Adapters 5-200W, indoor 50-400W, IP67 10-400W, IP65 100-600W. OEM ODM, 50 pcs MOQ, 48h burn-in, 3-year warranty."},
  zh:{title:"LED 电源厂家 | 中国中山 CHUGAO，OEM ODM，最小起订 50 台",desc:"中国中山 LED 开关电源厂家，始于 2008 年。适配器 5-200W、室内驱动 50-400W、IP67 防水 10-400W、IP65 防雨 100-600W。OEM ODM，最小起订 50 台，48 小时老化，3 年质保。"},
  es:{title:"Fábrica de fuentes LED China | Fabricante OEM ODM, MOQ 50",desc:"Fabricante de fuentes LED en China. Adaptadores 5-200W, interior 50-400W, IP67 10-400W, IP65 100-600W. OEM ODM, pedido mínimo 50 uds, garantía 3 años."},
  fr:{title:"Fabricant d'alimentations LED Chine | OEM ODM, MOQ 50",desc:"Fabricant d'alimentations LED en Chine. Adaptateurs 5-200W, intérieur 50-400W, IP67 10-400W, IP65 100-600W. OEM ODM, MOQ 50 pièces, garantie 3 ans."},
  de:{title:"LED-Netzteil Hersteller China | OEM ODM, MOQ 50 Stk",desc:"LED-Netzteil Hersteller in China. Adapter 5-200W, Innen 50-400W, IP67 10-400W, IP65 100-600W. OEM ODM, Mindestmenge 50 Stk, 3 Jahre Garantie."},
  pt:{title:"Fábrica de fontes LED China | Fabricante OEM ODM, MOQ 50",desc:"Fabricante de fontes LED na China. Adaptadores 5-200W, interior 50-400W, IP67 10-400W, IP65 100-600W. OEM ODM, pedido mínimo 50 peças, garantia 3 anos."},
  ru:{title:"Производитель блоков питания LED Китай | OEM ODM, MOQ 50",desc:"Производитель блоков питания LED в Китае. Адаптеры 5-200 Вт, драйверы 50-400 Вт, IP67 10-400 Вт, IP65 100-600 Вт. OEM ODM, заказ от 50 шт, гарантия 3 года."},
  ja:{title:"LED 電源メーカー 中国 | CHUGAO、OEM ODM、最小ロット 50 台",desc:"中国中山の LED 電源メーカー、2008 年創業。アダプター 5-200W、屋内 50-400W、IP67 10-400W、IP65 100-600W。OEM ODM、最小ロット 50 台、48 時間エージング、3 年保証。"},
  ko:{title:"LED 전원 공급 장치 제조업체 중국 | OEM ODM, MOQ 50",desc:"2008년부터 중국 중산의 LED 전원 공급 장치 제조업체. 어댑터 5-200W, 실내 50-400W, IP67 10-400W, IP65 100-600W. OEM ODM, 최소 주문 50개, 48시간 번인, 3년 보증."},
  ar:{title:"مصنع مزودات طاقة LED في الصين | OEM ODM والحد الأدنى 50",desc:"مصنع مزودات طاقة LED في الصين منذ 2008. محولات 5-200 واط، داخلية 50-400 واط، IP67 10-400 واط، IP65 100-600 واط. OEM ODM، حد أدنى 50 قطعة، ضمان 3 سنوات."},
  it:{title:"Produttore alimentatori LED Cina | OEM ODM, MOQ 50 pz",desc:"Produttore di alimentatori LED in Cina. Adattatori 5-200W, interni 50-400W, IP67 10-400W, IP65 100-600W. OEM ODM, ordine minimo 50 pz, garanzia 3 anni."}
};

// Navigate to the localized subdirectory for the chosen language.
// Strips any leading /xx/ from the current path so it works on both the
// homepage and nested pages (e.g. /zh/about/ -> /about/ for en).
function goLang(lang) {
  var path = location.pathname;
  var m = path.match(/^\/([a-z]{2})\//);
  if (m) { path = path.slice(m[1].length + 1); }
  if (path === "") path = "/";
  if (path.length > 1 && !path.endsWith("/")) path = path + "/";
  var target = (lang === "en" ? "" : "/" + lang) + path;
  if (target === "") target = "/";
  if (location.hash) target += location.hash;
  window.location.href = target;
}

// P0-3 TDK length safety net (mirrors build_i18n.py trim_meta so the
// client-side override matches the server-rendered HTML limits).
function _seoTrimTitle(t, limit) {
  t = (t || "").trim();
  if (t.length <= limit) return t;
  var seps = [" | ", " — ", " - "];
  for (var i = 0; i < seps.length; i++) {
    var sep = seps[i];
    var idx = t.lastIndexOf(sep);
    if (idx > -1) {
      var left = t.slice(0, idx);
      if (left.length >= 30 && left.length <= limit) return left;
    }
  }
  var cut = t.slice(0, limit);
  var sp = cut.lastIndexOf(" ");
  if (sp > 0) cut = cut.slice(0, sp);
  return cut.replace(/[\s\-|—,]+$/, "");
}
function _seoTrimDesc(d, limit) {
  d = (d || "").trim();
  if (d.length <= limit) return d;
  var cut = d.slice(0, limit);
  var sp = cut.lastIndexOf(" ");
  if (sp > 0) cut = cut.slice(0, sp);
  return cut.replace(/[\s\-|—,]+$/, "");
}

function setLang(lang) {
  if (T[lang] === undefined) {
    if (DEBUG) console.warn("[CHUGAO] Language pack missing for: " + lang + ", fallback to en");
    lang = "en";
  }
  currentLang = lang;
  // P0-3: sync document title + meta description to the active language.
  // META holds the HOMEPAGE TDK only. Product and blog pages ship their own
  // server-rendered title/description, so applying META there would silently
  // replace a page-specific TDK with the homepage one (bad for SERP snippets
  // and for Google's JS-rendered snapshot). Language-root paths only.
  var _p = (location.pathname || '/').replace(/\/+$/, '');
  var _isRoot = (_p === '' || /^\/[a-z]{2}$/.test(_p));
  if (_isRoot) {
    var meta = META[lang] || META.en;
    if (meta) {
      if (meta.title) document.title = _seoTrimTitle(meta.title, 70);
      var descEl = document.querySelector('meta[name="description"]');
      if (descEl && meta.desc) descEl.setAttribute('content', _seoTrimDesc(meta.desc, 160));
    }
  }
  var t = T[lang];
  var nodes = document.querySelectorAll("[data-i18n]");
  var missingCount = 0;
  for (var i = 0; i < nodes.length; i++) {
    var node = nodes[i];
    var key = node.getAttribute("data-i18n");
    var val = t[key];
    if (val === undefined) {
      // Fallback to en for missing keys
      val = T.en[key];
      if (val === undefined) {
        missingCount++;
        continue;
      }
    }
    // Auto-calculate years in business from founding year (2008) so it never goes stale
    if (key === "s_y") { val = String(new Date().getFullYear() - 2008); }
    if (node.tagName === "INPUT" || node.tagName === "TEXTAREA") {
      node.placeholder = val;
    } else {
      node.textContent = val;
    }
  }
  if (missingCount > 0) {
    if (DEBUG) console.warn("[CHUGAO] " + missingCount + " i18n keys missing in '" + lang + "' and 'en'");
  }

  // Update language selector highlight
  for (var j = 0; j < SUPPORTED.length; j++) {
    var code = SUPPORTED[j];
    var dd = document.getElementById("lang-" + code);
    if (dd) dd.classList.remove("active");
    var ml = document.getElementById("ml-" + code);
    if (ml) ml.classList.remove("active");
  }
  var active = document.getElementById("lang-" + lang);
  if (active) active.classList.add("active");
  var activeMl = document.getElementById("ml-" + lang);
  if (activeMl) activeMl.classList.add("active");

  // Update current language display
  var curLang = document.getElementById("current-lang");
  if (curLang) curLang.textContent = lang.toUpperCase();
  var langBtn = document.querySelector(".lang-btn");
  if (langBtn) langBtn.setAttribute("aria-expanded", "false");

  // Close the language dropdown after a selection
  var dd = document.getElementById("lang-dropdown");
  if (dd) dd.classList.remove("open");
  if (langBtn) langBtn.classList.remove("open");

  // Update <html lang> attribute
  document.documentElement.lang = (lang === "zh") ? "zh-CN" : lang;

  // Persist preference
  try { localStorage.setItem("chugao_lang", lang); } catch (e) {}

  // Update dir for RTL languages
  document.documentElement.dir = (lang === "ar") ? "rtl" : "ltr";

  // Highlight current language in dropdown
  var items = document.querySelectorAll(".lang-item");
  for (var i = 0; i < items.length; i++) {
    var code = items[i].id.replace("lang-", "");
    if (code === lang) items[i].classList.add("active");
    else items[i].classList.remove("active");
  }
  // Mobile lang indicator
  var mlItems = document.querySelectorAll(".ml span");
  for (var j = 0; j < mlItems.length; j++) {
    var id = mlItems[j].id.replace("ml-", "");
    if (id === lang) mlItems[j].classList.add("active");
    else mlItems[j].classList.remove("active");
  }

  if (DEBUG) console.log("[CHUGAO] Language switched to: " + lang + " (" + nodes.length + " nodes updated)");
}

function toggleLangDropdown() {
  var dd = document.getElementById("lang-dropdown");
  var btn = document.querySelector(".lang-btn");
  var isOpen = dd ? dd.classList.toggle("open") : false;
  if (btn) {
    btn.classList.toggle("open", isOpen);
    btn.setAttribute("aria-expanded", isOpen ? "true" : "false");
  }
}

// ==================== General events ====================
document.addEventListener("click", function(e) {
  var selector = document.querySelector(".lang-selector");
  var dd = document.getElementById("lang-dropdown");
  var btn = document.querySelector(".lang-btn");
  if (selector && !selector.contains(e.target)) {
    if (dd) dd.classList.remove("open");
    if (btn) {
      btn.classList.remove("open");
      btn.setAttribute("aria-expanded", "false");
    }
  }
});

document.addEventListener("keydown", function(e) {
  if (e.key === "Escape" || e.key === "Esc") {
    var mm = document.getElementById("mobileMenu");
    if (mm && mm.classList.contains("open")) closeMobileMenu();
    var dd = document.getElementById("lang-dropdown");
    var lb = document.querySelector(".lang-btn");
    if (dd && dd.classList.contains("open")) {
      dd.classList.remove("open");
      if (lb) { lb.classList.remove("open"); lb.setAttribute("aria-expanded", "false"); }
    }
  }
});

document.addEventListener("click", function(e) {
  var faqQ = e.target.closest(".faq-q");
  if (faqQ) { toggleFaq(faqQ); }
});

function toggleFaq(el) {
  var item = el.closest(".faq-i");
  if (!item) return;
  var wasOpen = item.classList.contains("open");
  var allItems = document.querySelectorAll(".faq-i");
  for (var i = 0; i < allItems.length; i++) {
    allItems[i].classList.remove("open");
    var btn = allItems[i].querySelector(".faq-q");
    if (btn) btn.setAttribute("aria-expanded", "false");
  }
  if (!wasOpen) {
    item.classList.add("open");
    el.setAttribute("aria-expanded", "true");
  }
}

function toggleMobileMenu() {
  var m = document.getElementById("mobileMenu");
  var t = document.getElementById("mobileToggle");
  if (!m || !t) return;
  var isOpen = m.classList.toggle("open");
  t.classList.toggle("open");
  t.setAttribute("aria-expanded", isOpen ? "true" : "false");
  document.body.style.overflow = isOpen ? "hidden" : "";
  if (isOpen) { var f = m.querySelector("a"); if (f) f.focus(); }
}
function closeMobileMenu() {
  var m = document.getElementById("mobileMenu");
  var t = document.getElementById("mobileToggle");
  if (m) m.classList.remove("open");
  if (t) { t.classList.remove("open"); t.setAttribute("aria-expanded", "false"); }
  document.body.style.overflow = "";
}

window.addEventListener("scroll", function() {
  var btn = document.getElementById("backToTop");
  if (!btn) return;
  if (window.scrollY > 300) btn.classList.add("show");
  else btn.classList.remove("show");
});

function observeFadeUp() {
  if (typeof IntersectionObserver === "undefined") return;
  var observer = new IntersectionObserver(function(entries) {
    entries.forEach(function(entry) {
      if (entry.isIntersecting) { entry.target.classList.add("visible"); }
    });
  }, { threshold: 0.1 });
  document.querySelectorAll(".fu").forEach(function(el) { observer.observe(el); });
}

// ==================== Inquiry form ====================
function handleInquiry(e) {
  e.preventDefault();
  var form = document.getElementById("inquiryForm");
  if (!form) return false;
  var success = document.getElementById("formSuccess");
  var submitBtn = form.querySelector('button[type="submit"]');
  var data = new FormData(form);

  // GDPR: explicit consent is required before we process personal data.
  var consentBox = form.querySelector('input[name="consent"]');
  if (consentBox && !consentBox.checked) {
    if (success) {
      success.style.background = "#fef2f2"; success.style.color = "#991b1b";
      success.textContent = tr("inq_consent_needed", "Please tick the privacy consent box before sending.");
      success.classList.add("show");
      setTimeout(function() { success.classList.remove("show"); }, 6000);
    }
    return false;
  }

  // Honeypot: if the hidden field is filled, it is a bot. Pretend success, do nothing.
  if (data.get("_gotcha")) {
    form.reset();
    if (success) { success.textContent = tr("inq_ok", "Sent. We reply within 1 hour during business hours."); success.classList.add("show"); }
    return false;
  }

  if (typeof gtag !== "undefined") {
    gtag("event", "submit_inquiry", { product: data.get("product") || "General" });
  }

  var submitLabel = tr("inq_submit", "Send");
  if (submitBtn) { submitBtn.disabled = true; submitBtn.textContent = tr("inq_sending", "Sending..."); }

  function showSuccess() {
    form.reset();
    if (success) {
      success.style.background = ""; success.style.color = "";
      success.textContent = tr("inq_ok", "Sent. We reply within 1 hour during business hours.");
      success.classList.add("show");
      setTimeout(function() { success.classList.remove("show"); }, 8000);
    }
    if (typeof gtag !== "undefined") gtag("event", "inquiry_success", { product: data.get("product") || "General" });
    if (submitBtn) { submitBtn.disabled = false; submitBtn.textContent = submitLabel; }
  }

  // Build a mailto draft as a graceful fallback if the backend is unreachable.
  function mailtoFallback() {
    var body = "New Inquiry from CHUGAO Website\n\n";
    body += "Name: " + (data.get("name") || "") + "\n";
    body += "Email: " + (data.get("email") || "") + "\n";
    body += "Phone: " + (data.get("phone") || "") + "\n";
    body += "Company: " + (data.get("company") || "") + "\n";
    body += "Product: " + (data.get("product") || "") + "\n";
    body += "Model: " + (data.get("model") || "") + "\n";
    body += "Quantity: " + (data.get("quantity") || "") + "\n";
    body += "Message: " + (data.get("message") || "") + "\n";
    body += "\nSent from: " + window.location.href;
    var mailtoLink = "mailto:" + INQUIRY_EMAIL + "?subject=" + encodeURIComponent("New Product Inquiry - " + (data.get("model") || data.get("product") || "General")) + "&body=" + encodeURIComponent(body);
    // Never lose a lead silently: copy the full text and offer a WhatsApp
    // escape hatch with the inquiry pre-filled. The mail draft is only a
    // secondary path (many visitors have no mail app configured).
    try { fallbackCopySilent(body); } catch (e) {}
    var waText = encodeURIComponent("New inquiry from CHUGAO website\n\n" + body);
    window.location.href = mailtoLink;
    if (success) {
      success.style.background = "#fffbeb"; success.style.color = "#92400e";
      success.innerHTML = "<span>" + tr("inq_fallback", "Submission channel unavailable. Your message has been copied - send it via WhatsApp or paste it into an email.") +
        "</span> <a href=\"https://wa.me/8618933373873?text=" + waText + "\" target=\"_blank\" rel=\"noopener noreferrer\" style=\"font-weight:700;text-decoration:underline\">WhatsApp</a>";
      success.classList.add("show");
      setTimeout(function() { success.classList.remove("show"); }, 20000);
    }
    if (typeof gtag !== "undefined") gtag("event", "inquiry_mailto");
    if (submitBtn) { submitBtn.disabled = false; submitBtn.textContent = submitLabel; }
  }

  if (typeof fetch === "function") {
    fetch(FORMSPREE_ENDPOINT, {
      method: "POST",
      body: data,
      headers: { "Accept": "application/json" }
    }).then(function(res) {
      if (res.ok) { showSuccess(); }
      else {
        // Formspree rejected the submission (e.g. 429 = free-tier quota exceeded,
        // 402/403 on plan issues). Emit a distinct analytics event so silent lead
        // loss is observable in GA4 rather than failing quietly to mailto.
        if (typeof gtag !== "undefined") gtag("event", "inquiry_formspree_error", { status: res.status || 0, reason: "formspree_http" });
        mailtoFallback();
      }
    }).catch(function() {
      // Network/transport failure reaching Formspree (offline, blocked, timeout).
      if (typeof gtag !== "undefined") gtag("event", "inquiry_formspree_error", { status: 0, reason: "network" });
      mailtoFallback();
    });
  } else {
    mailtoFallback();
  }
  return false;
}

function copyInquiry() {
  var form = document.getElementById("inquiryForm");
  if (!form) return;
  var data = new FormData(form);
  var name = data.get("name") || "", email = data.get("email") || "", phone = data.get("phone") || "";
  var company = data.get("company") || "", product = data.get("product") || "", qty = data.get("quantity") || "";
  var msg = data.get("message") || "";
  if (!name && !email && !msg) { alert("Please fill in the form first before copying."); return; }
  var text = "CHUGAO Product Inquiry\n";
  text += "------------------------\n";
  text += "Name: " + name + "\n";
  text += "Email: " + email + "\n";
  text += "Phone: " + phone + "\n";
  text += "Company: " + company + "\n";
  text += "Product: " + product + "\n";
  text += "Quantity: " + qty + "\n";
  text += "Message: " + msg + "\n";
  text += "------------------------\n";
  text += "Send to: " + INQUIRY_EMAIL;
  if (navigator.clipboard && navigator.clipboard.writeText) {
    navigator.clipboard.writeText(text).then(function() {
      alert("Inquiry content copied! You can paste it into WhatsApp, WeChat, or any email app and send to " + INQUIRY_EMAIL);
    }).catch(function() {
      fallbackCopy(text);
    });
  } else {
    fallbackCopy(text);
  }
}
function fallbackCopySilent(text) {
  if (navigator.clipboard && navigator.clipboard.writeText) {
    try { navigator.clipboard.writeText(text); return; } catch (e) {}
  }
  var ta = document.createElement("textarea");
  ta.value = text; document.body.appendChild(ta); ta.select();
  try { document.execCommand("copy"); } catch (e) {}
  document.body.removeChild(ta);
}
function fallbackCopy(text) {
  var ta = document.createElement("textarea");
  ta.value = text; document.body.appendChild(ta); ta.select();
  try { document.execCommand("copy"); } catch(e) {}
  document.body.removeChild(ta);
  alert("Inquiry content copied! You can paste it into WhatsApp, WeChat, or any email app and send to " + INQUIRY_EMAIL);
}

// ==================== Analytics: track key conversions ====================
// Delegated click tracking for WhatsApp and email links (GA4 events).
document.addEventListener("click", function(ev) {
  var a = ev.target && ev.target.closest ? ev.target.closest("a") : null;
  if (!a || !a.href) return;
  if (typeof gtag === "undefined") return;
  if (a.href.indexOf("wa.me") !== -1 || a.href.indexOf("whatsapp") !== -1) {
    gtag("event", "whatsapp_click", { location: a.getAttribute("data-i18n") || "link" });
  } else if (a.href.indexOf("mailto:") === 0) {
    gtag("event", "email_click");
  }
}, true);

// ==================== Email CTA fallback: copy to clipboard + visual feedback ====================
// Used by the CTA "Email us" button. Tries mailto (browser default), and also copies
// the email address to clipboard so the user always gets a usable result even without
// a configured mail client.
function handleEmailClick(el) {
  var addr = "info@chugaopower.com";
  var orig = el.textContent;
  if (navigator.clipboard && navigator.clipboard.writeText) {
    navigator.clipboard.writeText(addr).then(function() {
      el.textContent = "✓ " + (typeof tr === "function" ? tr("inq_copy", "Copied!") : "Copied!");
      setTimeout(function() { el.textContent = orig; }, 1800);
    }).catch(function() {});
  }
  if (typeof gtag !== "undefined") gtag("event", "email_click");
  return true; // let the native mailto: also fire
}

// ==================== Inquiry prefill ====================
// Product pages link to /#inquiry?product=<line> so the form keeps the context
// instead of dropping the buyer on a generic form.
function prefillInquiryProduct() {
  var sel = document.getElementById("inq-product");
  if (!sel) return;
  var val = null;
  try {
    var h = window.location.hash || "";
    var q = h.indexOf("?") !== -1
      ? h.slice(h.indexOf("?") + 1)
      : window.location.search.replace(/^\?/, "");
    var m = q.match(/(?:^|&)product=([^&#]*)/);
    if (m) val = decodeURIComponent(m[1].replace(/\+/g, " "));
  } catch (e) { return; }
  var modelMatch = q.match(/(?:^|&)model=([^&#]*)/);
  var modelInput = document.getElementById("inq-model");
  if (modelInput && modelMatch) {
    try { modelInput.value = decodeURIComponent(modelMatch[1].replace(/\+/g, " ")); } catch (e) {}
  }
  if (!val) return;
  for (var i = 0; i < sel.options.length; i++) {
    if (sel.options[i].value === val) {
      sel.value = val;
      try { sel.dispatchEvent(new Event("change", { bubbles: true })); } catch (e2) {}
      break;
    }
  }
}

function prefillWhatsAppLinks() {
  var model = '';
  var mi = document.getElementById('inq-model');
  if (mi && mi.value) model = mi.value;
  if (!model && /\/products\//.test(location.pathname)) {
    var h1 = document.querySelector('h1');
    if (h1) model = (h1.textContent || '').split('&mdash;')[0].split('|')[0].trim();
  }
  var links = document.querySelectorAll('a[href*="wa.me"]');
  for (var i = 0; i < links.length; i++) {
    var a = links[i];
    if (a.getAttribute('data-wa-ready')) continue;
    var href = a.getAttribute('href') || '';
    if (href.indexOf('text=') !== -1) { a.setAttribute('data-wa-ready', '1'); continue; }
    var title = (document.title || 'CHUGAO').replace(/\s*\|\s*CHUGAO.*$/, '').trim();
    var msg = 'Hi CHUGAO, I am interested in ' + title + (model ? ' - Model: ' + model : '') + '.';
    a.setAttribute('href', href + (href.indexOf('?') === -1 ? '?' : '&') + 'text=' + encodeURIComponent(msg));
    a.setAttribute('data-wa-ready', '1');
  }
}

// ==================== Init ====================
// Read ?lang=xx from URL on first visit, then save preference
document.addEventListener("DOMContentLoaded", function() {
  // Language is decided purely by the URL path (path-based i18n).
  // Pre-rendered pages already contain the correct language:
  //   /zh/about/  -> zh     /about/ -> en (default, no prefix)
  // We must NOT fall back to localStorage here, otherwise clicking "English"
  // (which navigates to a prefix-less URL like /about/) would re-translate the
  // page back to the previously chosen language.
  var lang = "en";
  try {
    var m = window.location.pathname.match(/^\/([a-z]{2})\//);
    if (m && SUPPORTED.indexOf(m[1]) !== -1) lang = m[1];
  } catch (e) {}
  if (SUPPORTED.indexOf(lang) === -1) lang = "en";
  setLang(lang);
  prefillInquiryProduct();
  prefillWhatsAppLinks();
  observeFadeUp();
  if (DEBUG) console.log("[CHUGAO] Site initialized, language: " + lang);
});
