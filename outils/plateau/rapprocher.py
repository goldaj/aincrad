"""Montrer côte à côte une référence fournie et une vue du jeu, sans recopier l’œuvre.

Page de travail locale uniquement. Le chemin de la capture est relatif au
fichier de séance. La taille des deux cadres reste identique même quand
la planche du roman et la fenêtre du jeu ont des proportions différentes.
"""

from argparse import ArgumentParser
import csv
from hashlib import sha256
from html import escape
import json
from pathlib import Path

PROJET = Path(__file__).resolve().parents[2]


def lire(base, session):
    with (base / "catalogue.csv").open("r", encoding="utf-8-sig", newline="") as f:
        catalogue = {l["id"]: l for l in csv.DictReader(f)}
    for ligne in json.loads(session.read_text(encoding="utf-8-sig")):
        identifiant = ligne["source"]
        ref = catalogue[identifiant]
        source = (base / ref["fichier"]).resolve(strict=True)
        if not source.is_relative_to(base) or sha256(source.read_bytes()).hexdigest() != ref["sha256"]:
            raise ValueError(f"{identifiant} · fichier non conforme au manifeste")
        image = (session.parent / ligne["capture"]).resolve(strict=True)
        if image.is_relative_to(base) or image.suffix.lower() not in {".png", ".jpg", ".webp"}:
            raise ValueError(f"{identifiant} · capture attendue hors du fonds")
        repere = ref["repere"]
        if repere.endswith(" s") and identifiant.startswith("AJ"):
            mn, sec = divmod(float(repere[:-2]), 60)
            temps = f"{sec:06.3f}".removesuffix(".000").replace(".", ",")
            repere = f"Ép. {identifiant[2:4]} · {int(mn):02} min {temps} s"
        titre = escape(ligne["titre"])
        gauche = escape(f"{ref['support']} · {repere}")
        droite = escape(ligne["vue"])
        note = escape(ligne.get("note", ""))
        a, b = escape(source.as_uri()), escape(image.as_uri())
        yield (
            titre,
            f"""
<article hidden>
 <h1>{titre}</h1>
 <div class="deux">
 <figure><figcaption>Référence <small>{gauche}</small></figcaption>
 <div><img src="{a}" alt="{gauche}"></div><a target="_blank" rel="noopener" href="{a}">Voir la source · {escape(identifiant)}</a></figure>
 <figure><figcaption>Aincrad <small>{droite}</small></figcaption>
 <div><img src="{b}" alt="{titre} dans le jeu"></div><a target="_blank" rel="noopener" href="{b}">Voir la capture originale</a></figure>
 </div>
 <p>{note}</p>
</article>""",
        )


