(function () {
  var D = window.NOTCHIFY_I18N;
  var LANGS = Object.keys(D);
  var KEY = "notchify-lang";

  function match(code) {
    if (!code) return null;
    code = String(code).toLowerCase();
    if (code.indexOf("zh") === 0) return "zh-Hans";
    var base = code.split("-")[0];
    return LANGS.indexOf(base) >= 0 ? base : null;
  }

  function detect() {
    var q = match(new URLSearchParams(location.search).get("lang"));
    if (q) return q;
    try { var s = match(localStorage.getItem(KEY)); if (s) return s; } catch (e) {}
    var list = navigator.languages || [navigator.language];
    for (var i = 0; i < list.length; i++) { var m = match(list[i]); if (m) return m; }
    return "en";
  }

  function apply(lang) {
    var t = D[lang];
    document.documentElement.lang = lang;
    document.querySelectorAll("[data-i18n]").forEach(function (el) {
      var v = t[el.getAttribute("data-i18n")];
      if (v != null) el.innerHTML = v;
    });
    document.querySelectorAll("[data-i18n-alt]").forEach(function (el) {
      var v = t[el.getAttribute("data-i18n-alt")]; if (v != null) el.alt = v;
    });
    document.querySelectorAll("[data-i18n-aria]").forEach(function (el) {
      var v = t[el.getAttribute("data-i18n-aria")]; if (v != null) el.setAttribute("aria-label", v);
    });
    document.querySelectorAll("[data-mail-subject]").forEach(function (el) {
      el.href = "mailto:imvalox.off@gmail.com?subject=" + t[el.getAttribute("data-mail-subject")];
    });
    var b = document.body.dataset;
    if (b.pageTitle && t[b.pageTitle]) document.title = t[b.pageTitle];
    var desc = document.querySelector('meta[name="description"]');
    if (desc && b.pageDesc && t[b.pageDesc]) desc.content = t[b.pageDesc];
    var sel = document.getElementById("lang-select");
    if (sel) sel.value = lang;
    document.dispatchEvent(new CustomEvent("notchify:lang", { detail: lang }));
  }

  var current = detect();
  apply(current);

  var sel = document.getElementById("lang-select");
  if (sel) sel.addEventListener("change", function () {
    current = sel.value;
    try { localStorage.setItem(KEY, current); } catch (e) {}
    var u = new URL(location.href);
    u.searchParams.set("lang", current);
    history.replaceState(null, "", u);
    apply(current);
  });
})();
