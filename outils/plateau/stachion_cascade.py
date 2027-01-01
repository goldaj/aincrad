"""Le grand pilier et la naissance du cours de Suribus, 006.

La position vient du plan V1. La nef traversante suit la dernière portion
du chemin de rive, les eaux suivent l'axe du pilier à la vasque. Les deux
axes divergent. Les bancs de tuf, les nervures et le balcon sont des choix
d'atelier. Construire après stachion_plan, sans déplacer la rivière.
"""
from math import cos, sin, pi, tau
from random import Random

from fabrique_blender import (
    Fabrique, point, equerre, anneau, disque, feuille, corolle, cintre, lanterne,
    melange, Y, PLEIN, BOIS, TRONC, LAMPE, LAITON, GRÈS, CUIVRE, ROC, MOUSSE, FER,
    BLOC,
)
from relief_jeu import Relief


O = point(560., 0., -4440.)
V = point(-24., 0., 110.).normalized()
U = Y.cross(V)
T = point(.222, 0., 1.).normalized()
R = Y.cross(T)
AU = equerre(U)
AR = equerre(R)
BORD = point(536., .55, -4330.)
RIVE = point(710., 0., 26.).normalized()
TUF = ("817f73", "657477", "736e61", "788179", "a49c81", "b4a988", "546366")
VERTS = ("254c40", "467346", "738c38", "96b448", "688642", "528568")
JADE, OR, IVOIRE, NOIR = "307d79", "dba354", "ded0a7", "324351"


def p(u, y, t):
    return O + u*U + t*V + y*Y


def nef(u, y, t):
    return O + u*R + t*T + y*Y


def pied(sol, q):
    return point(q.x, sol.hauteur(q.x, q.z), q.z)


def couronne(o, q, r, teinte=OR, n=9, axe=U, taille=.11):
    """Des boutons en forme de graines, incrustés dans le pourtour du cercle."""
    v = axe.cross(Y)
    anneau(o, q, axe, v, r, taille*.37, teinte, LAITON, 3*n)
    for i in range(n):
        a = tau*i/n
        centre = q + r*(cos(a)*axe + sin(a)*v)
        disque(o, centre, Y, taille, .52*taille, teinte, LAITON, 8)
        disque(o, centre + .33*taille*Y, Y, taille*.58, .24*taille, JADE, CUIVRE, 6)


def liane(o, q, u, v, h, r, e=1.):
    """Pousses retombantes. La feuille repliée sort de la face du rocher."""
    n = max(4, round(h/(.28*e)))
    origine = r.uniform(0., tau)
    def brin(i):
        a = origine + 4.*i/n
        return q - Y*(h*i/n) + (.16*sin(a)+.045*sin(a*3.))*u*e + v*(.24+.15*sin(a*2.))*e
    pts = [brin(i) for i in range(n+1)]
    o.courbe([q, *pts], [.042*e] + [e*(.01+.024*(1-i/n)) for i in range(n+1)], "594b31", TRONC, 4)
    for i, centre in enumerate(pts):
        d = (-1 if i%2 else 1)*u
        l = r.uniform(.28, .53)*e*(1.-.44*i/n)
        feuille(o, centre, (d*.84+v*.49-Y*.65)*l, (d*.47+Y*.76)*l*.43, r.choice(VERTS))
        if i%7 == 1:
            corolle(o, centre+(d*.14+v*.21)*e, u, Y, .116*e, "fff4c2", nb=5, relief=True)


def pousse(o, q, r, e=1.):
    phase = r.uniform(0., tau)
    for i in range(9):
        a = phase + 2.4*i
        w = U*cos(a)+V*sin(a)
        l = e*r.uniform(.27, .61)
        feuille(o, q, l*(w*(1.-.081*i)+Y*(.17+.107*i)), w.cross(Y)*l*.143, r.choice(VERTS))
    if r.random() < .42:
        d = q + e*(Y*.49+.22*U*sin(phase)+.22*V*cos(phase))
        o.fut(q, d, .016*e, .008*e, "708242", TRONC, 4)
        corolle(o, d, U, V, .118*e, "fff4ca", nb=6, relief=True)


