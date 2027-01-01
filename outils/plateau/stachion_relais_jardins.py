"""Petites scènes en lisière du marché et mobilier de piste."""
from math import sin, tau, pi, radians
from random import Random

from fabrique_blender import (
    X, Y, Z, point as p, radial, disque, anneau, lanterne, cable,
    feuille, corolle, PLEIN, BOIS, LAITON, ÉTOFFE, GRÈS, ÉMAIL,
)
from stachion_relais_atelier import (
    Modele, pied, visser, MER, BLEU, VERT, CUIR, BOIS_NOIR, BOIS_CLAIR, OR,
    LIN, BLANC, SAFRAN, GRENADE, PLATRE, ARGILE,
)
from stachion_relais_oasis import B, C
from stachion_relais_plan import pistes
from stachion_rues import socle
from karluin_rue import pot


def bourrelet(m, q, t, e=1.):
    for y, h, r, teinte in ((.231, .712, 1.112, PLATRE), (.563, .316, 1.061, t),
                            (.755, .114, 1.143, LIN), (.814, .027, .973, "593927")):
        disque(m.o, q+Y*y*e, Y, r*e, h*e, teinte, ÉMAIL if t==teinte else GRÈS, 12)
    disque(m.c, q+Y*.341*e, Y, 1.113*e, .919*e, t, PLEIN, 10)


def decor(g):
    catalogue = {}
    for k in range(2):
        m = Modele(g, "JardinDesUrnes"+str(k))
        r = Random(8801+k)
        couleur = (GRENADE, VERT)[k]
        bourrelet(m, Y*.0, couleur)
        for j in range(16):
            u = radial(j*2.39)
            a = u*r.uniform(.321, .926)+Y*.818
            b = a+u*.247+Y*r.uniform(.344, .947)
            for s in (-1, 1):
                v = u.cross(Y)*s
                feuille(m.o, a, b-a+v*.193, v*.151, r.choice(("abc156", "6e963a", "347755")))
            if j%2==0:
                corolle(m.d, b, u, u.cross(Y)+Y*.251, .141,
                        r.choice((GRENADE, SAFRAN, BLANC)), nb=5)
        catalogue["bac"+str(k)] = m.enregistrer()
        m = Modele(g, "VenteDesJarres"+str(k))
        socle(m.o, m.c, Y*.107, (2.332, .384, 1.416), PLATRE)
        for i in range(-1, 2):
            for j in range(2):
                q = p(.717*i, .301, (j-.5)*.732)
                h = r.uniform(.496, 1.081)
                t = (ARGILE, MER, BLEU, LIN, CUIR)[(i+j*2+k)%5]
                pot(m.o, q, .321, h, t, True, 9)
                disque(m.c, q+Y*h*.5, Y, .289, h, t, PLEIN, 7)
                for y in (.51, .663):
                    anneau(m.d, q+Y*y*h, X, Z, .323, .021, OR, LAITON, 12)
        catalogue["pots"+str(k)] = m.enregistrer()
    m = Modele(g, "BancDesCaravanes")
    socle(m.o, m.c, Y*.161, (3.261, .71, .833), PLATRE)
    socle(m.o, m.c, p(0., .81, -.331), (3.287, .689, .17), LIN)
    for i in range(-2, 3):
        q = p(i*.633, .554, .091)
        m.o.taille_douce(q, (.611, .109, .735), MER if i%2 else BLEU, ÉTOFFE, k=0, coupe=.077)
        visser(m.d, q+Y*.316-Z*.303, X, .173, MER)
    catalogue["banc"] = m.enregistrer()
    m = Modele(g, "LuminaireDuRelais")
    pied(m.o, m.c, Y*0., 3.481, MER, .132)
    for s in (-1, 1):
        m.o.poutre(Y*2.53, X*.579*s+Y*3.104, .079, BOIS_CLAIR)
        lanterne(m.o, X*.521*s+Y*2.713, X, 1.102)
        m.d.poutre(Y*.836, X*.331*s+Y*1.231, .066, OR, LAITON)
        m.d.poutre(Y*1.626, X*.331*s+Y*1.231, .066, OR, LAITON)
    m.o.poutre(p(-.71, 3.131, 0.), p(.71, 3.131, 0.), .128, BOIS_NOIR)
    catalogue["fanal"] = m.enregistrer()
    return catalogue


