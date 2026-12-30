"""Rives des lacs, réseaux de la Cité et fonds accessibles du plateau.

Les altitudes et ellipses se lisent dans relief.cjs. Les contours sont des
interprétations à l'échelle de la promenade, pas de nouvelles cotes du roman.
"""
import math
import numpy as np
import parcs
from terrain import CARTE, CULEES, MONDE, triangle, NX, NZ, PAS, N, TUILE, lire, lisse, lignes, save_bin


def m(a):
    return (a - 450) * 10450 / 900


LACS = [
    (-5.2, [(161, 724, 43, 35), (179, 711, 23, 22)]),
    (7.4, [(616, 412, 77, 39), (580, 429, 33, 32)]),
    (9.3, [(762, 405, 54, 49), (742, 449, 47, 45), (767, 479, 44, 33), (706, 494, 51, 38), (657, 498, 59, 32)]),
    (5.7, [(845, 475, 36, 66)]), (-3.6, [(693, 577, 52, 29), (712, 603, 36, 37)]),
    (14.4, [(695, 349, 12, 10)]), (-2.8, [(759, 610, 13, 11)]),
]

COURS = [
    [(731, 210, 26), (773, 255, 23), (761, 278, 22), (789, 338, 20), (780, 368, 9.3)],
    [(680, 518, 9.3), (683, 527, 9.3), (688, 557, -3.6), (677, 565, -3.6)],
    [(579, 447, 7.4), (571, 476, 6.8), (585, 510, 5.2), (625, 551, 4), (611, 582, 3.1)],
    [(148, 217, 23), (134, 275, 22), (150, 347, 21), (105, 422, 6), (111, 460, 5), (90, 491, -1)],
]


# Axe et largeur des ruisseaux proposés aux deux franchissements V2.
# Sur ces petits fonds, le contour de la nappe suit le terrain déjà creusé.
RUISSEAUX = {
    "Chataigniers": (-.71, -.015, 16., 24.),
    "Chenaux": (5.27, .022, 10.5, 20.),
}


def affluents():
    """Fenêtres de sommets, distance à la limite du vallon et cote de la nappe."""
    for nom, (hauteur, pente, demi_x, demi_z) in RUISSEAUX.items():
        cx, cz, az, *_ = CULEES[nom]
        i, j = round((cx-NX)/PAS), round((cz-NZ)/PAS)
        cadre = np.s_[j-15:j+16, i-15:i+16]
        x = NX + PAS*np.arange(i-15, i+16)[None, :] - cx
        z = NZ + PAS*np.arange(j-15, j+16)[:, None] - cz
        u = x*math.cos(az) + z*math.sin(az)
        v = z*math.cos(az) - x*math.sin(az)
        marge = np.minimum(demi_x-abs(u), demi_z-abs(v))
        yield cadre, marge, hauteur + pente*v


def retirer_affluents(masque):
    """Réserver ces deux bosquets de rive pour un peuplement local séparé."""
    for cadre, marge, _ in affluents():
        masque[cadre][marge > -5.8] = 0


def asseoir(h):
    """En travers d'un pont, mettre le talus de niveau sur toute sa largeur."""
    for cx, cz, az, longueur, largeur, fleche in CULEES.values():
        c, s = math.cos(az), math.sin(az)
        for k in (-1, 1):
            u = (cx + k * c * longueur * .5 - NX) / PAS
            v = (cz + k * s * longueur * .5 - NZ) / PAS
            y = float(triangle(h, u, v))
            i, j = int(u), int(v)
            cadre = np.s_[j-6:j+7, i-6:i+7]
            x = (np.arange(i-6, i+7)[None, :] - u) * PAS
            z = (np.arange(j-6, j+7)[:, None] - v) * PAS
            dedans = -k * (x*c + z*s)
            bord = abs(z*c - x*s) - largeur * .5
            # Prolonger la tangente de raccord au moins sur le triangle
            # de contact. Côté intérieur, rester sous la face du tablier.
            pente = .13 if fleche < 0 else .078
            plan = y - pente * dedans
            serrage = lisse((6.4 - abs(dedans)) / 3.) * lisse((5.5 - bord) / 3.)
            if fleche < 0 and k == -1:
                # Tolbana. Protéger la pelouse de la fontaine jusqu'à la
                # dernière rangée plane de la place, à l'ouest du pont.
                serrage *= lisse((dedans + 3.5) / 2.5)
                plan = np.where(dedans <= 1.5, y - .08 * dedans, plan)
            sol = h[cadre]
            masque = lisse((10.4 - dedans) / 3.) * lisse((5.5 - bord) / 2.5)
            sol += (plan - sol) * serrage
            sol += np.minimum(0., y - .234 - sol) * masque * lisse((dedans-3.)/2.5)


