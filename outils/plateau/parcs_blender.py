"""Vasques, reposoirs et préaux des jardins de la Cité."""
from __future__ import annotations

from collections import defaultdict
import json
from math import cos, sin, tau, pi, ceil
from pathlib import Path
import sys
from mathutils import Vector as V

sys.path.insert(0, str(Path(__file__).resolve().parent))
from ensembles_blender import preparer, livrer, ROOT, radial, anneau
from arriere_blender import arriere
from placette_blender import bacs
from maillage import (Lot, X, Y, Z, rotation, melange, LAITON, GRÈS, BOIS,
                       CUIVRE, BLOC, ÉTOFFE, FER, LAMPE, CHAUX, TUILE, ÉMAIL)

BRONZE, HETRE, NOYER, OR = "404f58", "ba784b", "7b4632", "e9ad50"
IVOIRE, AMBRE, EAU, GRIS = "f1dcb8", "ffd895", "529ba0", "949386"
GRES = ("d5c9b0", "d4a681", "dfdccb", "cfbb9c", "ddc1a8")
PATINES = ("50747a", "945f49", "367d81", "466689", "767659")


def losange(o, p, u, v, ton):
    """Quatre coudes à angle vif. Garder la normale du plan au passage des angles droits."""
    sections=[]
    for s, hauteur in ((v, .166), (Y, .18), (-v, .166), (-Y, .18)):
        sections.append([p+s*(hauteur+.031*cos(i*tau/6))+u*(.023*sin(i*tau/6)) for i in range(6)])
    for i, b in enumerate(sections):
        a=sections[i-1]
        q=.5*(sum(a, X*0.)+sum(b, X*0.))/6.
        for j in range(6):
            faces=[a[j-1], a[j], b[j], b[j-1]]
            if (faces[1]-faces[0]).cross(faces[2]-faces[0]).dot(faces[1]-q)<0.:
                faces.reverse()
            o.face(faces,ton,FER)


def banc(o, p, a, fin, motif, ton):
    """Le dossier est à l'opposé du croisement et l'assise à 47 cm."""
    u, _, v = axes = rotation(a)
    for k in (-1, 1):
        pied = p+v*(k*1.17)
        o.bloc(pied+Y*.099, (.68,.51,.25), GRIS, GRÈS, axes)
        o.bloc(pied+Y*.38, (.733,.11,.308), IVOIRE, GRÈS, axes)
        o.bloc(pied+Y*.624+u*.284, (.101,.736,.109), ton, FER, axes)
        if fin:
            o.boule(pied+u*.284+Y*1.043, (.085,.105,.085), OR, LAITON, 8)
            pts = [pied+u*.279+Y*.85,pied-u*.196+Y*.724,pied-u*.244+Y*.652,pied-u*.23+Y*.401]
            o.courbe(pts,.043,ton,FER,6)
    if not fin:
        o.bloc(p+Y*.44,(.648,.107,2.88),HETRE,BOIS,axes)
        o.bloc(p+Y*.813+u*.288,(.09,.255,2.61),NOYER,BOIS,axes)
        return
    for j in range(4):
        o.bloc(p+Y*.445+u*(j-1.5)*.177, (.167,.073,2.859), HETRE if j!=2 else "ac683e", BOIS, axes)
    o.bloc(p+Y*.978+u*.291,(.088,.118,2.613),HETRE,BOIS,axes)
    o.bloc(p+Y*.561+u*.32,(.068,.064,2.403),ton,FER,axes)
    for j in range(-3,4):
        e = p+u*.304+v*j*.326+Y*.754
        if motif:
            anneau(o,e,v,Y,.151,.02,ton,FER,10)
        else:
            losange(o,e,u,v,ton)
    o.boule(p+u*.3+Y*.746,(.06,.107,.107),OR,LAITON,8)