PAGE = """<!doctype html>
<html lang="fr"><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<meta http-equiv="Content-Security-Policy" content="default-src 'none'; img-src file:; script-src 'unsafe-inline'; style-src 'unsafe-inline'">
<title>Aincrad · Comparaison en jeu</title>
<style>
:root{color-scheme:dark;font:16px/1.45 system-ui,sans-serif;background:#111720;color:#f6eece}
body{margin:0 auto;width:min(97vw,3020px)}
nav,figure,h1,p{margin:0}nav{display:flex;align-items:center;gap:.45rem;flex-wrap:wrap;margin:1.35rem 0}
strong{color:#d8b274;letter-spacing:.13em;margin-right:auto}
button,select{cursor:pointer;font:inherit;padding:.42rem .67rem;border-radius:.43rem;border:1px solid #536376;background:#1f2936;max-width:85vw}
button:hover,a:hover{color:#ffd69a}button:focus,select:focus,a:focus{outline-color:#deb970}
h1{font:500 clamp(1.45rem,2.4vw,2.6rem)/1.2 Georgia,serif;margin:1.15rem 0}
.deux{display:grid;grid-template-columns:1fr 1fr;gap:1vw}figure{min-width:0}figure>div{background:#090b11;overflow:hidden;height:min(27vw,65vh);cursor:zoom-in}
figure>div{position:relative}
figure>div::after{pointer-events:none;content:'';position:absolute;inset:0;display:none}
.grille figure>div::after{
 display:block;
 background:linear-gradient(to right,#ffe7a670 1px,transparent 1px) 0 0/10% 100%,
 linear-gradient(to bottom,#ffe7a670 1px,transparent 1px) 0 0/100% 10%,
 linear-gradient(to right,transparent calc(50% - .5px),#ffe4a3 50%,transparent calc(50% + 1px)),
 linear-gradient(to bottom,transparent calc(50% - .5px),#ffe4a3 50%,transparent calc(50% + 1px))}
figure>div::before{content:'';position:absolute;pointer-events:none;inset:0;z-index:1;display:none}
.pointe figure>div::before{display:block;
 background:linear-gradient(to right,#7affee,#7affee) var(--ax) 0/1px 100% no-repeat,
 linear-gradient(to bottom,#7affee,#7affee) 0 var(--ay)/100% 1px no-repeat}
button[aria-pressed=true]{color:#111720;background:#e3c88a}
img{width:100%;height:100%;object-fit:contain;display:block;transform-origin:center}
.zoom figure>div{cursor:zoom-out}.zoom img{transform:scale(2.5)}
figcaption{color:#ecf0f5;font-weight:600;display:flex;flex-wrap:wrap;justify-content:space-between;margin-bottom:.6em}
small,a,footer{font-weight:400;color:#a6bfce;font-size:.86em}
a{display:inline-block;padding:.55rem 0;text-underline-offset:.25em}
p{color:#e0e6ea;max-width:84ch;line-height:1.55;margin:.84rem 0 1.4rem}
footer{border-top:1px solid #3c4652;padding:1rem 0}
@media(max-width:720px){body{font-size:.77rem}small{width:100%}figcaption{min-height:4.7em}nav{margin:1rem 0}strong{width:100%}}
</style>
<nav><strong>AINCRAD</strong><span id="n"></span><button aria-label="Précédent" id="prev">←</button>
<select aria-label="Choisir le point de vue" id="vue">CHOIX</select>
<button aria-label="Suivant" id="next">→</button><button id="zoom">Agrandir les deux</button><button id="grille" aria-pressed="false">Grille commune</button></nav>
<main>PAIRES</main>
<footer>← et → changent de lieu. Un clic agrandit les deux images autour du même point. La grille partage les deux cadres en dixièmes. Le réticule suit la souris dans les deux cadres. Échap rétablit la vue entière.</footer>
<script>
const $=s=>document.querySelector(s),t=[...document.querySelectorAll('article')],choix=$('#vue')
let index=0,large=false
function taille(on){
 large=on
 document.body.classList.toggle('zoom',on)
 $('#zoom').textContent=on?'Vue entière':'Agrandir les deux'
 if(!on) for(let img of t[index].querySelectorAll('img'))img.style.transformOrigin='center'
}
function placer(evt){
 const r=evt.currentTarget.getBoundingClientRect()
 const x=(evt.clientX-r.left)/r.width*100,y=(evt.clientY-r.top)/r.height*100
 document.body.classList.add('pointe')
 document.body.style.setProperty('--ax',x+'%')
 document.body.style.setProperty('--ay',y+'%')
 for(let img of t[index].querySelectorAll('img')) img.style.transformOrigin=x+'% '+y+'%'
}
for(let cadre of document.querySelectorAll('figure>div')){
 cadre.onclick=e=>{placer(e);taille(!large)}
 cadre.onpointermove=e=>{if(large||document.body.classList.contains('grille'))placer(e)}
 cadre.onpointerleave=()=>document.body.classList.remove('pointe')
}
function grille(){
 const active=document.body.classList.toggle('grille')
 $('#grille').setAttribute('aria-pressed',String(active))
 if(!active)document.body.classList.remove('pointe')
}
$('#grille').onclick=grille
function voir(i){
 document.body.classList.remove('pointe')
 taille(false)
 index=(i+t.length)%t.length
 t.forEach((v,j)=>v.hidden=j!==index)
 choix.selectedIndex=index
 $('#n').textContent=(index+1)+' / '+t.length
 location.hash='vue-'+(index+1)
}
function ancre(){
 const i=Number(location.hash.replace('#vue-',''))
 voir(Number.isInteger(i)&&i>0&&i<=t.length?i-1:0)
}
$('#prev').onclick=()=>voir(index-1)
$('#next').onclick=()=>voir(index+1)
$('#zoom').onclick=()=>taille(!large)
choix.onchange=()=>voir(choix.selectedIndex)
document.onkeydown=e=>{
 if(e.key==='Escape'){taille(false);document.body.classList.remove('pointe')}
 if(e.target!==choix && ['ArrowLeft','ArrowRight'].includes(e.key))voir(index+(e.key==='ArrowRight'?1:-1))
}
window.onhashchange=ancre
ancre()
</script></html>"""


def produire(base, session, sortie):
    base = base.resolve(strict=True)
    sortie = sortie.resolve()
    if sortie.suffix.lower() != ".html" or sortie.is_relative_to(base) or sortie.is_relative_to(PROJET):
        raise ValueError("Garder la page locale hors des dépôts")
    selections = list(lire(base, session))
    if not selections:
        raise ValueError("Aucun point de vue")
    choix = "".join(f"<option>{t}</option>" for t, _ in selections)
    paires = "".join(p for _, p in selections)
    page = PAGE.replace("CHOIX", choix).replace("PAIRES", paires)
    sortie.write_text(page, encoding="utf-8", newline="\n")
    print(f"{len(selections)} rapprochements locaux")


if __name__ == "__main__":
    p = ArgumentParser(description=__doc__)
    p.add_argument("fonds", type=Path)
    p.add_argument("seance", type=Path)
    p.add_argument("sortie", type=Path)
    args = p.parse_args()
    produire(args.fonds, args.seance, args.sortie)
