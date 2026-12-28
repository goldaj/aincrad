"""Les deux jardinières de la promenade sud, vues depuis le banc de pierre."""
from math import cos, sin, tau
from random import Random

from mathutils import Vector as V

from ensembles_blender import limbe, radial
from maillage import X, Y, Z, GRÈS, ÉMAIL, LAITON, PETALE, PLEIN, melange

CRAIE, CALCAIRE, SOCLE = "f1dec0", "cfbb9d", "867d70"
AZUR, CUIVRE = "467074", "d5a25e"
TIGE, TERRE = "54763b", "5f5137"
VERTS = ("689645", "496e44", "759931", "4d8362", "869d43")
FLEURS = (("807acc", "6055b3", "9684d6", "f7eabe", "f7f6fb"),
          ("ec904e", "f0b547", "e78351", "ffd986", "fffbed"))
UV = [(.5, .0), (.062, .226), (.0, .619), (.5, 1.), (1., .619), (.938, .226)]


def vasque(o, p, l, d, h, fin):
    # Le talon entre dans le sol. La lèvre a sa face interne et le fond
    # de terre reste toujours en retrait, même en vue rasante.
    def boucle(y, recul):
        a, b = l*.5-recul, d*.5-recul
        r = .212-.267*recul
        return [p+V((x,y,z)) for x,z in ((-a+r,-b), (a-r,-b), (a,-b+r), (a,b-r),
                                           (a-r,b), (-a+r,b), (-a,b-r), (-a,-b+r))]

    base = boucle(-.217, .063)
    o.face(base, SOCLE, GRÈS)
    if fin:
        profil = ((.073,.063,SOCLE,GRÈS), (.111,.075,CALCAIRE,GRÈS), (.136,.117,CRAIE,GRÈS),
                  (h-.211,.087,CALCAIRE,GRÈS), (h-.17,.078,AZUR,ÉMAIL), (h-.134,.046,CALCAIRE,GRÈS),
                  (h-.101,.0,CRAIE,GRÈS), (h-.022,.0,CALCAIRE,GRÈS), (h,.023,CRAIE,GRÈS),
                  (h,.163,CRAIE,GRÈS), (h-.019,.181,CALCAIRE,GRÈS), (h-.073,.211,SOCLE,GRÈS))
    else:
        profil = ((h-.121,.057,CALCAIRE,GRÈS), (h,.0,CRAIE,GRÈS), (h-.073,.211,SOCLE,GRÈS))
    for y, recul, teinte, mat in profil:
        c = boucle(y, recul)
        o.fibres(c[0])
        for i in range(8):
            o.face([base[i-1],c[i-1],c[i],base[i]],teinte,mat)
        base = c
    o.face(base[::-1], TERRE, PLEIN)
    if not fin:
        return
    for k in (-1, 1):
        for i in (-1, 0, 1):
            q = p+Z*(k*(d*.5-.102))+Y*(h*.475)+X*(i*(l*.5-.516))
            o.fut(q-Z*(k*.036),q+Z*(k*.064),.148,.13,AZUR,ÉMAIL,8,angle=tau/16)
            o.fut(q+Z*(k*.058),q+Z*(k*.103),.088,.054,CUIVRE,LAITON,8)
            for t in range(6):
                a = t*tau/6.
                o.boule(q+(X*cos(a)+Y*sin(a))*.099+Z*(k*.064),(.021,.022,.015),CRAIE,GRÈS,5,3)
        for t in (-1,1):
            o.taille_douce(p+Y*(h*.476)+Z*(k*(d*.5-.091))+X*(t*(l*.25-.252)),
                           (l*.5-.881, .05, .052), CALCAIRE, GRÈS, k=0, coupe=.014)


def feuille(o, q, d, hauteur, largeur, ton):
    # Dos bombé et nervure plus claire. Les pointes passent au-dessus
    # de la lèvre avant de retomber au dehors.
    w = d.cross(Y).normalized()*largeur
    n = Y*(.159*hauteur)
    a = q+d*.326+n
    b = q+d*.687+n*.924
    limbe(o, [q, a+w*.727, b+w, q+d, b-w, a-w*.727], ton, uv=UV,
          nervure=(.5,.51), souffle=14.)


def corolle(o, p, direction, r, teinte, nombre, g):
    n = (Y+direction*.75).normalized()
    u = n.cross(direction).normalized()
    v = n.cross(u)
    phase = g.uniform(0., tau)
    for i in range(nombre):
        a = phase+tau*i/nombre
        d = u*cos(a)+v*sin(a)
        large = (v*cos(a)-u*sin(a))*r*(.463 if nombre==5 else .295)
        q = p+d*(r*.106)
        bras = d*r*g.uniform(.905,1.057)
        bord = q+bras+n*(r*g.uniform(.124,.527))
        base = q+bras*.346-n*(r*.091)
        pli = bord-bras*.286-n*(r*.104)
        ton = melange(teinte, g.uniform(.94,1.183))
        tons = (melange(ton,.589),ton,ton,melange(ton,1.15),ton,ton)
        limbe(o,[q,base+large*.51,pli+large,bord,pli-large,base-large*.51],ton,PETALE,tons=tons)
    o.boule(p+n*(r*.073),(r*.34,r*.237,r*.34), "f6ba39" if nombre==5 else "ca7436", PLEIN, 6, 3)


def bouquet(o, q, graine, fin, teinte, rang):
    g = Random(graine)
    t = g.uniform(0., tau)
    hauteur = g.uniform(.217, .338)*(1. if rang!=1 else 1.432)
    if not fin:
        o.boule(q+Y*(hauteur*.371),(.275,hauteur*.713,.237),g.choice(VERTS),PLEIN,5,3)
        o.boule(q+Y*(hauteur+.058),(.158,.081,.166),teinte,PLEIN,5,3)
        return
    for k in range(11):
        u = radial(t+2.4*k)
        long = g.uniform(.168,.317)
        h = g.uniform(.079,.264)
        feuille(o,q,u*long+Y*h,g.uniform(.423,.947),g.uniform(.052,.109),g.choice(VERTS))
    for j in range(1+g.randrange(3)):
        u = radial(t+2.138*j)
        v = u.cross(Y)
        haut = hauteur*g.uniform(.872,1.246)+.092
        f = q+Y*haut+u*g.uniform(.05,.178)
        c = f.lerp(q,.461)+v*.057
        o.courbe([q,c,f],[.009,.007,.004],TIGE,PLEIN,4)
        feuille(o,c,v*.158+Y*.075,.311,.043,g.choice(VERTS))
        r = g.uniform(.069,.122)
        corolle(o,f,u,r,teinte if j<2 else "fcf4cd",5 if j==0 else 8,g)


def bacs(o, d, fin):
    for i, (x, y, z, l, ep, h) in enumerate(d["bacs"]):
        p = V((x,y,z))
        vasque(o,p,l,ep,h,fin)
        g = Random(24728+427*i)
        # Reprendre les pieds de chaque groupe et sa dominante dans le relais.
        # Les tirages de feuillage restent locaux, à part de cette répartition.
        n = 11 if i==0 else 14
        for j in range(3):
            for k in range(n):
                b = (k+.5+g.uniform(-.24,.24))/n-.5
                q = p+X*(b*(l-.566))+Z*((j-1+g.uniform(-.234,.234))*(ep-.611)*.423)+Y*(h-.086)
                secondaire = sin(k*1.164+j*.315+i*1.811)+g.gauss(0.,.382)
                ton = g.choice(FLEURS[i][:3] if secondaire>-.493 else FLEURS[i][3:])
                bouquet(o,q,733*i+55*j+k+7319,fin,ton,j)
