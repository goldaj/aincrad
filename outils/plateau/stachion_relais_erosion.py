"""Volumes de sable et de gypse réutilisables, exprimés en mètres.

Le vent définit l'orientation des croissants. Les profils de chaque voûte
sont balayés dans le plan de sa tangente avec des lèvres décalées. Les
contacts sont triangulés en même temps que la peau, diagonale comprise.
"""
from math import cos, sin, tau, pi
from random import Random

from fabrique_blender import (
    X, Y, Z, point as p, radial, melange, PLEIN, ROC, TERRE, ÉMAIL,
)
from stachion_relais_atelier import Modele, GRÈVE, MER

GYPSE = ("dfb59d", "f5e1c2", "ffebd4", "e5bba8", "f9d6ad", "fbefda", "f7e0bf")
ROUX = ("b75d38", "d07441", "b96342", "ce8c5a", "ebae6d", "f4c18b", "c7875a")


def deux_faces(o, c, v, ton, t=ROC, couleurs=None):
    """Les triangles communs au parement et à l'appui gardent le même sens."""
    for i in range(1, len(v)-1):
        ids = (0, i, i+1)
        pts = [v[k] for k in ids]
        o.face(pts, ton, t, tons=[couleurs[k] for k in ids] if couleurs else None)
        if c is not None:
            c.face(pts, ton, PLEIN)


def crete(o, c, altitude, q, u, demi, largeur, h, courbure, phase):
    """Bourrelet adossé au relief source, croissant ouvert vers u × Y."""
    v = u.cross(Y)
    n = 16
    y = (-1., -.811, -.524, -.263, -.079, .0, .068, .341, .653, 1.)
    def ondulation(t, a):
        x = t/demi
        b = largeur*(courbure*x*x+.087*sin(phase+x*3.544))
        b += a*largeur*(1.117 if a<0 else .776)
        t0 = q+u*t+v*b
        k = (1.-x*x)**1.213*(1.-a*a)**2*(.932+.057*cos(phase+x*7.28))
        # La tranche disparaît sous le terrain et jamais sur une route.
        t0.y = altitude(t0.x, t0.z)-.425+k*(h+.425)
        return t0
    coupe = [[ondulation(demi*(2*i/n-1.), a) for a in y] for i in range(n+1)]
    couleurs = ("c57b43", "d88b51", "eda25e", "efb16c", "ffcb82",
                "ffdf94", "eca365", "ce804c", "c36942", "be623d")
    for i in range(n):
        for j in range(len(y)-1):
            t = [coupe[i][j], coupe[i][j+1], coupe[i+1][j+1], coupe[i+1][j]]
            col = [melange(couleurs[k], .969+.043*cos(a.x*.167+a.z*.229))
                   for k, a in zip((j, j+1, j+1, j), t)]
            deux_faces(o, c, t, col[0], TERRE, col)
    # Retours latéraux sous le relief, y compris entre deux sondes quand le
    # terrain s'infléchit plus vite que l'ourlet de la dune.
    bord = coupe[0]+[ligne[-1] for ligne in coupe[1:]]
    bord += coupe[-1][-2::-1]+[ligne[0] for ligne in coupe[-2:0:-1]]
    for a, b in zip(bord, bord[1:]+bord[:1]):
        t = [a.lerp(b, j*.2) for j in range(1, 5)]
        if all(a0.y<altitude(a0.x, a0.z)-.047 for a0 in t):
            continue
        profondeur = max(a0.y-altitude(a0.x, a0.z) for a0 in t)+.729
        deux_faces(o, c, [a, a-Y*profondeur, b-Y*profondeur, b], couleurs[0], TERRE)