def fut(g):
    cle = "orgues_du_nord"
    o = g.lot(cle, "FutDuNord")
    c = g.contact(cle, "FutDuNord")
    # Une section à neuf pans, chacun partagé par une nervure, s'élargit
    # au raccord avec la voûte mobile du jeu (103,4 à 117,35 m).
    etages = ((22., 24.7), (25., 25.7), (26.4, 25.5), (28.8, 23.8),
              (35., 23.2), (54., 21.7), (72., 21.4), (90., 22.4),
              (98., 24.7), (103., 28.1), (107., 31.7), (111., 34.), (118., 36.))
    axes = [V*cos(i*tau/36)+U*sin(i*tau/36) for i in range(36)]
    for i, axe in enumerate(axes):
        v = axes[(i+1)%36]
        teinte = ("a1a393", "748888", "6a7d80", "979c8d")[i%4]
        for j, ((a, ra), (b, rb)) in enumerate(zip(etages, etages[1:])):
            bord = [O+axe*ra+Y*a, O+v*ra+Y*a, O+v*rb+Y*b, O+axe*rb+Y*b]
            o.face(bord, melange(teinte, (.88, .97, .92, 1.)[(i+2*j)%4]), ROC)
            c.face(bord)
            if j == 0:
                o.face([O+a*Y, bord[1], bord[0]], NOIR, BLOC)
                c.face([O+a*Y, bord[1], bord[0]])
        if i%4 == 2:
            ax = equerre(Y.cross(axe))
            for j, ((a, ra), (b, rb)) in enumerate(zip(etages, etages[1:])):
                e = (ra+rb)*.5
                q = O+axe*e+Y*((a+b)/2)
                o.poutre(O+axe*ra+Y*a, O+axe*rb+Y*b, 1.68, "d3c7a6", GRÈS, 2.94)
                o.poutre(O+axe*(ra+1.53)+Y*a, O+axe*(rb+1.53)+Y*b, .29, JADE, CUIVRE, .61)
                if j in (3, 5, 7, 9):
                    o.taille_douce(q+axe*1.08, (3.4, 1.05, 2.), OR, LAITON, ax, coupe=.3)
            # Une amande de cuivre et une veinure lumineuse entre deux bagues.
            v = ax[0]
            milieu = O+axe*22.08+Y*83.3
            for signe in (-1, 1):
                suite = [milieu+v*(signe*3.*sin(pi*k/12))+Y*(k-6)*1.44+axe*(1.+k*.078)
                         for k in range(13)]
                o.courbe(suite, .29, OR, LAITON, 6)
        if i%4 in (1, 3):
            bout = [O+axe*(rad+.08)+Y*y for y, rad in etages[3:9]]
            o.courbe(bout, [.56,.38,.31,.32,.54,.8], "d5c9a9", GRÈS, 6)
    for y, r, h in ((25.6,25.9,.88), (29.,24.6,.59), (51.,22.35,.9), (72.8,22.07,.62),
                    (94.2,24.34,1.22), (102.5,28.76,1.36), (110.,34.51,1.55)):
        disque(o, O+Y*y, Y, r, h, JADE, CUIVRE, 36)
        for k in (-1, 1):
            anneau(o, O+Y*(y+k*h*.49), U, V, r, .17*h, OR, LAITON, 54)
    # Déversoir haut. Le talon se perd dans une bouche sombre et profonde.
    for q, cote, teinte, mat in (
            (p(-4.,65.52,24.8), (17.,2.8,12.7), "b7ad92", GRÈS),
            (p(-4.,64.13,25.), (17.8,.5,13.), JADE, CUIVRE),
            (p(-4.,63.71,25.), (16.9,.3,12.7), OR, LAITON),
            (p(-4.,69.2,21.5), (13.,6.8,2.4), "243f48", BLOC)):
        o.taille_douce(q, cote, teinte, mat, AU, 0, .13)
        c.bloc(q, cote, IVOIRE, axes=AU)
    cintre(o, p(-4.,71.6,22.), U, V, 6.3, 5.2, 1.9, 4.8, IVOIRE, GRÈS, 17, claveaux=True, cle=.57)
    for i in (-1, 1):
        q = p(-4.+i*7.2,69.,25.7)
        o.taille_douce(q, (1.88, 5.7, 10.4), IVOIRE, GRÈS, AU, 1, .32)
        o.poutre(q-Y*17.-V*4.8, q-Y*4.57+V*3.5, 2.8, "939582", GRÈS)
        for j in range(3):
            o.fut(q+V*(2.2+j*1.33)+Y*2.66, q+V*(2.2+j*1.33)+Y*(6.1-j*.7),
                  .74, .23, JADE, CUIVRE, 8)
    g.ajouter(cle, o, c)


