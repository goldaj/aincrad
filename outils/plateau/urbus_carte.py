"""Fond du plan de marche du 002. Un pixel par mètre dans le repère local.

Recalculer après urbus_blender.py. La fenêtre, les plantations et l'axe du
premier escalier viennent de la scène. Tracé, légende et repères restent
vectoriels dans Godot et suivent le joueur aux différentes échelles.
"""

import argparse
import json
from pathlib import Path
from math import cos, sin, tau

import numpy as np
from PIL import Image, ImageDraw, ImageFilter

from pavage_002 import Plan, emballer
from urbus_plan import CONTOUR, EST, SUD, Quartier, contient


def _ombrer(q, x, haut, bas):
    z = np.arange(haut, bas)[:, None] + 0.5
    i, j = EST.searchsorted(x) - 1, SUD.searchsorted(z) - 1
    a, b = (x - EST[i]) / (EST[i + 1] - EST[i]), (z - SUD[j]) / (SUD[j + 1] - SUD[j])
    # Même diagonale que le terrain et son contact dans la scène.
    h = np.where(
        a + b < 1,
        (1 - a - b) * q.h[j, i] + a * q.h[j, i + 1] + b * q.h[j + 1, i],
        (a + b - 1) * q.h[j + 1, i + 1] + (1 - a) * q.h[j + 1, i] + (1 - b) * q.h[j, i + 1],
    )
    dz, dx = np.gradient(h)
    ombre = np.clip((dx + dz) * 0.55, -0.59, 0.48)
    altitude = np.clip((h + 3.0) * 0.124, 0, 1.3)
    relief = 1.0 + ombre + 0.23 * altitude
    encre = np.asarray([27, 60, 62]) * relief[:, :, None]
    encre += np.array([4.0, 4.0, 0.5]) * np.cos(h[:, :, None] * 1.57)
    return Image.fromarray(encre.clip(0, 255).astype("uint8"))