def berge_rezeru(h, s, x, z):
    """Laisser la gorge au pont et ménager une banquette devant la maison 6."""
    from bati_plan import PIERRES, maisons

    r = np.hypot(x, z)
    travers = x*math.sin(.59) + z*math.cos(.59)
    profondeur = 5.5 * lisse((8.5 - abs(r - 4951)) / 5.)
    decoupe = lisse((29 - abs(travers)) / 13.)
    h[s] -= profondeur * decoupe
    maison = next(p for p in maisons() if p.nom=="Reze6")
    u, v = (maison.x-NX)/PAS, (maison.z-NZ)/PAS
    cote = float(triangle(h,u,v))

    # Interrompre la faille plus tôt du côté habité. Conserver les
    # triangles de l'arche et les fondations en restreignant la reprise.
    cote_rue = lisse((16.85 - travers) / 11.)
    portee = lisse((travers-6.46)/2.54) * lisse((26.35-travers)/3.)
    h[s] += profondeur * (decoupe-cote_rue) * portee

    # Le giron au bas du perron reste visible sur toute sa largeur. Le
    # profil est celui de bati_rezeru.porte, y compris les 3 mm de saillie.
    _, abscisse, palier, n = PIERRES[maison.x]
    nez = 5.32 + .292 + (n-1)*.281 - .003 + .267
    bas = cote + (palier - .137*(n-1) + .003)*maison.echelle[1]
    u0, v0 = maison.local(abscisse,0)
    c, t = math.cos(maison.angle), math.sin(maison.angle)
    large = (x-u0)*c + (z-v0)*t
    long = (z-v0)*c - (x-u0)*t
    talus = lisse((6.1-abs(large))/3.45) * lisse((long-2.25)/2.34) * lisse((15.42-long)/4.)
    seuil = bas - .134 + .025*(long-nez)
    h[s] += (seuil-h[s])*talus
    # Sillon à sec en amont et épaulement plus court à l'aval. Le courant
    # ancien attaquait le flanc extérieur puis repartait vers l'autre bord.
    # Ne pas toucher aux têtes du pont, à la banquette ni au haut des rues.
    veine = r - 4954.72 - .92*np.sin(.39*travers+.51)
    flanc = lisse((3.91-abs(veine))/3.1)
    amont = lisse((-travers+3.1)/7.1) * lisse((travers+22.)/8.)
    aval = lisse((travers-1.6)/4.3) * lisse((11.3-travers)/3.7)
    h[s] -= (1.-talus) * (1.182*flanc*amont + .842*lisse((3.6-abs(r-4947.45))/2.7)*aval)
    if abs(float(triangle(h,u,v))-cote)>.0001:
        raise ValueError("Fondation de la maison 6 déplacée à Rēzeru")


def chenal(largeur, numero, position, t, dx, dz, u, v):
    """Onduler le fond de part et d'autre des sauts, entre les nœuds V2."""
    longueur = math.hypot(dx, dz)
    # Repère du profil de la cascade. Maintenir le déversoir, les rochers
    # de l'aval et les deux raccords au cours libre à leurs cotes exactes.
    s = (t-position)*longueur + 4.9
    poids = lisse((-s-14.)/24.) + lisse((s-25.)/20.)
    poids *= lisse(t*longueur/23.) * lisse((1.-t)*longueur/23.)
    if numero == 1:  # Bancs peu profonds au pied des calcaires.
        axe = np.where(s < 0., .137*np.sin(s*.046+.67) + .049*np.sin(s*.108-1.42),
                       .149*np.sin((s-26.)*.095) + .034*np.cos(s*.181-.61))
        amplitude = .048*np.cos(s*.117-.51) + .026*np.sin(s*.267)
    else:  # Replis plus courts de la gorge.
        axe = np.where(s < 0., .149*np.sin(s*.064-1.21) + .052*np.cos(s*.159+.42),
                       .171*np.sin((s-25.)*.111) + .061*np.cos(s*.163+.45))
        amplitude = .049*np.cos(s*.157) + .038*np.sin(s*.352-.21)
    amplitude += .054*lisse((s-60.)/26.)  # Le lit s'élargit en débouchant dans le lac.
    devers = axe * poids * largeur / longueur
    rayon = (.5 + amplitude*poids) * largeur
    return rayon - np.hypot(u - dz*devers, v + dx*devers)


