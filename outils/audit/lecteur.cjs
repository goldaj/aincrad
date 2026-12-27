// Exporte les observations du lecteur publié. Utiliser uniquement une édition locale de confiance.
"use strict";
const fs = require("node:fs");
const path = require("node:path");
const vm = require("node:vm");
const root = path.resolve(process.argv[2]);
const box = { atob, window: {} };
for (const name of ["donnees/atlas.js", "donnees/hauteurs.js", "relief.js"]) {
  vm.runInNewContext(fs.readFileSync(path.join(root, name), "utf8"), box, { filename: name });
}
const { ATLAS: A, RELIEF } = box.window;
const { indexEmprises, relever } = require(path.join(root, "releves.js"));
const { alt } = RELIEF;
const { items } = indexEmprises(A);
const r = relever(A, {}, { alt, visible: () => true });

function send(data) {
  process.stdout.write(JSON.stringify(data) + "\n");
}
send(
  items.map((q) => ({
    id: "E" + String(q.id).padStart(5, "0"),
    type: q.type,
    x: q.x,
    y: q.y,
    largeur: q.w,
    profondeur: q.h,
    rotation: q.a,
    forme: q.round ? "disque" : "rectangle",
    sol: alt(q.x, q.y),
  })),
);
for (const p of A.lieux) {
  for (const cote of [100, 250, 500]) {
    r.locate(p.x, p.y, null, cote);
    send([p.id, cote, r.extract()]);
  }
}
