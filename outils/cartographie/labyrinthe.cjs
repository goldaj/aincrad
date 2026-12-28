// Générateur de passages du premier atlas, indépendant du monde et de la taille
// de la travée. L’appelant fixe le site, ses paliers et la coupe de chaque étage.
"use strict";
const { abs, hypot, min, max, round } = Math;
module.exports = function tracer({ level, start, end, h, center, C, seed }) {
  let etat = seed;
  const rand = () => (etat = (Math.imul(etat, 1664525) + 1013904223) >>> 0) / 4294967296;
  const nodes = new Map(),
    edges = [];
  let basis = level % 4 === 0 ? -1 : 1;
  for (let y = -6; y <= 6; y++)
    for (let x = -6; x <= 6; x++) {
      if (hypot(x, y) > 6.17) continue;
      // Des cours de service à ciel fermé sont ménagées derrière des anneaux de piliers.
      if (
        ![start, end].some(([i, j]) => i === x && j === y) &&
        ((level % 5 === 2 && max(abs(x), abs(y)) < 2) ||
          (level % 5 === 3 && abs(x) === 3 && abs(y) === 3) ||
          (level % 5 === 4 && abs(y) < 2 && abs(x) > 3) ||
          (level % 5 === 0 && abs(x) === 2 && abs(y) === 2))
      )
        continue;
      const pt = [x * C + center[0], y * C + center[1]];
      const item = { x, y, pt, key: x + "," + y, next: [], root: null };
      item.root = item;
      nodes.set(item.key, item);
      for (let [u, v] of [
        [x - 1, y],
        [x, y - 1],
      ]) {
        let near = nodes.get(u + "," + v);
        if (!near) continue;
        const axial =
          level % 3 === 0
            ? x === u
              ? -0.15
              : 0.13
            : level % 3 === 1
              ? x === u
                ? 0.18
                : -0.14
              : max(abs(x), abs(y)) === max(abs(u), abs(v))
                ? -0.15
                : 0.1;
        edges.push([item, near, rand() + axial * basis]);
      }
    }
  const up = nodes.get(end.join(",")),
    base = nodes.get(start.join(","));
  const root = (k) => (k.root === k ? k : (k.root = root(k.root)));
  const chosen = [];
  for (const [a, b] of edges.sort((a, b) => a[2] - b[2])) {
    if (root(a) === root(b) && rand() > 0.07 + (level % 3) * 0.035) continue;
    root(a).root = root(b);
    a.next.push(b);
    b.next.push(a);
    chosen.push([a, b]);
  }
  const prev = new Map([[base, null]]),
    list = [base];
  for (let k = 0; k < list.length; k++)
    for (let item of list[k].next)
      if (!prev.has(item)) {
        prev.set(item, list[k]);
        list.push(item);
      }
  if (list.length !== nodes.size) throw Error("Salle isolée " + level);
  const way = [];
  for (let current = up; current; current = prev.get(current)) way.unshift(current);
  const path = new Set(way.slice(1).map((b, i) => [way[i].key, b.key].sort().join(";")));
  const annexes = chosen
    .filter(([a, b]) => !path.has([a.key, b.key].sort().join(";")))
    .map(([a, b]) => [a.pt, b.pt]);
  const rest = way[Math.floor(way.length * 0.5)],
    pieces = [];
  const turn = level % 3;
  for (let q of nodes.values()) {
    let { x, y, pt } = q,
      kind = "",
      w = 10,
      l = 10;
    if (q === up || q === base) {
      kind = q === up ? "up" : level === 1 ? "vest" : "down";
      w = l = 15;
    } else if (q === rest) {
      kind = "repos";
      w = 16;
      l = 13;
    } else if (q.next.length >= 4 || (max(abs(x), abs(y)) === 3 && q.next.length >= 3 && rand() < 0.6)) {
      kind = "halle";
      w = l = turn === 1 ? 17 : 15;
    } else if (q.next.length === 1) {
      kind = "cul";
      w = rand() > 0.35 ? 10 : 13;
      l = 9 + round(rand() * 3);
    } else if (rand() < 0.24) {
      kind = rand() < 0.55 ? "rot" : "halle";
      w = 10 + round(rand() * 4);
      l = kind === "rot" ? w : 11;
    }
    if (kind) pieces.push([...pt, w, l, kind]);
  }
  const spine = way.map((n) => [...n.pt, h]);
  return { spine, pieces, annexes, milieu: [...rest.pt, h] };
};