def reperes(o, p, a, fin, ton):
    """Petits fanaux à deux branches. L'éclairage est celui du jour."""
    u, _, v = rotation(a)
    for y, h, r, s, c, mat in [
        (-.26,.14,.488,.45,GRIS,GRÈS), (.14,.58,.352,.317,IVOIRE,GRÈS),
        (.58,.7,.423,.433,GRIS,GRÈS), (.7,.96,.19,.16,ton,FER),
        (.96,3.54,.094,.069,ton,FER), (3.53,3.93,.117,.001,OR,LAITON)]:
        o.fut(p+Y*y,p+Y*h,r,s,c,mat,8 if fin else 5)
    for k in (-1,1):
        f = p+Y*3.23+v*(.681*k)
        o.poutre(p+Y*3.23,f,.082,ton,FER)
        o.fut(f-Y*.466,f-Y*.095,.14,.225,AMBRE,LAMPE,6)
        o.fut(f-Y*.133,f,.321,.071,ton,CUIVRE,6)
        o.fut(f-Y*.56,f-Y*.466,.024,.185,OR,LAITON,6)
        if fin:
            o.courbe([p+Y*2.83,p+Y*3.06+v*k*.2,p+Y*3.23+v*k*.54],.041,OR,LAITON,6)
            for i in range(6):
                b=radial(tau*i/6.)
                o.poutre(f-Y*.481+b*.132,f-Y*.111+b*.206,.021,ton,FER)


def margelle(o, r, fin, pierre, ton, n):
    # La nappe animée du jeu se pose 6 cm au-dessus des tesselles fixes.
    o.fut(-Y*.216,Y*.303,r+.94,r+.874,pierre,BLOC,n)
    o.fut(Y*.284,Y*.369,r+.81,r+.74,EAU,ÉMAIL,n)
    if not fin:
        for i in range(n):
            angle=tau*(i+.5)/n
            o.bloc(radial(angle)*(r+.33)+Y*.409, (.84,.528,(r+.85)*tau/n),
                   pierre, GRÈS, rotation(angle))
        return
    for i in range(n):
        angle=tau*(i+.5)/n
        bord=radial(angle)
        axes=rotation(angle)
        m=i%6
        ton_pierre=melange(pierre,1.+.065*sin(i*25.03))
        # La tranche externe, la bande de faïence et le dessus se raccordent
        # au même angle que la moulure arrondie.
        o.bloc(bord*(r+.364)+Y*.449,(.695,.341,(r+.774)*tau/n), ton_pierre, BLOC, axes)
        o.bloc(bord*(r+.33)+Y*.65,(.921,.133,(r+.741)*tau/n-.007), ton_pierre, GRÈS, axes)
        o.bloc(bord*(r+.743)+Y*.467,(.076,.125,(r+.701)*tau/n), ton, ÉMAIL, axes)
        if m==0:
            q=bord*(r+.775)+Y*.47
            o.fut(q,q+bord*.055,.159,.14,OR,LAITON,8)
            o.fut(q+bord*.056,q+bord*.094,.105,.068,ton,ÉMAIL,8)
    for rr,y,ep,col,mat in [(r+.726,.567,.019,OR,LAITON), (r+.812,.647,.036,IVOIRE,GRÈS),
                              (r+.85,.297,.06,GRIS,GRÈS)]:
        anneau(o,Y*y,X,Z,rr,ep,col,mat,n)


def couronne(o, pos, r, fin, ton, style):
    """Trois profils de couronnement, sans personnage ni inscription."""
    m=style%3
    if m==0:
        # Aiguille en cuivre avec nervures de laiton.
        o.fut(pos,pos+Y*r*1.18,r*.44,r*.156,ton,CUIVRE,10)
        o.fut(pos+Y*r*1.18,pos+Y*r*1.98,r*.156,.005,OR,LAITON,10)
        if fin:
            for j in range(10):
                u=radial(j*tau/10)
                o.courbe([pos+u*r*.45,pos+u*r*.158+Y*r*1.18,pos+Y*r*1.94],.036,OR,LAITON,6)
    elif m==1:
        # Petite coupe à bec évasé.
        o.fut(pos,pos+Y*r*.79,r*.413,r*.112,IVOIRE,GRÈS,12)
        o.fut(pos+Y*r*.79,pos+Y*r*1.06,r*.112,r*.645,IVOIRE,GRÈS,12)
        o.fut(pos+Y*r*1.06,pos+Y*r*1.116,r*.645,r*.664,ton,CUIVRE,12)
        o.boule(pos+Y*r*1.18,(r*.363,r*.363,r*.363),OR,LAITON,12 if fin else 6)
    else:
        # Goutte d'ambre suspendue dans une monture ajourée à deux arceaux.
        c=pos+Y*r*.894
        for j in range(2):
            anneau(o,c,radial(.36+pi/2*j),Y,r*.664,.087,OR,LAITON,32 if fin else 9,rayon_v=r*.894)
        o.fut(c+Y*r*.43,c+Y*r*.931,.095,.063,OR,LAITON,8)
        o.fut(c-Y*r*.124,c+Y*r*.559,r*.363,.043,AMBRE,ÉMAIL,10)
        o.fut(c-Y*r*.489,c-Y*r*.124,.013,r*.363,AMBRE,LAITON,10)