def fond(plan, q=None):
    if q is None:
        q = Quartier()
    # Les poses et les lampes viennent de Blender. Les données géographiques
    # doivent encore coïncider avec la V1 au moment du contrôle du fond.
    attendu = q.plan()
    attendu["centre"] = list(attendu["centre"])
    for cle, valeur in attendu.items():
        if cle not in {"lumieres", "motifs"} and plan.get(cle) != valeur:
            raise ValueError(f"Rebâtir les volumes d’Urbus avant le fond du plan ({cle})")
    x0, z0 = np.floor(np.min(CONTOUR, axis=0)).astype(int)
    x1, z1 = np.ceil(np.max(CONTOUR, axis=0)).astype(int)
    # Une ligne de rappel de chaque côté conserve le gradient central.
    # Les bords externes gardent la différence unilatérale de numpy.gradient.
    terrain = Image.new("RGB", (x1 - x0, z1 - z0))
    x = np.arange(x0, x1) + 0.5
    for debut in range(z0, z1, 128):
        fin = min(z1, debut + 128)
        haut, bas = max(z0, debut - 1), min(z1, fin + 1)
        bande = _ombrer(q, x, haut, bas)
        terrain.paste(bande.crop((0, debut - haut, len(x), fin - haut)), (0, debut - z0))

    def pixel(x, z):
        return round(x - x0), round(z - z0)

    # Le grès est sous les arbres sur la carte aussi. La lèvre haute et le
    # pied de la paroi viennent des mêmes coupes que les contacts de la scène.
    dessin = ImageDraw.Draw(terrain)
    front = plan.get("front")
    if not front or not plan.get("eperons"):
        raise ValueError("Rebâtir les volumes d’Urbus avec les empreintes des parois")
    for i, (a, b) in enumerate(zip(front, front[1:])):
        x, z, pied = a
        u, v, bas = b
        if not (x < u and z <= pied and v <= bas):
            raise ValueError("Coupe de falaise incohérente")
        dessin.polygon([pixel(x,z-2), pixel(u,v-2), pixel(u,bas+1), pixel(x,pied+1)],
                       fill=("#865e44","#855c41","#806049")[i%3])
    dessin.line([pixel(x,z-2) for x,z,_ in front],fill="#cfa56a",width=2)
    for bord in plan["eperons"]:
        points=[pixel(*q) for q in bord]
        dessin.polygon(points, fill="#666d44", outline="#c6935b")
    botanique = Image.new("RGBA", terrain.size)
    crayon = ImageDraw.Draw(botanique)
    for nom, lot in plan["motifs"].items():
        arbre = nom.startswith("Bosquet")
        if not (arbre or nom.startswith("Chaume")):
            continue
        for u, _, v, angle, e, *_ in lot:
            if not contient(u, v) or u * u + v * v < 150**2:
                continue
            r = (6.3 if "Ombelle" in nom else 3.9) * e if arbre else 2.6 * e
            x, z = pixel(u, v)
            crayon.ellipse(
                (x - r + 1, z - r + 2, x + r + 1, z + r + 2),
                (9, 35, 39, 171) if arbre else (137, 113, 51, 121),
            )
            crayon.ellipse((x - r, z - r, x + r, z + r), (50, 99, 83, 204) if arbre else (187, 158, 78, 172))
    terrain.paste(botanique, mask=botanique.getchannel("A"))
    terrain = terrain.filter(ImageFilter.GaussianBlur(0.62))
    dessin = ImageDraw.Draw(terrain)
    # Donner un repère de circulation à courte portée, notamment dans les
    # allées entre les clôtures. Les traverses marquent la fin des pistes.
    lieux = plan["abords"]
    for a, b, _ in lieux["clotures"]:
        dessin.line([pixel(*a), pixel(*b)], fill="#be985f", width=1)
    for u, v, r in lieux["gres"]:
        dessin.polygon(
            [pixel(u + r * 0.55 * cos(i * tau / 7), v + r * 0.392 * sin(i * tau / 7)) for i in range(7)],
            fill="#94664c",
            outline="#d0915b",
        )
    for cle, teinte, w, h in [
        ("abreuvoir", "#7adbd7", 1, 2),
        ("poteau", "#f1ce7c", 1, 1),
        ("sechoir", "#dbb658", 2, 1),
    ]:
        u, v = pixel(*lieux[cle])
        dessin.rectangle((u - w, v - h, u + w, v + h), fill=teinte)
    # La couronne d'Urbus se distingue du relief naturel de la vallée.
    x, z = pixel(0, 0)
    for r, col in ((152, "#805b43"), (149, "#d1a26f"), (143, "#395b60")):
        dessin.ellipse((x - r, z - r, x + r, z + r), fill=col)
    x,z = pixel(1160,7880)
    for r,col in ((95,"#a57450"),(91,"#c28d60"),(86,"#504942")):
        dessin.ellipse((x-r,z-r,x+r,z+r),fill=col)
    for a,b in (([1160,7784],[1160,7797]),([1244,7880],[1256,7880])):
        dessin.line([pixel(*a),pixel(*b)],fill="#48372d",width=9)
    # Le fût couvre ses plans intérieurs. Le parvis se lit au nord-ouest.
    for u,v,anneaux in ((2320,8220,((125,"#42363a"),(119,"#bf9c70"),(115,"#625552"),
                                     (102,"#826c5f"),(99,"#504747"))),
                         (2140,8060,((17,"#544244"),(15,"#cea766"),(12,"#8d684e")))):
        x,z = pixel(u,v)
        for r,col in anneaux:
            dessin.ellipse((x-r,z-r,x+r,z+r),fill=col)
    dessin.line([pixel(2235,8109),pixel(2251,8128)],fill="#30292c",width=7)
    for u,_,v in plan["lampes_bois"]:
        x,z = pixel(u,v)
        dessin.ellipse((x-2,z-2,x+2,z+2),fill="#ffcc78")
    taran = [t[1:] for t in plan["taran"]["batiments"]]
    for u, v, w, d, angle in plan["batiments"] + plan["marome"]["batiments"] + taran:
        dessin.polygon(
            [
                pixel(
                    u + i * w * cos(angle) - j * d * sin(angle), v + j * d * cos(angle) + i * w * sin(angle)
                )
                for i, j in [(-0.5, -0.5), (-0.5, 0.5), (0.5, 0.5), (0.5, -0.5)]
            ],
            fill="#827663",
        )
    # Même découpe au bord de la piste que sur les huit nappes d'eau.
    for bassin in plan["craie"]+plan["sources"]["eaux"]:
        dessin.polygon([pixel(*p) for p in bassin["bord"]],fill="#489f9d",outline="#d5ecd5")
    for x in (3882.,3886.,3891.):
        dessin.line([pixel(x+2.,6068.),pixel(x-1.,6085.),pixel(x+3.,6109.)],fill="#b5f3ed",width=2)
    for x,h,z in sorted(plan["cimes_spire"]+plan["balcons"]+plan["tables_ouest"]+plan["tables_col"],key=lambda s:s[1]):
        u,v = pixel(x,z)
        r = 2+h*.14
        dessin.ellipse((u-r,v-r,u+r,v+r),fill="#885e49",outline="#c58f64")
        dessin.ellipse((u-r*.67,v-r*.84,u+r*.31,v+r*.37),fill="#e1ba86")
    dessin.line([pixel(x,z) for x,z,_ in plan["sources"]["voie"]],fill="#f7cf8e",width=3)
    u,v=pixel(-426.,8355.)
    dessin.ellipse((u-9,v-6,u+9,v+6),fill="#78cebd",outline="#d5ac6d")
    a,b=pixel(-404.,8348.)
    dessin.ellipse((a-9,b-9,a+9,b+9),fill="#709854",outline="#b1d083")
    a,b=pixel(-373.,8364.)
    dessin.rectangle((a-5,b-4,a+5,b+4),fill="#ac854c",outline="#f7cf8e")
    for x,z in ((-740,8070),(-450,8330)):
        a,b=pixel(x,z)
        dessin.ellipse((a-5,b-4,a+5,b+4),fill="#14293b",outline="#f7cf8e")
    import aqueduc_002
    for voie in plan["confins"].values():
        dessin.line([pixel(x,z) for x,z,_ in voie],fill="#f7cf8e",width=2)
    a,b=pixel(-2136.,6949.)
    dessin.ellipse((a-7,b-7,a+7,b+7),fill="#436275",outline="#d7bb88")
    for j in range(3):
        a,b=pixel(-1381.+j*6.,5462.+j*12.)
        dessin.ellipse((a-5,b-4,a+5,b+4),fill="#559a96",outline="#ed924c")
    for voie in plan["oued"].values():
        dessin.line([pixel(x,z) for x,z,_ in voie],fill="#f7cf8e",width=2)
    for x,z,r in ((-2621.,1581.,5.8),(-2737.,2175.,1.4)):
        a,b=pixel(x,z)
        dessin.ellipse((a-r,b-r,a+r,b+r),fill="#579da6",outline="#e8c99a")
    for v in aqueduc_002.PILES:
        dessin.polygon([pixel(*aqueduc_002.xz(i,v+j)) for i,j in [(-3,-4),(3,-4),(3,4),(-3,4)]],
                       fill="#ca855c",outline="#803f36")
    for v in aqueduc_002.ARCHES:
        dessin.line([pixel(*aqueduc_002.xz(0,v+i)) for i in (-6,6)],fill="#874d42",width=3)
    for voie in plan["falun"].values():
        dessin.line([pixel(x,z) for x,z,_ in voie],fill="#f7cf8e",width=2)
    for x,z,d,c in ((3130,808,6,"#4d9884"),(3781,1625,5,"#a04338"),(2041,228,9,"#f1deb6")):
        a,b=pixel(x,z)
        dessin.ellipse((a-d,b-d,a+d,b+d),fill=c,outline="#895836")
    for x,z,l,h,a,c in ([(2699,718,10,7,.13,"#c79d5e")]
        +[(3170+7*i,2141+6*j,5.8,4.5,.21,"#a25b48") for j in range(4) for i in range(11)]):
        dessin.polygon([pixel(x+i*l*cos(a)-j*h*sin(a),z+i*l*sin(a)+j*h*cos(a))
            for i,j in [(-.5,-.5),(-.5,.5),(.5,.5),(.5,-.5)]],fill=c)
    for x,z,d in plan["sources"]["arbres"]:
        a,b=pixel(x,z)
        dessin.ellipse((a-d*.5,b-d*.5,a+d*.5,b+d*.5),fill="#dec342",outline="#b07638")
    for x,z,r in plan["verger"]:
        a,b=pixel(x,z)
        dessin.ellipse((a-r,b-r,a+r,b+r),fill="#859f47",outline="#436133")
    import verger_002
    for (x,z,w,h,ang),ton in ((verger_002.PRESSOIR,"#c65843"),(verger_002.HANGAR,"#e4be6c")):
        dessin.polygon([pixel(x+i*w*cos(ang)-j*h*sin(ang),z+i*w*sin(ang)+j*h*cos(ang))
            for i,j in [(-.5,-.5),(-.5,.5),(.5,.5),(.5,-.5)]],fill=ton)
    from mare_plan import rive
    for echelle,ton in ((1.075,"#c6b577"),(1.013,"#a3d8b7"),(1.,"#639c99"),(.876,"#45818d"),(.61,"#35697e")):
        dessin.polygon([pixel(*rive(tau*i/128,echelle)) for i in range(128)],fill=ton)
    for chemin in plan["mare"]["sentes"].values():
        dessin.line([pixel(*p) for p in chemin],fill="#d3bd8f",width=2)
    platelage = [pixel(*p) for p in plan["mare"]["ponton"]]
    dessin.line(platelage, fill="#614531", width=6)
    dessin.line(platelage, fill="#f3bd75", width=4)
    for x,_,z in plan["mare"]["lampes"]:
        u,v=pixel(x,z)
        dessin.ellipse((u-2,v-2,u+2,v+2),fill="#ffdf91")
    # Les sept axes complets se superposent en vectoriel à hauteur de pont.
    for u, v in plan["ponts"]:
        dessin.line([pixel(0, 0), pixel(u * 0.25, v * 0.25)], fill="#89947f", width=2)

    masque = Image.new("L", terrain.size, 0)
    ImageDraw.Draw(masque).polygon([pixel(*p) for p in CONTOUR], fill=255)
    terrain.putalpha(masque)
    return terrain