def galerie(g, sol):
    cle = "nef_des_neuf"
    o = g.lot(cle, "NefDuPilier")
    h = g.lot(cle, "JardinDesOrgues")
    c = g.contact(cle, "NefDuPilier")
    r = Random(6063)
    # La route du plan passe exactement entre les culées.
    for signe in (-1, 1):
        a = signe*R
        centre = nef(14.8*signe, 13., 0.)
        o.taille_douce(centre, (11.8, 18.6, 33.), "667775", ROC, AR, 1, 2.4)
        c.bloc(centre, (11.8, 18.6, 32.), IVOIRE, axes=AR)
        for k in range(-4, 5):
            q = nef(signe*8.89, 15.3, k*3.6)
            o.taille_douce(q, (.48, 12.6, 3.53), r.choice(("a3a088", "b2a987", "999982")), BLOC, AR, 1, .146)
            pied_q = pied(sol, q)
            for dy, largeur, mat, ton in ((.17, .7, GRÈS, IVOIRE), (.96,.21,CUIVRE,JADE),
                                          (1.12,.066,LAITON,OR), (5.5,.36,GRÈS,IVOIRE)):
                o.taille_douce(pied_q+Y*dy, (.85,largeur,3.54), ton, mat, AR, 2, min(.029,largeur*.28))
            if k%2 == 0:
                q = pied_q-a*.29+Y*3.15
                disque(o, q, a, 1.21,.17, NOIR, ROC, 18)
                anneau(o, q-a*.093, T, Y, 1.18,.063,OR,LAITON,27)
                for i in range(9):
                    u = Y*cos(tau*i/9)+T*sin(tau*i/9)
                    o.fut(q-a*.11+u*.44, q-a*.11+u*1.03, .15,.032,"85cbc6",CUIVRE,6)
                disque(o, q-a*.13, a, .32,.14, "fedc91", LAMPE, 9)
        for j in range(-5, 6):
            t = j*4.05
            u = (22.8-.016*t*t + r.uniform(-.6,.6))*signe
            q = pied(sol, nef(u,0.,t))
            h1 = r.uniform(25.,42.) if abs(j)<4 else r.uniform(18.,26.)
            for m in range(3):
                l = r.uniform(1.94,3.17)
                d = q+R*(signe*m*2.7)+T*r.uniform(-.64,.64)
                top = point(d.x, h1-m*r.uniform(2.4,4.35), d.z)
                if top.y < d.y+2.: continue
                o.fut(d-Y*4., top, l*1.28,l*.83,r.choice(TUF),ROC,6,nuance=.1)
                c.fut(d-Y*4., top, l*1.28,l*.83,IVOIRE,PLEIN,6)
                disque(h, top, Y, l*.86, .32, r.choice(VERTS[1:]), MOUSSE, 6)
                if (m+j)%3 == 0:
                    liane(h, top+a*l*.87, T, a, r.uniform(2.,6.4), r, 1.76)
                    pousse(h, top+Y*.1, r, 3.)
                if m==2:
                    pousse(h, pied(sol, d+a*(l*1.16))-Y*.05, r, 1.77)
    for k in (-2,-1,0,1,2):
        t = 8.67*k
        q = nef(0.,15.4,t)
        cintre(o, q, R, T, 7.47, 5.45, 1.49, 2.2, IVOIRE, GRÈS, 19, claveaux=True, cle=.19)
        cintre(c, q, R, T, 7.47, 5.45, 1.49, 2.2, IVOIRE, GRÈS, 10)
        cintre(o, q, R, T, 7.41, 5.39, .29, 2.3, JADE, CUIVRE, 23)
        for signe in (-1,1):
            b = q+signe*R*8.24
            o.taille_douce(b-Y*3.75, (1.6,7.53,2.1), "aea788", BLOC, AR, coupe=.29)
            c.bloc(b-Y*3.75, (1.66,7.53,2.14), IVOIRE, axes=AR)
            for dy, largeur, mat, ton in ((-.09, .49, GRÈS, IVOIRE), (-.43,.2,CUIVRE,JADE),
                                         (-.58,.073,LAITON,OR), (-5.58,1.3,GRÈS,"8a8b79")):
                o.taille_douce(b+Y*dy, (2.12,largeur,2.5), ton, mat, AR, coupe=.174)
            lampe = b - R*signe*1.62 - Y*2.3
            o.poutre(lampe+Y*.61, b-Y*1.69, .109, NOIR, FER)
            lanterne(o, lampe, T, e=1.65)
            if k%2 == 0:
                g.eclairer(lampe, "ffdc94", 6.7, 1.7)
            if abs(k)==2:
                for i in range(4):
                    liane(h, b+R*r.uniform(-.65,.65)+T*(.685*k)+Y*.11, R, T*(.5*k), r.uniform(1.2,3.9), r)
    # Un oeil de cuivre sous le pilier, en réponse au motif incrusté au sol.
    disque(o, O+Y*21.62, Y, 7.03, 1.07, "365557", ROC, 36)
    couronne(o, O+Y*21.04, 5.84, OR, 18, R, .39)
    disque(o, O+Y*20.78, Y, 2.53, .88, JADE, CUIVRE, 27)
    disque(o, O+Y*20.26, Y, 2.12, .31, "fce5a4", LAMPE, 27)
    for j in range(9):
        a = tau*j/9
        axe = R*cos(a)+T*sin(a)
        o.poutre(O+Y*21.03+axe*2.3, O+Y*21.03+axe*5.84, .19, OR, LAITON, .36)
        q = O+axe*4.37
        o.fut(q+Y*21.12, q+Y*18.31, .035,.043, NOIR, FER, 6)
        lanterne(o, q+Y*17.84, axe, e=1.69)
    g.eclairer(O+Y*16.8, "ffdf94", 11.6, 2.)
    for j in range(72):
        a = j*tau/72
        b = a+tau/72
        u = R*cos(a)+T*sin(a)
        v = R*cos(b)+T*sin(b)
        for r0,r1,ton,mat in ((.026,.55,JADE,CUIVRE),(.55,.71,OR,LAITON),
                              (.71,1.3,"778783",GRÈS),(1.3,2.1,"939788",GRÈS),
                              (2.1,3.3,JADE if j%8 in (0,7) else "c3ba9b",GRÈS),
                              (3.3,3.46,OR,LAITON),(3.46,4.2,"808d85",ROC)):
            pts = [pied(sol, O+axe*rad)+Y*.036 for axe,rad in ((u,r0),(v,r0),(v,r1),(u,r1))]
            o.face(pts, melange(ton, .92+.06*(j%3)), mat)
    porches(o,c,h,sol)
    g.ajouter(cle, o, h, c)