def fontaine(o, d, fin):
    r, k = d["bassin"], d["variante"]
    pierre, ton = GRES[k], PATINES[k]
    n = 6*ceil(r*.94) if fin else 6*ceil(r*.31)
    margelle(o,r,fin,pierre,ton,n)
    # La vasque et les deux couronnes de buses sont calées sur le même
    # profil que les jets et leurs points d'impact au sol dans le jeu.
    m0, haut, _, _, _, _, _ = d["jets"][0]
    n=48 if fin else 14
    h=haut-.26
    for y,z,a,b,c,mat in [
        (.29,.83,1.08,.88,pierre,BLOC), (.82,1.,.927,.95,ton,CUIVRE),
        (.99,h*.68,.66,.28,IVOIRE,GRÈS), (h*.68,h*.841,.28,.678,pierre,GRÈS),
        (h*.841,h,.678,1.,ton,CUIVRE),(h,h+.21,1.,1.029,pierre,GRÈS),
        (h+.205,h+.291,1.057,1.04,OR,LAITON),(h+.29,h+.316,.974,.96,EAU,ÉMAIL)]:
        o.fut(Y*y,Y*z,a*m0,b*m0,c,mat,n,nuance=.036)
    if fin:
        for j in range(16):
            u=radial(j*pi/8)
            o.courbe([u*m0*.669+Y*.991, u*m0*.29+Y*h*.68, u*m0*.681+Y*h*.841,u*m0+Y*h],
                     .061,OR,LAITON,6)
    couronne(o,Y*(h+.308),m0*.906,fin,ton,k)
    for idx, (b,y,_,nb,_,_,angle) in enumerate(d["jets"]):
        for j in range(nb):
            a=angle+j*tau/nb
            u=radial(a)
            if idx:
                p=u*(b-.35)
                o.fut(p+Y*.305,p+Y*.663,.551,.413,pierre,GRÈS,8)
                o.fut(p+Y*.656,p+Y*.703,.466,.477,OR,LAITON,8)
                o.boule(p+Y*.716,(.289,.266,.289),ton,CUIVRE,8 if fin else 5)
            if fin:
                p=u*b+Y*y
                axe=(u+Y*(.94 if idx else .68)).normalized()
                o.fut(p-axe*.51,p,.183,.124,ton,CUIVRE,8)
                o.fut(p-axe*.073,p+axe*.013,.136,.148,OR,LAITON,8)
    for x,y,z,a,k in d.get("assises",[]):
        p=V((x,y,z))
        if k:
            banc(o,p,a,fin,1,ton)
        else:
            reperes(o,p,a,fin,ton)


def parement(o, boucle, vers, teinte, mat):
    a,b,c,*_=boucle
    o.face(boucle if (b-a).cross(c-a).dot(vers)>0 else list(reversed(boucle)),teinte,mat)


def cote_toit(k,haut,h,t,part):
    # Même courbe aux nervures de couverture et à l'ossature. « part »
    # repère le milieu de la laize de toile entre les deux pignons.
    f = (.56*t+.44*t*t, t**1.44, sin(pi*.5*t))[k]
    feston = .118*(1.-abs(part))*(1.-t) if k==1 else 0.
    return haut+(.29,.14,.18)[k]+h*(.47,.375,.63)[k]*f-feston


def charpente(o,d,l,h,haut,station):
    x,_,z = rotation(d["cap"])
    p = x*station
    k = d["variante"]
    sommet = min(1., (l-abs(station))/h) if k==0 else 1.
    def appui(a):
        t = max(0., min(1.-abs(a)/h, sommet))
        niveau=cote_toit(k,haut,h,t,station/l)
        return p+z*a+Y*(niveau-.119)
    # Poinçon et deux décharges. Les extrémités prennent appui sur
    # l'arbalétrier réel, y compris sous les petits pans de la croupe.
    o.poutre(p+Y*haut,appui(0.),.223,NOYER,BOIS)
    for sg in (-1,1):
        for j in range(6):
            o.poutre(appui(sg*h*j/6),appui(sg*h*(j+1)/6),.194,HETRE,BOIS)
        for t in (.5, .8333):
            q=appui(sg*h*t)
            if q.y>haut+.126:
                o.poutre(p+z*(sg*h*(t-.217))+Y*haut,q,.142,NOYER,BOIS)
        # Entaille au-dessus de chaque chapiteau.
        q=appui(sg*(h-1.184))
        if q.y>haut+.036:
            o.poutre(p+z*(sg*(h-1.184))+Y*(haut-.1),q,.26,HETRE,BOIS)


