/* Homepage particle network: drifting nodes joined by faint lines, fixed behind all content.
   Rewritten from the NeuralNetwork canvas removed in fcbcd7d, using the parameters of 2bc55a0
   (distance 180px, node radius 2.5-5px, node opacity .5-.9, line opacity .4). */
(function () {
  var canvas = document.getElementById('home-bg');
  if (!canvas || !canvas.getContext) return;
  var ctx = canvas.getContext('2d');
  var reduce = matchMedia('(prefers-reduced-motion: reduce)').matches;
  var DIST = 180, nodes = [], w = 0, h = 0, dpr = 1, raf = 0, t = 0;
  var NODE_RGB = '90,110,150', LINE_RGB = '224,17,95';

  function count() { return innerWidth < 600 ? 22 : 40; }

  function init() {
    dpr = Math.min(window.devicePixelRatio || 1, 2);
    var nw = innerWidth, nh = innerHeight;
    canvas.width = Math.round(nw * dpr);
    canvas.height = Math.round(nh * dpr);
    ctx.setTransform(dpr, 0, 0, dpr, 0, 0);
    var n = count();
    if (!nodes.length) {
      for (var i = 0; i < n; i++) nodes.push(make(nw, nh));
    } else {
      nodes.forEach(function (o) { o.x = o.x / w * nw; o.y = o.y / h * nh; });
      while (nodes.length > n) nodes.pop();
      while (nodes.length < n) nodes.push(make(nw, nh));
    }
    w = nw; h = nh;
    if (reduce) draw();
  }

  function make(nw, nh) {
    return { x: Math.random() * nw, y: Math.random() * nh,
      vx: (Math.random() - .5) * .5, vy: (Math.random() - .5) * .5,
      r: 2.5 + Math.random() * 2.5, a: .5 + Math.random() * .4, p: Math.random() * 6.28 };
  }

  function draw() {
    ctx.clearRect(0, 0, w, h);
    var i, j, a, b, dx, dy, d, k;
    ctx.lineWidth = 1;
    for (i = 0; i < nodes.length; i++) {
      a = nodes[i];
      for (j = i + 1; j < nodes.length; j++) {
        b = nodes[j]; dx = a.x - b.x; dy = a.y - b.y; d = Math.sqrt(dx * dx + dy * dy);
        if (d < DIST) {
          k = (1 - d / DIST) * .6;
          ctx.strokeStyle = 'rgba(' + LINE_RGB + ',' + k.toFixed(3) + ')';
          ctx.beginPath(); ctx.moveTo(a.x, a.y); ctx.lineTo(b.x, b.y); ctx.stroke();
        }
      }
    }
    for (i = 0; i < nodes.length; i++) {
      a = nodes[i];
      k = a.a * (reduce ? 1 : .75 + .25 * Math.sin(t * .02 + a.p)) * .85;
      ctx.fillStyle = 'rgba(' + NODE_RGB + ',' + k.toFixed(3) + ')';
      ctx.beginPath(); ctx.arc(a.x, a.y, a.r, 0, 6.2832); ctx.fill();
    }
  }

  function step() {
    t++;
    for (var i = 0; i < nodes.length; i++) {
      var o = nodes[i];
      o.x += o.vx; o.y += o.vy;
      if (o.x < 0) o.x = w; else if (o.x > w) o.x = 0;
      if (o.y < 0) o.y = h; else if (o.y > h) o.y = 0;
    }
    draw();
    raf = requestAnimationFrame(step);
  }

  function start() { if (!raf && !reduce && document.visibilityState === 'visible') raf = requestAnimationFrame(step); }
  function stop() { if (raf) { cancelAnimationFrame(raf); raf = 0; } }

  var rt = 0;
  addEventListener('resize', function () { clearTimeout(rt); rt = setTimeout(init, 120); });
  document.addEventListener('visibilitychange', function () { document.visibilityState === 'visible' ? start() : stop(); });
  init();
  if (reduce) draw(); else start();
})();
