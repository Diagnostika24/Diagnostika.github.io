// Diagnostika24 – meniu: aktyvus puslapis ir mobilus meniu
(function () {
  var nav = document.querySelector('.d24-nav');
  if (!nav) return;
  var kelias = location.pathname.replace(/index\.html$/, '');
  nav.querySelectorAll('.d24-links a').forEach(function (a) {
    var u = new URL(a.href, location.href);
    if (u.hash) return;
    var p = u.pathname.replace(/index\.html$/, '');
    if (p === kelias || (p !== '/' && kelias.indexOf(p) === 0)) a.classList.add('aktyvus');
  });
  var mygt = nav.querySelector('.d24-burger');
  function uzdaryti() { nav.classList.remove('atidaryta'); mygt.setAttribute('aria-expanded', 'false'); }
  mygt.addEventListener('click', function () {
    var atv = nav.classList.toggle('atidaryta');
    mygt.setAttribute('aria-expanded', atv ? 'true' : 'false');
  });
  nav.querySelectorAll('.d24-links a').forEach(function (a) { a.addEventListener('click', uzdaryti); });
  document.addEventListener('keydown', function (e) { if (e.key === 'Escape') uzdaryti(); });
  document.addEventListener('click', function (e) { if (!nav.contains(e.target)) uzdaryti(); });
})();
