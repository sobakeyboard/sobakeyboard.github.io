// 언어 고르기: 영어 페이지(기본)에서만, 사용자가 고른 적이 없으면 브라우저 언어를 따라 한국어·일본어 페이지로 옮긴다.
// 언어 메뉴를 누르면 그 언어를 기억해 다음부터 옮기지 않는다.
(function () {
  var KEY = "soba-lang";
  var langs = ["en", "ko", "ja"];
  function store(lang) { try { localStorage.setItem(KEY, lang); } catch (e) {} }
  function saved() { try { return localStorage.getItem(KEY); } catch (e) { return null; } }

  document.addEventListener("click", function (e) {
    var a = e.target.closest && e.target.closest("a[data-lang]");
    if (a) store(a.getAttribute("data-lang"));
  });

  var page = document.documentElement.getAttribute("data-page-lang");
  if (page !== "en") return;
  var want = saved();
  if (!want) {
    var list = navigator.languages && navigator.languages.length ? navigator.languages : [navigator.language || "en"];
    for (var i = 0; i < list.length && !want; i++) {
      var code = String(list[i]).toLowerCase().slice(0, 2);
      if (langs.indexOf(code) >= 0) want = code;
    }
  }
  if (want === "ko" || want === "ja") {
    var target = document.querySelector('link[rel="alternate"][hreflang="' + want + '"]');
    if (target) location.replace(new URL(target.href).pathname + location.hash);
  }
})();
