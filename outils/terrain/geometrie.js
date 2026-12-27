// Une seule fonction de maillage dans la vue, le téléchargement et la commande Node.
// Coordonnées glTF en mètres. L’origine du plan est au centre du disque.
(function (api) {
  "use strict";
  const { min, max, sqrt, floor, hypot, abs, round } = Math;
  function lire64(base64) {
    const txt = atob(base64),
      raw = new Uint8Array(txt.length);
    for (let i = 0; i < raw.length; i++) raw[i] = txt.charCodeAt(i);
    return raw;
  }
  function ouvrir(d) {
    const { n, rayon: r, zero, pas } = d.mnt;
    if (
      (n - 1) * pas !== 2 * r ||
      !(pas > 0 && r > 0 && n >= 3 && n % 2 === 1 && n < 8192 && d.largeur >= 2 * r)
    )
      throw Error("Dimensions de la grille incompatibles");
    const bin = lire64(d.mnt.valeurs),
      table = new Uint16Array(n * n);
    let i = 0,
      j = 0,
      v = 0;
    function entier() {
      let x = 0,
        e = 0,
        b;
      do {
        if (i >= bin.length || e > 28) throw Error("Codage des hauteurs illisible");
        b = bin[i++];
        x += (b & 127) * 2 ** e;
        e += 7;
      } while (b & 128);
      return x;
    }
    while (i < bin.length) {
      const t = entier();
      if (t === 0) {
        const k = entier();
        if (k < 1 || j + k > table.length) throw Error("Répétition hors de la grille");
        table.fill(v, j, j + k);
        j += k;
      } else {
        v += t % 2 ? -(t + 1) / 2 : t / 2;
        if (j >= table.length || v < 0 || v > 65535) throw Error("Hauteur R16 invalide");
        table[j++] = v;
      }
    }
    if (j !== n * n) throw Error("Nombre de nœuds inattendu");
    const metre = (h) => (h - zero) / 100;
    // Le bord récupère le poids des nœuds extérieurs manquants, comme dans la carte.
    function altitude(x, z) {
      if (x * x + z * z > r * r + 0.001) return NaN;
      const fx = (x + r) / pas,
        fz = (z + r) / pas;
      const a = min(n - 2, max(0, floor(fx))),
        b = min(n - 2, max(0, floor(fz)));
      const u = fx - a,
        w = fz - b;
      let h = 0,
        p = 0;
      for (let k = 0; k < 4; k++) {
        const code = table[a + (k & 1) + (b + (k >> 1)) * n];
        if (!code) continue;
        const coef = (k & 1 ? u : 1 - u) * (k & 2 ? w : 1 - w);
        h += code * coef;
        p += coef;
      }
      return p ? metre(h / p) : NaN;
    }
    return { d, n, pas, r, table, metre, altitude };
  }

  function mailler(grille, stride = 1) {
    const { d, n, pas, r, table, metre, altitude } = grille;
    if (!Number.isInteger(stride) || stride <= 0 || (n - 1) % (2 * stride))
      throw Error("Pas de maillage incompatible");
    const m = 1 + (n - 1) / stride,
      saut = pas * stride;
    // Deux intersections par ligne, deux par colonne. Aucun triangle dans le vide.
    const nb = m * m + 4 * m,
      data = new Float32Array(nb * 8),
      references = new Int32Array(m * m).fill(-1);
    const elements = new Uint32Array(6 * m * m + 24 * m),
      surBord = new Map();
    let nv = 0,
      ni = 0;
    const bas = [Infinity, Infinity, Infinity],
      haut = [-Infinity, -Infinity, -Infinity];
    function sommet(x, y, z) {
      if (!Number.isFinite(y)) throw Error("Altitude manquante sur le disque");
      const id = nv++,
        k = id * 8;
      data[k] = x;
      data[k + 1] = y;
      data[k + 2] = z;
      data[k + 6] = 0.5 + x / d.largeur;
      data[k + 7] = 0.5 + z / d.largeur;
      for (let a = 0; a < 3; a++) {
        bas[a] = min(bas[a], data[k + a]);
        haut[a] = max(haut[a], data[k + a]);
      }
      return id;
    }
    for (let j = 0; j < m; j++)
      for (let i = 0; i < m; i++) {
        const code = table[(j * n + i) * stride];
        if (code) references[j * m + i] = sommet(i * saut - r, metre(code), j * saut - r);
      }
    const valides = nv;
    // Toute arête coupée est partagée avec la cellule contiguë. Si l’intersection
    // est déjà un point de la grille, les deux cellules conservent cet indice.
    function intersection(a, b) {
      const dedans = references[a] >= 0 ? a : b;
      const point = references[dedans],
        k = point * 8;
      const x = data[k],
        z = data[k + 2];
      if (abs(x * x + z * z - r * r) < 1e-6) return point;
      const cle = 2 * min(a, b) + (abs(a - b) === 1 ? 0 : 1);
      if (surBord.has(cle)) return surBord.get(cle);
      const sens = dedans === min(a, b) ? 1 : -1;
      const X = abs(a - b) === 1 ? sens * sqrt(max(0, r * r - z * z)) : x;
      const Z = abs(a - b) === 1 ? z : sens * sqrt(max(0, r * r - x * x));
      const nouveau = sommet(X, altitude(X, Z), Z);
      surBord.set(cle, nouveau);
      return nouveau;
    }
    function face(i, j, k) {
      if (i === j || j === k || i === k) return;
      const a = i * 8,
        b = j * 8,
        c = k * 8;
      const u = data[b] - data[a],
        v = data[b + 1] - data[a + 1],
        w = data[b + 2] - data[a + 2];
      const x = data[c] - data[a],
        y = data[c + 1] - data[a + 1],
        z = data[c + 2] - data[a + 2];
      const nx = v * z - w * y,
        ny = w * x - u * z,
        nz = u * y - v * x;
      if (!(ny > 0)) throw Error("Face de terrain retournée ou aplatie");
      data[a + 3] += nx;
      data[a + 4] += ny;
      data[a + 5] += nz;
      data[b + 3] += nx;
      data[b + 4] += ny;
      data[b + 5] += nz;
      data[c + 3] += nx;
      data[c + 4] += ny;
      data[c + 5] += nz;
      elements[ni++] = i;
      elements[ni++] = j;
      elements[ni++] = k;
    }
    for (let j = 0; j < m - 1; j++) {
      for (let i = 0; i < m - 1; i++) {
        const k = j * m + i,
          a = references[k],
          b = references[k + m],
          c = references[k + m + 1],
          e = references[k + 1];
        if ((a | b | c | e) >= 0) {
          face(a, b, e);
          face(e, b, c);
        } else if (a >= 0 || b >= 0 || e >= 0 || c >= 0) {
          const ordre = [k, k + m, k + m + 1, k + 1],
            contour = [];
          for (let l = 0; l < 4; l++) {
            const p = ordre[(l + 3) % 4],
              q = ordre[l];
            if (references[p] < 0 !== references[q] < 0) contour.push(intersection(p, q));
            if (references[q] >= 0) contour.push(references[q]);
          }
          const ids = [...new Set(contour)];
          for (let g = 2; g < ids.length; g++) face(ids[0], ids[g - 1], ids[g]);
        }
      }
    }
    if (nv > nb || ni > elements.length || !ni) throw Error("Taille de la surface invalide");
    for (let p = 0; p < nv * 8; p += 8) {
      const v = hypot(data[p + 3], data[p + 4], data[p + 5]);
      if (!v) throw Error("Sommet isolé dans la grille");
      data[p + 3] /= v;
      data[p + 4] /= v;
      data[p + 5] /= v;
    }
    return {
      data: data.subarray(0, nv * 8),
      elements: elements.subarray(0, ni),
      nv,
      ni,
      valides,
      bas,
      haut,
      saut,
    };
  }

  // Pas de plancher factice, de transformation de caméra ni d’amplification des hauteurs dans le GLB.
  function exporter(grille, mesh) {
    const { d, r, pas } = grille;
    const { data, elements, nv, ni, valides, bas, haut, saut } = mesh;
    if (saut !== pas || new Uint8Array(new Uint16Array([1]).buffer)[0] !== 1)
      throw Error("L’export demande la grille native en petit-boutiste");
    const image = lire64(d.fond);
    const a = data.byteLength,
      b = elements.byteLength,
      c = image.byteLength;
    const tailleBin = a + b + ((c + 3) & ~3),
      nom = "Terrain · " + d.titre;
    const extras = {
      format: "aincrad.terrain/1",
      etage: d.etage,
      edition: d.edition,
      unite: "m",
      rayon: r,
      axes: "X est, Y haut, Z sud",
      origine_plan: [0, 0, 0],
      pas,
      largeur_texture_m: d.largeur,
      noeuds_grille: valides,
      intersections_bord: nv - valides,
      triangles: ni / 3,
      empreintes: d.empreintes,
      statut:
        "Relief et texture interprétés. Bâti, arbres, plans intérieurs et ouvrages sont hors du maillage du terrain.",
      registre: d.registre,
      reperes: d.lieux.map(({ id, titre, x, y, genre, preuves, fans }) => ({
        id,
        titre,
        x,
        z: y,
        appui: { o: "œuvre", f: "fans", x: "projet" }[genre],
        lectures: preuves.map((n) => "L" + String(n).padStart(3, "0")),
        fans,
      })),
    };
    const doc = {
      asset: {
        version: "2.0",
        generator: "Atelier d’Aincrad",
        copyright: "2026 goldaj · contributions originales sous licence MIT",
      },
      scene: 0,
      scenes: [{ name: nom, nodes: [0], extras }],
      nodes: [{ name: nom, mesh: 0 }],
      meshes: [
        {
          name: nom,
          primitives: [{ attributes: { POSITION: 0, NORMAL: 1, TEXCOORD_0: 2 }, indices: 3, material: 0 }],
        },
      ],
      materials: [
        {
          name: "Carte du plateau",
          pbrMetallicRoughness: { baseColorTexture: { index: 0 }, metallicFactor: 0, roughnessFactor: 1 },
        },
      ],
      textures: [{ sampler: 0, source: 0 }],
      images: [{ name: "Fond du plan", mimeType: "image/jpeg", bufferView: 2 }],
      samplers: [{ magFilter: 9729, minFilter: 9987, wrapS: 33071, wrapT: 33071 }],
      accessors: [
        { bufferView: 0, byteOffset: 0, componentType: 5126, count: nv, type: "VEC3", min: bas, max: haut },
        { bufferView: 0, byteOffset: 12, componentType: 5126, count: nv, type: "VEC3" },
        { bufferView: 0, byteOffset: 24, componentType: 5126, count: nv, type: "VEC2" },
        { bufferView: 1, byteOffset: 0, componentType: 5125, count: ni, type: "SCALAR" },
      ],
      bufferViews: [
        { buffer: 0, byteOffset: 0, byteLength: a, byteStride: 32, target: 34962 },
        { buffer: 0, byteOffset: a, byteLength: b, target: 34963 },
        { buffer: 0, byteOffset: a + b, byteLength: c },
      ],
      buffers: [{ byteLength: tailleBin }],
    };
    const json = new TextEncoder().encode(JSON.stringify(doc));
    const l = (json.length + 3) & ~3,
      raw = new Uint8Array(28 + l + tailleBin);
    const entete = new DataView(raw.buffer),
      u32 = (off, v) => entete.setUint32(off, v, true);
    u32(0, 0x46546c67);
    u32(4, 2);
    u32(8, raw.length);
    u32(12, l);
    u32(16, 0x4e4f534a);
    raw.set(json, 20);
    raw.fill(32, 20 + json.length, 20 + l);
    u32(20 + l, tailleBin);
    u32(24 + l, 0x004e4942);
    raw.set(new Uint8Array(data.buffer, data.byteOffset, a), 28 + l);
    raw.set(new Uint8Array(elements.buffer, elements.byteOffset, b), 28 + l + a);
    raw.set(image, 28 + l + a + b);
    return raw;
  }

  // Coupe au droit d’un repère, vers l’est (0°) ou vers le sud (90°).
  // Tous les calculs de distance sont faits dans le repère du plan.
  function section(grille, repere, deg, etendue = 0) {
    const { altitude, r, pas } = grille;
    const { x, y } = repere,
      theta = (deg * Math.PI) / 180,
      u = Math.cos(theta),
      v = Math.sin(theta);
    const zero = x * u + y * v,
      demi = sqrt(max(0, r * r - (x * v - y * u) ** 2));
    let a = -zero - demi,
      b = -zero + demi;
    if (etendue > 0) {
      a = max(a, -etendue / 2);
      b = min(b, etendue / 2);
    }
    const n = max(1, Math.ceil((b - a) / (pas / 2)));
    const points = [];
    let mini = Infinity,
      maxi = -Infinity;
    function ajouter(t) {
      const est = x + u * t,
        sud = y + v * t,
        h = altitude(est, sud);
      if (!Number.isFinite(h)) throw Error("Section hors du disque");
      points.push({ distance: t - a, est, sud, altitude: h });
      mini = min(h, mini);
      maxi = max(h, maxi);
    }
    for (let i = 0; i <= n; i++) {
      const t = a + ((b - a) * i) / n;
      if (i > 0 && t > 1e-8 && points.at(-1).distance + a < -1e-8) ajouter(0);
      ajouter(t);
    }
    return { a, b, mini, maxi, points, angle: deg };
  }
  Object.assign(api, { ouvrir, mailler, exporter, section });
})(typeof module !== "undefined" ? module.exports : (window.TERRAIN = {}));