def orgue(o, c, jardin, sol, u, t, y, l, r, cote, tapisse=True):
    """Prismes de travertin contigus. La lèvre reste légèrement humide."""
    q = p(u,y,t)
    base = pied(sol,q)-Y*1.56
    if y <= base.y+.2:
        return
    axe = p(u+r.uniform(-.46,.46),y,t+r.uniform(-.32,.32))
    w = r.uniform(.71,.93)*l
    ton = r.choice(TUF)
    o.fut(base, axe, l,w,ton,ROC,7,nuance=.125)
    c.fut(base, axe, l,w,ton,PLEIN,7)
    if y > base.y+2.:
        for i in range(r.randint(1,3)):
            f = r.uniform(.6,.95)
            d = base.lerp(axe, f)
            a = (1.-f)*l+f*w
            o.fut(d-.12*Y, d+.13*Y, a+.056,a+.028, melange(ton,1.26), ROC, 7)
    if tapisse:
        o.fut(axe-.074*Y, axe+.188*Y,w+.055,w*.94,r.choice(VERTS[1:]), MOUSSE, 7)
        pousse(jardin, axe+Y*.15, r, l*.95)
        if r.random()<.54 and y>base.y+3.:
            liane(jardin, axe+cote*w+Y*.08, Y.cross(cote), cote, min(r.uniform(2.2,7.), y-base.y-1.), r, l*.69)


