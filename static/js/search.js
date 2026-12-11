(function () {
  var me = document.currentScript, data = null;
  var q = document.getElementById('q'), res = document.getElementById('res'), cnt = document.getElementById('cnt');
  function esc(s) { return s.replace(/[&<>"]/g, function (c) { return {'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]; }); }
  function draw() {
    if (!data) return;
    var terms = q.value.toLowerCase().split(/\s+/).filter(Boolean);
    if (!terms.length) { res.innerHTML = ''; cnt.textContent = ''; return; }
    var hits = data.filter(function (p) {
      var t = (p.t + ' ' + p.c + ' ' + p.x).toLowerCase();
      return terms.every(function (w) { return t.indexOf(w) >= 0; });
    }).sort(function (a, b) {
      var ta = terms.every(function (w) { return a.t.toLowerCase().indexOf(w) >= 0; });
      var tb = terms.every(function (w) { return b.t.toLowerCase().indexOf(w) >= 0; });
      return (tb - ta) || (a.d < b.d ? 1 : -1);
    });
    cnt.textContent = hits.length + '개';
    res.innerHTML = hits.slice(0, 200).map(function (p) {
      return '<li><time>' + p.d.replace(/-/g, '.') + '</time><a href="' + p.u + '">' + esc(p.t) + '</a>' + (p.c ? '<span class="cats">' + esc(p.c) + '</span>' : '') + '</li>';
    }).join('');
  }
  fetch(me.getAttribute('data-index')).then(function (r) { return r.json(); }).then(function (d) {
    data = d;
    var u = new URLSearchParams(location.search).get('q');
    if (u) q.value = u;
    draw();
  });
  q.addEventListener('input', draw);
})();