def auvent(o, d, haut, fin, ton, ivoire):
    """Quatre pans, velum ou voûte sur une file de supports commune."""
    l,h=d["w"]*.5,d["h"]*.5
    k=d["variante"]
    x,_,z=rotation(d["cap"])
    sommet=haut+(.29,.14,.18)[k]
    montee=h*(.47,.375,.63)[k]
    mat = (CUIVRE,ÉTOFFE,TUILE)[k]
    largeur = 2*ceil(l*.789) if fin else 4
    niveaux=(5,7,9)[k] if fin else (2,3,4)[k]
    # Les arêtes et leurs joints suivent le même profil que les faces.
    for cote in (-1,1):
        for bout in (False,True):
            if bout and k!=0: continue
            u,v=(z,x*cote) if bout else (x,z*cote)
            a,b=(h,l) if bout else (l,h)
            n=largeur if not bout else largeur//2
            def point(i,j):
                t=j/niveaux
                f=(2*i/n-1.)
                recul=h*t if k==0 else .0
                return u*(f*(a-recul))+v*(b-(recul if k==0 else h*t))+Y*cote_toit(k,haut,h,t,f)

            for i in range(n):
                couleur=melange(ton,1.+.093*cos(i*24.8))
                if k==1 and i%2: couleur=ivoire
                for j in range(niveaux):
                    points=[point(i,j),point(i+1,j),point(i+1,j+1),point(i,j+1)]
                    if bout and j==niveaux-1: points.pop()
                    parement(o,points,Y,couleur,mat)
                    if fin:
                        parement(o,[p-Y*.072 for p in points],-Y,melange(couleur,.71),mat if k==1 else BOIS)
                if not fin: continue
                q,t=point(i,0),point(i+1,0)
                if k==1:
                    milieu=(q+t)*.5
                    o.face([q,t,t-Y*.221,milieu-Y*.471,q-Y*.221],couleur,ÉTOFFE)
                    o.courbe([q-Y*.227,milieu-Y*.463,t-Y*.227],.029,OR,LAITON,5)
                else:
                    o.poutre(q-Y*.13,t-Y*.13,.258,ton,mat)
                if (k==0 and i>0) or (k!=0 and i%3==0):
                    o.courbe([point(i,j)+Y*.027 for j in range(niveaux+1)], .046,
                             OR if k==0 and i%4==0 else melange(ton,.768), CUIVRE,5)
            # Le long pan et la croupe se rejoignent sur une même
            # arête. Un seul profil de chaque côté, sur les longs pans.
            if fin and not (k==0 and bout):
                for i in (0,n):
                    if k==0:
                        o.courbe([point(i,j)+Y*.027 for j in range(niveaux+1)],.046,OR,CUIVRE,5)
                    o.courbe([point(i,j)-Y*.046 for j in range(niveaux+1)],.108,
                             OR if k==0 else NOYER,LAITON if k==0 else BOIS,8)
    sommet+=montee
    bord=l-h if k==0 else l
    o.poutre(-x*bord+Y*sommet,x*bord+Y*sommet,.249,ton,mat if k!=1 else BOIS)
    for cote in (-1,1):
        pied=x*bord*cote+Y*sommet
        o.fut(pied-Y*.163,pied+Y*.758,.174,.017,OR,LAITON,7)
        if fin:
            o.boule(pied+Y*.47,(.131,.134,.131),OR,LAITON,8)
    if k==0:
        q=Y*sommet
        o.fut(q-Y*.596,q+Y*.294,1.43,1.13,ivoire,GRÈS,8)
        o.fut(q+Y*.294,q+Y*1.683,1.26,.111,ton,CUIVRE,8)
        o.fut(q+Y*1.511,q+Y*2.235,.185,.021,OR,LAITON,8)
    elif k==2 and fin:
        for sign in (-1,1):
            p=x*(l*sign)+Y*haut
            o.poutre(p-z*h,p+z*h,.264,ton,CUIVRE)
            o.poutre(p,p+Y*montee,.31,HETRE,BOIS)
            for i in range(1,4):
                t=i/4
                for sens in (-1,1):
                    q=p+z*(h*t*sens)
                    o.poutre(q,q+Y*(montee*cos(pi*.5*t)+.104),.163,HETRE,BOIS)