def table(g, sol, profils, cle, numero, chutes):
    """Chaque table possède sa propre emprise et ses propres lèvres."""
    from chutes_blender import Chute
    o = g.lot(cle, "TablesTuf"+numero)
    c = g.contact(cle, "TablesTuf"+numero)
    jardin = g.lot(cle, "Fissures"+numero)
    eau = g.lot(cle, "SourceStachion"+numero)
    r = Random(6060+len(profils))
    haute = numero=="Haute"
    fil = Chute(eau, O, V, 6070+len(profils))
    fil.nappe(profils, "428e91")
    if haute:
        fil.nappe(((20.,67.,-4.,6.4),(26.,67.,-4.,6.4),(31.,67.,-4.,6.4)), "539b9d")
        fil.rideau((31.,67.,-4.,6.4),41.,35.,derive=-.73)
        fil.ressac(p(-4.73,35.,41.),6.4,1.28)
    else:
        fil.ressac(p(-6.52,13.7,66.),4.52)
        fil.ressac(p(4.22,13.7,67.1),2.52,.88)
    for args in chutes:
        fil.rideau(*args)
    # Le socle massif se perd sous le terrain. Les piliers latéraux sont
    # décalés en hauteur pour éviter tout effet de muret régulier.
    apres = None
    h = profils[0][1]
    for i, (t, y, x, l) in enumerate(profils):
        a,b = p(x-l,y-.16,t),p(x+l,y-.16,t)
        ligne = (p(x-l,-1.,t),a,b,p(x+l,-1.,t))
        if i==0 or i==len(profils)-1:
            o.face(ligne,"636c67",ROC)
            c.face(ligne)
            o.bloc(p(x,y-.092,t), (2.*l,.245,.44), "8d9785", ROC, AU)
        if apres:
            for j in range(3):
                pts = [ligne[j],ligne[j+1],apres[j+1],apres[j]]
                o.face(pts, r.choice(TUF), ROC)
                if j==1:
                    pts = [q+.155*Y for q in pts]
                c.face(pts)
            for cote in (-1,1):
                t0, _, x0, l0 = profils[i-1]
                nb = max(1,round((t-t0)/2.13))
                for k in range(nb):
                    f = (k+.2)/nb
                    u = (1.-f)*(x0+cote*l0)+f*(x+cote*l)
                    t1 = t0+(t-t0)*f
                    orgue(o,c,jardin,sol,u,t1,y+r.uniform(.28,2.1),r.uniform(1.59,2.04),r,U*cote)
                    if i>1 or cote<0:
                        e = r.uniform(1.55,2.3)
                        orgue(o,c,jardin,sol,u+cote*(e*1.16),t1-.73,
                              y-r.uniform(.5,11. if haute else 3.64),e,r,U*cote)
                    base = pied(sol, p(u+cote*4.3,0.,t1))
                    pousse(jardin,base-Y*.07,r,r.uniform(1.14,2.13))
        apres = ligne
    # Stries pendantes sur les fronts, et piliers avancés au sec sous les déversoirs.
    for j in range(2):
        t, y, x, l = profils[0 if not j else -1]
        v = V if j else -V
        for k in range(round(1.33*l)):
            e = r.uniform(1.25,1.69)
            u = x-l+1.5*k
            orgue(o,c,jardin,sol,u,t+(.12 if j else -.26),y-r.uniform(.26,2.14),e,r,v,False)
            if k%2 == 0:
                liane(jardin, p(u,y-1.6,t)+v*1.56,U,v, r.uniform(2.,6.36),r,1.35)
    if haute:
        orgue(o,c,jardin,sol,-.54,56.94,h+1.32,1.91,r,V)
        for t in (38.,45.,51.):
            for d in (-1,1):
                q = p(-4.+d*15.,0.,t)
                for k in range(3):
                    a = pied(sol,q+d*U*2.7*k)
                    if d>0 and (a-O).dot(R)>-6.35:
                        continue
                    orgue(o,c,jardin,sol,(a-O).dot(U),t,
                          h-6.-k*r.uniform(4.1,7.3),2.33,r,U*d)
    g.ajouter(cle,o,c,jardin,eau)


def bassin(g, sol):
    from chutes_blender import Chute
    cle = "vasque_suribus"
    o = g.lot(cle, "VasqueMousse")
    c = g.contact(cle, "VasqueMousse")
    eau = g.lot(cle, "SourceStachionVasque")
    jardin = g.lot(cle, "AstersDesRives")
    fil = Chute(eau, O, V, 6067)
    fil.nappe(((101.,1.5,.4,9.3),(103.,1.17,.23,9.5),(105.,.84,.06,9.5),
               (107.,.68,.0,9.56),(109.,.592,0.,9.54),(112.58,.55,0.,9.5)),
              "469397", (BORD,RIVE))
    fil.ressac(p(3.75,.94,104.64),2.91,.73)
    fil.ressac(p(-3.75,.94,104.64),2.91,.73)
    r = Random(608)
    for signe in (-1, 1):
        for i in range(14):
            t = r.uniform(99.25,109.63)
            x = signe*r.uniform(8.7,11.95)
            h = r.uniform(.6,2.76)
            orgue(o,c,jardin,sol,x,t,h,r.uniform(.79,1.56),r,signe*U)
            for j in range(2):
                q = pied(sol,p(x+signe*r.uniform(.54,6.7),0.,t))
                pousse(jardin,q-Y*.046,r,r.uniform(.71,1.39))
        for i in range(21):
            t = r.uniform(101.,108.3)
            x = signe*r.uniform(7.5,9.1)
            q = pied(sol,p(x,0.,t))
            o.boule(q, (r.uniform(.12,.48),.17,.31), r.choice(TUF), ROC, 6,3)
    g.ajouter(cle,o,c,jardin,eau)


