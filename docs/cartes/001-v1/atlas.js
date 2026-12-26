"use strict";
const $ = (id) => document.getElementById(id);
const map = $("map"),
  base = new Image(),
  tiles = new Map(),
  pending = new Set(),
  failures = new Set();
const canvas = $("terrain"),
  heat = $("heat"),
  ctx = canvas.getContext("2d", { alpha: false }),
  tint = heat.getContext("2d"),
  test = document.createElement("canvas").getContext("2d");
const N = 1254,
  tileSize = N / 10,
  widthM = 10450;
let w,
  h,
  dpr,
  fit,
  zoom = 1,
  x,
  y,
  pixels,
  active = zones.findIndex((z) => z[0] === "Place d’arrivée"),
  colors = false,
  show = true,
  mode = 4,
  frame = 0;
const clamp = (v, l, r) => Math.max(l, Math.min(r, v));
const palette = ["#ee4558", "#ff8c35", "#ffd34e", "#46cfc6", "#348cff"];
const color = (q) => palette[Math.min(4, Math.floor(q / 20))];
const pressed = (id, b) => $(id).setAttribute("aria-pressed", String(b));
const shapes = zones.map((z) => {
  let p = z[6];
  if (typeof p === "string") return new Path2D(p);
  let c = new Path2D();
  c.arc(...p, 0, Math.PI * 2);
  return c;
});
const edge = new Path2D();
rim.forEach(([u, v], i) => (i ? edge.lineTo(u, v) : edge.moveTo(u, v)));
edge.closePath();
const webRoot = "https://github.com/goldaj/aincrad/blob/main/docs/";
$("guide").href = webRoot + "cartes/001-v1/README.md";
for (let c of palette) {
  const a = document.createElement("div");
  a.style.background = c;
  $("ramp").append(a);
}
function identify(u, v) {
  if (!test.isPointInPath(edge, u, v)) return -1;
  for (let i = zones.length - 1; i >= 0; i--) if (test.isPointInPath(shapes[i], u, v)) return i;
  return 0;
}
function schedule() {
  if (!frame) frame = requestAnimationFrame(draw);
}
function coord(u, v) {
  const fmt = (n) => (Math.round(n) >= 0 ? "+" + Math.round(n) : "−" + Math.abs(Math.round(n)));
  return "X " + fmt((u - 626) / 0.12) + " m   ·   Y " + fmt((v - 606) / 0.12) + " m";
}
function select(i, u, v) {
  if (i < 0) return;
  active = i;
  const z = zones[i];
  $("name").textContent = z[0];
  $("desc").textContent = z[7];
  $("source").textContent = z[8] + " ↗";
  $("source").href = new URL(z[9], webRoot).href;
  $("eyebrow").textContent =
    z[0] === "Place d’arrivée" ? "POINT DE DÉPART" : "REPÈRE " + String(i + 1).padStart(2, "0");
  for (let k = 0; k < 2; k++) {
    const score = z[4 + k];
    $(k ? "b" : "a").textContent = score + " %";
    const bar = document.querySelectorAll(".gauge div")[k];
    bar.style.width = score + "%";
    bar.style.background = color(score);
  }
  $("coords").textContent = coord(u ?? z[1], v ?? z[2]);
  $("choose").value = String(i);
  document.querySelector("aside").scrollTop = 0;
  schedule();
}
function place(i) {
  if (i < 0) {
    home();
    return;
  }
  select(i);
  zoom = zones[i][3];
  pixels = fit * zoom;
  x = w / 2 - zones[i][1] * pixels;
  y = h / 2 - zones[i][2] * pixels;
  schedule();
}
function home() {
  zoom = 1;
  pixels = fit;
  x = (w - N * fit) / 2;
  y = (h - N * fit) / 2;
  $("choose").value = "";
  schedule();
}
function size() {
  const u = (w / 2 - x) / pixels,
    v = (h / 2 - y) / pixels;
  w = map.clientWidth;
  h = map.clientHeight;
  dpr = Math.min(window.devicePixelRatio || 1, 2);
  for (let c of [canvas, heat]) {
    c.width = Math.round(w * dpr);
    c.height = Math.round(h * dpr);
  }
  fit = Math.min(w, h) / N;
  pixels = fit * zoom;
  if (zoom === 1 || !Number.isFinite(u)) home();
  else {
    x = w / 2 - u * pixels;
    y = h / 2 - v * pixels;
    schedule();
  }
}
function scaleTo(z, a = w / 2, b = h / 2) {
  z = clamp(z, 1, 80);
  if (z <= 1.00001) {
    home();
    return;
  }
  x = a - ((a - x) * z) / zoom;
  y = b - ((b - y) * z) / zoom;
  zoom = z;
  pixels = fit * zoom;
  schedule();
}
function fetchTile(key) {
  if (tiles.has(key)) return tiles.get(key);
  if (pending.has(key) || failures.has(key)) return;
  pending.add(key);
  const im = new Image();
  im.decoding = "async";
  im.onload = () => {
    pending.delete(key);
    tiles.set(key, im);
    schedule();
  };
  im.onerror = () => {
    pending.delete(key);
    failures.add(key);
    schedule();
  };
  im.src = "tuiles/" + key + ".webp";
}
function draw() {
  frame = 0;
  const side = N * pixels;
  x = clamp(x, Math.min(w / 2 - side, -side * 0.82), Math.max(w / 2, w - side * 0.18));
  y = clamp(y, Math.min(h / 2 - side, -side * 0.82), Math.max(h / 2, h - side * 0.18));
  ctx.setTransform(dpr, 0, 0, dpr, 0, 0);
  ctx.fillStyle = "#0d202d";
  ctx.fillRect(0, 0, w, h);
  if (base.naturalWidth) ctx.drawImage(base, x, y, side, side);
  const current = new Set(),
    t = side / 10;
  if (side * dpr > 3450 && base.naturalWidth) {
    for (let j = Math.max(0, Math.floor(-y / t)); j < Math.min(10, Math.ceil((h - y) / t)); j++) {
      for (let i = Math.max(0, Math.floor(-x / t)); i < Math.min(10, Math.ceil((w - x) / t)); i++) {
        let key = j * 10 + i;
        current.add(key);
        const tile = fetchTile(key);
        if (tile) {
          let left = Math.round((x + i * t) * dpr) / dpr,
            top = Math.round((y + j * t) * dpr) / dpr;
          ctx.drawImage(
            tile,
            left,
            top,
            Math.round((x + (i + 1) * t) * dpr) / dpr - left,
            Math.round((y + (j + 1) * t) * dpr) / dpr - top,
          );
        }
      }
    }
  }
  for (let key of tiles.keys())
    if (tiles.size > Math.max(14, current.size) && !current.has(key)) tiles.delete(key);
  $("status").textContent = failures.size
    ? "Tuile manquante · vue réduite"
    : !base.naturalWidth
      ? base.complete
        ? "Image introuvable"
        : "Chargement…"
      : pending.size
        ? "Détail en cours…"
        : "";
  tint.resetTransform();
  tint.clearRect(0, 0, heat.width, heat.height);
  if (colors) {
    tint.save();
    tint.setTransform(pixels * dpr, 0, 0, pixels * dpr, x * dpr, y * dpr);
    tint.clip(edge);
    for (let [i, p] of shapes.entries()) {
      tint.fillStyle = color(zones[i][mode]);
      tint.fill(p);
      tint.lineWidth = 1 / pixels;
      tint.strokeStyle = "#ffffffbd";
      tint.stroke(p);
    }
    tint.strokeStyle = "#ffffff";
    tint.lineWidth = 2 / pixels;
    tint.stroke(shapes[active]);
    tint.restore();
  }
  updatePins();
  const m = 110 / (pixels * 0.12);
  const unit =
    [1, 2, 5, 10, 20, 25, 50, 100, 200, 250, 500, 1000, 2000, 5000].filter((f) => f <= m).at(-1) || 1;
  $("scale").textContent = unit >= 1000 ? unit / 1000 + " km" : unit + " m";
  $("scale").style.width = unit * pixels * 0.12 + "px";
  $("factor").textContent = "× " + zoom.toLocaleString("fr-FR", { maximumFractionDigits: 1 });
}
const pins = zones.map((z, i) => {
  const b = document.createElement("button");
  b.className = "pin";
  b.hidden = true;
  b.append(document.createTextNode(z[0]), document.createElement("em"));
  b.onclick = () => place(i);
  $("pins").append(b);
  return b;
});
const priority = [
  "Place d’arrivée",
  "Tour du labyrinthe",
  "Tolbana",
  "Horunka",
  "Medai",
  "Pays des lacs",
  "Cité du Départ",
  "Plaine de Rata",
  "Forêt occidentale",
  "Lac du sud-ouest",
  "Canyon",
  "Ruines",
  "Grotte occidentale",
  "Prairie de l’ouest",
  "Rēzeru",
];
function updatePins() {
  let taken = [];
  const large = zoom > 1.65;
  const order = [
    ...new Set([active, ...priority.map((n) => zones.findIndex((z) => z[0] === n)), ...zones.keys()]),
  ];
  for (let i of order) {
    const b = pins[i],
      z = zones[i],
      l = x + pixels * z[1],
      t = y + pixels * z[2] - 14;
    b.hidden = true;
    if (
      !show ||
      l < 0 ||
      l > w ||
      t < 0 ||
      t > h - 10 ||
      (!large && !colors && !priority.includes(z[0]) && i !== active)
    )
      continue;
    b.classList.toggle("active", i === active);
    b.style.setProperty("--dot", colors ? color(z[mode]) : "#ffe1a4");
    const em = b.lastChild;
    em.hidden = !colors;
    if (colors) em.textContent = z[mode] + " %";
    b.hidden = false;
    let r = b.offsetWidth / 2 + 4;
    const block =
      (colors && l - r < $("legend").offsetWidth + 20 && t < $("legend").offsetHeight + 52) ||
      (l + r > w - 48 && t < 100) ||
      (l + r > w - 74 && t > h - 158) ||
      (l - r < 192 && t > h - 54);
    if (
      l - r < 0 ||
      l + r > w ||
      t < 34 ||
      block ||
      taken.some(([a, u, s]) => Math.abs(a - l) < s + r && Math.abs(u - t) < 49)
    ) {
      b.hidden = true;
      continue;
    }
    b.style.left = l + "px";
    b.style.top = t + "px";
    taken.push([l, t, r]);
  }
}
function filter(v) {
  colors = v;
  cursor.hidden = true;
  pressed("filter", v);
  $("legend").hidden = !v;
  schedule();
}
function changeMode(n) {
  mode = n;
  pressed("location", n === 4);
  pressed("detail", n === 5);
  schedule();
}
$("labels").onclick = () => {
  show = !show;
  pressed("labels", show);
  schedule();
};
$("filter").onclick = () => filter(!colors);
$("location").onclick = () => changeMode(4);
$("detail").onclick = () => changeMode(5);
$("opacity").oninput = () => {
  heat.style.opacity = $("opacity").value / 100;
  document.querySelector("output").textContent = $("opacity").value + " %";
};
$("opacity").oninput();
$("full").onclick = () => {
  pressed("full", document.body.classList.toggle("max"));
  size();
};
$("plus").onclick = () => scaleTo(zoom * 1.6);
$("minus").onclick = () => scaleTo(zoom / 1.6);
$("home").onclick = home;
$("focus").onclick = () => place(active);
for (let [z, i] of zones.map((z, i) => [z, i]).sort(([a], [b]) => a[0].localeCompare(b[0], "fr")))
  $("choose").add(new Option(z[0], String(i)));
