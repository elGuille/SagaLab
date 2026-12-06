/* Homepage background: soft drifting dust on a curl-noise flow field, 3 depth layers, no lines.
   Fixed canvas behind all content. Pointer gives a small eased parallax per layer. */
(function () {
  var canvas = document.getElementById('home-bg');
  if (!canvas || !canvas.getContext) return;
  var ctx = canvas.getContext('2d');
  var reduce = matchMedia('(prefers-reduced-motion: reduce)').matches;
  var w = 0, h = 0, dpr = 1, raf = 0, last = 0, time = 0, P = [];
  var mx = 0, my = 0, px = 0, py = 0;
  var GREY = '60,70,90', PINK = '224,17,95';
  // layers: size multiplier, alpha multiplier, speed, parallax px
  var L = [
    { r: .7, a: .85, v: .55, par: 4 },
    { r: 1.2, a: 1.1, v: .8, par: 9 },
    { r: 1.8, a: 1.3, v: 1.1, par: 16 }
  ];

  // compact 3D value noise (smooth, no allocations)
  var perm = new Uint8Array(512), val = new Float32Array(256);
  (function () {
    var s = 1337, i, j, t;
    function rnd() { s = (s * 16807) % 2147483647; return s / 2147483647; }
    for (i = 0; i < 256; i++) { perm[i] = i; val[i] = rnd() * 2 - 1; }
    for (i = 255; i > 0; i--) { j = (rnd() * (i + 1)) | 0; t = perm[i]; perm[i] = perm[j]; perm[j] = t; }
    for (i = 0; i < 256; i++) perm[i + 256] = perm[i];
  })();
  function fade(t) { return t * t * t * (t * (t * 6 - 15) + 10); }
  function noise(x, y, z) {
    var xi = Math.floor(x), yi = Math.floor(y), zi = Math.floor(z);
    var xf = x - xi, yf = y - yi, zf = z - zi;
    xi &= 255; yi &= 255; zi &= 255;
    var u = fade(xf), v = fade(yf), q = fade(zf);
    var a = perm[xi] + yi, b = perm[xi + 1] + yi;
    var aa = perm[a] + zi, ab = perm[a + 1] + zi, ba = perm[b] + zi, bb = perm[b + 1] + zi;
    var x1 = val[perm[aa]] + u * (val[perm[ba]] - val[perm[aa]]);
    var x2 = val[perm[ab]] + u * (val[perm[bb]] - val[perm[ab]]);
    var x3 = val[perm[aa + 1]] + u * (val[perm[ba + 1]] - val[perm[aa + 1]]);
    var x4 = val[perm[ab + 1]] + u * (val[perm[bb + 1]] - val[perm[ab + 1]]);
    var y1 = x1 + v * (x2 - x1), y2 = x3 + v * (x4 - x3);
    return y1 + q * (y2 - y1);
  }

  function count() { return innerWidth < 600 ? 60 : 160; }

  function make(o) {
    var r = Math.random();
    o.layer = r < .3 ? 0 : r < .7 ? 1 : 2;
    o.x = Math.random() * w; o.y = Math.random() * h;
    o.pink = Math.random() < .12;
    o.base = (o.pink ? .3 : .2) + Math.random() * (o.pink ? .2 : .3); // alpha .12-.45
    o.r = L[o.layer].r * (.8 + Math.random() * .5);
    o.p = Math.random() * 6.28;
    o.col = 'rgba(' + (o.pink ? PINK : GREY) + ',';
    return o;
  }

  function init() {
    dpr = Math.min(window.devicePixelRatio || 1, 2);
    var nw = innerWidth, nh = innerHeight;
    canvas.width = Math.round(nw * dpr);
    canvas.height = Math.round(nh * dpr);
    ctx.setTransform(dpr, 0, 0, dpr, 0, 0);
    var n = count();
    if (!P.length) { w = nw; h = nh; for (var i = 0; i < n; i++) P.push(make({})); }
    else {
      P.forEach(function (o) { o.x = o.x / w * nw; o.y = o.y / h * nh; });
      w = nw; h = nh;
      while (P.length > n) P.pop();
      while (P.length < n) P.push(make({}));
    }
    draw();
  }

  // mask: lower alpha over the hero text (left ~45% of first viewport)
  function mask(x, y) {
    var m = 1;
    if (x < w * .5 && y < h * .95) {
      var fx = x < w * .45 ? 1 : 1 - (x - w * .45) / (w * .05);
      m = 1 - .5 * fx;
    }
    var e = Math.min(x, y, w - x, h - y) / 60; // soft edge fade
    return e < 1 ? m * Math.max(e, 0) : m;
  }

  function draw() {
    ctx.clearRect(0, 0, w, h);
    var i, o, l, k, ox, oy, pulse;
    for (i = 0; i < P.length; i++) {
      o = P[i]; l = L[o.layer];
      ox = o.x + px * l.par; oy = o.y + py * l.par;
      pulse = reduce ? 1 : .8 + .2 * Math.sin(time * .6 + o.p);
      k = o.base * l.a * pulse * mask(ox, oy);
      if (k < .005) continue;
      ctx.fillStyle = o.col + k.toFixed(3) + ')';
      ctx.beginPath(); ctx.arc(ox, oy, o.r, 0, 6.2832); ctx.fill();
    }
  }

  var S = .0016, E = 1; // field scale, epsilon
  function step(ts) {
    var dt = Math.min((ts - last) / 1000 || .016, .05); last = ts;
    time += dt;
    px += (mx - px) * .05; py += (my - py) * .05;
    var tz = time * .06, i, o, l, x, y, dx, dy, vx, vy;
    for (i = 0; i < P.length; i++) {
      o = P[i]; l = L[o.layer];
      x = o.x * S; y = o.y * S;
      // curl of scalar noise: (dn/dy, -dn/dx)
      dx = noise(x + .002, y, tz) - noise(x - .002, y, tz);
      dy = noise(x, y + .002, tz) - noise(x, y - .002, tz);
      vx = dy * 90 * l.v; vy = -dx * 90 * l.v;
      o.x += (vx + 6 * l.v) * dt * 5; o.y += (vy - 2 * l.v) * dt * 5;
      if (o.x < -10) o.x += w + 20; else if (o.x > w + 10) o.x -= w + 20;
      if (o.y < -10) o.y += h + 20; else if (o.y > h + 10) o.y -= h + 20;
    }
    draw();
    raf = requestAnimationFrame(step);
  }

  function start() { if (!raf && !reduce && document.visibilityState === 'visible') { last = performance.now(); raf = requestAnimationFrame(step); } }
  function stop() { if (raf) { cancelAnimationFrame(raf); raf = 0; } }

  var rt = 0;
  addEventListener('resize', function () { clearTimeout(rt); rt = setTimeout(init, 120); });
  document.addEventListener('visibilitychange', function () { document.visibilityState === 'visible' ? start() : stop(); });
  if (!reduce && matchMedia('(pointer:fine)').matches) {
    addEventListener('pointermove', function (e) { mx = e.clientX / innerWidth - .5; my = e.clientY / innerHeight - .5; }, { passive: true });
  }
  init();
  start();
})();