def passerelle(g, sol):
    """Le pont traverse la chambre sèche de la dernière chute, puis fait
    saillie dans l'échancrure du rideau. Ses deux extrémités mordent le sol.
    """
    cle = "balcon_suribus"
    o = g.lot(cle, "PontDesGouttes")
    c = g.contact(cle, "PontDesGouttes")
    b = g.lot(cle, "CuivresDuBalcon")
    fr = g.lot(cle,"MoussesDuPont")
    y, t = 5.08, 93.8
    r = Random(6068)
    # Dalle continue pour les pieds, claveaux et carreaux visibles pour l'œil.
    c.bloc(p(-2.5,y-.316,t), (70.,.632,3.35), IVOIRE, axes=AU)
    o.taille_douce(p(-2.5,y-.41,t), (70.,.49,3.31), "696d63", ROC, AU, 0, .112)
    for i in range(-38,33):
        x = i+.5
        for k in (-1,0,1):
            ton = r.choice(("baaf95","bcb097","c9bb9a","afad94","b8b293"))
            o.taille_douce(p(x,y-.092,t+k*1.1),(.987,.18,1.08),ton,GRÈS,AU,0,.033)
        for signe in (-1, 1):
            if signe==1 and -3.<x<3.:
                continue
            o.taille_douce(p(x,y-.196,t+signe*1.64),(.99,.429,.38),"b1a585",GRÈS,AU,0,.054)
            o.bloc(p(x,y-.145,t+signe*1.84),(.988,.107,.04),JADE,CUIVRE,AU)
        if i%3==1:
            for j in (-1,1):
                q = p(x,y+.005,t+j*.91)
                disque(b,q,Y,.077,.009,OR,LAITON,8)
    # Culées et intrados, lisibles depuis la vasque et les berges.
    for i in range(-5,5):
        x = 6.*i
        q = p(x,2.38,t)
        taille = (1.35,5.,3.12)
        o.taille_douce(q-Y*1.59, taille, "77837b", BLOC, AU, coupe=.19)
        c.bloc(q-Y*1.59, taille, IVOIRE, axes=AU)
        o.bloc(q+Y*.006, (1.61,.393,3.22), IVOIRE, GRÈS, AU)
        if i==4:
            continue
        cintre(o, q+U*3., U,V,2.39,1.71,.478,3.09,"a09983",GRÈS,13,claveaux=True,cle=.085)
        cintre(c, q+U*3., U,V,2.39,1.71,.478,3.09,IVOIRE,PLEIN,7)
        for signe in (-1,1):
            liane(fr,q+U*1.04+Y*2.08+V*signe*1.65,U,V*signe,r.uniform(.81,1.98),r,.77)
    for x in (-33.,28.4):
        for a in range(5):
            orgue(o,c,fr,sol,x+1.6*(a-2),t,4.64,1.66,r,V,False)
    # Corbeau en encorbellement. La face arrière est commune au tablier.
    pts = [p(u,y,z) for u,z in ((-3.,95.43),(-3.,96.32),(-1.72,97.68),
                                  (1.72,97.68),(3.,96.32),(3.,95.43))]
    for a,d in zip(pts,pts[1:]):
        c.face([a,d,p(0.,y,95.43)])
        c.face([a,d,d-Y*.52,a-Y*.52])
        o.face([a,d,p(0.,y,95.43)],"bcb494",GRÈS)
        o.face([a,d,d-Y*.52,a-Y*.52],IVOIRE,GRÈS)
        o.face([a-Y*.52,d-Y*.52,p(0.,y-.52,95.43)],"807c70",ROC)
        o.poutre(a-Y*.38,d-Y*.38,.116,JADE,CUIVRE)
    for signe in (-1,1):
        for k in range(3):
            q = p(signe*(.46+.76*k),4.57,97.5-.27*k)
            o.poutre(q, p(signe*(.41+.38*k),2.88,95.14),.275, NOIR, FER)
            o.poutre(q-Y*.09,p(signe*(.41+.38*k),2.73,95.14),.085, OR, LAITON)
    disque(b,p(0.,y+.004,96.47),Y,.863,.012,"336869",CUIVRE,27)
    couronne(b,p(0.,y+.024,96.47),.702,OR,9,U,.082)
    # Deux chaînes de lisses. La main suit le coude du balcon sans rupture.
    avant = [p(i,y,95.42) for i in range(-33,-3,3)]+pts+[p(i,y,95.42) for i in range(6,31,3)]
    arriere = [p(i,y,92.18) for i in range(-33,31,3)]
    for suite in (avant,arriere):
        signe = 1. if suite is avant else -1.
        for i,q in enumerate(suite):
            o.taille_douce(q+Y*.53, (.221,1.074,.221),"474e4b",FER,AU,coupe=.054)
            for w,h in ((.1,.24),(.89,.088),(1.095,.079)):
                disque(b,q+Y*w,Y,.18,h,OR if w>.2 else IVOIRE,LAITON if w>.2 else GRÈS,8)
            disque(b,q+Y*1.161,Y,.12,.076,JADE,CUIVRE,8)
            if i==0:
                continue
            a = suite[i-1]
            u = (q-a).normalized()
            mid = (q+a)*.5
            l = (q-a).length
            c.bloc(mid+Y*.51,(l,1.02,.16),IVOIRE,axes=equerre(u))
            for z,e,teinte,mat in ((.29,.061,NOIR,FER),(.94,.052,OR,LAITON),(1.016,.138,"835330",BOIS)):
                o.poutre(q+Y*z,a+Y*z,e,teinte,mat)
            for j in range(1,4):
                point0 = a+u*l*.25*j+Y*.62
                if j==2:
                    anneau(b,point0,u,Y,min(.27,l*.18),.025,OR,LAITON,16)
                    b.fut(point0-Y*.31, point0+Y*.31,.023,.023,NOIR,FER,6)
                    disque(b,point0,u.cross(Y),.09,.082,JADE,CUIVRE,8)
                else:
                    b.fut(point0-Y*.31, point0+Y*.31,.027,.027,NOIR,FER,6)
        for i in (-30,-15,15,27):
            q = p(i,y,t+signe*1.62)
            b.fut(q+Y*1.13,q+Y*2.45,.081,.044,NOIR,FER,8)
            b.poutre(q+Y*2.43,q+Y*2.43+signe*V*.53,.068,OR,LAITON)
            lieu = q+Y*2.081+V*signe*.473
            lanterne(b,lieu,U)
            if signe>0:
                g.eclairer(lieu, "ffda93",4.48,1.48)
            pousse(fr, pied(sol,q+V*signe*.63)-Y*.04,r,1.43)
    # Dans l'ombre du rideau, un ex-voto en métal, neuf petites gouttes
    # de nacre et deux lampes. Les meneaux s'appuient sur le mur de tuf.
    q = p(0.,7.74,91.71)
    disque(o, q, V, 2.43,.57,NOIR,ROC, 27)
    disque(b, q+V*.29,V,1.93,.057,"38736d",CUIVRE,27)
    for rayon in (.44,1.83,2.23):
        anneau(b,q+V*.312,U,Y,rayon,.042,OR,LAITON,36)
    for i in range(9):
        a = i*tau/9
        axe = U*sin(a)+Y*cos(a)
        d = q+V*.37+axe*1.19
        b.fut(d-axe*.59,d+axe*.34,.036,.172,OR,LAITON,9)
        disque(b,d+axe*.34,V,.155,.235,"afd5bf",LAMPE,9)
    disque(b,q+V*.37,V,.31,.138,"ffc578",LAMPE,12)
    for signe in (-1,1):
        lampe = p(2.94*signe,7.56,91.86)
        o.poutre(lampe+Y*.38, lampe+Y*.38-V*2.,.132,NOIR,FER)
        lanterne(b,lampe,U,1.15)
        g.eclairer(lampe+V*.33,"ffdaa8",5.5,2.)
    g.ajouter(cle,o,b,fr,c)