def creuser(h, masque):
    """Réunir les distances signées avant le modelage pour éviter un lit en escalier."""
    eau = np.full_like(h, -64.)
    portee = np.full_like(h, -2000.)

    def cadre(x0, z0, x1, z1):
        a = max(0, math.floor((x0 - 20 - NX) / PAS))
        b = max(0, math.floor((z0 - 20 - NZ) / PAS))
        c = min(N, math.ceil((x1 + 20 - NX) / PAS))
        d = min(N, math.ceil((z1 + 20 - NZ) / PAS))
        x = np.arange(a, c + 1, dtype="f4")[None, :] * PAS + NX
        z = np.arange(b, d + 1, dtype="f4")[:, None] * PAS + NZ
        return (slice(b, d + 1), slice(a, c + 1)), x, z

    def nappe(s, distance, niveau):
        garder = distance > portee[s]
        np.copyto(eau[s], np.broadcast_to(niveau, garder.shape), where=garder, casting="unsafe")
        np.maximum(portee[s], distance, out=portee[s])

    def lac(cx, cz, rx, rz, niveau, ecart=1., ang=0.):
        r = max(rx, rz) + abs(ecart) * 16
        s, x, z = cadre(cx-r, cz-r, cx+r, cz+r)
        dx, dz = x - cx, z - cz
        u = (math.cos(ang) * dx + math.sin(ang) * dz) / rx
        v = (math.cos(ang) * dz - math.sin(ang) * dx) / rz
        d = (1 - np.hypot(u, v)) * min(rx, rz)
        d += ecart * (6 * np.sin(.031 * x + .008 * z) + 3.4 * np.cos(.059 * z + .009 * x) + 1.94 * np.sin(.13 * x - .072 * z))
        nappe(s, d, niveau)

    def riviere(pts, largeur, numero=None):
        for j, ((u, v, haut), (a, b, bas)) in enumerate(zip(pts, pts[1:])):
            r = largeur * .5
            s, x, z = cadre(min(a,u) - r, min(v,b) - r, max(u,a) + r, max(v,b) + r)
            dx, dz = a - u, b - v
            t = np.clip(((x-u)*dx + (z-v)*dz) / max(dx*dx+dz*dz, .01), 0., 1.)
            seuil = denivele(numero,j)
            rx, rz = x - u - dx*t, z - v - dz*t
            if seuil:
                position, part = seuil
                f = (1.-part)*t + part*lisse(.5+(t-position)*math.hypot(dx,dz)/3.2)
                distance = chenal(largeur, numero, position, t, dx, dz, rx, rz)
            else:
                distance = r - np.hypot(rx, rz)
                f = t
            nappe(s, distance, haut + (bas-haut)*f)

    from escales import ANSE_SOURCES, BASSIN, denivele
    lac(*BASSIN)
    lac(*ANSE_SOURCES)
    for cote, ellipses in LACS:
        for i, j, a, b in ellipses:
            lac(m(i), m(j), a * 10450 / 900, b * 10450 / 900, cote)
    for num, cours in enumerate(COURS):
        pts = [(m(i), m(j), altitude) for i, j, altitude in cours]
        if num == 2:
            pts.append((1790, 2135, 1.55))
        riviere(pts, [17, 26, 19, 16][num], num)
    # La Cité, sa rivière et les douves distinctes du Palais. Trois îles au jardin.
    courbe = next(lignes(lire("traces.json")["riviere"]))
    riviere([(x, z, .00124 * (3300 - z) - .31) for x, z in courbe], 45)
    lac(1790, 2135, 45, 45, 1.13, 0)
    riviere([(-196, 2985, .15), (-196, 2714, .15), (196, 2714, .15), (196, 2985, .15)], 44)
    s, x, z = cadre(-210, 3965, 210, 4155)
    d = np.minimum(205 - abs(x), 91 - abs(z - 4060))
    for cx, cz, ray in ((-138, 4063, 42), (4, 4058, 24), (119, 4062, 28)):
        d = np.minimum(d, np.hypot(x - cx, z - cz) - ray)
    nappe(s, d, -1.285)
    # Square de l'Anse. Chercher le point le plus proche de l'arc,
    # extrémités comprises, afin de fermer le canal sur deux anses rondes.
    cx, cz, _, a = parcs.plan()[parcs.ANSE]
    s, x, z = cadre(cx-64., cz-64., cx+64., cz+64.)
    u = np.arctan2(z-cz, x-cx)-a
    angle = a+np.clip(np.arctan2(np.sin(u),np.cos(u)), *parcs.ARC)
    nappe(s, parcs.DEMI_LIT-np.hypot(x-cx-parcs.RAYON*np.cos(angle), z-cz-parcs.RAYON*np.sin(angle)), .661)
    # Poches humides de Rata. Les deux franchissements restent individualisés.
    rng = np.random.default_rng(3701)
    for i in range(72):
        a, t = i * 2.4, math.sqrt(rng.random())
        cx, cz = -310 + math.cos(a) * t * 429, -338 + math.sin(a) * t * 235
        rx = rng.uniform(10, 52)
        tj, _, _ = cadre(cx-rx, cz-rx, cx+rx, cz+rx)
        if np.max(masque[tj][..., 0]) < 22:
            niveau = h[round((cz-NZ)/PAS), round((cx-NX)/PAS)]
            lac(cx, cz, rx, rx * .518, float(niveau) - .17, .27, rng.uniform(-.6,.6))
    for cx, cz, niveau, r in [(-290, -113, -.53, 12), (-411.5, -333, -.79, 10)]:
        lac(cx, cz, 36, r, niveau, .05)
    # Un champ de distance continu pour le dernier tronçon de ces deux pistes.
    # Une variation de couverture de quelques pixels ne doit pas faire varier
    # l'altitude d'un mètre sur les chemins des rives.
    bords = []
    for nom, cx, cz, rayon, cote in [("peche", -3348, 2898, 16, -5.2), ("quai", 1775, 600, 21, 9.3)]:
        pts = [(x,z) for _,x,z,*_ in lire("itineraires.json")["troncons"][nom]["points"]][-65:]
        s, x, z = cadre(min(p[0] for p in pts)-rayon, min(p[1] for p in pts)-rayon,
                        max(p[0] for p in pts)+rayon, max(p[1] for p in pts)+rayon)
        distance = np.hypot(x-cx,z-cz) - rayon
        for (u, v), (a, b) in zip(pts, pts[1:]):
            dx, dz = a-u, b-v
            k = np.clip(((x-u)*dx+(z-v)*dz)/max(dx*dx+dz*dz,.01),0.,1.)
            np.minimum(distance,np.hypot(x-u-dx*k,z-v-dz*k) - 6.7,out=distance)
        actif = (portee[s] > -18.) & (abs(eau[s]-cote) < .1)
        bords.append((s, distance, actif*lisse((portee[s]+18.)/12.), cote))
        np.minimum(portee[s], distance, out=portee[s], where=actif)
    # Les appuis du chemin restent à sec hors des ouvrages dessinés. La nappe
    # continue sous les dix ponts urbains, le jardin et les deux platelages.
    for j in range(0, N, 128):
        k = j + 128
        x = np.arange(N, dtype="f4")[None, :] * PAS + NX
        z = np.arange(j, k, dtype="f4")[:, None] * PAS + NZ
        d = portee[j:k, :N]
        if np.max(d) < -15:
            continue
        r = masque[j:k, :, 0].astype("f4") / 255.
        ouvrages = np.zeros_like(d, bool)
        for cx, cz, rayon in [(-290, -113, 24), (-411, -333, 27), (1696, 748, 26), (1641.25, 768.79, 24)]:
            ouvrages |= (x - cx) ** 2 + (z - cz) ** 2 < rayon ** 2
        ville = ((z > 2110) & (x > 1200)) | ((z > 2690) & (x < -3290)) | ((z < 720) & (x > 1660) & (z > 492) & (x < 1820))
        # Sous le viaduc à trois arches, maintenir la rivière ouverte.
        # Affleurements sur les pistes forestières, étangs distincts des routes.
        np.minimum(d, np.where(ouvrages | ville, 1000., 14. - 38. * r), out=d)
        # Les choix de l'illustration et les ellipses du relief peuvent diverger.
        # Laisser des terrasses sèches au port et au pied de la cabane de pêche.
        for cx, cz, rayon in [(825, -450, 122), (2292, -1592, 62)]:
            np.minimum(d, np.hypot(x-cx, z-cz)-rayon, out=d)
        sol = h[j:k, :N]
        surface = eau[j:k, :N]
        plage = np.clip((-d) * .149, 0, 1)
        fond = np.minimum(2.5, np.maximum(0., d) * .143)
        cible = surface + .38 * plage - fond
        influence = lisse((d + 14.) / 10.)
        sol += (cible - sol) * influence
        surface[d < -7.] = -64.
        # La géométrie d’eau se prolonge sous la grève, et le sol cache la marge.
        np.copyto(surface, sol - .4, where=(d < -1.) & (d >= -7.) & (surface > sol))
    for s, distance, actif, cote in bords:
        # Arrivée sur le terre-plein à 54 cm de l'eau. Transition douce
        # vers la pente du terrain naturel entre 5 et 18 mètres de la grève.
        cible = cote + .54 + .025*np.sin(distance)
        h[s] += (cible-h[s]) * lisse(-distance/4.) * actif
    # Trois creux sous les passerelles. Celui des Hauts reste sec.
    for cx, cz, a, l, chute, port in [
        (-2752.27, 999.48, 1.161, 51, 2.85, 44),
        (1696, 748, -.424, 36, 2.25, 28),
        (2160, -1746, -2.31, 51, 3.78, 35),
    ]:
        s, x, z = cadre(cx-port, cz-port, cx+port, cz+port)
        u = (x-cx)*math.cos(a)+(z-cz)*math.sin(a)
        v = (z-cz)*math.cos(a)-(x-cx)*math.sin(a)
        lit = u + 2.5 * np.sin(.12*v)
        h[s] -= chute * lisse((l*.39-abs(lit))/(l*.30)) * lisse((port-abs(v))/(port*.55))
    # Faille sèche sous l'arche de Rēzeru.
    s, x, z = cadre(-4150, 2720, -4077, 2791)
    berge_rezeru(h, s, x, z)
    asseoir(h)
    # Alimenter deux fonds sans déplacer le sol ni les rives précédentes.
    # Les bords de chaque fenêtre sont à sec, même à la cote des vaguelettes.
    for s, marge, niveau in affluents():
        actif = marge > -2.1
        assert np.all(eau[s][actif] == -64.) and np.all(h[s][(marge < 0.) & actif] > niveau[(marge < 0.) & actif])
        eau[s][actif] = niveau[actif]
        portee[s][actif] = np.maximum(-6., 6.7 * (niveau[actif] - h[s][actif]))
    # Moyenne des quatre coins au centre d'un texel. Alpha > .5 en eau.
    for j in range(0, N, 128):
        d = portee[j:j + 129]
        moyenne = (d[:-1, :-1] + d[1:, :-1] + d[:-1, 1:] + d[1:, 1:]) * .25
        masque[j:j + 128, :, 3] = np.rint(255 * lisse((moyenne + 3.) / 6.)).astype("u1")
    tuiles, plein_lac = [], []
    for z in range(0, N, TUILE):
        for x in range(0, N, TUILE):
            zone = np.s_[z:z + TUILE + 1, x:x + TUILE + 1]
            if np.max(portee[zone]) <= -2.5:
                continue
            cle = [x // TUILE, z // TUILE]
            tuiles.append(cle)
            # Une seule cote d’eau et au moins 2 m de fond à tous les sommets,
            # bord compris. La teinte profonde est alors uniforme, même au raccord.
            if np.ptp(eau[zone]) == 0 and np.min(eau[zone] - h[zone]) >= 2.:
                plein_lac.append(cle)
    save_bin(MONDE / "plateau_eau.bin", eau)
    return tuiles, plein_lac