def seuils(g, plan, obstacles):
    """Deux portiques signalent la traversée. Trois châles sur chaque haussière."""
    cle = "relais_accueil"
    o, d = (g.lot(cle, a+"PortiquesDuRelais") for a in ("", "Proche"))
    c = g.contact(cle, "PortiquesDuRelais")
    axe = plan["voies"][18]
    for j, i in enumerate((67, 77)):
        x, z = axe[i]
        q = p(x, 13., z)
        v = (p(axe[i+1][0], 0., axe[i+1][1])-p(axe[i-1][0], 0., axe[i-1][1])).normalized()
        u = Y.cross(v)
        ton = (BLEU, GRENADE)[j]
        for s in (-1, 1):
            t = q+u*(s*4.394)
            if not obstacles.libre(t.x, t.z, .521):
                raise ValueError(f"Emprise du portique {j}, poteau {s} à revoir")
            obstacles.reserver(t.x, t.z, .92)
            pied(o, c, t, 6.403, ton, .25)
            o.poutre(t+Y*4.043, t+Y*5.106-u*s*.953, .15, BOIS_NOIR)
            for t0 in (1, -1):
                b = t+Y*2.481+v*.521*t0
                lanterne(o, b, u, 1.186)
                o.poutre(t+Y*2.875, b+Y*.394, .113, BOIS_NOIR)
                visser(d, t+Y*1.569+v*t0*.235, u*t0, .282, ton)
            g.eclairer(t+Y*2.367-u*s*.31, "ffd082", 6.17, 1.62)
        o.poutre(q+Y*5.192-u*4.693, q+Y*5.192+u*4.693, .194, BOIS_CLAIR)
        cable(o, q+Y*6.218-u*4.378, q+Y*6.218+u*4.378, .561, .05)
        for k in range(-6, 7):
            a = q+u*(k*.619)+Y*(5.676+.011*k*k)
            h = (1.681, 1.279, 1.038)[k%3]
            t = a-Y*h+v*(.251*sin(k+.37))
            w = u*.279
            color = (ton, LIN, SAFRAN)[k%3]
            o.face([a-w, a+w, t+w, t-Y*.341, t-w], color, ÉTOFFE)
            d.poutre(t-w, t-Y*.34, .028, OR, BOIS)
            d.poutre(t+w, t-Y*.34, .028, OR, BOIS)
            d.fut(t-Y*.34, t-Y*.487, .018, .059, OR, ÉTOFFE, 6)
    g.ajouter(cle, o, d, c)


def massifs(g, arbres, plan, parcelles, mobilier):
    r = Random(6354)
    espace = pistes(plan)
    espace.reserver(C.x, C.z, 13.41)
    espace.reserver(B.x, B.z, 9.779)
    # Les baies donnent sur l'axe des porches, y compris au dos des maisons.
    for typ, q, largeur, e, a in parcelles:
        if typ=="toit":
            v = radial(a+pi/2)
            espace.reserver(q.x, q.z, .5*(largeur*largeur+e*e)**.5+.474)
            t, t1 = q-v*13.4, q+v*13.4
            espace.reserver(t.x, t.z, 1.803, (t1.x, t1.z))
        elif typ=="arbre":
            espace.reserver(q.x, q.z, 2.163)
    for deg, rayon in ((48, 25.11), (260, 31.877), (165, 33.211)):
        q = C+radial(radians(deg))*rayon
        espace.reserver(q.x, q.z, 4.197)
    for cellule in g.instances["relais_argile"].values():
        for nom, lignes in cellule.items():
            if not nom.startswith("Dattier"):
                continue
            for poses in lignes.values():
                for j in range(0, len(poses), 7):
                    espace.reserver(poses[j], poses[j+2], 2.69)
    seuils(g, plan, espace)
    cible = [("fanal", .891), ("bac0", 1.712), ("bac1", 1.712), ("banc", 1.823),
             ("pots1", 1.407), ("pots0", 1.407), ("palmier", 3.64), ("cycas", 1.619)]
    # Alentours du bassin et deuxième couronne de l'oasis.
    for i in range(322):
        index = (6 if i%4==0 else 7) if i<61 else i%len(cible)
        nom, rayon = cible[index]
        angle = r.uniform(0., tau)
        q = (B+radial(angle)*r.uniform(11., 23.3) if i<61 else
             C+radial(angle)*r.uniform(19.2, 73.123))
        if (q-C).length>72.9 or not espace.libre(q.x, q.z, rayon+.52, retenir=True):
            continue
        if nom=="palmier":
            arbres["Dattier"+str(i%3%2)].poser(q, angle, r.uniform(.886, 1.671))
        elif nom=="cycas":
            arbres["Cycas"+str(i%3%2)].poser(q, angle, r.uniform(.71, 1.157))
        else:
            mobilier[nom].poser(q, angle+pi/2)
            if nom=="fanal":
                g.eclairer(q+Y*2.622, "ffca86", 6.842, 1.513)
            elif nom.startswith("bac"):
                arbres["Cycas1"].poser(q+Y*.819, angle, .618)
    for i in range(219):
        a = r.uniform(0., tau)
        q = C+radial(a)*r.uniform(25., 81.)
        if not espace.libre(q.x, q.z, 1.126, retenir=True):
            continue
        for j in range(3):
            t = q+radial(j*2.381)*.381
            arbres["Herbe"+str(i%3)].poser(t, a, r.uniform(.454, .943), loin=134)
