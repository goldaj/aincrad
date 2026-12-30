"""Blender 4.5 en arrière-plan. Le seuil, les ponts et les arbres de la V1."""

from math import cos, sin, tau, pi, ceil
from pathlib import Path
from random import Random
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
from ensembles_blender import preparer, livrer, ROOT, anneau, radial
from maillage import (Lot, V, X, Y, Z, rotation, melange, BOIS, TRONC, LAMPE,
                      LAITON, BLOC, ROC, GRÈS, FER, CUIVRE, LIMBE, PETALE, MOUSSE)
import racines_002
import zumfut_plan as plan


def point(x, h, z):
    return V((x, h, z))


class Decor:
    """Les volumes et leurs contacts appartiennent au même fichier source."""
    def __init__(self, nom, h):
        self.nom = nom
        self.h = h
        self.objets = []
        self.contact = self.lot("Appuis"+nom, "Contacts")
        self.r = Random(1073 + sum(map(ord,nom)))

    def lot(self, nom, collection=None):
        obj = Lot(nom, groupe=collection or self.nom)
        self.objets.append(obj)
        return obj

    def sol(self, x, z):
        return point(x, float(plan.altitude(self.h, x, z)), z)

    def eclairer(self, *args):
        # Les points lumineux sont regroupés dans la fiche de la scène.
        pass

    def finir(self, mat):
        return [o.finir(mat) for o in self.objets if o.faces]


def limbe(o, a, direction, lateral, ton, t=LIMBE):
    """Deux pans et une nervure, de la base à la pointe."""
    p = a+direction*.46
    b = p+Y*lateral.length*.27
    o.face([a,p+lateral,b], ton,t)
    o.face([b,p+lateral,a+direction], melange(ton,1.14),t)
    o.face([a,b,p-lateral], melange(ton,.81),t)
    o.face([b,a+direction,p-lateral], ton,t)


def buisson(o, p, taille, r, ton="97bb59", nombre=10, fleurs=False):
    for i in range(nombre):
        v = radial(i*2.39+r.uniform(-.24,.24))
        u = v.cross(Y)
        s = r.uniform(.71,1.21)*taille
        bout = p+v*s*.82+Y*r.uniform(.22,1.02)*s
        t = melange(ton, r.uniform(.61,1.32))
        limbe(o,p,bout-p,u*s*.158,t)
        if fleurs and i % 3 == 0:
            b = bout+Y*.172
            o.poutre(p,b,.014,"597333",LIMBE)
            for k in range(5):
                d = radial(k*tau/5)
                limbe(o,b,d*.135+Y*.077,d.cross(Y)*.061,"ffe7a4",PETALE)
            o.boule(b+Y*.074,(.042,.037,.042),"ffb833",PETALE,5,3)


def rocher(o, p, rayon, haut, ton, r, n=9):
    points = [radial(tau*(i+r.uniform(-.16,.16))/n)*r.uniform(.79,1.12) for i in range(n)]
    pente = radial(r.random()*tau)
    for k,(b,y) in enumerate(((.86,-.33),(1.,.32),(.78,.78),(.48,1.))):
        ligne = [p+q*(rayon*b*r.uniform(.92,1.08))+Y*(haut*(y+.107*q.dot(pente))) for q in points]
        if k:
            for j in range(n):
                t = melange(ton,r.uniform(.79,1.08)*(.66+k*.137))
                o.face([avant[j-1],ligne[j-1],ligne[j],avant[j]], t, ROC)
        avant = ligne
    o.face(ligne[::-1],melange(ton,1.14),ROC)


def branche(o, p, a, longueur, rayon, ton, r, n=7):
    axe = radial(a)
    inflexion = axe.cross(Y)*r.uniform(-.17,.17)
    bout = p+(axe+Y*.75+inflexion)*longueur
    o.courbe([p, p+(axe*.38+Y*.18)*longueur,
              p+(axe*.71+Y*.49+inflexion)*longueur,bout],
             [rayon,rayon*.814,rayon*.49,rayon*.108],ton,TRONC,n,lisser=True)
    return bout


