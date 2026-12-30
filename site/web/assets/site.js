// Zepa Web Docs — theme, mobile nav, search, copy, TOC, progress
(function () {
  var root = document.documentElement;
  var saved = null;
  try { saved = localStorage.getItem('zw-theme'); } catch (e) {}
  if (saved) root.dataset.theme = saved;
  else if (window.matchMedia && matchMedia('(prefers-color-scheme: dark)').matches) root.dataset.theme = 'dark';

  var sun = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"><circle cx="12" cy="12" r="4"/><path d="M12 2v2M12 20v2M4.9 4.9l1.4 1.4M17.7 17.7l1.4 1.4M2 12h2M20 12h2M4.9 19.1l1.4-1.4M17.7 6.3l1.4-1.4"/></svg>';
  var moon = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M21 12.8A9 9 0 1 1 11.2 3a7 7 0 0 0 9.8 9.8z"/></svg>';
  var t = document.getElementById('theme');
  function paintTheme() { if (t) t.innerHTML = root.dataset.theme === 'dark' ? sun : moon; }
  paintTheme();
  if (t) t.onclick = function () {
    var n = root.dataset.theme === 'dark' ? 'light' : 'dark';
    root.dataset.theme = n; paintTheme();
    try { localStorage.setItem('zw-theme', n); } catch (e) {}
  };

  // mobile sidebar drawer
  var menu = document.getElementById('menu');
  if (menu) menu.onclick = function () {
    var open = document.body.classList.toggle('nav-open');
    menu.setAttribute('aria-expanded', open ? 'true' : 'false');
  };
  document.querySelectorAll('aside.side a').forEach(function (a) {
    a.addEventListener('click', function () { document.body.classList.remove('nav-open'); });
  });

  // sidebar search (hide empty groups too)
  var s = document.getElementById('search');
  if (s) s.oninput = function () {
    var q = s.value.trim().toLowerCase();
    document.querySelectorAll('aside.side a').forEach(function (a) {
      a.style.display = a.textContent.toLowerCase().indexOf(q) >= 0 ? '' : 'none';
    });
    document.querySelectorAll('aside.side h4').forEach(function (h) {
      var n = h.nextElementSibling, any = false;
      while (n && n.tagName !== 'H4') {
        if (n.tagName === 'A' && n.style.display !== 'none') any = true;
        n = n.nextElementSibling;
      }
      h.style.display = any ? '' : 'none';
    });
  };

  // copy buttons on code blocks
  document.querySelectorAll('main pre').forEach(function (pre) {
    var wrap = document.createElement('div'); wrap.className = 'codewrap';
    pre.parentNode.insertBefore(wrap, pre); wrap.appendChild(pre);
    var b = document.createElement('button');
    b.className = 'copybtn'; b.type = 'button'; b.textContent = 'Copy';
    b.onclick = function () {
      var done = function () { b.textContent = 'Copied'; setTimeout(function () { b.textContent = 'Copy'; }, 1400); };
      if (navigator.clipboard && navigator.clipboard.writeText) navigator.clipboard.writeText(pre.innerText).then(done, done);
      else done();
    };
    wrap.appendChild(b);
  });

  // wrap tables for horizontal scroll on small screens
  document.querySelectorAll('main table').forEach(function (tb) {
    var wrap = document.createElement('div'); wrap.className = 'tablewrap';
    tb.parentNode.insertBefore(wrap, tb); wrap.appendChild(tb);
  });

  // right-rail "On this page" from h2s (subpages only: has breadcrumb)
  var main = document.querySelector('main');
  var layout = document.querySelector('.layout');
  if (main && layout && document.querySelector('.crumb')) {
    var heads = main.querySelectorAll('h2');
    if (heads.length >= 2) {
      var rail = document.createElement('aside'); rail.className = 'toc-rail';
      var my = root.lang === 'my';
      rail.innerHTML = '<h4>' + (my ? 'ဒီစာမျက်နှာမှာ' : 'On this page') + '</h4>';
      var links = [];
      heads.forEach(function (h, i) {
        if (!h.id) h.id = 's' + i;
        var a = document.createElement('a');
        a.href = '#' + h.id; a.textContent = h.textContent;
        rail.appendChild(a); links.push(a);
      });
      layout.appendChild(rail); layout.classList.add('has-toc');
      var spy = function () {
        var cur = 0;
        heads.forEach(function (h, i) { if (h.getBoundingClientRect().top <= 110) cur = i; });
        links.forEach(function (a, i) { a.classList.toggle('on', i === cur); });
      };
      document.addEventListener('scroll', spy, { passive: true }); spy();
    }
  }

  // reading progress + back to top
  var bar = document.createElement('div'); bar.id = 'progress'; document.body.appendChild(bar);
  var top = document.createElement('button');
  top.id = 'toTop'; top.type = 'button'; top.textContent = '↑'; top.setAttribute('aria-label', 'Back to top');
  top.onclick = function () { window.scrollTo({ top: 0, behavior: 'smooth' }); };
  document.body.appendChild(top);
  document.addEventListener('scroll', function () {
    var h = document.documentElement;
    var max = h.scrollHeight - h.clientHeight;
    bar.style.width = (max > 0 ? (h.scrollTop / max) * 100 : 0) + '%';
    top.classList.toggle('show', h.scrollTop > 600);
  }, { passive: true });
})();
