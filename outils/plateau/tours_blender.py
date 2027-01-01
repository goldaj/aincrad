"""Fabrication des tours à colimaçons. Les contours sont préparés par tours_plan."""

from itertools import pairwise
from fabrique_blender import (
    BLOC,
    CHAUX,
    CUIVRE,
    FER,
    GRÈS,
    LAITON,
    LAMPE,
    X,
    Y,
    Z,
    anneau,
    disque,
    equerre,
    json,
    livrer,
    melange,
    point,
    preparer,
    radial,
)
from ensembles_blender import SCENES
from granit_blender import Galerie, q, cap


def chiffre(o, p, u, num, teinte):
    """Cartouches du 001. Les deux jambages du V partagent un seul empattement."""
    roman = "X" * (num // 10) + ("", "I", "II", "III", "IV", "V", "VI", "VII", "VIII", "IX")[num % 10]
    for j, c in enumerate(roman):
        a = p + u * 0.425 * (j - (len(roman) - 1) * 0.5)
        for s in (0,) if c == "I" else (-1, 1):
            t = a + u * (s * 0.146) + Y * 0.239
            b = a - (u * (s * 0.146) if c == "X" else u * 0) - Y * 0.239
            o.poutre(t, b, 0.061, teinte, LAMPE)
            for x in (t,) if c == "V" and s == 1 else (t, b):
                o.poutre(x - u * 0.056, x + u * 0.056, 0.037, teinte, LAITON)


def dalle(lot, pts, teinte, mat=BLOC, sens=1):
    if (pts[1] - pts[0]).cross(pts[-1] - pts[0]).y * sens < 0:
        pts = pts[::-1]
    lot.face(pts, teinte, mat)


def paroi(lot, a, b, bas, haut, ton, mat=CHAUX):
    lot.face([a + Y * bas, b + Y * bas, b + Y * haut, a + Y * haut], ton, mat)


class Tour(Galerie):
    """Les tronçons droits, la silhouette et la parure relèvent de chaque plateau."""

    retombee_externe = False
    entree_radiale = False
    # Déclinaison de la volée en quatre métaux et pierres.
    tons = ()

    def coque(self):
        NUIT = self.tons[0]
        for cle, h, ton, sens in (
            ("sol", 0.0, self.pierre, 1),
            ("plafond", self.h, melange(self.pierre, 0.648), -1),
        ):
            for points in self.b[cle]:
                dalle(self.base, [q(p, h) for p in points], ton, BLOC, sens)
        for boucle in self.b["limites"]:
            for debut, fin in pairwise(boucle):
                a, b = q(debut), q(fin)
                if (b - a).length < 0.001:
                    continue
                couleur = melange(self.pierre, self.r.uniform(0.862, 1.103))
                if self.decoupe(a, b, couleur):
                    continue
                paroi(self.base, a, b, 0.0, self.h, couleur)
                if self.parements:
                    self.parement(a, b)
        for x, z, angle, largeur in self.b["arcs"]:
            if not self.portique(x, z):
                continue
            u = radial(angle)
            p = point(x, 0, z)
            self.pose(self.nom_portique(), p, angle, (largeur / 3.0, 1.0, 1.0))
            for s in (-1, 1):
                self.c.bloc(
                    p + u * (s * largeur * 0.458) + Y * 1.382,
                    (largeur * 0.082, 2.786, 0.436),
                    NUIT,
                    FER,
                    equerre(u),
                )

    def nom_portique(self):
        return "Portique" + str(self.n)

    def decoupe(self, a, b, couleur):
        return False

    def portique(self, x, z):
        return True

    def colimacon(self, modele=None):
        """Une rampe partagée conserve ses contacts exacts à chaque niveau.

        Le modèle optionnel est dessiné en local avec l'origine au centre
        du colimaçon et le premier giron sur +X. Il convient aux seuls
        escaliers de même profil, sens, hauteur et développement.
        """
        NUIT, BLEU, ETAIN, JAUNE = self.tons
        d = self.d
        s = d["spirale"]
        m = s["debut"]
        r = s["rayon"]
        centre = self.fin
        h = d["cotes"][-1]
        e = s["largeur"] / 2
        a, b = r - e, r + e
        chemin = [((q(p) - centre).normalized(), y) for p, y in zip(d["axe"][m:], d["cotes"][m:])]
        o, c = self.lot("Escalier") if modele is None else None, self.c
        if modele is not None:
            self.pose(modele, centre, cap(chemin[0][0]))

        # Quatre marches à flanc ouvert dégagent l'accès transversal.
        # À la neuvième volée l'arrivée longe la première marche à rebours.
        # Son bord extérieur s'incline pour rejoindre la dalle sans ressaut.
        def retombee(i):
            return self.retombee_externe and i < 8

        def bord(j, h):
            return h - 0.579 * min(1.0, (8 - j) / 4) if retombee(j) else h

        for i, ((u, y), (v, t)) in enumerate(pairwise(chemin)):
            q0, q1 = centre + Y * y, centre + Y * t
            milieu = (t + y) * 0.5 - (0.033 if i < 2 else 0.0)
            couleur = melange(self.pierre, self.r.uniform(0.912, 1.173))
            # Les faces d'appui se rejoignent sur chaque point du tracé.
            # Deux bandes font porter l'axe sur une arête, même en diagonale.
            ex0, ex1 = bord(i, y), bord(i + 1, t)

            # Au débouché radial, le flanc intérieur rejoint le sol sur
            # toute la première marche. La pente se résorbe en huit pas.
            def aile(j, hauteur):
                if not self.entree_radiale or j >= 9:
                    return 0.0
                return min(hauteur, chemin[1][1] * (9 - j) / 8)

            e0, e1 = aile(i, y), aile(i + 1, t)
            for x, z, d0, d1 in ((a, r, y, t), (r, b, ex0, ex1)):
                A, B = q0 + u * x - Y * (e0 if x == a else 0.0), q1 + v * x - Y * (e1 if x == a else 0.0)
                C, D = centre + v * z + Y * d1, centre + u * z + Y * d0
                dalle(c, [A, B, C], NUIT)
                dalle(c, [A, C, D], NUIT)
            if o is not None:
                # Une marche mince laisse passer la première allée sous la volée.
                coins = [centre + u * a, centre + v * a, centre + v * b, centre + u * b]
                couche = [p + Y * milieu for p in coins]
                if retombee(i):
                    couche[2] = coins[2] + Y * ex1
                    couche[3] = coins[3] + Y * ex0
                    # Le nez de marche conserve sa cote sur toute la bande intérieure.
                    couche.insert(2, centre + v * r + Y * t)
                    couche.append(centre + u * r + Y * y)
                    panneaux = [couche[:3] + [couche[5]], couche[2:]]
                else:
                    panneaux = [couche]
                for panneau in panneaux:
                    dalle(o, panneau, couleur, GRÈS)
                    dalle(o, [p - Y * 0.107 for p in panneau], NUIT, BLOC, -1)
                for j, (A, B) in enumerate(pairwise(couche + [couche[0]])):
                    face = [A, B, B - Y * 0.107, A - Y * 0.107]
                    if (u.cross(v)).y > 0:
                        face.reverse()
                    o.face(face, self.metal if j == 0 else BLEU, CUIVRE)
                o.poutre(couche[-1] + Y * 0.009, couche[0] + Y * 0.009, 0.019, JAUNE, LAITON, 0.033)
                if retombee(i):
                    o.poutre(
                        centre + u * r + Y * (y + 0.009),
                        couche[-2] + Y * 0.009,
                        0.018,
                        JAUNE,
                        LAITON,
                        0.031,
                    )
            if i >= 4:
                for rayon in (a, b):
                    origine = q0 + u * rayon
                    f = q1 + v * rayon
                    if rayon == b:
                        origine += Y * (ex0 - y)
                        f += Y * (ex1 - t)
                    c.face([origine, f, f + Y * 1.038, origine + Y * 1.038], NUIT, FER)
                    if o is None:
                        continue
                    o.poutre(origine + Y * 0.167, f + Y * 0.167, 0.052, self.metal, FER)
                    if i % 2 == 0:
                        o.fut(origine, origine + Y * 1.042, 0.031, 0.023, self.metal, CUIVRE, 7)
                        o.fut(origine + Y * 0.846, origine + Y * 0.985, 0.057, 0.033, JAUNE, LAITON, 7)
                    if i % 7 == 0 and rayon == a:
                        disque(o, origine + Y * 1.066, Y, 0.066, 0.148, self.lueur, LAMPE, 8)
        if o is not None:
            for rayon in (a, b):
                o.courbe(
                    [
                        centre + u * rayon + Y * ((bord(i, y) if rayon == b else y) + 1.032)
                        for i, (u, y) in enumerate(chemin[4:], 4)
                    ],
                    0.045,
                    JAUNE if rayon == a else ETAIN,
                    LAITON,
                    8,
                    lisser=True,
                )
        for i, (u, y) in enumerate(chemin):
            if i % 13 == 0:
                self.feu(centre + u * (r - 0.138) + Y * (y + 1.645), self.lueur, 4.529, 1.441)
        if o is not None:
            self.noyau(o, centre, h, chemin, a)
        self.sas(h, r, e)

    def noyau(self, o, centre, h, chemin, a):
        _, _, ETAIN, _ = self.tons
        # Gnomon suspendu. L'axe reste traversable au sol.
        o.fut(centre + Y * 2.589, centre + Y * (h + 2.862), 0.113, 0.249, ETAIN, FER, 10)
        o.fut(centre + Y * 2.346, centre + Y * 2.591, 0.013, 0.224, self.lueur, LAMPE, 10)
        for i, (u, y) in enumerate(chemin):
            if not i % 9 and y > 2.612:
                disque(o, centre + Y * y, Y, 0.352, 0.163, self.metal, LAITON, 10)
                o.poutre(centre + Y * y, centre + u * a + Y * (y + 0.047), 0.111, self.metal, CUIVRE)
                disque(o, centre + Y * (y + 0.131), Y, 0.27, 0.078, self.lueur, LAMPE, 10)

    def sas(self, h, r, e):
        NUIT, BLEU, ETAIN, JAUNE = self.tons
        haut = q(self.d["haut"], h)
        u = (haut - q(self.d["axe"][-2], h)).normalized()
        # Palier tangent, avec un seuil perpendiculaire au sens de marche.
        v = (haut - self.fin - Y * h).normalized()
        u = v.cross(Y) * (1 if u.dot(v.cross(Y)) > 0 else -1)
        p = haut + u * 0.536
        for lot in self.c, self.s:
            lot.bloc(p - Y * 0.069, (1.072, 0.138, e * 2.0), BLEU, BLOC, equerre(u))
        for s in (-1, 1):
            t = haut + v * (e * s)
            self.c.face([t, t + u, t + u + Y * 1.036, t + Y * 1.036], NUIT, FER)
            self.s.poutre(t + Y * 1.031, t + u + Y * 1.031, 0.083, JAUNE, LAITON)
        self.acces(haut + u * 1.04, -u, self.destination, haut=True)
        self.feu(haut + Y * 1.822 - u * 0.364, self.lueur, 5.133, 2.139)
        toit = h + 3.127
        if self.h < toit:
            for a, b in pairwise(self.b["trappes"][0]):
                paroi(
                    self.base, q(a), q(b), self.h, toit, melange(self.pierre, self.r.uniform(0.484, 0.753))
                )
                dalle(self.base, [q(a, toit), q(b, toit), self.fin + Y * toit], NUIT, BLOC, -1)
        for y in (self.h - 0.063, toit - 0.334):
            anneau(self.s, self.fin + Y * y, X, Z, r + e + 0.028, 0.056, ETAIN, FER, 48)


def exporter(sortie, plans, nom, quartier, banque, salle, decorer, registre, centre, rayon):
    SCENES[nom] = quartier
    mat = preparer()
    lots = {quartier + "_parures": banque(mat, plans)}
    for b in plans:
        g = salle(b)
        g.coque()
        g.courant()
        g.colimacon()
        decorer(g)
        lots[g.d["cle"]] = [o.finir(mat) for o in g.objets if o.faces]
        print(g.d["cle"], g.d["nom"], flush=True)
    livrer(nom, quartier, lots, centre, rayon, ("Contacts", "Ornements"))
    fichier = sortie / "jeu/monde" / (quartier + ".json")
    fichier.parent.mkdir(parents=True, exist_ok=True)
    source = registre([b["plan"] for b in plans])
    fichier.write_text(
        json.dumps(source, ensure_ascii=False, separators=(",", ":"), allow_nan=False) + "\n",
        encoding="utf-8",
        newline="\n",
    )