def houppier(o, p, rayon, hauteur, ton, r, niveau):
    n = [5,7,10][niveau]
    m = [2,3,4][niveau]
    debut = p-Y*hauteur*.62
    for j in range(1,m+1):
        t = j/(m+1)
        centre = debut+Y*hauteur*t*1.52
        rang = []
        for i in range(n):
            angle = tau*(i+.33*(j%2))/n
            largeur = rayon*r.uniform(.802,1.119)*sin(pi*t)**.66
            rang.append(centre+radial(angle)*largeur+Y*r.uniform(-.17,.17)*hauteur)
        for i in range(n):
            col = melange(ton,(.493+.735*t)*r.uniform(.81,1.14))
            if j == 1:
                o.face([debut,rang[i-1],rang[i]],melange(col,.69),LIMBE)
            else:
                o.face([prec[i-1],rang[i-1],rang[i]],col,LIMBE)
                o.face([prec[i-1],rang[i],prec[i]],melange(col,.89),LIMBE)
        prec = rang
    for i in range(n):
        o.face([rang[i-1],p+Y*hauteur,rang[i]],melange(ton,1.347),LIMBE)
    if niveau == 2:
        for i, q in enumerate(rang):
            d = (q-p).normalized()
            for k in (-1, 0, 1):
                limbe(o,q,d*rayon*.28+Y*rayon*(.1+.13*k),d.cross(Y)*rayon*.123,ton)


def sapin(o, niveau, feu, ton):
    """Les mêmes huit verticilles, même quand les petits rameaux disparaissent."""
    for j in range(8):
        t = j/7
        r = Random(2319+j)
        centre = Y*(7.51+18.47*t)+Z*.214*t
        rayon = 5.32*(1.-.719*t)
        col = melange(feu,.744+t*.563)
        # Cœur dense, nettement en retrait du contour des branches.
        o.fut(centre+Y*.1,centre+Y*(5.17 if j==7 else 4.07),
              rayon*.718,.072,col,LIMBE,7,False,nuance=.137,angle=j*.823)
        for i in range(7):
            a = j*1.173+i*tau/7+r.uniform(-.135,.135)
            u = radial(a)
            v = u.cross(Y)
            h = r.uniform(.97,1.32)
            long = rayon*r.uniform(.845,1.108)
            cote = long*.327
            bout = centre+u*long-Y*(h*.927)+v*r.uniform(-.38,.38)
            racine = centre+Y*2.868
            dos = centre+u*long*.547+Y*(.83+t*.356)
            pied = centre+u*long*.367-Y*.064
            teinte = melange(col,r.uniform(.812,1.137))
            if niveau==2:
                o.fut(centre-Y*.06,bout.lerp(centre,.33),.134,.034,ton,TRONC,4,False)
            for s in (-1,1):
                haut = pied+v*s*cote*1.257+Y*.261
                bas = centre+u*long*.804+v*s*cote*.737-Y*(.384+h*.384)
                o.face([racine,dos,haut],melange(teinte,1.118),LIMBE)
                o.face([dos,bas,haut],teinte,LIMBE)
                o.face([dos,bout,bas],melange(teinte,.862),LIMBE)
                if niveau==2:
                    o.face([haut,pied,bas],melange(teinte,.648),LIMBE)
                    o.face([pied,bout,bas],melange(teinte,.791),LIMBE)
                    # Des extrémités plus longues marquent les trouées du ciel.
                    for k in range(2):
                        q=haut.lerp(bas,.491+k*.366)
                        pointe=q+u*long*.216+v*s*cote*.491-Y*.686
                        o.face([q,pointe,q+u*long*.243-v*s*cote*.186],melange(teinte,.871+k*.274),LIMBE)
                        o.face([q,pointe,q-u*long*.119+Y*.162],teinte,LIMBE)