def preau(o,d,fin):
    k, cap = d["variante"], d["cap"]
    l, h = d["w"]*.5-1.159, d["h"]*.5-1.184
    haut=3.741+h*.161
    x,_,z=axes=rotation(cap)
    choix=int(d["w"]*10)%5
    ton=PATINES[choix] if k==0 else ("af583e","528179","465980","bd732f","ad6547")[choix]
    pale=GRES[choix]
    trav = max(3, 2*int(l/7)+1)
    for signe in (-1,1):
        p=z*(h*signe)
        o.bloc(p+Y*(haut-.172), (l*2.+1.643,.369,.41), NOYER, BOIS, axes)
        for i in range(trav+1):
            pied=p+x*(l*(i*2/trav-1))
            chap=pied+Y*haut
            if k==1:
                o.bloc(pied+Y*(haut*.5), (.373,haut,.373), HETRE, BOIS, axes)
            else:
                o.fut(pied,chap,.364,.266,IVOIRE if k==0 else pale,GRÈS,12 if fin else 6)
            o.fut(pied-Y*.197,pied+Y*.44,.55,.497,GRIS,GRÈS,8)
            o.fut(chap-Y*.61,chap-Y*.251,.254,.577,pale,GRÈS,8)
            if signe==1:
                o.poutre(chap,chap-z*h*2,.372,HETRE,BOIS)
                if fin:
                    charpente(o,d,d["w"]*.5,d["h"]*.5,haut,l*(i*2/trav-1))
            if not fin: continue
            for b in (-1,1):
                if b<0 and i==0 or b>0 and i==trav: continue
                o.poutre(chap-Y*1.514,chap+x*b*1.636-Y*.17,.183,HETRE,BOIS)
            o.poutre(chap-Y*1.628,chap-z*signe*1.79-Y*.131,.211,HETRE,BOIS)
            for y,q,ep,c,mat in [(.438,.483,.088,OR,LAITON),(.579,.437,.187,ton,CUIVRE),
                                 (haut-.658,.362,.089,OR,LAITON),(haut-.393,.52,.157,pale,GRÈS)]:
                o.fut(pied+Y*y,pied+Y*(y+ep),q,q,c,mat,10)
            if i==trav: continue
            demi=l/trav
            coin=chap+x*demi
            if k!=1:
                # Intrados ajouré, fait de segments tangents de même pas.
                cintre=[coin+x*cos(pi*j/14)*demi-Y*(1.71-1.388*sin(pi*j/14)) for j in range(15)]
                o.courbe(cintre,.115,ton,CUIVRE,7)
                for j in (3,5,9,11):
                    q=cintre[j]
                    o.poutre(q,q+Y*(haut-.217-q.y),.071,ton,FER)
            if i==trav//2:
                p0=coin-z*signe*.711
                o.poutre(coin-Y*.087,p0-Y*.087,.104,BRONZE,FER)
                o.poutre(p0-Y*.057,p0-Y*.697,.068,BRONZE,FER)
                o.fut(p0-Y*1.27,p0-Y*.701,.221,.348,AMBRE,LAMPE,8)
                o.fut(p0-Y*.763,p0-Y*.571,.453,.067,OR,LAITON,8)
        # Bancs au fond de deux travées, hors du croisement du milieu.
        for b in (-1,1):
            u=l-l/trav
            if u<4.2: continue
            banc(o,x*b*u+z*signe*(h-.51),cap+signe*pi*.5,fin,k%2,BRONZE)
    auvent(o,d,haut,fin,ton,IVOIRE)


def produire():
    doc=json.loads((ROOT/"jeu/monde/parcs.json").read_text(encoding="utf-8"))
    mats=preparer()
    lots=defaultdict(list)
    for nom,d in doc["sites"].items():
        x,z=d["centre"]
        centre=V((x,d["y"],z))
        groupe_fin, fabriquer = {"vasque": ("Fontaines", fontaine), "abri": ("Preaux", preau),
                                 "cour": ("Arriere", arriere), "halte": ("Banc", bacs)}[d["genre"]]
        for fin in (True,False):
            groupe=groupe_fin if fin else "Silhouettes"
            o=Lot(nom if fin else "Loin_"+nom,centre,groupe=groupe)
            fabriquer(o,d,fin)
            lots[d["banque"] if fin else "silhouettes"].append(o.finir(mats))
    anse=next(f for f in lots["fontaines"] if f.name=="Anse")
    livrer("Parcs","parcs",lots,anse.location,136.)


if __name__=="__main__":
    produire()