$("choose").onchange = () => place($("choose").value === "" ? -1 : Number($("choose").value));
const cursor = $("cursor"),
  pointers = new Map();
const local = (e) => {
  let r = map.getBoundingClientRect();
  return [e.clientX - r.left, e.clientY - r.top];
};
function gesture() {
  const [[a, b], [c, d] = [a, b]] = [...pointers.values()];
  return [(a + c) / 2, (b + d) / 2, Math.hypot(a - c, b - d)];
}
let start, dragged;
map.onwheel = (e) => {
  if (e.target.closest(".overlay")) return;
  e.preventDefault();
  cursor.hidden = true;
  scaleTo(zoom * Math.exp(-clamp(e.deltaY, -180, 180) * 0.0028), ...local(e));
};
map.onpointerdown = (e) => {
  if (e.target !== map || e.button !== 0) return;
  cursor.hidden = true;
  map.setPointerCapture(e.pointerId);
  pointers.set(e.pointerId, local(e));
  if (pointers.size === 1) {
    start = local(e);
    dragged = false;
  } else dragged = true;
  map.classList.add("grab");
};
map.onpointermove = (e) => {
  const [a, b] = local(e);
  if (!pointers.has(e.pointerId)) {
    if (e.pointerType === "touch" || e.target !== map) {
      cursor.hidden = true;
      return;
    }
    const i = identify((a - x) / pixels, (b - y) / pixels);
    cursor.hidden = i < 0 || !colors;
    if (!cursor.hidden) {
      cursor.textContent = zones[i][0] + " · " + zones[i][mode] + " %";
      cursor.style.left = clamp(a + 15, 6, w - cursor.offsetWidth - 8) + "px";
      cursor.style.top = (b > 55 ? b - 45 : b + 15) + "px";
    }
    return;
  }
  const [l, t, d] = gesture();
  pointers.set(e.pointerId, [a, b]);
  const [u, v, q] = gesture();
  if (d > 0 && q > 0) scaleTo((zoom * q) / d, l, t);
  if (Math.hypot(a - start[0], b - start[1]) > 4) dragged = true;
  if (dragged) {
    x += u - l;
    y += v - t;
    schedule();
  }
};
map.onpointerleave = () => (cursor.hidden = true);
map.onpointerup = map.onpointercancel = (e) => {
  if (!pointers.has(e.pointerId)) return;
  pointers.delete(e.pointerId);
  if (!pointers.size) map.classList.remove("grab");
  if (!dragged && e.type === "pointerup") {
    let [a, b] = local(e);
    select(identify((a - x) / pixels, (b - y) / pixels), (a - x) / pixels, (b - y) / pixels);
  }
};
map.ondblclick = (e) => {
  if (e.target === map) scaleTo(zoom * 2, ...local(e));
};
window.addEventListener("keydown", (e) => {
  if (e.ctrlKey || e.altKey || e.metaKey || ["INPUT", "SELECT"].includes(e.target.tagName)) return;
  let key = e.key.toLowerCase();
  if (
    ["+", "=", "-", "0", "f", "r", "c", "arrowright", "arrowleft", "arrowup", "arrowdown", "escape"].includes(
      key,
    )
  )
    e.preventDefault();
  else return;
  if (key === "+" || key === "=") $("plus").click();
  if (key === "-") $("minus").click();
  if (key === "0") home();
  if (key === "c") filter(!colors);
  if (key === "r") $("labels").click();
  if (key === "f" || (key === "escape" && document.body.classList.contains("max"))) $("full").click();
  if (key === "arrowleft") x += 90;
  if (key === "arrowright") x -= 90;
  if (key === "arrowup") y += 90;
  if (key === "arrowdown") y -= 90;
  schedule();
});
base.onload = schedule;
base.onerror = schedule;
base.src = "ensemble.webp";
select(active);
size();
new ResizeObserver(size).observe(map);