def arbre(o, k, niveau):
    """Les trois distances partagent axes, racines, cime et palette."""
    r = Random(311+k)
    ton = ["816047","735540","6d5744"][k]
    feu = ["81aa47","40785d","b1b94c"][k]
    haut = [24.7,27.,21.8][k]
    inclinaison = (X*.92-Z*.33) if k!=1 else Z*.246
    if niveau == 0:
        o.fut(-Y*1.5,Y*haut+inclinaison,.78,.316,ton,TRONC,4,False)
        if k==1:
            o.fut(Y*6,Y*31,5.,.04,feu,LIMBE,6)
        else:
            houppier(o,Y*(haut-1),7.4,6.12,feu,r,0)
        return
    o.courbe([-Y*1.9,Y*.33,Y*2.6,-inclinaison*.423+Y*8.01,inclinaison*.76+Y*14.14,
              inclinaison*.57+Y*(haut-3.),inclinaison+Y*haut],
             [1.32,.89,.662,.535,.447,.286,.147],ton,TRONC,10 if niveau==2 else 6,lisser=True)
    if niveau==2:
        for i in range(8):
            u = radial(i*tau/8+.14*sin(i))
            v = u.cross(Y)
            o.courbe([Y*1.9+u*.415,Y*.62+u*.772,u*1.47+v*.27-Y*.01,u*2.32+v*.16-Y*.41,u*3.1-Y*1.66],
                     [.228,.362,.28,.156,.06],melange(ton,.87+.19*sin(i)),TRONC,6,lisser=True)
        for i in range(5):
            n = radial(i*2.39)
            p = n*.58+Y*(2.3+i*.82)
            o.courbe([p*.815,p+n*.315,p+n*.82+Y*.37],[.17,.12,.02],ton,TRONC,5)
            if i%2==0:
                limbe(o,p+n*.49,n*.45+Y*.34,n.cross(Y)*.147,"87a039")
    if k==1:
        sapin(o,niveau,feu,ton)
        return
    for j in range(7 if niveau==2 else 4):
        a = 2.371*j+k
        u = radial(a)
        pos = Y*(haut-10+j*1.39)+inclinaison*.68
        d = 6.37-j*.39
        q = branche(o,pos,a,d,.337,ton,r,6 if niveau==2 else 4)
        teinte = melange(feu,.709+j*.069)
        houppier(o,q,4.52,3.81,teinte,r,niveau-1)
        if niveau==2:
            b = branche(o,pos.lerp(q,.49),a+.88,3.4,.175,ton,r,5)
            houppier(o,b,2.77,2.34,teinte,r,0)
            for i in range(7):
                c = pos.lerp(q,.62)+u.cross(Y)*(i-3)*.51+Y*(.3*i)
                limbe(o,c,u*1.81-Y*.35,u.cross(Y)*.6,melange(feu,.85))
    houppier(o,inclinaison+Y*haut,4.9,4.85,melange(feu,1.31),r,niveau)


def taillis():
    # Deux groupes très courts. Les points d'ancrage et les couleurs
    # varient encore à chaque parcelle selon le masque du sous-bois.
    r = Random(107)
    for k in range(2):
        o = Lot(["Laiche", "Taillis"][k], centre=((k-2)*4,0,9), groupe="Sylve2")
        if k == 1:
            for j in range(5):
                p = radial(j*2.39)*r.uniform(.1,.8)-Y*.14
                t = ["4d7841","7a9839","9fba4c","517e50","85a64e"][j]
                for i in range(7):
                    v = radial(i*2.39+j)
                    a = v*r.uniform(.27,.72)+Y*r.uniform(.31,1.14)
                    limbe(o,p,a,v.cross(Y)*r.uniform(.08,.15),melange(t,r.uniform(.79,1.21)))
            for j in range(2):
                p = radial(j*2.7)*.53
                b = p+Y*(1.12-.33*j)
                o.poutre(p-Y*.12,b,.021,"799839",LIMBE)
                for i in range(5):
                    a = radial(i*2.39)
                    o.face([b, b+a*.093+Y*.093,b+a.cross(Y)*.083+Y*.063],"ffdc9d",PETALE)
        else:
            for j in range(6):
                p = radial(j*2.39)*r.uniform(0.,.54)-Y*.086
                for i in range(5):
                    v = radial(i*2.39+j)
                    a = v*r.uniform(.05,.37)+Y*r.uniform(.19,.62)
                    u = v.cross(Y)*r.uniform(.021,.048)
                    t = r.choice(["58833c","789c33","a0af43","8ba548","b5be55"])
                    o.face([p-u,p+u,p+a],t,LIMBE,tons=[melange(t,.51),melange(t,.61),melange(t,1.36)])
        yield o


