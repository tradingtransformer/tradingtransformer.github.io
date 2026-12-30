/*
 * Shared multilingual switcher for www.tradingtransformer.com
 * - Injects a floating language picker (no per-page markup needed).
 * - Shows an Apple-style, dismissible "view in your language?" banner on first visit.
 * - Never hard-redirects; the requested URL is always served as-is (SEO-safe).
 *
 * Each page declares its locale via <html lang="...">. Localized copies live in
 * top-level folders; English lives at the site root.
 */
(function () {
  "use strict";

  // locale code (matches <html lang>) -> { path prefix, native label }
  var LOCALES = [
    { code: "en", prefix: "", label: "English" },
    { code: "es", prefix: "es", label: "Español" },
    { code: "fr", prefix: "fr", label: "Français" },
    { code: "ja", prefix: "ja", label: "日本語" },
    { code: "zh-Hant", prefix: "zh-tw", label: "繁體中文" },
    { code: "ko", prefix: "ko", label: "한국어" },
    { code: "de", prefix: "de", label: "Deutsch" },
    { code: "it", prefix: "it", label: "Italiano" },
    { code: "pt", prefix: "pt", label: "Português" },
    { code: "nl", prefix: "nl", label: "Nederlands" },
    { code: "da", prefix: "da", label: "Dansk" },
    { code: "sv", prefix: "sv", label: "Svenska" },
    { code: "no", prefix: "no", label: "Norsk" },
    { code: "fi", prefix: "fi", label: "Suomi" },
    { code: "pl", prefix: "pl", label: "Polski" },
    { code: "cs", prefix: "cs", label: "Čeština" },
    { code: "sk", prefix: "sk", label: "Slovenčina" },
    { code: "hu", prefix: "hu", label: "Magyar" },
    { code: "ro", prefix: "ro", label: "Română" },
    { code: "hr", prefix: "hr", label: "Hrvatski" },
    { code: "el", prefix: "el", label: "Ελληνικά" },
    { code: "ru", prefix: "ru", label: "Русский" },
    { code: "uk", prefix: "uk", label: "Українська" },
    { code: "tr", prefix: "tr", label: "Türkçe" },
    { code: "ar", prefix: "ar", label: "العربية" },
    { code: "he", prefix: "he", label: "עברית" },
    { code: "hi", prefix: "hi", label: "हिन्दी" },
    { code: "id", prefix: "id", label: "Bahasa Indonesia" },
    { code: "ms", prefix: "ms", label: "Bahasa Melayu" },
    { code: "th", prefix: "th", label: "ไทย" },
    { code: "vi", prefix: "vi", label: "Tiếng Việt" }
  ];

  // Short prompt shown in the suggestion banner, written in the *target* language.
  var BANNER = {
    "en": { msg: "View this page in English?", cta: "Switch", close: "Dismiss" },
    "es": { msg: "¿Ver esta página en español?", cta: "Cambiar", close: "Cerrar" },
    "fr": { msg: "Afficher cette page en français ?", cta: "Changer", close: "Fermer" },
    "ja": { msg: "このページを日本語で表示しますか？", cta: "切り替え", close: "閉じる" },
    "zh-Hant": { msg: "要用繁體中文瀏覽此頁嗎？", cta: "切換", close: "關閉" },
    "ko": { msg: "이 페이지를 한국어로 볼까요?", cta: "전환", close: "닫기" },
    "de": { msg: "Diese Seite auf Deutsch ansehen?", cta: "Wechseln", close: "Schließen" },
    "it": { msg: "Vuoi vedere questa pagina in italiano?", cta: "Cambia", close: "Chiudi" },
    "pt": { msg: "Ver esta página em português?", cta: "Mudar", close: "Fechar" },
    "nl": { msg: "Deze pagina in het Nederlands bekijken?", cta: "Wisselen", close: "Sluiten" },
    "da": { msg: "Vil du se siden på dansk?", cta: "Skift", close: "Luk" },
    "sv": { msg: "Vill du se sidan på svenska?", cta: "Byt", close: "Stäng" },
    "no": { msg: "Vil du se siden på norsk?", cta: "Bytt", close: "Lukk" },
    "fi": { msg: "Näytetäänkö sivu suomeksi?", cta: "Vaihda", close: "Sulje" },
    "pl": { msg: "Wyświetlić tę stronę po polsku?", cta: "Zmień", close: "Zamknij" },
    "cs": { msg: "Zobrazit tuto stránku v češtině?", cta: "Přepnout", close: "Zavřít" },
    "sk": { msg: "Zobraziť túto stránku v slovenčine?", cta: "Prepnúť", close: "Zavrieť" },
    "hu": { msg: "Megnézed ezt az oldalt magyarul?", cta: "Váltás", close: "Bezárás" },
    "ro": { msg: "Vrei să vezi această pagină în română?", cta: "Schimbă", close: "Închide" },
    "hr": { msg: "Prikazati ovu stranicu na hrvatskom?", cta: "Promijeni", close: "Zatvori" },
    "el": { msg: "Να εμφανιστεί η σελίδα στα ελληνικά;", cta: "Αλλαγή", close: "Κλείσιμο" },
    "ru": { msg: "Показать эту страницу на русском?", cta: "Переключить", close: "Закрыть" },
    "uk": { msg: "Показати цю сторінку українською?", cta: "Перемкнути", close: "Закрити" },
    "tr": { msg: "Bu sayfayı Türkçe görmek ister misiniz?", cta: "Değiştir", close: "Kapat" },
    "ar": { msg: "هل تريد عرض هذه الصفحة بالعربية؟", cta: "تبديل", close: "إغلاق" },
    "he": { msg: "להציג את הדף בעברית?", cta: "מעבר", close: "סגירה" },
    "hi": { msg: "यह पेज हिन्दी में देखें?", cta: "बदलें", close: "बंद करें" },
    "id": { msg: "Lihat halaman ini dalam bahasa Indonesia?", cta: "Ganti", close: "Tutup" },
    "ms": { msg: "Lihat halaman ini dalam bahasa Melayu?", cta: "Tukar", close: "Tutup" },
    "th": { msg: "ดูหน้านี้เป็นภาษาไทยไหม", cta: "เปลี่ยน", close: "ปิด" },
    "vi": { msg: "Xem trang này bằng tiếng Việt?", cta: "Chuyển", close: "Đóng" }
  };

  var PREFIXES = LOCALES.map(function (l) { return l.prefix; }).filter(Boolean);

  function localeByCode(code) {
    for (var i = 0; i < LOCALES.length; i++) {
      if (LOCALES[i].code === code) return LOCALES[i];
    }
    return LOCALES[0];
  }

  var currentCode = (document.documentElement.getAttribute("lang") || "en").trim();
  var currentCodeLower = currentCode.toLowerCase();
  var current = localeByCode(currentCode);

  // Strip any known locale prefix from the current path -> base path relative to root.
  // e.g. "/es/wsw_ai/privacy-policy.html" -> "/wsw_ai/privacy-policy.html"; "/es/" -> "/"
  function basePath() {
    var p = window.location.pathname;
    for (var i = 0; i < PREFIXES.length; i++) {
      var pre = "/" + PREFIXES[i];
      if (p === pre || p === pre + "/") return "/";
      if (p.indexOf(pre + "/") === 0) return p.slice(pre.length); // keep leading slash
    }
    return p === "" ? "/" : p;
  }

  // The same page in another language, as the page itself declares it (or null).
  function alternate(locale) {
    if (locale.code === current.code) return window.location.pathname;
    var links = document.querySelectorAll('link[rel="alternate"][hreflang]');
    for (var i = 0; i < links.length; i++) {
      if (links[i].getAttribute("hreflang").toLowerCase() === locale.code.toLowerCase()) return new URL(links[i].href).pathname;
    }
    return null;
  }

  // A page that does not exist in a language leads to the closest one there.
  function urlFor(locale) {
    var found = alternate(locale);
    if (found) return found;
    var base = basePath(), root = locale.prefix ? "/" + locale.prefix + "/" : "/";
    if (base.indexOf("/annual-letter") === 0) return root + "investing.html";
    if (base.indexOf("/blog/") === 0) return root + "blog/";
    return root;
  }

  // Map the browser's preferred languages to one of our locales (or null).
  function detectBrowserLocale() {
    var langs = navigator.languages && navigator.languages.length
      ? navigator.languages
      : [navigator.language || ""];
    for (var i = 0; i < langs.length; i++) {
      var l = (langs[i] || "").toLowerCase();
      if (!l) continue;
      if (l.indexOf("zh") === 0) return localeByCode(/hant|tw|hk|mo/.test(l) ? "zh-Hant" : "en"); // no Simplified Chinese pages
      var two = l.split("-")[0];
      two = { nb: "no", nn: "no", iw: "he", "in": "id" }[two] || two;
      for (var j = 0; j < LOCALES.length; j++) if (LOCALES[j].code === two) return LOCALES[j];
    }
    return null;
  }

  function injectStyles() {
    var css =
      ".ttx-lang{position:fixed;top:10px;right:12px;z-index:2147483000;}" +
      ".ttx-lang select{font:500 13px/1.2 -apple-system,BlinkMacSystemFont,'Segoe UI',Roboto,Helvetica,Arial,sans-serif;" +
        "color:#1d1d1f;background:rgba(255,255,255,0.9);-webkit-backdrop-filter:saturate(180%) blur(12px);" +
        "backdrop-filter:saturate(180%) blur(12px);border:1px solid rgba(0,0,0,0.15);border-radius:980px;" +
        "padding:6px 30px 6px 14px;cursor:pointer;appearance:none;-webkit-appearance:none;" +
        "background-image:url(\"data:image/svg+xml;utf8,<svg xmlns='http://www.w3.org/2000/svg' width='12' height='12' viewBox='0 0 24 24' fill='none' stroke='%231d1d1f' stroke-width='2'><path d='M6 9l6 6 6-6'/></svg>\");" +
        "background-repeat:no-repeat;background-position:right 11px center;box-shadow:0 2px 10px rgba(0,0,0,0.08);}" +
      ".ttx-lang select:focus{outline:2px solid #0071e3;outline-offset:1px;}" +
      ".ttx-banner{position:fixed;left:0;right:0;bottom:0;z-index:2147483000;display:flex;gap:14px;" +
        "align-items:center;justify-content:center;flex-wrap:wrap;padding:12px 16px;" +
        "background:rgba(20,20,22,0.92);-webkit-backdrop-filter:blur(12px);backdrop-filter:blur(12px);" +
        "color:#f5f5f7;font:500 15px/1.4 -apple-system,BlinkMacSystemFont,'Segoe UI',Roboto,Helvetica,Arial,sans-serif;" +
        "box-shadow:0 -2px 16px rgba(0,0,0,0.2);}" +
      ".ttx-banner a.ttx-cta{background:#0071e3;color:#fff;text-decoration:none;padding:8px 18px;border-radius:980px;font-weight:500;}" +
      ".ttx-banner a.ttx-cta:hover{background:#0077ed;}" +
      ".ttx-banner button.ttx-x{background:transparent;border:1px solid rgba(255,255,255,0.4);color:#f5f5f7;" +
        "padding:8px 16px;border-radius:980px;cursor:pointer;font:inherit;}" +
      ".ttx-banner button.ttx-x:hover{border-color:rgba(255,255,255,0.8);}" +
      "@media(max-width:1100px){.ttx-lang{top:auto;bottom:74px;right:10px;}}";
    var s = document.createElement("style");
    s.textContent = css;
    document.head.appendChild(s);
  }

  function injectPicker() {
    var wrap = document.createElement("div");
    wrap.className = "ttx-lang";
    var sel = document.createElement("select");
    sel.setAttribute("aria-label", "Select language");
    LOCALES.forEach(function (loc) {
      var opt = document.createElement("option");
      opt.value = loc.code;
      opt.textContent = loc.label;
      if (loc.code === current.code) opt.selected = true;
      sel.appendChild(opt);
    });
    sel.addEventListener("change", function () {
      var target = localeByCode(sel.value);
      try { localStorage.setItem("preferredLang", target.code); } catch (e) {}
      window.location.href = urlFor(target);
    });
    wrap.appendChild(sel);
    document.body.appendChild(wrap);
  }

  function showBanner(target) {
    var t = BANNER[target.code] || BANNER.en;
    var bar = document.createElement("div");
    bar.className = "ttx-banner";
    bar.dir = /^(ar|he)$/.test(target.code) ? "rtl" : "ltr";

    var msg = document.createElement("span");
    msg.textContent = t.msg;

    var cta = document.createElement("a");
    cta.className = "ttx-cta";
    cta.href = urlFor(target);
    cta.textContent = t.cta;
    cta.addEventListener("click", function () {
      try { localStorage.setItem("preferredLang", target.code); } catch (e) {}
    });

    var pick = null;
    var x = document.createElement("button");
    x.className = "ttx-x";
    x.type = "button";
    x.textContent = t.close;
    x.addEventListener("click", function () {
      try { localStorage.setItem("langBannerDismissed", "1"); } catch (e) {}
      bar.parentNode && bar.parentNode.removeChild(bar);
      if (pick) pick.style.removeProperty("bottom");
    });

    bar.appendChild(msg);
    bar.appendChild(cta);
    bar.appendChild(x);
    document.body.appendChild(bar);
    pick = document.querySelector(".ttx-lang"); // keep the picker visible above the bar
    if (pick) pick.style.setProperty("bottom", bar.offsetHeight + 12 + "px", "important");
  }

  function maybeSuggest() {
    var pref = null, dismissed = null;
    try {
      pref = localStorage.getItem("preferredLang");
      dismissed = localStorage.getItem("langBannerDismissed");
    } catch (e) {}

    // If the user already chose a language and we're not on it, offer to switch.
    if (pref && pref !== current.code && alternate(localeByCode(pref))) {
      showBanner(localeByCode(pref));
      return;
    }
    if (pref === current.code) return; // already where they want to be

    if (dismissed) return;

    var detected = detectBrowserLocale();
    if (detected && detected.code !== current.code && alternate(detected)) {
      showBanner(detected);
    }
  }

  function init() {
    injectStyles();
    injectPicker();
    maybeSuggest();
  }

  if (document.readyState === "loading") {
    document.addEventListener("DOMContentLoaded", init);
  } else {
    init();
  }
})();
