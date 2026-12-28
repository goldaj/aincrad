"""Rampes, clochetons et ouvrages sous les îlots. Les volumes initiaux restent dans Horunka."""
from collections import defaultdict
import json
from math import cos, sin, sqrt, pi, tau
from pathlib import Path
import sys
from mathutils import Vector as V

sys.path.insert(0,str(Path(__file__).resolve().parent))
from ensembles_blender import preparer, livrer, ROOT, radial, anneau
from maillage import Lot, X, Y, Z, melange, LAITON, PLEIN, GRÈS, BOIS, CUIVRE, BLOC, FER, LAMPE

OR, PATINE, ETAMÉ, CRAIE = "e9ad49", "418583", "384a55", "e4d7ba"
COULEURS = {
    "Hetres": ("6a4532","3a8071","c3ba95","dddcae"),
    "Erables": ("743420","a84524","ddbe8c","f0b547"),
    "Cloches": ("483633","26677d","b8b2a1","e2d29a"),
    "Brumes": ("4d554c","566997","c3cfca","b2e8de"),
}


def rampe(o,nom,d,fin):
    bois,ton,pierre,incrustation=COULEURS[nom]
    piliers=[V(p) for p in d["garde"]]
    n=len(piliers)
    forge=nom in ("Cloches","Brumes")
    for j,p in enumerate(piliers):
        q=piliers[(j+1)%n]
        u=(q-p).normalized()
        v=u.cross(Y).normalized()
        axe=(Y.cross(v),Y,v)
        passage=(j%7==0 if nom!="Cloches" else j%4==0)
        h=1.164 if passage else 1.048
        o.fut(p-.32*Y,p+h*Y,.205 if passage else .113,.106 if passage else .084,
              pierre if passage else ETAMÉ if forge else bois,GRÈS if passage else FER if forge else BOIS,6)
        o.fut(p+Y,q+Y,.072,.072,PATINE if forge else bois,CUIVRE if forge else BOIS,6 if fin else 4)
        o.fut(p+Y*.165,q+Y*.165,.056,.056,ton,FER if forge else BOIS,4)
        if not fin: continue
        if passage:
            o.fut(p+Y*1.092,p+Y*1.175,.213,.185,pierre,GRÈS,8)
            o.fut(p+Y*1.175,p+Y*1.224,.158,.09,OR,LAITON,8)
            if nom in ("Hetres","Cloches"):
                o.boule(p+1.316*Y,(.119,.162,.119),incrustation,LAITON,9,6)
            else:
                o.fut(p+Y*1.205,p+Y*1.31,.102,.136,ton,CUIVRE,5)
                o.fut(p+Y*1.31,p+Y*1.512,.136,.013,OR,LAITON,5)
        else:
            o.fut(p+.913*Y,p+Y*1.062,.121,.121,OR,LAITON,7)
        o.bloc(p+Y*.065,(.392,.334,.367),pierre,BLOC,axe)
        den=max(2,round((p-q).length/1.351))
        for k in range(den):
            a=p.lerp(q,k/den)
            b=p.lerp(q,(k+1)/den)
            m=(a+b)*.5
            if k: o.fut(a+Y*.116,a+Y*1.057,.033,.031,ETAMÉ,FER,5)
            if nom=="Cloches":
                anneau(o,m+Y*.584,u,Y,.479*(b-a).length,.028,OR,LAITON,12,rayon_v=.397)
                o.fut(m+.184*Y,m+.978*Y,.013,.024,ton,FER,5)
                o.boule(m+.666*Y,(.064,.098,.064),ton,CUIVRE,6,4)
            elif nom=="Brumes":
                o.courbe([a+.955*Y,a.lerp(b,.25)+.532*Y,m+.426*Y,
                          a.lerp(b,.75)+.532*Y,b+.955*Y],.028,PATINE,CUIVRE,5)
                o.fut(m+.165*Y,m+.793*Y,.014,.026,ETAMÉ,FER,5)
                o.boule(m+.71*Y,(.051,.109,.051),incrustation,LAITON,6,4)
            elif nom=="Erables":
                o.courbe([a+.562*Y,m+Y*.972,b+.562*Y,m+Y*.184,a+.562*Y],.034,ton,BOIS,5)
                o.fut(m+.165*Y,m+.93*Y,.029,.029,OR,LAITON,5)
            else:
                for t in (0,1):
                    s=v*(.032-.064*t)
                    o.fut(a+Y*(.189+t*.764)+s,b+Y*(.953-t*.764)+s,.039,.037,bois,BOIS,5)
                o.fut(m+.572*Y-v*.104,m+.572*Y+v*.104,.062,.062,OR,LAITON,7)