def distance_pistes(q):
    """Distances en demi-mètres aux axes, ramenées à la largeur du matériau.

    À une jonction, l'écart signé d'une seule piste décrirait une couture
    entre deux chemins. Ici chaque segment contribue à l'écart minimum.
    """
    # Les sentes et le fondu de la chaussée peuvent dépasser le dernier
    # échantillon de marche. Garder une tuile de 32 m après la limite.
    x0, z0 = -3968, -96
    x1, z1 = ((max(p[k] for p in CONTOUR)//32+2)*32 for k in (0,1))
    xs = np.arange(x0, x1, 0.5) + 0.25
    zs = np.arange(z0, z1, 0.5) + 0.25
    resultat = np.full((len(zs), len(xs)), 12., dtype=np.float32)
    from relief_cuvette import montee
    voies = [(q.routes["prairie"], 4.76), (montee(q)[:-4], 1.86)]
    for cle in ("marome", "falun", "dorsale", "mine", "relais", "bazar",
                "herbes", "vallon", "desert", "croix", "ravin", "pont", "creux",
                "liaison", "couloir", "bassin", "defile", "traverse", "paves", "taran", "t-est", "corne", "bambou", "brume", "flanc", "rouge", "vergers", "ouest-haut","oued","balcon","ocre","mont","eau","jardin"):
        voies.append((q.sillons[cle], q.largeurs[cle]))
    from sente_sources import trace
    voies.append((trace(),2.32))
    import gres_ouest, citerne_ouest, aqueduc_002
    voies.extend((v,2.1) for v in (gres_ouest.chemins()|citerne_ouest.chemins()).values())
    voies.append((aqueduc_002.chemin(q),2.58))
    import karst_002
    for cle,voie in karst_002.chemins().items():
        if cle.startswith("poche"):
            voies.append((voie,3.8))
    import col_002
    import arche_ouest
    voies.extend((v,2.1) for v in (arche_ouest.chemins()|col_002.chemins()).values())
    import acces_falun, refuge_002
    voies.append((refuge_002.trace(), 2.26))
    voies.extend((t, 2.12) for t in acces_falun.chemins().values())
    for rue in q.ruelles:
        voies.append(([[x, z, 4.] for x,z in rue], 2.1))
    from cours_marome import circulation, sols
    sols(q,xs,zs,resultat)
    for acces, largeur in circulation(q):
        voies.append(([[x, z, 4.] for x,z in acces], largeur))
    import taran_carte
    for acces, largeur in taran_carte.circulation():
        voies.append(([[x,z,3.] for x,z in acces],largeur))
    from mare_plan import sentes
    for acces in sentes(q).values():
        voies.append(([[x,z,1.30] for x,z in acces],1.81))
    for voie, largeur in voies:
        for (u, v, _), (a, b, _) in zip(voie, voie[1:]):
            i = slice(*xs.searchsorted([min(u, a) - 13, max(u, a) + 13]))
            j = slice(*zs.searchsorted([min(v, b) - 13, max(v, b) + 13]))
            if i.start == i.stop or j.start == j.stop:
                continue
            x, z = xs[i] - u, zs[j, None] - v
            dx, dz = a - u, b - v
            t = np.clip((dx * x + dz * z) / (dx * dx + dz * dz), 0., 1.)
            distance = np.hypot(x - dx * t, z - dz * t) * (4.76 / largeur)
            np.minimum(resultat[j, i], distance, out=resultat[j, i])
    resultat *= 255. / 12.
    brut = np.rint(resultat, out=resultat).astype("u1")
    del resultat
    return emballer(x0,z0,brut)


def dessiner(jeu, args, q):
    plan = json.loads((jeu / "monde/urbus.json").read_text(encoding="utf-8"))
    image = fond(plan, q)
    x0,z0 = np.floor(np.min(CONTOUR,axis=0)).astype(int)
    for nom,x,z,w,h,g,n,d,s in plan["fonds"]:
        cible = jeu / "art/urbus" / (nom+".png")
        a,b = int(x-x0),int(z-z0)
        tuile = image.crop((a-g,b-n,a+w+d,b+h+s))
        if args.verifier:
            with Image.open(cible) as source:
                if source.size != tuile.size or source.tobytes() != tuile.tobytes():
                    raise SystemExit(f"Fond à régénérer · {nom}")
        else:
            tuile.save(cible,compress_level=9)
    return image.size


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--verifier", action="store_true")
    parser.add_argument("--chemins",action="store_true",help="Recalculer seulement les distances aux pistes, sans retoucher les fonds.")
    args=parser.parse_args()
    jeu = Path(__file__).resolve().parents[2] / "jeu"
    q = Quartier()
    taille = "inchangé" if args.chemins else dessiner(jeu,args,q)
    champ = jeu / "monde/chemins_urbus.bin"
    donnees = distance_pistes(q)
    if args.verifier:
        # Accepter les différents niveaux de compression d’un même atlas.
        if vars(Plan(champ.read_bytes())) != vars(Plan(donnees)):
            raise SystemExit("Champ de distance des pistes à régénérer")
    else:
        champ.write_bytes(donnees)
    print("Plan d’Urbus", taille, "chemins", len(donnees), "octets")


if __name__ == "__main__":
    main()