def sylve_ancienne(g):
    # Le soleil découpe des rais minces devant les trouées du vieux chemin.
    for j,(x,z) in enumerate([(1320,4130),(1307,4107),(940,3600),(720,2970),(-2040,-170)]):
        o = g.lot("VoilesFrondaisons"+str(j))
        for i in range(14):
            p = g.sol(x+g.r.uniform(-18,18),z+g.r.uniform(-23,12))-Y*.75
            som = p+X*6.-Z*5.+Y*g.r.uniform(18.,26.)
            u = radial(g.r.uniform(0.,tau))*g.r.uniform(.63,2.9)
            o.face([p-u, p+u, som+u*.36, som-u*.36], "ffd88b", BLOC,
                   uv=[(0,0),(1,0),(1,1),(0,1)])
        for i in range(68):
            p = g.sol(x+g.r.uniform(-14.,14.),z+g.r.uniform(-17.,14.))+Y*g.r.uniform(.35,6.6)
            u = radial(g.r.uniform(0.,tau))*g.r.uniform(.013,.054)
            v = Y*u.length
            o.face([p-u-v,p+u-v,p+u+v,p-u+v],"ffedaa",29,
                   uv=[(0,0),(1,0),(1,1),(0,1)],vent=g.r.random())


def corniche(g):
    # En bord de disque, la lisse supérieure laisse apercevoir le ciel.
    # Placer les bandes par secteurs pour les occulter indépendamment.
    for k in range(48):
        o = g.lot("TrancheBois%02d"%k)
        c = g.lot("AppuisRive%02d"%k,"Contacts")
        for i in range(48):
            a = tau*(k*48+i)/2304
            v, w = radial(a),radial(a+tau/2304)
            x, z = v*4918+Y*7, w*4918+Y*7
            t = (z-x).normalized()
            u = (v+w).normalized()
            milieu = (x+z)*.5
            d = (z-x).length
            c.bloc(milieu+Y*.55,(d+.025,1.36,1.1),"777777",axes=(t,Y,-u))
            for h,ra,h2,rb,col,mat in [(7.,4917.45,7.94,4917.45,"716c60",BLOC),
                    (7.94,4917.45,8.07,4917.28,"a09371",GRÈS),
                    (8.07,4917.28,8.07,4919.83,"99916d",GRÈS),
                    (8.07,4919.83,6.,4920.,"897654",BLOC),
                    (6.,4920.,4.7,4919.9,"a39878",GRÈS),
                    (4.7,4919.9,1.8,4918.6,"61594e",BLOC),
                    (1.8,4918.6,.01,4880.,"514738",BLOC)]:
                o.face([v*ra+Y*h,w*ra+Y*h,w*rb+Y*h2,v*rb+Y*h2],col,mat)
            o.bloc(x+Y*.65,(1.33,1.43,1.76),"776c53",BLOC,(t,Y,-u))
            o.bloc(x+Y*1.41,(1.51,.19,1.97),"839157",MOUSSE,(t,Y,-u))


def modeles():
    yield from taillis()
    for k,nom in enumerate(["Charme","Sapin","Erable","Bloc","Fougere"]):
        for niveau in range(0 if k<3 else 1,3):
            o = Lot(nom+str(niveau),centre=((k-2)*18,0,(niveau-2)*20),groupe="Sylve"+str(niveau))
            if k<3:
                arbre(o,k,niveau)
            elif k==3:
                rocher(o,Y*.0,1.04,1.66,"837d69",Random(81),6 if niveau==1 else 12)
            else:
                buisson(o,Y*.0,1.4,Random(35),"7e9f46",5 if niveau==1 else 15, niveau==2)
            yield o