def banc(o, c, q, r, h, phase, e=.665, nuancier=GYPSE, n=11):
    """Piton à corniches successives, avec une cassure hélicoïdale."""
    anneaux = []
    profils = (
        ((0., 1.24), (.172, 1.), (.312, .771), (.362, .94),
         (.67, .631), (.84, .528), (.886, .714), (1., .531)),
        ((0., 1.16), (.12, 1.06), (.28, 1.111), (.34, .851),
         (.691, .641), (.739, .872), (.829, .691), (1., .261)),
        ((0., 1.232), (.291, 1.073), (.331, .821), (.706, .731),
         (.754, .949), (.803, .981), (.941, .717), (1., .677)),
        ((0., 1.186), (.137, 1.096), (.21, .891), (.269, .993),
         (.543, .673), (.671, .494), (.807, .379), (1., .173)),
    )
    profil = profils[int((phase+8.)*2.787)%len(profils)]
    for i, (k, s) in enumerate(profil):
        ligne = []
        for j in range(n):
            a = tau*j/n
            d = r*s*(1.+.179*sin(3*a+phase+k)+.089*cos(a*7.+phase+i*.373))
            x = d*cos(a)+r*.486*sin(phase)*k
            z = d*sin(a)*e+r*.226*cos(phase+2*k)
            y = h*(k+.024*cos(phase+a*1.88+k*.922)) if i else -max(1.217, .393*r)
            ligne.append(q+p(x, y, z))
        anneaux.append(ligne)
    for i, (a, b) in enumerate(zip(anneaux, anneaux[1:])):
        for j in range(n):
            teinte = melange(nuancier[i], .963+.077*cos(phase+j*4.317+i*.427))
            deux_faces(o, c, [a[j-1], b[j-1], b[j], a[j]], teinte)
    b = anneaux[-1]
    sommet = sum(b, Y*.0)/n+Y*(.089*r)
    for j in range(n):
        deux_faces(o, c, [b[j], b[j-1], sommet], nuancier[5])


