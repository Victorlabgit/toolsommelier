// La lumière de Tool Sommelier : un voile de couleurs vivant, peint avec les teintes d'un film.
// <canvas class="lumiere" data-c="#fond,#a,#b,#c" data-e="1"> ; data-e : 1 = texte blanc en haut, -1 = texte noir en haut ; 2 et -2 = texte partout.
window.rvb = h => [1, 3, 5].map(i => parseInt(h.slice(i, i + 2), 16) / 255);
window.lampe = (() => {
  const W = 760, H = 520, cv = document.createElement("canvas"); cv.width = W; cv.height = H;
  const gl = cv.getContext("webgl", { alpha: false, antialias: false, preserveDrawingBuffer: true });
  if (!gl) return null;
  const FRAG = `precision highp float;uniform vec2 r;uniform float t,m,e;uniform vec3 f,a,b,c;
    float h(vec2 p){p=fract(p*vec2(123.34,456.21));p+=dot(p,p+45.32);return fract(p.x*p.y);}
    float n(vec2 p){vec2 i=floor(p),u=fract(p);u=u*u*u*(u*(u*6.-15.)+10.);return mix(mix(h(i),h(i+vec2(1,0)),u.x),mix(h(i+vec2(0,1)),h(i+vec2(1,1)),u.x),u.y);}
    float g(vec2 p){return n(p)*.62+n(p*2.03+3.1)*.27+n(p*4.1+7.7)*.11;}
    void main(){vec2 p=gl_FragCoord.xy/r,q=vec2(p.x*r.x/r.y,p.y);
      mat2 R=mat2(.80,.60,-.60,.80);vec2 s=R*q;
      float w=g(s*vec2(.9,1.5)+vec2(t*.05,-t*.04));
      vec2 k=s+vec2(w*.9,w*.55);
      float x=g(k*vec2(.75,3.4)+vec2(-t*.045,t*.03)+m);
      float y=g(k*vec2(.55,2.3)+vec2(t*.035,t*.05)+m+11.);
      float z=g(k*vec2(1.1,5.2)+m+23.);
      vec3 o=mix(f,a,smoothstep(.34,.70,x));
      o=mix(o,b,smoothstep(.50,.78,y)*smoothstep(.28,.62,z));
      o=mix(o,c,smoothstep(.60,.86,x*.55+y*.62)*.85);
      float l=dot(o,vec3(.299,.587,.114)),zt=smoothstep(.22,.46,p.y);
      if(abs(e)>1.5)zt=1.;
      if(e>.5){float cap=mix(1.,.47,zt);o*=min(1.,cap/max(l,.001));}
      if(e<-.5){float bas=mix(0.,.60,zt);o+=max(0.,bas-l);}
      gl_FragColor=vec4(o,1.);}`;
  const pr = gl.createProgram();
  for (const [ty, src] of [[gl.VERTEX_SHADER, "attribute vec2 p;void main(){gl_Position=vec4(p,0,1);}"], [gl.FRAGMENT_SHADER, FRAG]]) {
    const s = gl.createShader(ty); gl.shaderSource(s, src); gl.compileShader(s);
    if (!gl.getShaderParameter(s, gl.COMPILE_STATUS)) { console.warn(gl.getShaderInfoLog(s)); return null; }
    gl.attachShader(pr, s);
  }
  gl.linkProgram(pr); gl.useProgram(pr);
  gl.bindBuffer(gl.ARRAY_BUFFER, gl.createBuffer()); gl.bufferData(gl.ARRAY_BUFFER, new Float32Array([-1, -1, 3, -1, -1, 3]), gl.STATIC_DRAW);
  const lp = gl.getAttribLocation(pr, "p"); gl.enableVertexAttribArray(lp); gl.vertexAttribPointer(lp, 2, gl.FLOAT, false, 0, 0);
  const u = Object.fromEntries("rtmfabce".split("").map(k => [k, gl.getUniformLocation(pr, k)]));
  return (cible, cols, t, m = 0, e = 0) => {
    const cw = cible.clientWidth, ch = cible.clientHeight; if (!cw || !ch) return;
    const d = Math.max(cw / W, ch / H, 1), w = Math.max(2, Math.round(cw / d)), hh = Math.max(2, Math.round(ch / d));
    if (cible.width !== w || cible.height !== hh) { cible.width = w; cible.height = hh; }
    gl.viewport(0, 0, w, hh); gl.uniform2f(u.r, w, hh); gl.uniform1f(u.t, t); gl.uniform1f(u.m, m); gl.uniform1f(u.e, e);
    ["f", "a", "b", "c"].forEach((k, i) => gl.uniform3fv(u[k], cols[i])); gl.drawArrays(gl.TRIANGLES, 0, 3);
    cible.getContext("2d").drawImage(cv, 0, H - hh, w, hh, 0, 0, w, hh);
  };
})();
// Anime tous les voiles d'une page. Renvoie de quoi changer les teintes ou la vitesse d'un voile.
window.eclairer = (voiles = document.querySelectorAll(".lumiere")) => {
  const calme = matchMedia("(prefers-reduced-motion:reduce)").matches, zones = [...voiles].map((cv, i) => {
    const cols = cv.dataset.c.split(",").map(rvb), z = { cv, cols, vise: cols, m: +(cv.dataset.m ?? 30 + i * 9), e: +(cv.dataset.e || 0), t: 8 + i, v: 1, vu: true };
    if (!lampe) cv.style.background = `linear-gradient(120deg,${cv.dataset.c.split(",").slice(0, 3).join(",")})`;
    new IntersectionObserver(x => { z.vu = x[0].isIntersecting; }).observe(cv); return z;
  });
  if (!lampe) return zones;
  const peindre = dt => { for (const z of zones) if (z.vu) { z.t += dt * z.v; z.cols = z.cols.map((c, i) => c.map((v, j) => v + (z.vise[i][j] - v) * (calme ? 1 : .06))); lampe(z.cv, z.cols, z.t, z.m, z.e); } };
  if (calme) { peindre(0); addEventListener("resize", () => peindre(0)); return zones; }
  let d = 0; const boucle = ms => { requestAnimationFrame(boucle); if (document.hidden || ms - d < 30) return; peindre(Math.min(.1, (ms - d) / 1000)); d = ms; }; requestAnimationFrame(boucle);
  return zones;
};
