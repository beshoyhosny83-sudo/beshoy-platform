/* هيدر الموبايل لنسخة البلوبرنت: زرار قائمة + لوحة بتنزل تحت الهيدر. */
(function () {
  var header = document.querySelector('header');
  var btn = document.getElementById('bpBurger');
  var panel = document.getElementById('bpMNav');
  if (!header || !btn || !panel) return;

  panel.hidden = false;
  panel.setAttribute('aria-hidden', 'true');
  function setOpen(v) {
    header.classList.toggle('bpopen', v);
    btn.setAttribute('aria-expanded', v ? 'true' : 'false');
    panel.setAttribute('aria-hidden', v ? 'false' : 'true');
    document.body.style.overflow = v ? 'hidden' : '';
  }
  function isOpen() { return header.classList.contains('bpopen'); }

  btn.addEventListener('click', function (e) {
    e.stopPropagation();
    setOpen(!isOpen());
  });
  panel.addEventListener('click', function (e) {
    if (e.target.closest('a')) setOpen(false);
  });
  document.addEventListener('keydown', function (e) {
    if (e.key === 'Escape' && isOpen()) { setOpen(false); btn.focus(); }
  });
  document.addEventListener('click', function (e) {
    if (isOpen() && !panel.contains(e.target) && !btn.contains(e.target)) setOpen(false);
  });
  window.addEventListener('resize', function () {
    if (window.innerWidth > 900 && isOpen()) setOpen(false);
  });
})();