def lanterne(o, p, taille=1., verre="ffdf91"):
    for h,ra,rb,col,mat in [(.0,.204,.156,"635249",FER),
                           (.083,.143,.16,verre,LAMPE),
                           (.464,.238,.068,"69917b",CUIVRE),
                           (.62,.067,.039,"f3c45f",LAITON)]:
        fin = {.0:.083,.083:.464,.464:.62,.62:.731}[h]
        o.fut(p+Y*h*taille,p+Y*fin*taille,ra*taille,rb*taille,col,mat,6)
    for i in range(6):
        u = radial(i*tau/6)
        o.poutre(p+(u*.147+Y*.078)*taille,p+(u*.165+Y*.463)*taille,.021*taille,"554737",FER)


def seuil(g):
    # La face sculptée est commune à la tour et au bois. X de la salle
    # haute devient Z dans la clairière, la terre du plateau est à +14 m.
    racines_002.porte(g)
    for lot in g.objets:
        lot.sommets=[(1204.+y, -4154.+1.67-x, z+1.4) for x,y,z in lot.sommets]
        for k, liste in lot.normales.items():
            lot.normales[k] = [(y,-x,z) for x,y,z in liste]
    p = point(1320,14,4154)
    o = g.lot("SeuilMousse")
    o.bloc(p+Z*1.35+Y*2.83,(12.4,6.34,2.4),"4d5045",BLOC)
    g.contact.bloc(p+Z*1.29+Y*2.98,(12.4,6.31,2.6),"777777")
    for s in (-1,1):
        for j in range(3):
            q = p+X*(3.92+j*1.77)*s+Z*(.63+j*.49)
            h = 7.65-1.42*j
            col = ["756857","847665","665e56"][j]
            o.taille_douce(q+Y*(h*.5-.19),(1.6,h+.38,3.22),col,BLOC,coupe=.13)
            for y in (.16,.64,h-.95,h-.56):
                o.bloc(q+Y*y,(1.89,.205,3.46),"b5ac8b",GRÈS)
            o.bloc(q+Y*(h-.17),(1.99,.341,3.51),"7b8650",MOUSSE)
            o.bloc(q+Y*(h+.04),(1.61,.086,3.15),"b2b261",MOUSSE)
            if j<2: lanterne(o,q-Z*1.78+Y*1.96,1.43)
            for i in range(11):
                u = q+X*g.r.uniform(-.88,.88)+Z*g.r.uniform(-1.6,1.6)+Y*h
                buisson(o,u,g.r.uniform(.225,.593),g.r,"87a44a",6)
            g.contact.bloc(q+Y*h*.5,(1.73,h,3.3),"777777")
        for i in range(12):
            q = p+X*s*(6.62+g.r.uniform(0.,6.62))+Z*g.r.uniform(-.61,4.07)
            rocher(o,q,g.r.uniform(.72,2.17),g.r.uniform(1.02,4.52),"666951",g.r)
        for j in range(3):
            a = p+X*s*(3.49+.53*j)-Z*.96
            o.courbe([a+Y*(6.4+.87*j),a+Y*4.-X*.22*s,a+Y*2.17+X*.339*s,
                      a+Y*.42-Z*.36,a+X*s*1.17-Z*2.47,a+X*s*4.74-Z*3.49-Y*.57],
                     [.157,.24,.31,.49,.32,.044],"735133",TRONC,9,lisser=True)
        for j in range(64):
            q = p+X*s*g.r.uniform(3.35,12.5)-Z*g.r.uniform(1.91,7.)
            buisson(o,q,g.r.uniform(.25,.91),g.r,g.r.choice(["648844","b2b957","90a939"]),7,j%8==0)
    for j in range(6):
        q = p+Y*(6.07+.45*sin(pi*j/5))+X*((j-2.5)*1.13)
        o.taille_douce(q,(1.125,1.26,2.49),"998668",GRÈS,coupe=.06)
        o.bloc(q+Y*.667,(1.156,.128,2.66),"87944e",MOUSSE)
    for i in range(15):
        a = p+X*g.r.uniform(-4.44,4.44)-Z*1.27+Y*g.r.uniform(6.7,7.13)
        for k in range(g.r.randint(4,16)):
            b = a+X*.083*sin(k+i)-Y*.14-Z*.02
            o.poutre(a,b,.023,"5b7034",LIMBE)
            limbe(o,a,X*.14*(-1)**k-Y*.19-Z*.074,X*.101,"90bd5f")
            a=b
    # Le vieux dallage s'efface dans l'allée, en dehors du jour du battant.
    for i in range(19):
        for k in range(-3,4):
            q = p+X*(k*1.089+.26*(i%2)-i*.105)-Z*(.67+i*.816)
            o.taille_douce(q-Y*.115,(1.07,.26,.803),
                           melange("a99f83",g.r.uniform(.76,1.079)),GRÈS,coupe=.023)
            if abs(k)==3 and i%3!=1:
                buisson(o,q+X*.51*(1 if k>0 else -1),.294,g.r,"a3af4b",7)


