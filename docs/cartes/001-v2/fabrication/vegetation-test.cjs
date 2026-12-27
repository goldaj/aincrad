// Une trouée d’essai ne doit pas affecter la forêt sur les autres versants.
// Ce processus modifie uniquement le masque en mémoire. Aucun fichier écrit.
const fs = require("node:fs"),
  path = require("node:path"),
  zlib = require("node:zlib"),
  assert = require("node:assert/strict");
const paysage = require("./paysage.cjs"),
  { curves } = require("./geographie.cjs");
async function main() {
  const reference = zlib
    .gunzipSync(fs.readFileSync(path.resolve(__dirname, "../donnees/foret.csv.gz")))
    .toString("utf8")
    .trimEnd()
    .split("\n")
    .slice(1);
  const [x, y] = reference[Math.floor(reference.length / 3)].split(",").map(Number);
  const sample = { id: "controle", d: `M${x - 47} ${y}H${x + 47}`, width: 38 };
  curves.push(sample);
  await paysage.init();
  const local = (u, v) => Math.abs(+u - x) <= 77 && Math.abs(+v - y) <= 30;
  const next = paysage.vegetation;
  let j = 0,
    oldLocal = 0,
    nextLocal = 0;
  for (const line of reference) {
    const [u, v] = line.split(",");
    if (local(u, v)) {
      oldLocal++;
      continue;
    }
    while (j < next.length && local(...next[j])) {
      nextLocal++;
      j++;
    }
    assert.equal(next[j]?.join(","), line, "Le changement dépasse le voisinage de la trouée.");
    j++;
  }
  while (j < next.length && local(...next[j])) {
    nextLocal++;
    j++;
  }
  assert.equal(j, next.length);
  assert(nextLocal < oldLocal, "Le test doit retirer au moins une couronne");
  console.log(
    "Végétation · " +
      (oldLocal - nextLocal) +
      " emprises retirées dans la trouée fictive. " +
      (reference.length - oldLocal) +
      " emprises inchangées en dehors de son voisinage.",
  );
}
main().catch((e) => {
  console.error(e);
  process.exitCode = 1;
});