def arche(o, c, q, u, r, h, epaisseur, phase, palette=GYPSE, n=28):
    """Baie irrégulière. r et h cotent la ligne médiane du pont rocheux."""
    v = u.cross(Y)
    m = 14
    def axe(a):
        s = sin(a)
        return (q+u*r*(cos(a)+.166*s*sin(a*2.087+phase))
                +Y*h*(s+.076*s*sin(phase+3*a))
                +v*r*(.083*cos(phase+3.*a)+.056*sin(phase*.9+4*a)))
    sections = []
    for i in range(-1, n+2):
        a = min(pi, max(.0, i*pi/n))
        centre = axe(a)
        t = axe(a+.003)-axe(a-.003)
        normale = (u*t.y-Y*t.dot(u)).normalized()
        if i<0 or i>n:
            centre -= Y*(epaisseur*.789+3.746)
            normale = u if i<0 else -u
        section = []
        for j in range(m):
            b = tau*j/m
            w = epaisseur*(.94+.418*abs(cos(a))**4+.084*sin(phase+a*7.))
            # Les saillies de l'extrados et les lèvres de l'intrados restent corrélées.
            w *= 1.+.084*cos(b*5.+.831*a)+.121*cos(phase+3*b+a*2.133)
            w *= 1.+.056*sin(a*12.23+b*3.21+phase)+.087*sin(a*9.41+phase)
            section.append(centre+normale*(w*.913*cos(b))+v*(w*1.183*sin(b)))
        sections.append(section)
    for i, (a, b) in enumerate(zip(sections, sections[1:])):
        couleur = palette[(i//2+int(phase))%len(palette)]
        for j in range(m):
            col = [melange(couleur, .949+.094*cos(j0*tau/m)+.071*sin(phase+i0+j0*1.365))
                   for i0, j0 in ((i, j-1), (i+1, j-1), (i+1, j), (i, j))]
            deux_faces(o, c, [a[j-1], b[j-1], b[j], a[j]], couleur, couleurs=col)
            # Une veine coupe les deux triangles selon leur diagonale réelle.
            # L'écart à la peau reste faible jusque dans les creux de l'intrados.
            if i in (0, n+1) or i%3==0:
                continue
            def ruban(alpha):
                x = a[j-1].lerp(b[j-1], alpha)
                y = a[j-1].lerp(b[j], alpha)
                z = a[j].lerp(b[j], alpha)
                centre = axe(pi*(i-1+alpha)/n)
                return [p0+(p0-centre).normalized()*.029 for p0 in (x, y, z)]
            f = .43+.18*sin(phase+i*1.633)
            d = ruban(f)
            e = ruban(f+(.029 if i%2 else .072))
            for k in (0, 1):
                o.face([d[k], e[k], e[k+1], d[k+1]], "f6e5ca" if i%2 else "ce9e86", ROC)


def prisme(o, q, v, r, col, mat=ÉMAIL, n=6):
    """Cristal à terminaison oblique. Six arêtes aux éclats différents."""
    a = v.normalized()
    u = a.cross(Z if abs(a.z)<.87 else X).normalized()
    w = a.cross(u)
    contour = [u*(r*cos(tau*j/n))+w*(r*sin(tau*j/n)) for j in range(n)]
    pointe = q+v+u*r*.437
    for j in range(n):
        x, y = contour[j-1], contour[j]
        b, c = q+v*.769+x*.72, q+v*.769+y*.72
        o.face([q+x, q+y, c, b], melange(col, .911+.063*(j%4)), mat)
        o.face([b, c, pointe], melange(col, 1.231), mat)


def modeles(g):
    banque = {}
    for i in range(4):
        r = Random(76501+i)
        m = Modele(g, "LamesDuVent"+str(i), GRÈVE)
        col = GYPSE if i%2 else ROUX
        banc(m.o, m.c, Y*.0, 1.851, (3.741, 5.718, 2.163, 1.127)[i], i*1.517,
             nuancier=col, n=8)
        for j in range(3+i):
            a = radial(j*2.4+i)
            q = a*r.uniform(1.089, 1.942)
            banc(m.d, None, q, .344, r.uniform(.248, .792), j, nuancier=col, n=6)
        banque["lame"+str(i)] = m.enregistrer()
        m = Modele(g, "CristauxDuVent"+str(i), GRÈVE)
        for j in range(13):
            a = radial(j*2.398)
            v = a.cross(Y)
            q = a*.051*j-Y*.294
            h = (.83+.164*i)*r.uniform(.923, 1.361)
            vecteur = Y*h*(1.-j*.049)+a*r.uniform(.085, .636)+v*.117
            prisme(m.o if j<8 else m.d, q, vecteur, r.uniform(.124, .236),
                   (("f6cf83", "efb368", "ffe3ae"), ("bae0df", "9ec7cf", "f5f1ee"),
                    ("e59f74", "ecbe8b", "ecbe99"), ("e2c6db", "ffa899", "f9e9d8"))[i][j%3])
        m.c.fut(-Y*.294, Y*(.713+.143*i), .808, .213, MER, PLEIN, 8)
        banque["cristal"+str(i)] = m.enregistrer()
        m = Modele(g, "PierresDuVent"+str(i), GRÈVE)
        for j in range(9):
            a = radial(j*2.398)
            q = a*(.128*j)
            rayon = r.uniform(.108, .341)
            m.o.boule(q, (rayon*1.09, rayon*.463, rayon*.74), r.choice(col), ROC, 5, 3)
        banque["pierre"+str(i)] = m.enregistrer()
    # Minces rides groupées comme des croissants, couchées sur les accotements.
    for i in range(3):
        m = Modele(g, "RidesDuVent"+str(i), GRÈVE)
        for k in range(6):
            def sillon(t):
                return p(t*(1.576+.513*sin(k+i)), .088*(1.-t*t)-.039,
                         (k-2.5)*.331+.434*t*t+.076*cos(t*4.213+k))
            for j in range(7):
                a, b = sillon(2*j/7.-1.), sillon(2*(j+1)/7.-1.)
                h = Y*.349
                m.o.face([a, b, b-h-Z*.367, a-h-Z*.367], "efb66f", TERRE)
                m.o.face([b, a, a-h+Z*.237, b-h+Z*.237], "ba683d", TERRE)
        banque["ride"+str(i)] = m.enregistrer()
    return banque
