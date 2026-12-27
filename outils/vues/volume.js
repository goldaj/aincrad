// Lecteur limité au profil aincrad.volume/1 produit par l’atelier.
// Le WebGL et le téléchargement partagent les mêmes octets GLB.
(() => {
  "use strict";
  const $ = (id) => document.getElementById(id);
  const { sin, cos, min, max, round, abs, hypot, PI } = Math;
  const rads = (d) => (d * PI) / 180,
    clamp = (x, a, b) => min(b, max(a, x));
  const fr = (x, n = 1) => Number(x).toLocaleString("fr-FR", { maximumFractionDigits: n });
  const m = (x) => fr(x, 2) + " m",
    esc = (s) =>
      String(s).replace(
        /[&<>"']/g,
        (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&apos;" })[c],
      );
  const raw = JSON.parse($("donnees").textContent);
  const octets = Uint8Array.from(atob(raw.glb), (t) => t.charCodeAt(0)),
    vue = new DataView(octets.buffer);
  const fin = 20 + vue.getUint32(12, true),
    don = JSON.parse(new TextDecoder().decode(octets.subarray(20, fin)));
  const A = don.scenes[0].extras,
    noeuds = don.nodes,
    cote = A.cadre.cote;
  if (vue.getUint32(0, true) !== 0x46546c67 || A.format !== "aincrad.volume/1")
    throw Error("Fichier incompatible");
  const batis = noeuds.filter((v) => v.extras.role === "bati"),
    objets = noeuds.filter((v) => v.extras.emprise);
  const choix = batis.length ? batis : objets,
    lieu = (k) => A.reperes.find((q) => q.id === k);
  let selection = null,
    azimut = 28,
    pente = 34,
    largeur = cote * 0.66,
    focus = [0, 3, 0],
    mode = "centre",
    arbres = true;
  const principal = () => selection?.extras.repere || (!selection && A.profil) || "";
  const terrain = noeuds.find((t) => t.extras.role === "terrain");
  const at = don.accessors[don.meshes[terrain.mesh].primitives[0].attributes.POSITION];
  const altitude = (at.max[1] + at.min[1]) / 2;
  const canvas = $("paysage"),
    gl = canvas.getContext("webgl2", { alpha: true, antialias: true, preserveDrawingBuffer: false });
  let renderer = null;
  function axes(orientation, angle, cible, champ, hauteur) {
    const a = rads(orientation),
      b = rads(angle);
    const x = [cos(a), 0, -sin(a)],
      y = [-sin(a) * sin(b), cos(b), -cos(a) * sin(b)],
      z = [sin(a) * cos(b), sin(b), cos(a) * cos(b)];
    const produit = (v) => v.reduce((sum, c, i) => sum + c * cible[i], 0);
    const fx = 2 / champ,
      fy = 2 / hauteur,
      fz = -1 / (2 * cote + 120);
    const matrice = new Float32Array([
      x[0] * fx,
      y[0] * fy,
      z[0] * fz,
      0,
      x[1] * fx,
      y[1] * fy,
      z[1] * fz,
      0,
      x[2] * fx,
      y[2] * fy,
      z[2] * fz,
      0,
      -produit(x) * fx,
      -produit(y) * fy,
      -produit(z) * fz,
      1,
    ]);
    return { x, y, z, matrice };
  }
  function matriceLocale(q) {
    const [x, y, z] = q.translation,
      s = 2 * q.rotation[1] * q.rotation[3],
      c = 1 - 2 * q.rotation[1] ** 2;
    return new Float32Array([c, 0, -s, 0, 0, 1, 0, 0, s, 0, c, 0, x, y, z, 1]);
  }
  const sommet = `#version 300 es
precision highp float;
layout(location=0) in vec3 position;
layout(location=1) in vec3 normal;
layout(location=2) in vec4 color;
uniform mat4 local;
uniform mat4 vp;
out vec3 monde;
out vec3 n;
out vec3 rgb;
void main(){
 vec4 p=local*vec4(position,1.0);
 monde=p.xyz;
 n=mat3(local)*normal;
 rgb=color.rgb;
 gl_Position=vp*p;
}`;
  const fragment = `#version 300 es
precision highp float;
precision highp sampler2DShadow;
in vec3 monde;
in vec3 n;
in vec3 rgb;
uniform mat4 soleil;
uniform vec3 direction;
uniform vec3 regard;
uniform sampler2DShadow profondeur;
uniform vec4 objet;
uniform float teinte;
uniform float sol;
uniform float grain;
out vec4 couleur;
float h(vec2 p){
 vec3 v=fract(p.xyx*vec3(.1031,.1030,.0973));
 v+=dot(v,v.yzx+33.33);
 return fract((v.x+v.y)*v.z);
}
float bruit(vec2 p){
 vec2 a=floor(p),b=fract(p);b=b*b*(3.0-2.0*b);
 return mix(mix(h(a),h(a+vec2(1,0)),b.x),mix(h(a+vec2(0,1)),h(a+vec2(1,1)),b.x),b.y);
}
void main(){
 if(objet.a>0.5){couleur=objet;return;}
 vec3 normal=normalize(n);
 float lambert=max(0.0,dot(normal,direction));
 vec3 uv=(soleil*vec4(monde+normal*grain*.33,1.0)).xyz*.5+.5;
 uv.z-=0.00006+0.00013*(1.0-lambert);
 float ombre=0.;
 vec2 px=1./vec2(textureSize(profondeur,0));
 for(int i=-1;i<=1;i++)for(int j=-1;j<=1;j++){
  ombre+=texture(profondeur,vec3(uv.xy+vec2(float(i),float(j))*px*.85,uv.z));
 }
 ombre/=9.;
 float ciel=.5+.5*normal.y;
 vec3 ambiante=mix(vec3(.39,.31,.25),vec3(.56,.64,.74),ciel);
 vec3 lumiere=ambiante+vec3(1.,.90,.69)*lambert*ombre;
 vec3 base=rgb;
 if(sol>.5){
   float t1=bruit(monde.xz*.19),t2=bruit(monde.xz*.75),t3=bruit(monde.xz*4.4);
   float touche=1.+(t1-.5)*.24+(t2-.5)*.16+(t3-.5)*.17;
   base*=sol>1.5?1.+(touche-1.)*.80:touche;
   base+=vec3(.09,.06,.025)*smoothstep(.65,.97,t3)*smoothstep(.4,.8,t2);
   lumiere*=.9+.1*ombre;
 }else if(abs(normal.y)>.48 && normal.y<.97 && monde.y>1.){
   base*=.98+.045*bruit(monde.xz*4.);
 }
 float contour=pow(1.-clamp(dot(normal,regard),0.,1.),4.);
 vec3 ton=base*lumiere+contour*vec3(.019,.028,.032);
 ton=mix(ton,ton*vec3(1.05,1.,.94)+vec3(.055,.027,.005),teinte);
 vec3 srgb=pow(max(ton,vec3(.001)), vec3(1./2.2));
 couleur=vec4(clamp(srgb,0.,1.),1.);
}`;
  function creerRendu() {
    function compile(type, src) {
      const s = gl.createShader(type);
      gl.shaderSource(s, src);
      gl.compileShader(s);
      if (!gl.getShaderParameter(s, gl.COMPILE_STATUS)) throw Error(gl.getShaderInfoLog(s));
      return s;
    }
    function programme(frag) {
      const p = gl.createProgram();
      gl.attachShader(p, compile(gl.VERTEX_SHADER, sommet));
      gl.attachShader(p, compile(gl.FRAGMENT_SHADER, frag));
      gl.linkProgram(p);
      if (!gl.getProgramParameter(p, gl.LINK_STATUS)) throw Error(gl.getProgramInfoLog(p));
      return {
        p,
        ...Object.fromEntries(
          ["vp", "local", "soleil", "direction", "regard", "profondeur", "objet", "teinte", "sol", "grain"].map(
            (t) => [t, gl.getUniformLocation(p, t)],
          ),
        ),
      };
    }
    const jour = programme(fragment),
      ombre = programme("#version 300 es\nprecision highp float;\nvoid main(){}");
    const bin = octets.subarray(fin + 8);
    const buffer = (cible) => {
      const b = gl.createBuffer();
      gl.bindBuffer(cible, b);
      gl.bufferData(cible, bin, gl.STATIC_DRAW);
      return b;
    };
    const vertices = buffer(gl.ARRAY_BUFFER),
      indices = buffer(gl.ELEMENT_ARRAY_BUFFER);
    const scene = noeuds.map((node, j) => {
      const primitive = don.meshes[node.mesh].primitives[0],
        attr = primitive.attributes;
      const vao = gl.createVertexArray();
      gl.bindVertexArray(vao);
      gl.bindBuffer(gl.ARRAY_BUFFER, vertices);
      gl.bindBuffer(gl.ELEMENT_ARRAY_BUFFER, indices);
      for (const [i, t] of ["POSITION", "NORMAL", "COLOR_0"].entries()) {
        const ac = don.accessors[attr[t]],
          v = don.bufferViews[ac.bufferView];
        gl.enableVertexAttribArray(i);
        gl.vertexAttribPointer(
          i,
          t === "COLOR_0" ? 4 : 3,
          ac.componentType,
          !!ac.normalized,
          v.byteStride,
          v.byteOffset + ac.byteOffset,
        );
      }
      const ac = don.accessors[primitive.indices],
        v = don.bufferViews[ac.bufferView],
        id = j + 1;
      return {
        node,
        vao,
        local: matriceLocale(node),
        count: ac.count,
        type: ac.componentType,
        offset: v.byteOffset + ac.byteOffset,
        pick: [(id & 255) / 255, ((id >> 8) & 255) / 255, ((id >> 16) & 255) / 255, 1],
      };
    });
    gl.bindVertexArray(null);
    const taille = min(gl.getParameter(gl.MAX_TEXTURE_SIZE), 2048);
    const lumiere = axes(239, 49, [0, altitude, 0], cote * 1.52, cote * 1.52);
    const tex = gl.createTexture();
    gl.activeTexture(gl.TEXTURE0);
    gl.bindTexture(gl.TEXTURE_2D, tex);
    gl.texStorage2D(gl.TEXTURE_2D, 1, gl.DEPTH_COMPONENT24, taille, taille);
    gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_COMPARE_MODE, gl.COMPARE_REF_TO_TEXTURE);
    gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_COMPARE_FUNC, gl.LEQUAL);
    gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_MIN_FILTER, gl.LINEAR);
    gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_MAG_FILTER, gl.LINEAR);
    gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_WRAP_S, gl.CLAMP_TO_EDGE);
    gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_WRAP_T, gl.CLAMP_TO_EDGE);
    const fb = gl.createFramebuffer();
    gl.bindFramebuffer(gl.FRAMEBUFFER, fb);
    gl.framebufferTexture2D(gl.FRAMEBUFFER, gl.DEPTH_ATTACHMENT, gl.TEXTURE_2D, tex, 0);
    gl.drawBuffers([gl.NONE]);
    gl.readBuffer(gl.NONE);
    if (gl.checkFramebufferStatus(gl.FRAMEBUFFER) !== gl.FRAMEBUFFER_COMPLETE)
      throw Error("Ombres indisponibles");
    gl.bindFramebuffer(gl.FRAMEBUFFER, null);
    gl.enable(gl.DEPTH_TEST);
    gl.enable(gl.CULL_FACE);
    gl.disable(gl.DITHER);
    gl.clearColor(0, 0, 0, 0);
    let cache = null;
    function tracer(s, cam, pick = false) {
      gl.useProgram(s.p);
      gl.uniformMatrix4fv(s.vp, false, cam.matrice);
      if (s === jour) {
        gl.uniformMatrix4fv(s.soleil, false, lumiere.matrice);
        gl.uniform3fv(s.direction, lumiere.z);
        gl.uniform3fv(s.regard, cam.z);
        gl.uniform1i(s.profondeur, 0);
        gl.uniform1f(s.grain, (cote * 1.52) / taille);
        gl.uniform4f(s.objet, 0, 0, 0, 0);
      }
      for (const d of scene) {
        const role = d.node.extras.role;
        if (role === "arbre" && !arbres) continue;
        gl.bindVertexArray(d.vao);
        gl.uniformMatrix4fv(s.local, false, d.local);
        if (s === jour) {
          gl.uniform1f(s.teinte, d.node === selection ? 1 : 0);
          gl.uniform1f(s.sol, role === "terrain" ? 1 : role === "voies" ? 2 : 0);
          if (pick) gl.uniform4fv(s.objet, d.pick);
        }
        gl.drawElements(gl.TRIANGLES, d.count, d.type, d.offset);
      }
      gl.bindVertexArray(null);
    }
    function rendu(cam, point = null) {
      if (cache !== arbres) {
        gl.bindFramebuffer(gl.FRAMEBUFFER, fb);
        gl.viewport(0, 0, taille, taille);
        gl.clear(gl.DEPTH_BUFFER_BIT);
        tracer(ombre, lumiere);
        gl.bindFramebuffer(gl.FRAMEBUFFER, null);
        cache = arbres;
      }
      gl.viewport(0, 0, canvas.width, canvas.height);
      gl.clear(gl.COLOR_BUFFER_BIT | gl.DEPTH_BUFFER_BIT);
      tracer(jour, cam, !!point);
      if (point) {
        const pv = new Uint8Array(4),
          [x, y] = point;
        gl.readPixels(
          clamp(Math.floor((x * canvas.width) / canvas.clientWidth), 0, canvas.width - 1),
          clamp(Math.floor((1 - y / canvas.clientHeight) * canvas.height), 0, canvas.height - 1),
          1,
          1,
          gl.RGBA,
          gl.UNSIGNED_BYTE,
          pv,
        );
        const value = pv[0] + pv[1] * 256 + pv[2] * 65536;
        return noeuds[value - 1];
      }
      const err = gl.getError();
      if (err !== gl.NO_ERROR) throw Error("WebGL " + err);
      return null;
    }
    return rendu;
  }

  function lien() {
    if (dansAtlas) return;
    const local = /\/docs\/atelier\/[^/]+\/[^/]+\.html$/i.test(location.pathname);
    $("carte").textContent = local ? "Plan dans l’atlas ↗" : "Registre des plans ↗";
    $("carte").href = local
      ? `../../cartes/${encodeURIComponent(A.edition)}/index.html#${encodeURIComponent(principal() || A.profil || "plateau")}`
      : A.registre;
  }
  function fiche() {
    const q = selection?.extras,
      b = q?.emprise;
    $("objet").textContent = selection?.name || (A.profil ? "Le village" : "Plan d’emprises");
    $("origine").textContent = b
      ? b.id + "   /   " + (q.role === "bati" ? "Volume proposé" : "Emprise au sol")
      : "Plateau " + String(A.etage).padStart(2, "0") + "  /  Maquette de travail";
    $("choix").value = b?.id || "";
    const cases = !b
      ? [
          ["Cadre", fr(cote) + " × " + m(cote)],
          [A.profil ? "Bâtiments" : "Emprises", A.profil ? A.batiments : A.empreintes],
          [A.profil ? "Arbres" : "Pas du sol", A.profil ? A.arbres : m(A.pas)],
        ]
      : [
          ["Emprise", fr(b.largeur, 2) + " × " + m(b.profondeur)],
          ["Sol", m(b.sol)],
          [q.faite ? "Faîtage" : "Rotation", q.faite ? m(q.faite) : fr(b.rotation, 2) + "°"],
        ];
    $("mesures").innerHTML = cases
      .map(([a, v]) => `<div><small>${esc(a)}</small><b>${esc(v)}</b></div>`)
      .join("");
    const description = b
      ? q.faite
        ? `<b>Toit ${q.forme === "croupe" ? "à croupes" : "à deux pans"}.</b> Égout à ${m(q.egout)} et faîtage à ${m(q.faite)} au-dessus du sol. Ces hauteurs sont proposées pour la maquette.`
        : "<b>Emprise de dessin.</b> La plaque indique l’empreinte au sol. Sa faible épaisseur sert à la lecture."
      : A.profil
        ? "<b>Sélectionnez une toiture</b> sur la maquette ou sur le plan. Les axes et les dimensions viennent du relevé 2D. Le nord est en haut du plan."
        : `<b>Relief de ${m(at.min[1])} à ${m(at.max[1])}.</b> Du bleu vers l’ocre sur le plan. Le blanc en dehors de la surface indique le vide. Le vert et la terre cuite indiquent les emprises.`;
    $("description").innerHTML =
      `<p>${description}</p><div class="mesure"><span>x ${fr(b?.x ?? A.cadre.x, 2)} · y ${fr(b?.y ?? A.cadre.y, 2)} m</span><span>${b ? "Angle " + fr(b.rotation, 2) + "°" : "Grille " + m(A.pas)}</span></div>`;
    $("annotation").textContent = selection?.name || "";
    lien();
    for (const el of $("plan").querySelectorAll("[data-pick]")) {
      const on = b?.id === el.dataset.pick;
      el.setAttribute("aria-pressed", on);
      const rect = el.firstElementChild;
      rect.setAttribute("stroke", on ? "#7d2c12" : "#fef5d6");
      rect.setAttribute("stroke-width", on ? 1.8 : 0.95);
      rect.setAttribute("fill", on ? "#efb253" : rect.dataset.val);
    }
  }
  function sources() {
    const item = selection?.extras,
      q = item?.emprise,
      k = principal(),
      site = lieu(k),
      docs = A.documentation[k];
    $("sources").innerHTML =
      `<small>${esc(A.titre)} · ${esc(A.edition)}</small><h2 id="titreDossier">${esc(selection?.name || "Sources et mesures")}</h2>
 ${
   site
     ? `<h3>Appui du motif · ${esc(site.origine)}</h3>
 ${docs?.oeuvre ? `<p>${esc(docs.oeuvre)}</p>` : ""}${site.lectures.length ? `<p><strong>Passages</strong> · ${site.lectures.map(esc).join(" · ")}</p>` : ""}
 ${docs?.fans ? `<p><strong>Apport de lecteurs</strong> · ${esc(docs.fans)} ${site.fans.map(esc).join(" · ")}</p>` : ""}
 <h3>Part du dessin</h3><p>${esc(site.interpretation)}</p>`
     : "<p>Cette forme n’a pas de fiche documentaire individuelle dans ce relevé. Elle appartient au dessin du projet.</p>"
 }
 ${q ? `<p><strong>${q.id}</strong> · ${m(q.largeur)} × ${m(q.profondeur)}. Rotation de ${fr(q.rotation, 2)}° depuis l’est dans le sens horaire. Le sol est à ${m(q.sol)} au centre de l’emprise.</p>` : ""}
 <h3>Passage aux volumes</h3>
 <p>Les hauteurs, ouvertures et matières proposées servent à vérifier les proportions. Les arbres du relevé utilisent la largeur des couronnes dessinées. La forêt de fond, les intérieurs, les collisions et le son sont hors du modèle.</p>
 <p>Cadre de ${m(cote)} de côté. Origine locale en x ${m(A.cadre.x)}, y ${m(A.cadre.y)} sur le plan. Dans le GLB, X va vers l’est, Y vers le haut et Z vers le sud. Les altitudes restent celles du plateau.</p>
 ${A.passages ? `<h3>Rues et accès</h3><p>${A.passages.length} voies sondées tous les 10 cm au plus. Contrôle en plan des toits, marches, auvents, montants et troncs. Marge minimale observée de ${fr(100 * min(...A.passages.flatMap((p) => [p.toit[0], p.tronc[0]]).filter((v) => v != null)), 0)} cm. Cette valeur décrit le dessin et dépend des choix de modélisation.</p>` : ""}
 <p>${fr(A.triangles)} triangles · ${fr(A.objets)} emprises · ${fr(A.reperes.length)} repères</p>
 <p><a target="_blank" rel="noopener" href="${esc(A.registre)}">Détail des données de la carte ↗</a></p>`;
    $("dossier").showModal();
    $("dossier").scrollTop = 0;
  }
  // En l’absence de profil, représenter le relief lu dans le GLB lui-même.
  function solDuPlan() {
    const d = don.meshes[terrain.mesh].primitives[0],
      ind = don.accessors[d.indices];
    const v = don.bufferViews[at.bufferView],
      start = fin + 8 + v.byteOffset + at.byteOffset;
    const indexStart = fin + 8 + don.bufferViews[ind.bufferView].byteOffset + ind.byteOffset;
    const idx =
      ind.componentType === 5123
        ? new Uint16Array(octets.buffer, indexStart, ind.count)
        : new Uint32Array(octets.buffer, indexStart, ind.count);
    const xyz = Array.from({ length: at.count }, (_, i) =>
      [0, 4, 8].map((k) => vue.getFloat32(start + v.byteStride * i + k, true)),
    );
    const teintes = [
      "#579bad",
      "#6ca8af",
      "#7bb6b0",
      "#90c2ab",
      "#acc6a3",
      "#c2cc9c",
      "#d1cc92",
      "#d8be82",
      "#ceaa6a",
      "#bb8955",
    ];
    const groupes = teintes.map(() => "");
    for (let i = 0; i < idx.length; i += 3) {
      const ps = [xyz[idx[i]], xyz[idx[i + 1]], xyz[idx[i + 2]]];
      const y = ps.reduce((s, p) => s + p[1], 0) / 3;
      const valeur = (y - at.min[1]) / max(0.001, at.max[1] - at.min[1]);
      groupes[clamp(Math.floor(valeur * teintes.length), 0, teintes.length - 1)] +=
        "M" + ps.map(([x, _, z]) => frCoord(x) + " " + frCoord(z)).join("L") + "Z";
    }
    function frCoord(v) {
      return round(v * 1000) / 1000;
    }
    return groupes
      .map((d, i) =>
        d
          ? `<path d="${d}" fill="${teintes[i]}" stroke="${teintes[i]}" stroke-width="${(0.35 * cote) / 250}"/>`
          : "",
      )
      .join("");
  }
  function mini() {
    const r = cote / 2,
      u = cote / 250,
      w = cote + 10 * u;
    const carte = `<rect x="${-r}" y="${-r}" width="${cote}" height="${cote}" fill="${A.profil ? "#dfe4cf" : "#fffdfa"}" stroke="#859a85" stroke-width="${0.6 * u}"/>${A.profil ? "" : solDuPlan()}
 <g fill="none" stroke="#647f6a" stroke-width="${0.32 * u}" opacity=".28">${Array.from(
   { length: 9 },
   (_, j) => {
     const x = ((j - 4) * cote) / 10;
     return `<path d="M${-r} ${x}h${cote}M${x} ${-r}v${cote}"/>`;
   },
 ).join("")}</g>`;
    const chemins = A.chemins
      .map(
        (q) =>
          `<polyline points="${q.points.map((p) => p.join(",")).join(" ")}" fill="none" stroke="#fff9dc" stroke-linejoin="round" stroke-linecap="round" stroke-width="${q.largeur}"/>`,
      )
      .join("");
    const parcelles = A.parcelles
      .map(
        ([x, z, w, h, ang, b]) =>
          `<rect x="${x - w / 2}" y="${z - h / 2}" width="${w}" height="${h}" transform="rotate(${(ang * 180) / PI} ${x} ${z})" fill="${b ? "#aac477" : "#dcc073"}" stroke="#8b8b59" stroke-width=".5"/>`,
      )
      .join("");
    const clotures = A.barrieres
      .map(
        (a) =>
          `<polyline points="${a.map((p) => p.join(",")).join(" ")}" fill="none" stroke="#a1825e" stroke-width="1"/>`,
      )
      .join("");
    const forets = noeuds
      .filter((v) => v.extras.role === "arbre")
      .map((v) => {
        const [x, y, z] = v.translation;
        return `<circle cx="${x}" cy="${z}" r="${v.extras.emprise.largeur / 2}" fill="${z < -60 ? "#89af5b" : "#53845f"}" opacity=".8" stroke="#38694c" stroke-width=".46"/>`;
      })
      .join("");
    const tons = { rouge: "#b55736", pots: "#bd7744", pailles: "#b88c36", pale: "#8e907e", ardoise: "#496a7a" };
    const edifices = choix
      .map((v) => {
        const [x, y, z] = v.translation,
          o = v.extras.emprise,
          w = o.largeur,
          h = o.profondeur,
          color = tons[v.extras.toiture] || (o.forme === "disque" ? "#4b895a" : "#ba7849");
        return `<g data-pick="${o.id}" aria-label="${esc(v.name)}" transform="translate(${x} ${z}) rotate(${o.rotation})">
    <rect data-val="${color}" x="${-w / 2}" y="${-h / 2}" rx="${o.forme === "disque" ? w / 2 : 0.2}" width="${w}" height="${h}" fill="${color}"/>
    ${v.extras.faite ? `<path d="M${-0.36 * w} 0h${0.72 * w}" stroke="#f6dec1" stroke-width=".7"/>` : ""}<title>${esc(v.name)}</title></g>`;
      })
      .join("");
    $("plan").innerHTML =
      `<svg xmlns="http://www.w3.org/2000/svg" viewBox="${-w / 2} ${-w / 2} ${w} ${w}">${carte}${parcelles}${clotures}${chemins}${forets}${edifices}
 <g transform="scale(${u})" pointer-events="none" fill="#204554"><text x="-110" y="-109" text-anchor="middle" font-family="Georgia,serif" font-size="9">N</text>
 <path d="M-110-106l-5 15 5-3 5 3Z"/>
 <path d="M-114 112v4h50v-4" stroke="#204554" stroke-width="1.3" fill="none"/><text x="-114" y="108" font-size="8">${m(cote / 5)}</text></g></svg>`;
    $("plan").onclick = (e) => {
      const id = e.target.closest("[data-pick]")?.dataset.pick;
      if (id) choisir(choix.find((v) => v.extras.emprise.id === id));
    };
  }

  let attente = false,
    cam;
  function rendu() {
    const w = canvas.clientWidth,
      h = canvas.clientHeight;
    if (!w || !h) return;
    const dpr = min(window.devicePixelRatio || 1, 2);
    if (canvas.width !== round(w * dpr) || canvas.height !== round(h * dpr)) {
      canvas.width = round(w * dpr);
      canvas.height = round(h * dpr);
    }
    const champ = largeur * max(1, (w / h) * 0.8);
    cam = axes(azimut, pente, focus, champ, (champ * h) / w);
    if (renderer) renderer(cam);
    for (const id of ["centre", "tout", "dessus"]) $(id).setAttribute("aria-pressed", id === mode);
    $("angle").value = round(azimut);
    $("pente").value = round(pente);
    $("rotation").value = round(azimut) + "°";
    $("inclinaison").value = round(pente) + "°";
    $("aiguille").setAttribute("transform", "rotate(" + azimut + ")");
    const echelle = (champ * min(96, w * 0.17)) / w,
      step = 10 ** Math.floor(Math.log10(echelle));
    const distance = [5, 2, 1].find((x) => x * step <= echelle) * step;
    $("mesure").textContent = m(distance);
    $("barre").style.width = (w * distance) / champ + "px";
    $("annotation").hidden = true;
    if (selection) {
      const cible = selection.translation.slice();
      cible[1] += (selection.extras.faite || 0.1) + 0.9;
      const proj = (v) => (v.reduce((sum, c, i) => sum + c * (cible[i] - focus[i]), 0) * w) / champ;
      const x = w / 2 + proj(cam.x),
        y = h / 2 - proj(cam.y);
      const el = $("annotation");
      if (x > 4 && x < w - 4 && y > 65 && y < h - 12) {
        el.hidden = false;
        el.style.left = clamp(x, el.offsetWidth / 2 + 10, w - el.offsetWidth / 2 - 10) + "px";
        el.style.top = y - 12 + "px";
      }
    }
    $("plus").disabled = largeur <= 12;
    $("moins").disabled = largeur >= cote * 2.7;
  }
  function raf() {
    if (!attente) {
      attente = true;
      requestAnimationFrame(() => {
        attente = false;
        rendu();
      });
    }
  }
  function choisir(q) {
    selection = q || null;
    if (!q) {
      mode = A.profil ? "centre" : "tout";
      azimut = A.profil ? 23 : 0;
      pente = A.profil ? 35 : 53;
      focus = [0, altitude + 2, 0];
      largeur = A.profil ? cote * 0.65 : cote * 1.35;
    } else {
      mode = "focalisé";
      const e = q.extras,
        f = e.emprise;
      focus = q.translation.slice();
      focus[1] += (e.faite || 1) * 0.4;
      largeur = clamp(max(f.largeur, f.profondeur) * 2.1, 25, cote * 1.5);
      pente = e.faite ? 24 : 67;
      azimut = (360 + 17 - f.rotation + (e.facade === -1 ? 180 : 0)) % 360;
    }
    fiche();
    raf();
  }
  function ensemble() {
    selection = null;
    mode = "tout";
    azimut = 23;
    pente = 42;
    largeur = cote * 1.48;
    focus = [0, altitude + 1, 0];
    fiche();
    raf();
  }
  function dessus() {
    mode = "dessus";
    azimut = 0;
    pente = 90;
    if (!selection) {
      focus = [0, altitude, 0];
      largeur = cote * 1.27;
    }
    raf();
  }
  function voisin(sens) {
    if (!choix.length) return;
    choisir(
      choix[(choix.indexOf(selection) + (selection ? sens : sens === 1 ? 1 : 0) + choix.length) % choix.length],
    );
  }
  function zoom(f) {
    largeur = clamp(largeur * f, 12, cote * 2.7);
    mode = "libre";
    raf();
  }
  function deplacer(x, y, depart) {
    const taille = (largeur * max(1, (canvas.clientWidth / canvas.clientHeight) * 0.8)) / canvas.clientWidth;
    const a = rads(azimut),
      v = y / max(0.25, sin(rads(pente)));
    focus = [
      clamp(depart[0] - (x * cos(a) + v * sin(a)) * taille, -cote * 0.55, cote * 0.55),
      depart[1],
      clamp(depart[2] + (x * sin(a) - v * cos(a)) * taille, -cote * 0.55, cote * 0.55),
    ];
  }
  const contacts = new Map();
  let glisse, pince;
  function ecart() {
    const [a, b] = [...contacts.values()];
    return max(2, hypot(a[0] - b[0], a[1] - b[1]));
  }
  canvas.addEventListener("pointerdown", (e) => {
    contacts.set(e.pointerId, [e.clientX, e.clientY]);
    canvas.setPointerCapture(e.pointerId);
    if (contacts.size > 1) {
      pince = { distance: ecart(), largeur };
      glisse = null;
      return;
    }
    glisse = {
      x: e.clientX,
      y: e.clientY,
      a: azimut,
      b: pente,
      focus: focus.slice(),
      mouvement: false,
      translation: e.shiftKey || e.button !== 0,
    };
  });
  canvas.addEventListener("contextmenu", (e) => e.preventDefault());
  canvas.addEventListener("pointermove", (e) => {
    if (!contacts.has(e.pointerId)) return;
    contacts.set(e.pointerId, [e.clientX, e.clientY]);
    if (pince && contacts.size > 1) {
      mode = "libre";
      largeur = clamp((pince.largeur * pince.distance) / ecart(), 12, cote * 2.7);
      raf();
      return;
    }
    if (!glisse) return;
    const x = e.clientX - glisse.x,
      y = e.clientY - glisse.y;
    if (!glisse.mouvement && hypot(x, y) < 4) return;
    glisse.mouvement = true;
    mode = "libre";
    if (glisse.translation) deplacer(x, y, glisse.focus);
    else {
      azimut = (((glisse.a - (x * 300) / canvas.clientWidth) % 360) + 360) % 360;
      pente = clamp(glisse.b + (y * 120) / canvas.clientHeight, 10, 90);
    }
    raf();
  });
  function finContact(e) {
    if (!contacts.delete(e.pointerId)) return;
    if (glisse && !glisse.mouvement && !glisse.translation && e.type === "pointerup" && renderer) {
      const zone = canvas.getBoundingClientRect();
      const cible = renderer(cam, [e.clientX - zone.left, e.clientY - zone.top]);
      if (choix.includes(cible)) choisir(cible);
      else raf();
    }
    if (contacts.size < 2) pince = null;
    glisse = null;
  }
  for (const type of ["pointercancel", "lostpointercapture", "pointerup"])
    canvas.addEventListener(type, finContact);
  canvas.addEventListener(
    "wheel",
    (e) => {
      if (!e.deltaY || e.ctrlKey || e.metaKey) return;
      e.preventDefault();
      zoom(e.deltaY < 0 ? 0.85 : 1 / 0.85);
    },
    { passive: false },
  );
  for (const k of ["angle", "pente"])
    $(k).oninput = () => {
      azimut = +$("angle").value;
      pente = +$("pente").value;
      mode = "libre";
      raf();
    };
  $("arbres").onchange = () => {
    arbres = $("arbres").checked;
    raf();
  };
  $("feuillage").hidden = A.arbres === 0;
  if (!A.arbres) $("feuillage").style.display = "none";
  $("titre").textContent = A.titre;
  $("edition").textContent = "ATELIER  /  PLATEAU " + String(A.etage).padStart(2, "0");
  document.title = "Aincrad · " + A.titre + " · Maquette";
  $("centre").textContent = A.profil ? "Village" : "Centre";
  $("centre").onclick = () => choisir(null);
  $("retablir").onclick = () => {
    arbres = true;
    $("arbres").checked = true;
    choisir(null);
  };
  $("tout").onclick = ensemble;
  $("dessus").onclick = dessus;
  $("plus").onclick = () => zoom(0.75);
  $("moins").onclick = () => zoom(1 / 0.75);
  $("source").onclick = sources;
  $("precedent").onclick = () => voisin(-1);
  $("suivant").onclick = () => voisin(1);
  $("precedent").disabled = $("suivant").disabled = !choix.length;
  $("choix").add(new Option(A.profil ? "Ensemble du village" : "Ensemble du cadre", ""));
  for (const q of choix) $("choix").add(new Option(q.name + " · " + q.extras.emprise.id, q.extras.emprise.id));
  $("choix").onchange = () => choisir(choix.find((v) => v.extras.emprise.id === $("choix").value));
  $("exporter").onclick = () => {
    const link = document.createElement("a");
    const url = URL.createObjectURL(new Blob([octets], { type: "model/gltf-binary" }));
    link.href = url;
    link.download = raw.nom;
    link.click();
    setTimeout(() => URL.revokeObjectURL(url), 2000);
  };
  window.addEventListener("keydown", (e) => {
    if (
      e.defaultPrevented ||
      e.metaKey ||
      e.altKey ||
      e.ctrlKey ||
      ["INPUT", "SELECT"].includes(e.target.tagName) ||
      $("dossier").open
    )
      return;
    const actions = {
      ArrowLeft: () => voisin(-1),
      ArrowRight: () => voisin(1),
      Home: () => choisir(null),
      "+": () => zoom(0.75),
      "-": () => zoom(1 / 0.75),
      0: ensemble,
    };
    if (Object.hasOwn(actions, e.key)) {
      e.preventDefault();
      actions[e.key]();
    }
  });
  function moteur() {
    try {
      renderer = gl ? creerRendu() : null;
    } catch (e) {
      renderer = null;
      console.error(e);
    }
    $("indispo").hidden = !!renderer;
  }
  canvas.addEventListener("webglcontextlost", (e) => {
    e.preventDefault();
    renderer = null;
    $("indispo").hidden = false;
  });
  canvas.addEventListener("webglcontextrestored", () => {
    moteur();
    raf();
  });
  mini();
  moteur();
  const cible = cibleInitiale();
  choisir(choix.find((v) => v.extras.emprise.id === cible || (cible && v.extras.repere === cible)));
  new ResizeObserver(raf).observe(canvas);
})();
