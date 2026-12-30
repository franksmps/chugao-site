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
  "sp_h8","sp_h9","sp_h10","sp_h11",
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

var T = window.T || {};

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
// Tier-1 buyer-intent wording: manufacturer / factory / OEM ODM / no hard MOQ /
// 2h burn-in / 3-year warranty. Applied to language-root paths only — see
// setLang(), which must NOT overwrite the per-page TDK of product/blog pages.
var META = {
  en:{title:"LED Power Supply Manufacturer China | OEM ODM, no hard MOQ",desc:"LED power supply manufacturer in China. Adapters 5-200W, indoor 6-1000W, IP67 10-400W, IP43 100-600W. OEM ODM, no hard MOQ, 2-hour aging test, 3-year warranty."},
  zh:{title:"LED 电源厂家 | 中国中山 CHUGAO，OEM ODM，常规型号无硬性起订量",desc:"中国中山 LED 开关电源厂家，始于 2008 年。适配器 5-200W、室内驱动 6-1000W、IP67 防水 10-400W、IP43 防雨 100-600W。OEM ODM，常规型号无硬性起订量，2 小时老化，3 年质保。"},
  es:{title:"Fábrica de fuentes LED China | Fabricante OEM ODM, no hard MOQ",desc:"Fabricante de fuentes LED en China. Adaptadores 5-200W, interior 6-1000W, IP67 10-400W, IP43 100-600W. OEM ODM, sin pedido mínimo fijo, garantía 3 años."},
  fr:{title:"Fabricant d'alimentations LED Chine | OEM ODM, no hard MOQ",desc:"Fabricant d'alimentations LED en Chine. Adaptateurs 5-200W, intérieur 6-1000W, IP67 10-400W, IP43 100-600W. OEM ODM, sans minimum fixe, garantie 3 ans."},
  de:{title:"LED-Netzteil Hersteller China | OEM ODM, kein festes Minimum",desc:"LED-Netzteil Hersteller in China. Adapter 5-200W, Innen 6-1000W, IP67 10-400W, IP43 100-600W. OEM ODM, kein festes Minimum, 3 Jahre Garantie."},
  pt:{title:"Fábrica de fontes LED China | Fabricante OEM ODM, no hard MOQ",desc:"Fabricante de fontes LED na China. Adaptadores 5-200W, interior 6-1000W, IP67 10-400W, IP43 100-600W. OEM ODM, sem pedido mínimo fixo, garantia 3 anos."},
  ru:{title:"Производитель блоков питания LED Китай | OEM ODM, no hard MOQ",desc:"Производитель блоков питания LED в Китае. Адаптеры 5-200 Вт, драйверы 50-400 Вт, IP67 10-400 Вт, IP43 100-600 Вт. OEM ODM, без жёсткого минимума, гарантия 3 года."},
  ja:{title:"LED 電源メーカー 中国 | CHUGAO、OEM ODM、固定の最小数量なし",desc:"中国中山の LED 電源メーカー、2008 年創業。アダプター 5-200W、屋内 6-1000W、IP67 10-400W、IP43 100-600W。OEM ODM、固定の最小数量なし、2 時間エージング、3 年保証。"},
  ko:{title:"LED 전원 공급 장치 제조업체 중국 | OEM ODM, no hard MOQ",desc:"2008년부터 중국 중산의 LED 전원 공급 장치 제조업체. 어댑터 5-200W, 실내 6-1000W, IP67 10-400W, IP43 100-600W. OEM ODM, 고정 최소 수량 없음, 2시간 번인, 3년 보증."},
  ar:{title:"مصنع مزودات طاقة LED في الصين | OEM ODM وبدون حد أدنى ثابت",desc:"مصنع مزودات طاقة LED في الصين منذ 2008. محولات 5-200 واط، داخلية 50-400 واط، IP67 10-400 واط، IP43 100-600 واط. OEM ODM، بدون حد أدنى ثابت، ضمان 3 سنوات."},
  it:{title:"Produttore alimentatori LED Cina | OEM ODM, nessun minimo fisso",desc:"Produttore di alimentatori LED in Cina. Adattatori 5-200W, interni 6-1000W, IP67 10-400W, IP43 100-600W. OEM ODM, nessun minimo fisso, garanzia 3 anni."}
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
