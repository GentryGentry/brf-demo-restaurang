// Skrollstyrd film. Skrollen bestämmer var i filmen man är, grafikkortet räknar fram rörelsen mellan rutorna.
// Sidan har <section class="film"> med .scen, canvas och .kap[data-fran][data-till]. window.FILM kommer från film/data.js.
(() => {
  const film = document.querySelector('.film'), D = window.FILM;
  if (!film || !D) return;
  const scen = film.querySelector('.scen'), duk = film.querySelector('canvas'), kap = [...film.querySelectorAll('.kap')], mapp = film.dataset.mapp || 'film/';
  const lugn = matchMedia('(prefers-reduced-motion: reduce)').matches || navigator.connection?.saveData === true;
  const klam = (x, a = 0, b = 1) => Math.min(b, Math.max(a, x));
  // Skroll till filmtid. Farten går ner mot noll vid stoppen, men aldrig i starten.
  const VAG = D.vag, lut = VAG.slice(1).map((v, i) => (v[1] - VAG[i][1]) / (v[0] - VAG[i][0]));
  const tang = VAG.map((_, i) => (i && i < lut.length && lut[i - 1] * lut[i] > 0 ? 2 / (1 / lut[i - 1] + 1 / lut[i]) : 0));
  tang[0] = lut[0] * 1.4;
  function tidAv(p) {
    let i = 0; while (i < VAG.length - 2 && p > VAG[i + 1][0]) i++;
    const h = VAG[i + 1][0] - VAG[i][0], u = klam((p - VAG[i][0]) / h), v = u * u, w = v * u;
    return klam((2 * w - 3 * v + 1) * VAG[i][1] + (w - 2 * v + u) * h * tang[i] + (3 * v - 2 * w) * VAG[i + 1][1] + (w - v) * h * tang[i + 1]);
  }

  // ---- Ritning ----
  const FB = 96, FH = 54, STEG = 4 + FB * FH * 2, GLES = 10;
  let gl, U, tid2d = null, texturer = new Map(), slag = 0;
  const VS = 'attribute vec2 p;uniform vec2 k,o;varying vec2 u;void main(){u=vec2(p.x,1.-p.y);gl_Position=vec4((p*2.-1.)*k+o,0.,1.);}';
  const FS = `precision highp float;varying vec2 u;uniform sampler2D A,B,F;uniform float t;uniform vec2 sk;
    float inne(vec2 q){vec2 s=step(vec2(0.),q)*step(q,vec2(1.));return s.x*s.y;}
    void main(){
      if(t<=0.){gl_FragColor=vec4(texture2D(A,u).rgb,1.);return;}
      vec2 m=(texture2D(F,u).ra*255.-128.)/127.*sk,a=u-t*m,b=u+(1.-t)*m;
      float w=mix(t,mix(1.,t,inne(a)),step(.5,inne(b)));
      gl_FragColor=vec4(mix(texture2D(A,a).rgb,texture2D(B,b).rgb,w),1.);
    }`;
  function startaGl() {
    gl = duk.getContext('webgl', { alpha: false, antialias: false, depth: false, powerPreference: 'high-performance' });
    if (!gl) { tid2d = duk.getContext('2d', { alpha: false }); return; }
    const pr = gl.createProgram();
    for (const [typ, kod] of [[gl.VERTEX_SHADER, VS], [gl.FRAGMENT_SHADER, FS]]) { const x = gl.createShader(typ); gl.shaderSource(x, kod); gl.compileShader(x); gl.attachShader(pr, x); }
    gl.linkProgram(pr); gl.useProgram(pr);
    gl.bindBuffer(gl.ARRAY_BUFFER, gl.createBuffer()); gl.bufferData(gl.ARRAY_BUFFER, new Float32Array([0, 0, 1, 0, 0, 1, 1, 1]), gl.STATIC_DRAW);
    const l = gl.getAttribLocation(pr, 'p'); gl.enableVertexAttribArray(l); gl.vertexAttribPointer(l, 2, gl.FLOAT, false, 0, 0);
    U = Object.fromEntries(['k', 'o', 'A', 'B', 'F', 't', 'sk'].map((n) => [n, gl.getUniformLocation(pr, n)]));
    gl.uniform1i(U.A, 0); gl.uniform1i(U.B, 1); gl.uniform1i(U.F, 2); gl.pixelStorei(gl.UNPACK_ALIGNMENT, 1);
    texturer = new Map();
  }
  duk.addEventListener('webglcontextlost', (e) => { e.preventDefault(); gl = null; });
  duk.addEventListener('webglcontextrestored', () => { startaGl(); gl?.viewport(0, 0, duk.width, duk.height); begar(); });
  function textur(namn, kalla) {
    let o = texturer.get(namn);
    if (!o) {
      if (texturer.size > 24) { let g; for (const [k, v] of texturer) if (v.slag < slag - 1 && typeof k === typeof namn && (g === undefined || v.slag < texturer.get(g).slag)) g = k; if (g !== undefined) { o = texturer.get(g); texturer.delete(g); } }
      o ??= { tex: gl.createTexture() };
      gl.activeTexture(gl.TEXTURE3); gl.bindTexture(gl.TEXTURE_2D, o.tex);
      if (kalla instanceof Uint8Array) gl.texImage2D(gl.TEXTURE_2D, 0, gl.LUMINANCE_ALPHA, FB, FH, 0, gl.LUMINANCE_ALPHA, gl.UNSIGNED_BYTE, kalla);
      else gl.texImage2D(gl.TEXTURE_2D, 0, gl.RGBA, gl.RGBA, gl.UNSIGNED_BYTE, kalla);
      for (const [k, v] of [[gl.TEXTURE_MIN_FILTER, gl.LINEAR], [gl.TEXTURE_MAG_FILTER, gl.LINEAR], [gl.TEXTURE_WRAP_S, gl.CLAMP_TO_EDGE], [gl.TEXTURE_WRAP_T, gl.CLAMP_TO_EDGE]]) gl.texParameteri(gl.TEXTURE_2D, k, v);
      texturer.set(namn, o);
    }
    o.slag = slag; return o.tex;
  }
  let zoom = [1, 0, 0]; // skala och förskjutning av bildens mitt i andelar av rutan
  const fond = (D.fond || [0, 0, 0]);
  function lagg(nA, A, par) {
    const { w, h } = set, s = Math.max(duk.width / w, duk.height / h) * zoom[0];
    if (tid2d) { tid2d.fillStyle = `rgb(${fond})`; tid2d.fillRect(0, 0, duk.width, duk.height); tid2d.drawImage(par && par.t > 0.5 ? par.B : A, (duk.width - w * s) / 2 + zoom[1] * duk.width, (duk.height - h * s) / 2 + zoom[2] * duk.height, w * s, h * s); return; }
    if (!gl) return;
    const tA = textur(nA, A), tB = par && textur(par.nB, par.B), tF = par && textur('f' + nA, par.f);
    gl.activeTexture(gl.TEXTURE0); gl.bindTexture(gl.TEXTURE_2D, tA);
    if (par) { gl.activeTexture(gl.TEXTURE1); gl.bindTexture(gl.TEXTURE_2D, tB); gl.activeTexture(gl.TEXTURE2); gl.bindTexture(gl.TEXTURE_2D, tF); gl.uniform2f(U.sk, par.sk / w, par.sk / h); }
    gl.uniform2f(U.k, w * s / duk.width, h * s / duk.height); gl.uniform2f(U.o, zoom[1] * 2, -zoom[2] * 2); gl.uniform1f(U.t, par ? par.t : 0);
    gl.clearColor(fond[0] / 255, fond[1] / 255, fond[2] / 255, 1); gl.clear(gl.COLOR_BUFFER_BIT);
    gl.drawArrays(gl.TRIANGLE_STRIP, 0, 4);
  }

  // ---- Rutorna: de första och var tionde hämtas först, sedan tätare. De packas upp i egna trådar. ----
  let form = '', set, blobbar = [], klara = new Map(), floden = null, omgang = 0, tradar = null, tur = 0, saknas = false, nuI = 0;
  function framme(min, i, b) { if (min !== omgang) return b?.close(); if (b) { klara.set(i, b); if (saknas) begar(); } else klara.delete(i); }
  const sjalv = (g, i) => createImageBitmap(blobbar[i]).then((b) => framme(g, i, b), () => framme(g, i, null));
  function packaUpp(i) {
    if (i < 0 || i >= set.n || klara.has(i) || !blobbar[i]) return;
    if (!tradar) {
      try {
        const kod = URL.createObjectURL(new Blob(['onmessage=async({data:[g,i,b]})=>{try{const m=await createImageBitmap(b,{premultiplyAlpha:"none",colorSpaceConversion:"none"}).catch(()=>createImageBitmap(b));postMessage([g,i,m],[m])}catch{postMessage([g,i,null])}}'], { type: 'text/javascript' }));
        tradar = [0, 1, 2].map(() => { const w = new Worker(kod); w.onmessage = ({ data: [g, j, m] }) => (m || g !== omgang ? framme(g, j, m) : sjalv(g, j)); w.onerror = () => { tradar = []; for (const [k, v] of klara) if (!v) klara.delete(k); begar(); }; return w; });
      } catch { tradar = []; }
    }
    klara.set(i, null);
    if (tradar.length) tradar[tur++ % tradar.length].postMessage([omgang, i, blobbar[i]]); else sjalv(omgang, i);
  }
  async function laddaFilm() {
    const min = ++omgang, f = form;
    laddaRorelse(min, f);
    for (let del = 0; del < 3 && min === omgang; del++) {
      try {
        const lasare = (await fetch(`${mapp}${f}${del}.bin?v=${D.ver}`)).body.getReader();
        let bitar = [], har = 0, behov = 6;
        for (;;) {
          const { done, value } = await lasare.read();
          if (min !== omgang) return lasare.cancel();
          if (done) break;
          bitar.push(value); har += value.length;
          if (har < behov) continue;
          const buf = new Uint8Array(har); let o = 0; for (const b of bitar) { buf.set(b, o); o += b.length; }
          o = 0; behov = 6;
          while (buf.length - o >= 6) {
            const v = new DataView(buf.buffer, o), i = v.getUint16(0, true), n = v.getUint32(2, true);
            if (buf.length - o - 6 < n) { behov = n + 6; break; }
            blobbar[i] = new Blob([buf.subarray(o + 6, o + 6 + n)], { type: 'image/avif' }); o += 6 + n;
            if (i % GLES === 0 || Math.abs(i - nuI) < 8) packaUpp(i);
          }
          bitar = [buf.slice(o)]; har = bitar[0].length; if (saknas) begar();
        }
      } catch { /* saknas en fil visas närmaste ruta i stället */ }
    }
  }
  async function laddaRorelse(min, f) {
    try {
      let b = await (await fetch(`${mapp}${f}-rorelse.bin?v=${D.ver}`)).arrayBuffer();
      const h = new Uint8Array(b, 0, 2);
      if (h[0] === 0x1f && h[1] === 0x8b) b = await new Response(new Blob([b]).stream().pipeThrough(new DecompressionStream('gzip'))).arrayBuffer();
      if (min === omgang) { floden = b; begar(); }
    } catch { /* utan rörelse visas närmaste ruta */ }
  }
  function stada(i) {
    nuI = i;
    for (let k = 0; k <= 10; k++) { packaUpp(i + k * riktning); if (k < 5) packaUpp(i - k * riktning); }
    if (klara.size > 34) for (const [k, b] of klara) if (b && k % GLES && Math.abs(k - i) > 14) { b.close(); klara.delete(k); }
  }

  // ---- Varje bildruta ----
  let nuP = 0, malP = 0, nuT = 0, riktning = 1, raf = 0, W = 0, H = 0, forra = 0;
  function rita() {
    if (!W) return; slag++;
    const T = D.tider[form]; let a = 0, b = T.length - 1;
    while (b - a > 1) { const m = (a + b) >> 1; if (T[m] <= nuT) a = m; else b = m; }
    const t = klam((nuT - T[a]) / (T[b] - T[a])); stada(t < 0.5 ? a : b);
    const A = klara.get(a), B = klara.get(b); saknas = !(A && B && floden);
    if (!saknas && gl) {
      lagg(a, A, { nB: b, B, f: new Uint8Array(floden, a * STEG + 4, FB * FH * 2), sk: new DataView(floden).getFloat32(a * STEG, true), t });
      const n = b + riktning; if (klara.get(n) && !texturer.has(n)) textur(n, klara.get(n));
      duk.style.opacity = 1; return;
    }
    const i = t < 0.5 ? a : b;
    for (let d = 0; d < set.n; d++) for (const j of [i - d, i + d]) { const k = klara.get(j); if (k) { lagg(j, k); duk.style.opacity = 1; return; } }
  }
  // Närbild: data-zoom="skala x y x y" på ett kapitel (punkt i bilden, först liggande och sedan stående format)
  const narbild = kap.map((k) => { const z = k.dataset.zoom?.split(' ').map(Number), a = +k.dataset.fran, b = +k.dataset.till; return { a, b, z }; }), harZoom = narbild.some((k) => k.z);
  function zooma() {
    if (!harZoom || lugn) return;
    const at = (k, u) => (k.z ? [k.z[0] * (k.b > 1 ? 1 : 0.95 + 0.1 * u), ...(form === 'l' ? k.z.slice(1, 3) : k.z.slice(3, 5)), 1] : [1, 0, 0, 0]);
    let i = 0; while (i < narbild.length - 1 && nuP > narbild[i + 1].a) i++;
    const A = at(narbild[i], klam((nuP - narbild[i].a) / (narbild[i].b - narbild[i].a))), B = i < narbild.length - 1 ? at(narbild[i + 1], 0) : A, slut = narbild[i].b, start = narbild[i + 1]?.a ?? 9;
    const q = klam((nuP - slut) / (start - slut)), m = q * q * (3 - 2 * q);
    const lada = Math.max(W / set.w, H / set.h), ruta = ([z, x, y, pa]) => { // var bilden hamnar för ett kapitel
      if (!pa) return [1, 0, 0];
      const f = [form === 'l' ? 0.73 : 0.5, form === 'l' ? 0.5 : 0.36];
      return [z, f[0] - 0.5 - z * (x - 0.5) * set.w * lada / W, f[1] - 0.5 - z * (y - 0.5) * set.h * lada / H];
    }, a = ruta(A), b = ruta(B);
    zoom = a.map((e, j) => e + (b[j] - e) * m);
  }
  function kapitel() { for (const k of kap) { const pa = nuP >= +k.dataset.fran && nuP <= +k.dataset.till; if (k.classList.contains('syns') !== pa) { k.classList.toggle('syns', pa); k.inert = !pa; } } }
  function begar() { if (!raf) raf = requestAnimationFrame(steg); }
  function steg(nu) {
    raf = 0;
    const dt = Math.min(50, nu - forra || 16); forra = nu;
    const d = malP - nuP; if (Math.abs(d) > 1e-5) riktning = Math.sign(d);
    nuP = lugn || Math.abs(d) < 0.00004 ? malP : nuP + d * (1 - Math.exp(-dt / 95));
    if (lugn) { // ingen rörelse: hoppa mellan stoppen
      const k = kap.find((q) => nuP <= +q.dataset.till) || kap.at(-1); nuT = tidAv(klam((+k.dataset.fran + +k.dataset.till) / 2));
    } else nuT = tidAv(nuP);
    zooma(); rita(); kapitel(); film.style.setProperty('--p', nuP.toFixed(4));
    if (nuP !== malP) begar(); else forra = 0;
  }
  function matt() {
    W = scen.clientWidth; H = scen.clientHeight;
    const f = W / H < 0.9 ? 'p' : 'l', S = D.matt[f], tat = Math.max(1, Math.min(devicePixelRatio || 1, (f === 'l' ? 1920 : 1080) / W));
    const nb = Math.round(W * tat), nh = Math.round(H * tat);
    if (duk.width !== nb || duk.height !== nh) { duk.width = nb; duk.height = nh; gl?.viewport(0, 0, nb, nh); }
    if (f !== form) { form = f; set = { n: D.tider[f].length, w: S[0], h: S[1] }; blobbar = Array(set.n); klara.forEach((b) => b?.close()); klara = new Map(); floden = null; texturer.forEach((o) => gl?.deleteTexture(o.tex)); texturer.clear(); omgang++; if (igang) laddaFilm(); }
    scrolla();
  }
  function scrolla() { const r = film.getBoundingClientRect(); malP = klam(-r.top / (r.height - H)); begar(); }
  let igang = false;
  startaGl(); matt(); nuP = malP; kapitel();
  addEventListener('resize', matt, { passive: true }); addEventListener('scroll', scrolla, { passive: true });
  const starta = () => { if (!igang) { igang = true; laddaFilm(); } };
  if (document.readyState === 'complete') starta(); else addEventListener('load', starta, { once: true });
})();