def pont(g, i, a, b, largeur):
    o = g.lot(["PontSud","PontLac","PontZumfut","PontonNord"][i])
    col = ["805137","745241","826242","714c34"][i]
    vert = ["567f63","8f4b39","42756d","567479"][i]
    q, t = point(a[0],plan.TABLIER,a[1]), point(b[0],plan.TABLIER,b[1])
    v = (t-q).normalized()
    u = Y.cross(v)
    axe = (u,Y,v)
    d = (t-q).length
    p = (t+q)*.5
    g.contact.bloc(p-Y*.141,(largeur,.282,d),"777777",axes=axe)
    for j in range(5):
        bord = p+u*((largeur-.6)*(.25*j-.5))-Y*.33
        o.bloc(bord,(.248,.379,d),col,BOIS,axe)
    nb = ceil(d/.347)
    for j in range(nb):
        centre = q+v*((j+.5)*d/nb)
        o.bloc(centre-Y*.066,(largeur,.132,d/nb-.009),melange("b78a5a",g.r.uniform(.67,1.18)),BOIS,axe)
        for s in (-1,1):
            o.fut(centre+u*(largeur*.5-.329)*s,centre+u*(largeur*.5-.329)*s+Y*.009,.022,.021,"635648",FER,6)
    for s in (-1,1):
        bord = u*(largeur*.5-.11)*s
        g.contact.bloc(p+bord+Y*.549,(.198,1.12,d),"777777",axes=axe)
        for y in (.249,.582,1.059):
            o.bloc(p+bord+Y*y,(.198,.138,d),vert if y<1. else col,BOIS,axe)
        n = round(d/2.5)
        for j in range(n+1):
            pied = q+bord+v*(d*j/n)
            o.bloc(pied+Y*.423,(.272,1.72,.285),col,BOIS,axe)
            o.bloc(pied+Y*1.23,(.331,.11,.343),"c5a06a",LAITON,axe)
            if j in (0,n) or j%5==0:
                lanterne(o,pied+Y*1.3,1.21)
            if j%3==0:
                o.fut(pied-Y*3.54,pied,.31,.21,col,TRONC,10)
                for k in (-1,1):
                    if (k<0 and j==0) or (k>0 and j==n): continue
                    o.poutre(pied-Y*1.48,pied+v*1.72*k-Y*.223,.196,col,BOIS)
            if j<n:
                a = pied+Y*.29
                b = pied+v*d/n+Y*1.
                o.poutre(a,b,.077,vert,BOIS)
                if i==0: o.poutre(a+Y*.7,b-Y*.7,.077,vert,BOIS)
                if i==2:
                    anneau(o,a.lerp(b,.5),v,Y,.335,.04,"d0944e",CUIVRE,14)
    if i==3:
        o.bloc(t+Y*.56,(largeur,1.12,.13),col,BOIS,axe)
        g.contact.bloc(t+Y*.56,(largeur,1.12,.13),"777777",axes=axe)


def main():
    mat = preparer()
    carte = plan.lire(plan.DOSSIER/"traces.json")
    g = Decor("Entree", plan.sol(carte))
    seuil(g)
    sylve_ancienne(g)
    corniche(g)
    for i, (a,b,w) in enumerate(plan.ponts(carte)):
        pont(g,i,a,b,w)
    lots = {"sylve":[o.finir(mat) for o in modeles()], "entree":g.finir(mat)}
    livrer("Sylve","zumfut",lots,(1320,-4150,17),16.,("Contacts","Sylve0","Sylve1"))


if __name__ == "__main__":
    main()
