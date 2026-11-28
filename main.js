(function () {
  var nav = document.querySelector('.nav');
  var menu = document.getElementById('menu');
  var burger = document.querySelector('.burger');
  var top = document.getElementById('top');

  function onScroll() {
    var y = window.scrollY;
    nav.classList.toggle('solid', y > 60 || document.body.classList.contains('solid-nav'));
    top.classList.toggle('show', y > 600);
  }
  window.addEventListener('scroll', onScroll, { passive: true });
  onScroll();

  burger.addEventListener('click', function () {
    var open = menu.classList.toggle('open');
    burger.setAttribute('aria-expanded', open);
    if (open) nav.classList.add('solid');
    else onScroll();
  });
  menu.addEventListener('click', function (e) {
    if (e.target.tagName === 'A') { menu.classList.remove('open'); burger.setAttribute('aria-expanded', false); }
  });
  document.addEventListener('keydown', function (e) {
    if (e.key === 'Escape') { menu.classList.remove('open'); burger.setAttribute('aria-expanded', false); onScroll(); }
  });

  top.addEventListener('click', function () { window.scrollTo({ top: 0, behavior: 'smooth' }); });

  // Ảnh lỗi -> hiện khung thay thế có ghi chú
  function mark(img) {
    var f = img.closest('.fig');
    if (f) { f.classList.add('broken'); f.setAttribute('data-label', img.alt); }
  }
  document.querySelectorAll('.fig img').forEach(function (img) {
    img.addEventListener('error', function () { mark(img); });
    if (img.complete && img.naturalWidth === 0) mark(img);
  });

  // Hiệu ứng fade-in khi cuộn
  var items = document.querySelectorAll('.reveal');
  if ('IntersectionObserver' in window) {
    var io = new IntersectionObserver(function (es) {
      es.forEach(function (e) { if (e.isIntersecting) { e.target.classList.add('in'); io.unobserve(e.target); } });
    }, { threshold: 0.12 });
    items.forEach(function (el) { io.observe(el); });
  } else items.forEach(function (el) { el.classList.add('in'); });
})();
