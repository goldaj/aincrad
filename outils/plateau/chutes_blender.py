"""Lames d'eau pour les plateaux, en mètres et secondes.

Un seul lot par secteur suffit. UV2.y décrit le mouvement pour le shader
de la cascade. Les deux rives, les lèvres et les appuis restent à composer
dans la recette de chaque site.
"""
from math import cos, sin, pi, sqrt
from random import Random

from fabrique_blender import Y, PLEIN, melange


class Chute:
    def __init__(self, lot, origine, aval, graine=1):
        self.o = lot
        self.v = aval.normalized()
        if abs(self.v.y) > 1e-5 or self.v.length < .99:
            raise ValueError("L'axe aval doit être horizontal et non nul")
        self.u = Y.cross(self.v)
        self.origine = origine
        self.r = Random(graine)

    def p(self, x, y, t):
        return self.origine+x*self.u+t*self.v+y*Y

    def _raccorder(self, a, b, mouvement, inverser=False):
        for i in range(len(a)-1):
            face = (a[i], b[i], b[i+1], a[i+1])
            if inverser:
                face = face[::-1]
            self.o.face([q[0] for q in face], "9bd4ce", PLEIN, uv=[q[1] for q in face],
                        vent=mouvement, tons=[q[2] for q in face])

    def nappe(self, profils, ton, raccord=None, n=12):
        """Traverses (distance aval, hauteur, déport, demi-largeur).
        Raccord facultatif (centre, axe transversal) d'un cours déjà tracé.
        """
        etape = None
        for j, (t, y, centre, l) in enumerate(profils):
            suite = []
            for i in range(n+1):
                f = 2.*i/n-1.
                x = centre+f*l
                lieu = self.p(x,y,t)
                if raccord and j==len(profils)-1:
                    milieu, axe = raccord
                    lieu = milieu + axe*(f*l)
                elif 0<i<n and 0<j<len(profils)-1:
                    lieu += Y*(.016*sin(.93*t+2.*x)+.027*cos(1.7*x-.46*t))
                suite.append((lieu, (x,t), melange(ton, .94+.09*sin(.17*t+f*7.))))
            if etape:
                self._raccorder(etape, suite, 0.)
            etape = suite

    def rideau(self, levre, fin, plan, derive=0., trou=0.):
        """Départ horizontal puis chute libre jusqu'au bassin. Le V des UV
        mesure le temps de vol. 'trou' ouvre une fenêtre évasée en bas.
        """
        t, y, centre, l = levre
        if plan>=y or fin<=t or not 0.<=trou<l:
            raise ValueError("Cotes de chute incompatibles")
        tvol = sqrt(2.*(y-plan+.12)/9.81)
        n = max(15, round(tvol*9))
        m = max(8, round(l*3.4))
        for signe in (-1, 1):
            precedent = None
            for j in range(n+1):
                f = j/n
                ligne = []
                for i in range(m+1):
                    k = i/m
                    ridule = sin(l*k*8.14+signe*k+1.6*f)+.6*sin(l*k*4.8+3.1*f)
                    bord = trou*(1.-k)*f**1.5
                    dx = l*k*(1.-.065*f+.053*f*f)+bord
                    if i==m or (i==0 and trou):
                        dx += f*(.173*sin(13.*f+i*1.16+signe*1.23)+.097*cos(23.*f+signe))
                    q = self.p(centre+derive*f+signe*dx, y-4.905*(tvol*f)**2,
                               t+(fin-t)*f+(.2*f+.066*sin(pi*f))*ridule)
                    eclat = .84+.064*ridule+.22*f+.074*cos(1.14*i+signe*2.)
                    teinte = melange("83cdd1" if i<m and (i or not trou) else "cee7df", eclat)
                    ligne.append((q, (signe*l*k, f*tvol), teinte))
                if precedent:
                    self._raccorder(precedent, ligne, 1., signe<0)
                    for i in (0,m):
                        if i==0 and not trou:
                            continue
                        a, b = precedent[i], ligne[i]
                        d = (.32*(1.-f)+.115)*self.v+.18*Y*(1.-f)
                        self.o.face([a[0], a[0]-d, b[0]-d, b[0]], "c4e3db", PLEIN,
                                    uv=[a[1],(a[1][0]+.23,a[1][1]),(b[1][0]+.23,b[1][1]),b[1]], vent=1.)
                precedent = ligne

            # Aux bords, le jet se rompt en filets plus courts. Ils partent
            # sous la lèvre, puis divergent très légèrement de sa trajectoire.
            for k in range(max(4, round(l*1.3))):
                debut = self.r.uniform(.085,.22)
                fin_fil = self.r.uniform(.68,1.)
                vitesse = self.r.uniform(.94,1.04)
                largeur = self.r.uniform(.024,.108)
                phase = self.r.uniform(.1,6.)
                bord_externe = (k%3 != 0 or not trou)
                debut_x = l-self.r.uniform(.17,.61) if bord_externe else self.r.uniform(.23,.36)
                precedent = None
                for j in range(10):
                    f = debut+(fin_fil-debut)*j/9.
                    x = (debut_x+.57*f) if bord_externe else (trou*f**1.5+debut_x-.43*f)
                    x += .133*sin(9.*f+phase)
                    w = largeur*(1.-.86*f)
                    q = self.p(centre+derive*f+signe*x,y-4.905*(tvol*f)**2,
                               t+(fin-t)*f*vitesse-.19-.14*cos(8.*f+phase))
                    suite = [(q+cote*self.u*w,(x+cote*w,f*tvol),"e4f6ed") for cote in (-1,1)]
                    if precedent:
                        self._raccorder(precedent,suite,1.)
                    precedent=suite

    def ressac(self, q, l, e=1.):
        """Courtes lames de retour, rides interrompues et filets de ressaut."""
        o, r, u, v = self.o, self.r, self.u, self.v
        for k in range(4):
            for j in (-1, 1):
                n = 20
                phase = r.uniform(.04,.31)
                precedent = None
                for i in range(n+1):
                    a = pi*(.91*i/n)+phase
                    axe = v*sin(a)*j+u*cos(a)
                    w = l*.88+e*(.32+k*.53)+.11*sin(7.*a)
                    p0 = q+u*(cos(a)*w)+v*(sin(a)*e*(1.+k*.74)*j)
                    haut = sin(pi*i/n)*(.47-.114*k)*e
                    pts = [p0+Y*.034, p0+Y*(.037+haut)+.11*e*axe, p0+.42*e*axe+Y*.019]
                    if precedent and (k==0 or r.random()<.78):
                        for z in range(2):
                            o.face([precedent[z],pts[z],pts[z+1],precedent[z+1]],
                                   "f7fff8" if not z else "abdcdb", PLEIN, vent=2.)
                    precedent = pts
        for i in range(round(11*l)):
            a = q+u*r.uniform(-l,l)+v*r.uniform(-.42,.78)*e-Y*.17*e
            b = a+v*r.uniform(.09,.92)*e+u*r.uniform(-.56,.56)*e+Y*r.uniform(.4,1.56)*e
            s = r.uniform(.063,.24)*e
            o.fut(a, b, s, s*.12, "d4f1ef", PLEIN, 4, cap=False)
            q0 = b + Y*r.uniform(.14,.46)*e
            s = r.uniform(.047,.132)*e
            for k in range(4):
                f = (u*cos(k*pi/2)+v*sin(k*pi/2))*s
                w = (u*cos((k+1)*pi/2)+v*sin((k+1)*pi/2))*s
                for signe in (-1, 1):
                    o.face([q0+w, q0+f, q0+Y*s*1.84*signe], "c2e9ea", PLEIN,
                           vent=3., uv=[(i*.72, 0.)]*3)
