// Fönsterljuset på sidorna. Samma ljus som i filmen, men uträknat direkt i grafikkortet i stället för filmat.
// <div class="ljus" data-styrka="1" data-x="0.66"></div> får en duk. LJUS.satt({ sol, ljus }) ändrar alla på sidan mjukt.
// sol: 0 natt till 1 midsommarkväll. ljus: hur mycket stearinljuset lyser.
window.LJUS = (() => {
  const FS = `precision highp float;uniform vec2 R;uniform float sol,ljus,styrka,x,drag;
    float h(vec2 p){p=fract(p*vec2(123.34,456.21));p+=dot(p,p+45.32);return fract(p.x*p.y);}
    float n(vec2 p){vec2 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);return mix(mix(h(i),h(i+vec2(1,0)),f.x),mix(h(i+vec2(0,1)),h(i+vec2(1,1)),f.x),f.y);}
    float fbm(vec2 p){float a=.5,s=0.;for(int i=0;i<5;i++){s+=a*n(p);p=p*2.03+7.1;a*=.5;}return s;}
    float box(float v,float a,float b,float m){return smoothstep(a-m,a+m,v)*(1.-smoothstep(b-m,b+m,v));}
    void main(){
      vec2 p=(gl_FragCoord.xy-.5*R)/min(R.y,R.x*1.5);float sida=.5*R.x/min(R.y,R.x*1.5);
      vec2 q=p-vec2((x-.5)*2.*sida,.06);
      // lägre sol ger snedare och längre ljus
      float v=mix(.60,.16,sol)+drag*.10,c=cos(v),s=sin(v);q=mat2(c,s,-s,c)*q;
      float lang=mix(1.75,1.12,sol);q.x=q.x/lang+drag*.07;
      float bort=clamp(.5+q.x*.6,0.,1.),m=mix(.007,.036,bort);
      float ruta=0.;
      for(int i=0;i<3;i++){float a=-.60+float(i)*.41;for(int j=0;j<2;j++){float b=-.37+float(j)*.38;ruta+=box(q.x,a,a+.37,m)*box(q.y,b,b+.345,m);}}
      float sten=.90+.17*(fbm(p*2.3+3.)-.5)+.11*(fbm(p*17.)-.5)+.06*(n(p*240.)-.5);
      vec3 lag=vec3(.52,.19,.055),hog=vec3(.56,.385,.235),fg=mix(lag,hog,smoothstep(.1,.95,sol));
      float fall=mix(.55,1.,smoothstep(1.1,-.3,length(q-vec2(-.1,0.))));
      vec3 k=vec3(.046,.045,.049)*(.75+.5*sten);
      k+=fg*ruta*sten*fall*smoothstep(0.,.35,sol)*(.62+.38*sol)*styrka;
      // stearinljusets sken
      vec2 w=p-vec2((x-.5)*2.*sida+.05,-.30);float d=length(w*vec2(.8,1.25));
      k+=vec3(.62,.29,.09)*ljus*sten*(.80/(1.+9.*d*d)-.05)*step(d,1.2)*styrka;
      k=max(k,vec3(.03));k+=(h(gl_FragCoord.xy*.731)-.5)/170.;
      gl_FragColor=vec4(k,1.);
    }`;
  const lugn = matchMedia('(prefers-reduced-motion: reduce)').matches;
  let nu = { sol: 0.45, ljus: 0.35 }, mal = { ...nu }, raf = 0, forst = true;
  const dukar = [...document.querySelectorAll('.ljus')].map((ram) => {
    const duk = document.createElement('canvas'); duk.setAttribute('aria-hidden', 'true');
    const gl = duk.getContext('webgl', { alpha: false, antialias: false, depth: false, powerPreference: 'low-power', preserveDrawingBuffer: true });
    if (!gl) return null; // utan WebGL syns den mörka toningen i styles.css
    const o = { ram, duk, gl, syns: true, styrka: +(ram.dataset.styrka || 1), x: +(ram.dataset.x || 0.66), fast: 'fast' in ram.dataset };
    const bygg = () => {
      const pr = gl.createProgram();
      for (const [t, k] of [[gl.VERTEX_SHADER, 'attribute vec2 p;void main(){gl_Position=vec4(p,0.,1.);}'], [gl.FRAGMENT_SHADER, FS]]) { const s = gl.createShader(t); gl.shaderSource(s, k); gl.compileShader(s); gl.attachShader(pr, s); }
      gl.linkProgram(pr); if (!gl.getProgramParameter(pr, gl.LINK_STATUS)) return false;
      gl.useProgram(pr); gl.bindBuffer(gl.ARRAY_BUFFER, gl.createBuffer()); gl.bufferData(gl.ARRAY_BUFFER, new Float32Array([-1, -1, 3, -1, -1, 3]), gl.STATIC_DRAW);
      const l = gl.getAttribLocation(pr, 'p'); gl.enableVertexAttribArray(l); gl.vertexAttribPointer(l, 2, gl.FLOAT, false, 0, 0);
      o.U = Object.fromEntries(['R', 'sol', 'ljus', 'styrka', 'x', 'drag'].map((k) => [k, gl.getUniformLocation(pr, k)])); return true;
    };
    if (!bygg()) return null;
    duk.addEventListener('webglcontextlost', (e) => { e.preventDefault(); o.U = null; }); duk.addEventListener('webglcontextrestored', () => { bygg(); begar(); });
    ram.append(duk); return o;
  }).filter(Boolean);
  function rita(o) {
    if (!o.U || !o.syns) return;
    const r = o.ram.getBoundingClientRect(); if (!r.width) return;
    const k = Math.min(1, 1100 / Math.max(r.width, r.height)), b = Math.round(r.width * k), h = Math.round(r.height * k), { gl, U } = o; // ljuset är mjukt, full upplösning behövs inte
    if (o.duk.width !== b || o.duk.height !== h) { o.duk.width = b; o.duk.height = h; gl.viewport(0, 0, b, h); }
    const drag = lugn ? 0 : o.fast ? Math.min(1.5, scrollY / innerHeight * 0.4) : Math.max(-1, Math.min(1, (innerHeight / 2 - r.top - r.height / 2) / innerHeight));
    gl.uniform2f(U.R, b, h); gl.uniform1f(U.sol, nu.sol); gl.uniform1f(U.ljus, nu.ljus); gl.uniform1f(U.styrka, o.styrka * (o.fast ? 1 - 0.5 * Math.min(1, scrollY / innerHeight) : 1)); gl.uniform1f(U.x, r.width < 760 ? Math.min(o.x, 0.56) : o.x); gl.uniform1f(U.drag, drag);
    gl.drawArrays(gl.TRIANGLES, 0, 3);
  }
  function steg() {
    raf = 0; let kvar = false;
    for (const n of ['sol', 'ljus']) { const d = mal[n] - nu[n]; if (Math.abs(d) < 0.002 || lugn || forst) nu[n] = mal[n]; else { nu[n] += d * 0.075; kvar = true; } }
    dukar.forEach(rita); if (kvar) begar();
  }
  function begar() { if (!raf) raf = requestAnimationFrame(steg); }
  const se = new IntersectionObserver((e) => { e.forEach((x) => { const o = dukar.find((d) => d.ram === x.target); if (o) o.syns = x.isIntersecting; }); begar(); }, { rootMargin: '20%' });
  dukar.forEach((o) => se.observe(o.ram));
  addEventListener('scroll', () => { if (dukar.length) begar(); }, { passive: true }); addEventListener('resize', begar, { passive: true });
  requestAnimationFrame(() => requestAnimationFrame(() => { forst = false; }));
  return { satt(m) { mal = { ...mal, ...m }; begar(); } };
})();
