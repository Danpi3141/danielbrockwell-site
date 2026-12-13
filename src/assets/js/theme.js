(function () {
  // Light or dark: the device's choice unless the footer button picked the other one. Only a pick
  // is kept (localStorage 'theme'); picking the device's own again forgets it. Inlined in <head>.
  var d = document.documentElement, m = matchMedia('(prefers-color-scheme: dark)');
  try { var t = localStorage.getItem('theme'); if (t === 'light' || t === 'dark') d.setAttribute('data-theme', t); } catch (e) {}
  d.classList.add('js');
  document.addEventListener('click', function (e) {
    if (!e.target.closest || !e.target.closest('.theme-toggle')) return;
    var dev = m.matches ? 'dark' : 'light', next = (d.getAttribute('data-theme') || dev) === 'dark' ? 'light' : 'dark';
    try {
      if (next === dev) { d.removeAttribute('data-theme'); localStorage.removeItem('theme'); }
      else { d.setAttribute('data-theme', next); localStorage.setItem('theme', next); }
    } catch (e) { if (next === dev) d.removeAttribute('data-theme'); else d.setAttribute('data-theme', next); }
  });
})();