def construire(racine, nom="CascadeStachion"):
    g = Fabrique(nom, "stachion", racine)
    sol = Relief(racine, "stachion")
    fut(g)
    galerie(g,sol)
    table(g,sol,((34.,35.,-4.3,11.3),(38.,35.,-4.3,12.41),(42.,35.,-4.8,13.56),
                 (46.,35.,-4.25,12.64),(51.,35.,-3.85,13.51),(54.,35.,-3.32,12.47),
                 (57.,35.,-2.37,9.3)), "table_amont","Haute",
          (((57.,35.,-6.,4.52),66.,13.7,-.52), ((57.,35.,3.85,2.52),67.1,13.7,.37)))
    table(g,sol,((60.,13.7,-2.,12.66),(64.,13.7,-1.,13.89),(68.,13.7,-2.14,14.58),
                 (73.,13.7,-1.,14.96),(78.,13.7,1.,14.55),(82.,13.7,1.26,13.26),
                 (87.,13.7,1.22,10.44),(90.,13.7,0.,7.3)), "table_aval","Basse",
          (((90.,13.7,0.,6.95),104.64,.94,0.,1.76),))
    passerelle(g,sol)
    bassin(g,sol)
    g.finir(p(0.,35.,46.),156.)


def porches(o, c, h, sol):
    """Tympans et dallage des deux embouchures de la nef."""
    r = Random(606034)
    for signe in (-1, 1):
        v = T*signe
        q = nef(0.,15.4,17.34*signe)
        for i in range(24):
            a,b = (i*pi/24,(i+1)*pi/24)
            def bord(angle):
                return q+R*(8.66*cos(angle))+Y*(6.34*sin(angle))
            p0,p1 = bord(a),bord(b)
            p2,p3 = p1+Y*(22.35-p1.y),p0+Y*(22.35-p0.y)
            pts = [p0,p1,p2,p3]
            o.face(pts, r.choice(("74847f","899083","8a968e")), BLOC)
            c.face(pts)
        # Deux contreforts montent jusqu'à la corniche, avec une cannelure
        # de cuivre et des gradins latéraux au niveau du premier feuillage.
        for k in (-1,1):
            d = q+R*(k*11.06)
            o.taille_douce(d-Y*.24,(5.06,15.78,4.7),"83918a",BLOC,AR,coupe=.62)
            c.bloc(d-Y*.24,(5.06,15.78,4.62),IVOIRE,axes=AR)
            o.taille_douce(d+v*2.37, (1.64,14.,1.49), IVOIRE, GRÈS, AR, coupe=.31)
            o.taille_douce(d+v*3.1, (.48,14.,.24), JADE, CUIVRE, AR, coupe=.054)
            for z, tail, ton, mat in ((-5.22,.95,"6d776c",BLOC),(-4.48,.5,IVOIRE,GRÈS),
                                       (-.69,.13,OR,LAITON),(-.32,.42,JADE,CUIVRE),
                                       (.04,.21,OR,LAITON),(5.51,.64,IVOIRE,GRÈS)):
                o.taille_douce(d+v*2.35+Y*z, (4.38,tail,2.38), ton, mat, AR, coupe=.31)
            for j in range(5):
                x = k*(.74+.39*j)
                liane(h,d+v*3.48+R*x+Y*5.79,R,v,r.uniform(2.4,6.1),r,1.63)
            d = q+R*k*8.15+v*1.14
            for z in (.54,1.56,2.58,3.6):
                disque(o,d+Y*z,v,.34,.36,JADE,CUIVRE,8)
                disque(o,d+Y*z+v*.211,v,.149,.11,OR,LAITON,8)
        # L'ancienne voie se prolonge en grès contre le tapis de galets.
        for j in range(32):
            t0,t1 = (4.29+j*.818,5.092+j*.818)
            def carreau(a,b,teinte,mat,ep):
                pts=[pied(sol,nef(x,0.,signe*z))+Y*ep for x,z in ((a,t0),(a,t1),(b,t1),(b,t0))]
                o.face(pts,teinte,mat)
            m = max(0.,(j-23)/9.)
            for k in range(-2,3):
                if m>0. and r.random()<.54*m:
                    continue
                x=.641*k
                carreau(x-.311,x+.311,r.choice(("9d9983","afa587","a09a80","b9aa89")),GRÈS,.037)
            if j<28:
                for k in (-1,1):
                    carreau(k*1.64,k*1.91,JADE if j%3==0 else "777f70",ROC,.043)
                if j%3==0:
                    carreau(-.039,.039,OR,LAITON,.061)
            if j in (3,10,17,24):
                for k in (-1,1):
                    q0 = pied(sol,nef(4.28*k,0.,signe*t0))
                    o.fut(q0-Y*.43,q0+Y*.64,.42,.287,"938c79",GRÈS,8)
                    c.fut(q0-Y*.43,q0+Y*.64,.42,.287,IVOIRE,PLEIN,8)
                    disque(o,q0+Y*.53,Y,.33,.109,JADE,CUIVRE,8)
                    disque(o,q0+Y*.66,Y,.3,.083,OR,LAITON,8)
                    pousse(h,q0+R*(k*.33)-Y*.04,r,1.16)