def couronnement(o,nom,repere,u,v):
    """Le profil et la mécanique de l'entrée changent d'un bosquet à l'autre."""
    bois,ton,pierre,clair = COULEURS[nom]
    if nom=="Hetres":
        # Deux rameaux de métal repoussé. Un pli central renvoie la lumière.
        for s in (-1,1):
            points=[repere(s*1.061,1.412,.396),repere(s*1.318,2.073,.432),
                    repere(s*1.215,2.622,.416),repere(s*.863,2.959,.392),repere(s*.114,3.148,.348)]
            o.courbe(points,[.079,.067,.058,.043,.018],PATINE,CUIVRE,7)
            for k in range(1,len(points)):
                for j in (0,1):
                    a=points[k].lerp(points[k-1],j*.391)
                    t=.517+.342*k+.471*j
                    h=.397 if k>2 else .329
                    axe=(s*u*cos(t)+Y*sin(t))*h
                    large=(-s*u*sin(t)+Y*cos(t))*.124
                    centre=a+axe*.43+v*.083
                    bord=(a,a+axe*.42-large,a+axe,a+axe*.46+large)
                    for m in range(4):
                        o.face([bord[m],bord[(m+1)%4],centre],(ton,clair,OR,PATINE)[(k+j+m//2)%4],CUIVRE)
                    o.fut(a,centre,.019,.012,OR,LAITON,6)
        o.fut(repere(0,2.882,.292),repere(0,3.306,.382),.143,.047,OR,LAITON,7)
        o.boule(repere(0,3.293,.382),(.127,.226,.139),ton,CUIVRE,9,7)
    elif nom=="Erables":
        # Console de bois et double pente de tuiles vernissées.
        for s in (-1,1):
            o.fut(repere(s*1.052,1.679,.259),repere(s*1.144,2.924,.72),.102,.078,bois,BOIS,7)
            o.fut(repere(s*1.084,2.134,.41),repere(s*1.184,2.797,1.085),.075,.053,bois,BOIS,7)
            o.fut(repere(s*1.187,2.806,-.843),repere(s*1.187,2.806,1.219),.097,.088,bois,BOIS,8)
            o.fut(repere(s*1.187,2.806,1.195),repere(s*1.187,2.806,1.273),.103,.079,OR,LAITON,8)
            for w in (-.394,1.051):
                o.fut(repere(0.,3.779,w),repere(s*1.571,2.646,w),.115,.096,bois,BOIS,6)
            a=u*.812-Y*(s*.584)
            b=v.cross(a)
            for j in range(5):
                for k in range(7):
                    largeur,ep=.281,.086
                    point=repere(s*(j+.5)*.331,3.945-(j+.5)*.238,(k-3.)*.268+.218)
                    o.bloc(point,(.441,ep,largeur),melange(ton,.773+.067*((2*k+j)%5)),CUIVRE,(a,b,v))
                    o.fut(point-a*s*.214+v*.127,point+a*s*.214+v*.127,.033,.031,bois,CUIVRE,6)
        o.fut(repere(0.,3.984,-.837),repere(0.,3.984,1.228),.109,.114,PATINE,CUIVRE,8)
        o.boule(repere(0.,3.984,1.247),(.159,.153,.102),OR,LAITON,12,6)
        # Feuille d'érable à sept pointes dans le tympan.
        m=repere(0.,3.179,1.144)
        o.fut(m,repere(0.,3.816,1.051),.044,.067,OR,LAITON,7)
        for k in range(7):
            t=(k-3)*.536
            axe=u*sin(t)+Y*cos(t)
            p=m+axe*(.579-.071*abs(k-3))
            w=(u*cos(t)-Y*sin(t))*.121
            q=m.lerp(p,.55)
            o.face([m,q+w,p,q-w],ton if k%2 else clair,CUIVRE)
            o.fut(m,p,.022,.008,OR,LAITON,5)
    elif nom=="Cloches":
        for s in (-1,1):
            o.fut(repere(s*1.117,2.134,.184),repere(s*1.207,4.118,.699),.092,.071,ton,CUIVRE,7)
            o.fut(repere(s*1.207,4.118,.69),repere(s*.148,4.586,-.831),.057,.087,bois,BOIS,6)
            o.boule(repere(s*1.397,4.097,.676),(.128,.156,.121),OR,LAITON,9,6)
        o.bloc(repere(0,4.097,.676),(2.845,.162,.179),bois,BOIS,(u,Y,v))
        for j in (-1,0,1):
            p=repere(j*.811,4.097,.676)
            r=.246 if j else .321
            o.fut(p,p-Y*.286,.041,.045,ton,CUIVRE,7)
            o.courbe([p-Y*(.231+r*t) for t in (0.,.218,.652,1.223,1.506,1.613)],
                      [r*k for k in (.19,.56,.651,.802,1.036,.991)],OR,LAITON,16)
            anneau(o,p-Y*(.231+r*1.232),u,v,r*.813,.023,ton,CUIVRE,16)
            o.fut(p-Y*(.22+r*1.58),p-Y*(.239+r*1.851),.037,.031,ETAMÉ,FER,6)
            o.boule(p-Y*(.239+r*1.867),(.065,.071,.065),OR,LAITON,8,6)
    else:
        # Deux croissants suspendus encadrent la goutte d'opaline.
        for k in range(2):
            anneau(o,repere(0.,1.61,.421),u,Y,1.429+k*.13,.034+k*.012,
                   PATINE if k==0 else OR, CUIVRE,28,-.091,pi+.091,1.821+k*.339)
        for t in (0.,.345,.733,1.128,pi*.5,pi-1.128,pi-.733,pi-.345,pi):
            a=repere(1.429*cos(t),1.61+1.821*sin(t),.421)
            b=repere(1.559*cos(t),1.61+2.16*sin(t),.421)
            o.fut(a,b,.024,.021,ton,CUIVRE,6)
            o.boule(a.lerp(b,.5),(.056,.076,.056),clair,LAMPE,8,5)
        for s in (-1,1):
            o.fut(repere(s*.22,3.735,.41),repere(0.,3.988,-.714),.037,.062,ton,CUIVRE,6)
            o.fut(repere(s*1.051,1.619,.187),repere(s*1.568,1.613,.422),.069,.043,ton,CUIVRE,6)
            o.fut(repere(s*1.568,1.613,.422),repere(s*1.568,1.314,.422),.038,.106,OR,LAITON,7)
        m=repere(0.,3.589,.496)
        o.fut(m,m+.327*Y,.177,.019,clair,LAMPE,6)
        o.fut(m,m-.397*Y,.177,.039,clair,LAMPE,6)
        anneau(o,m,u,v,.187,.023,OR,LAITON,12)


def seuil(o,nom,d,fin):
    x,y,z,a,r=d["porte"]
    bois,ton,pierre,incrustation=COULEURS[nom]
    p=V((x,y,z))
    v=radial(a)
    u=Y.cross(v)
    axes=(u,Y,v)
    l=.81
    haut=1.73
    def repere(b,c,w=.0): return p+u*b+Y*c+v*w
    # Le fond suit l'arrondi de la voûte, y compris dans la silhouette.
    o.bloc(p+.413*Y-.526*v,(2.274,2.634,1.396),pierre,BLOC,axes)
    n={"Hetres":11,"Erables":9,"Cloches":13,"Brumes":7}[nom]
    bornes=[p+Y*haut+1.094*(u*cos(pi*i/n)+Y*sin(pi*i/n)) for i in range(n+1)]
    for a,b in zip(bornes,bornes[1:]):
        o.face([repere(0.,haut,.147),a+.147*v,b+.147*v],pierre,BLOC)
        o.face([a+.147*v,a-1.21*v,b-1.21*v,b+.147*v],pierre,BLOC)
    if not fin: return
    for s in (-1,1):
        for j in range(6):
            o.bloc(repere(s*.99,-.181+j*.342,.124),(.34,.332,.442),
                   melange(pierre,.88+.036*(j%3)),GRÈS,axes)
        o.bloc(repere(s*.99,1.612,.17),(.412,.124,.496),CRAIE,GRÈS,axes)
        o.bloc(repere(s*.99,1.707,.2),(.413,.067,.487),OR,LAITON,axes)
    for i in range(n):
        q=[repere(l*cos(t),haut+l*sin(t),w) for t,w in
           ((pi*i/n+.005,.11),(pi*(i+1)/n-.005,.11),
            (pi*(i+1)/n-.005,.377),(pi*i/n+.005,.377))]
        cote=1.263 if i==n//2 else 1.158+.028*sin(2.42*i)
        e=[repere(cote*cos(t),haut+cote*sin(t),w) for t,w in
           ((pi*i/n+.005,-.438),(pi*(i+1)/n-.005,-.438),
            (pi*(i+1)/n-.005,.414),(pi*i/n+.005,.414))]
        for j in range(4):
            k=(j+1)%4
            o.face([q[j],q[k],e[k],e[j]],CRAIE if i%2 else pierre,GRÈS)
        o.face(e,pierre,GRÈS)
        o.face(q[::-1],CRAIE,GRÈS)
    for k in range(12):
        b=(k-5.5)*l/6.
        h=haut+sqrt(max(.0,l*l-b*b))
        o.bloc(repere(b,(h-.454)/2,.23),(.131,h+.467,.071),melange(bois,.877+.054*(k%4)),BOIS,axes)
    for j in range(2):
        anneau(o,repere(0,haut,.302),u,Y,.773-j*.096,.029,OR if j else PATINE,LAITON,24,0,pi)
    for s in (-1,1):
        o.bloc(repere(s*.047,.886,.29),(.048,2.822,.062),ton,CUIVRE,axes)
        for t in (.528,1.412):
            o.bloc(repere(s*.563,t,.295),(.521,.086,.055),ETAMÉ,FER,axes)
            for k in range(3):
                o.fut(repere(s*(.381+.17*k),t,.3),repere(s*(.381+.17*k),t,.348),.027,.023,OR,LAITON,7)
        o.fut(repere(s*.214,.998,.262),repere(s*.214,.998,.409),.067,.038,OR,LAITON,9)
        anneau(o,repere(s*.214,.901,.409),u,Y,.109,.019,OR,LAITON,17)
    m=repere(0,1.875,.349)
    o.fut(m-v*.045,m,.357,.348,ton,CUIVRE,16)
    anneau(o,m,u,Y,.336,.021,OR,LAITON,20)
    n={"Hetres":6,"Erables":5,"Cloches":8,"Brumes":4}[nom]
    for j in range(n):
        t=tau*j/n
        q=u*cos(t)+Y*sin(t)
        o.fut(m+v*.039,m+q*.261+v*.039,.043,.013,incrustation,LAITON,6)
    o.boule(m+v*.048,(.089,.099,.089),incrustation,LAMPE,9,6)
    couronnement(o,nom,repere,u,v)


def bagues(o,nom,d,fin):
    # Le profil bas porte un rythme lisible avant que les montants ne se dessinent.
    _,ton,pierre,_=COULEURS[nom]
    x,z,y,u,v=d["axes"]
    def point(a,c,b): return V((a*x+b*u,c*y,a*z+b*v))
    for j,(cx,cy,cz,r,haut) in enumerate(d["cloches"]):
        base=V((cx,cy,cz))
        h=haut-cy
        for frac,e,t in ((.124,1.21,ton),(.897,1.09,OR)):
            bande=[base+point(r*e*cos(k*pi/6),.0,r*e*sin(k*pi/6))+Y*(h*frac) for k in range(13)]
            o.courbe(bande,.105 if j==0 else .058,t,CUIVRE,7,cap=False)
            if fin:
                for k in range(12):
                    p=bande[k]
                    if not k%2: o.boule(p,(.118,.149,.118),OR,LAITON,7,4)
        if not fin: continue
        for k in range(12):
            a=(k+.5)*pi/6
            vecteur=point(cos(a),0.,sin(a))
            face=vecteur.normalized()
            axe=Y.cross(face)
            q=base+Y*(h*.749)+vecteur*r*1.045
            o.bloc(q,(r*.214,h*.174,.161),pierre,BLOC,(axe,Y,face))
            o.bloc(q+face*.099,(r*.129,h*.131,.061),ton,CUIVRE,(axe,Y,face))
            o.fut(q+.13*face,q+.215*face,.093,.035,OR,LAITON,8)
    for j in range(0,len(d["garde"]),4):
        a=V(d["garde"][j])
        # Une console descend derrière la rive et rentre dans la strate.
        t=V((a.x,0.,a.z)).normalized()
        q=a+.025*Y
        appui=q-t*.851-Y*(3.46+.47*sin(j*.81))
        bord=q+t*min(3.47,.062*V((a.x,0.,a.z)).length)-Y*1.73
        o.courbe([q,q+t*1.181-Y*.45,bord,appui],[.331,.371,.256,.269],pierre,GRÈS,7)
        o.fut(bord,bord-Y*(2.27 if nom!="Brumes" else 3.69),.216,.026,ton,CUIVRE,6)
        if fin:
            o.boule(bord,(.39,.51,.39),OR,LAITON,8,5)
            anneau(o,bord-.169*Y,t,Y,.491,.047,OR,LAITON,20,rayon_v=.769)


def dessous(o,nom,d,fin):
    """Entre la lèvre et la pointe, des faisceaux de pierre scellés dans le relief."""
    _,ton,pierre,clair = COULEURS[nom]
    indice=d["indice"]
    calcaire={"Hetres":"727b6b","Erables":"877461","Cloches":"677785","Brumes":"6a7184"}[nom]
    pointe=V(d["pointe"])
    o.fut(pointe+Y*1.173,pointe-Y*.084,.264,.132,PATINE,CUIVRE,8)
    o.boule(pointe,(.219,.311,.219),OR,LAITON,10,6)
    for j,(haut,bas) in enumerate(d["surplombs"]):
        a,b=V(haut),V(bas)
        t=V((a.x,0.,a.z)).normalized()
        v=Y.cross(t)
        majeur=j%4==0
        e=.71+.182*cos(j*2.23+indice)+.089*sin(j*.677)
        rayon=(2.956 if majeur else 1.882)*e
        longueur=(10.31 if majeur else 6.633)*e
        pointe_ext=a-Y*longueur-t*longueur*.278+v*(.816*sin(j*1.589))
        # Les cassures conduisent au porte-à-faux suivant sans fermer le ciel.
        o.courbe([a+Y*1.717,a-Y*.918,a.lerp(pointe_ext,.622),pointe_ext],
                 [rayon*1.34,rayon,rayon*.644,.134],melange(calcaire,.97+.184*sin(j)),GRÈS,7)
        if fin:
            for k in (-1,1):
                haut=a+v*rayon*(.97*k)-t*rayon*.384
                bout=haut.lerp(pointe_ext,.353)+v*(.526*k)-Y*(e*(.917+1.092*cos(j*2.482+k)))
                o.fut(haut+2.*Y,bout,rayon*.591,.153,melange(calcaire,.87+.124*k),GRÈS,6)
        if not majeur: continue
        queue=b-Y*(longueur*1.244)-t*(longueur*.266)
        o.courbe([b+2.146*Y,b-Y*1.126,b.lerp(queue,.746),queue],
                 [rayon*1.483,rayon*1.178,rayon*.497,.179],calcaire,GRÈS,6)
        biais=pointe_ext.lerp(queue,.44)-Y*(2.45+.511*cos(j))
        o.courbe([pointe_ext+Y*2.397,pointe_ext,biais,queue+Y*1.643,b+Y*1.1],
                 [.36,.279,.124,.229,.416],ton,CUIVRE,7)
        o.boule(pointe_ext,(.632,.897,.632),ton,CUIVRE,9,6)
        o.fut(queue+.539*Y,queue-.565*Y,.469,.336,ton,CUIVRE,8)
        o.fut(queue-.539*Y,queue-2.67*Y,.338,.043,OR,LAITON,8)
        if fin:
            anneau(o,pointe_ext,t,v,.607,.098,OR,LAITON,16)
            anneau(o,queue+1.583*Y,t,v,rayon*.381,.113,OR,LAITON,16)
            o.boule(biais,(.189,.376,.189),clair,LAMPE,8,6)
            # Une seconde courbe plus tendue sépare les deux profondeurs.
            o.courbe([a+1.1*Y,pointe_ext.lerp(b, .349)+2.069*Y,b+1.5*Y],
                     [.34,.143,.363],PATINE,CUIVRE,6)
            for k in (-1,1):
                p=queue+v*k*rayon*.412+t*.067
                o.fut(p+Y*4.183,p-Y*.613,.516,.094,pierre,GRÈS,7)


def produire():
    doc=json.loads((ROOT/"jeu/monde/hauts.json").read_text(encoding="utf-8"))
    mats=preparer()
    lots=defaultdict(list)
    for nom,d in doc["sites"].items():
        centre=V(d["centre"])
        for fin in (True,False):
            o=Lot(nom if fin else "Loin_"+nom,centre,groupe="Ferronnerie" if fin else "Silhouettes")
            rampe(o,nom,d,fin)
            seuil(o,nom,d,fin)
            bagues(o,nom,d,fin)
            dessous(o,nom,d,fin)
            lots[nom.lower() if fin else "silhouettes"].append(o.finir(mats))
    livrer("Balcons","balcons",lots,lots["hetres"][0].location,93.)


if __name__=="__main__":
    produire()
