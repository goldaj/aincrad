"""E00035 - Verrerie des aurores, invention non canonique.
Vases, luminaires, panneaux et atelier original; verre colore opaque stylise.
Rejouer Blender -- <racine sortie>. Geometrie et plan editables.
"""
import json,sys,os
from pathlib import Path
from math import sin,cos,pi,tau
from types import SimpleNamespace
ICI=Path(__file__).resolve().parent
sys.path.insert(0,str(ICI))
if os.environ.get("AINCRAD_SOURCE_TOOLS"):sys.path.append(os.environ["AINCRAD_SOURCE_TOOLS"])
from interieurs_001_blender import Interieur,exemplaires,cercle
from ensembles_blender import preparer,livrer,SCENES
from maillage import BOIS,FER,LAITON,CHAUX,GRÈS,ÉTOFFE,VITRE,ÉMAIL
from charpente_logis import Baie,huis,mur,sol,suspension,croisee,point
from boutiques import galerie
from surfaces import verifier_surfaces
CLE="e00035";SCENE="E00035";ID=100035
H=4.659235407;U=3.594696630;B=7.51;F=-10.89;R=-.19
SEUIL=(2376.704674377,1216.874950562);DEHORS=(-.518325581,.855183367)
CHENE="786b58";NOIR="454942";LAIT="b49c71";CHAUD="bdab91";CREME="dbdac5"
JADE="669e92";TURQ="79a9b5";INDIGO="526e9e";AMBRE="d9a25f";ROUGE="b56768";PRUNE="996c9d"
COULEURS=(TURQ,AMBRE,JADE,INDIGO,ROUGE,PRUNE)
def vase(m,r=.20,h=.53,kind=0):
    n=18;col=COULEURS[kind%6]
    profils=(((0,.53),(.13,.74),(.38,1),(.64,.74),(.89,.38),(1,.51)),((0,.63),(.10,.82),(.45,.84),(.78,1),(1,.88)),((0,.51),(.17,.91),(.58,.68),(.84,.80),(1,.54)))
    rings=[(.015+y*h,z*r) for y,z in profils[kind%3]]
    def p(i,y,t):return (t*cos(i*tau/n),y,t*sin(i*tau/n))
    for (y,r0),(yy,r1) in zip(rings,rings[1:]):
        for i in range(n):
            c=col if i%6!=1 else COULEURS[(kind+1)%6]
            m.face([p(i,y,r0),p(i+1,y,r0),p(i+1,yy,r1),p(i,yy,r1)],c,ÉMAIL)
            m.face([p(i,yy,max(.02,r1-.021)),p(i+1,yy,max(.02,r1-.021)),p(i+1,y,max(.02,r0-.021)),p(i,y,max(.02,r0-.021))],col,ÉMAIL)
    y,rt=rings[-1];cercle(m,(0,y,0),(1,0,0),(0,0,1),rt,.016,LAIT,LAITON,n)
    m.fut((0,.01,0),(0,.037,0),.55*r,.55*r,NOIR,ÉMAIL,16)
    if kind%3==0:
        for s in (-1,1):m.courbe([(s*r*.55,h*.82,0),(s*r*1.22,h*.72,0),(s*r*1.28,h*.48,0),(s*r*.91,h*.39,0)],.020,col,ÉMAIL,6)
def lantern(m,r=.22,h=.51,k=0):
    n=6;col=COULEURS[k%6]
    m.fut((0,.006,0),(0,.075,0),r*.92,r*.92,NOIR,FER,12)
    for i in range(n):
        a=i*tau/n;b=(i+1)*tau/n
        p=lambda a,y,rr:(rr*cos(a),y,rr*sin(a))
        m.face([p(a,.08,r),p(b,.08,r),p(b,h*.74,r),p(a,h*.74,r)],col if i%2 else CREME,ÉMAIL)
        m.poutre(p(a,.07,r),p(a,h*.75,r),.023,NOIR,FER)
        m.poutre(p(a,h*.75,r),p(b,h*.75,r),.027,LAIT,LAITON)
        m.face([p(a,h*.74,r),p(b,h*.74,r),p(b,h*.94,r*.47),p(a,h*.94,r*.47)],NOIR,FER)
    m.fut((0,h*.94,0),(0,h,0),r*.45,r*.40,NOIR,FER,12)
    cercle(m,(0,h+.075,0),(1,0,0),(0,1,0),.075,.013,LAIT,LAITON,16)
def chassis(m,w=2.8,h=2.48,d=.70,top_raise=0.):
    for x in (-w/2+.11,w/2-.11):
        m.taille_douce((x,h*.5,0),(.18,h,d),CHENE,BOIS,coupe=.033)
    m.bloc((0,h*.54,-d*.46),(w-.20,h*.88,.06),NOIR,BOIS)
    for y in (.22,.96,1.71,h-.10+top_raise):
        m.taille_douce((0,y,0),(w,.10,d),CHENE,BOIS,coupe=.020)
        m.bloc((0,y-.04,d*.49),(w-.05,.054,.03),LAIT,LAITON)
def armoire_vases(m):
    # Preserve the tall vases: move top board and its fascia together 18mm for clearance.
    chassis(m,top_raise=.018)
    for row,y in enumerate((.259,.999,1.749)):
        for j in range(4):
            with m.repere((j-1.5)*.62,y,0,.21*(j-row)):vase(m,.16+.026*((j+row)%3),.47+.09*((j+row)%2),j+row*2)
def armoire_lanternes(m):
    chassis(m,2.52,2.48,.72)
    for row,y in enumerate((.263,1.003,1.753)):
        for j in range(3):
            with m.repere((j-1)*.70,y,0,.21*(j-row)):lantern(m,.22,.48+.04*((j+row)%2),j+row*2)
def vitrail(m,r=.72,k=0):
    # Rosace faite de triangles et anneaux, visibles de deux cotes.
    for side in (-1,1):
        z=side*.018
        for i in range(12):
            a=i*tau/12;b=(i+1)*tau/12;mid=(a+b)/2
            p=lambda r,a:(r*cos(a),r*sin(a),z)
            m.face([p(0,a),p(.44*r,a),p(.68*r,mid),p(.44*r,b)],COULEURS[(i+k)%6],ÉMAIL)
            m.face([p(.44*r,a),p(r,a),p(r,b),p(.44*r,b),p(.68*r,mid)],COULEURS[(i+k+3)%6],ÉMAIL)
        for i in range(12):
            a=i*tau/12;mid=a+tau/24
            m.poutre((0,0,z),(.44*r*cos(a),.44*r*sin(a),z),.012,NOIR,FER)
            m.poutre((.44*r*cos(a),.44*r*sin(a),z),(r*cos(a),r*sin(a),z),.014,NOIR,FER)
            m.poutre((.44*r*cos(a),.44*r*sin(a),z),(.68*r*cos(mid),.68*r*sin(mid),z),.012,NOIR,FER)
    cercle(m,(0,0,0),(1,0,0),(0,1,0),r,.039,NOIR,FER,24)
def ilot_prismes(m):
    for x in (-1.20,1.20):
        for z in (-.43,.43):
            m.poutre((x,.006,z),(x*.95,.87,z*.92),.14,CHENE,BOIS)
        m.poutre((x,.28,-.45),(x,.28,.45),.10,NOIR,BOIS)
    m.taille_douce((0,.91,0),(3.04,.16,1.22),CHENE,BOIS,coupe=.11)
    m.taille_douce((0,1.004,0),(2.87,.032,1.04),JADE,ÉTOFFE,coupe=.085)
    for j in range(4):
        x=(j-1.5)*.66
        with m.repere(x,1.009,-.10,.17*j):vase(m,.19,.42+.11*(j%2),j+1)
    for j in range(3):
        x=(j-1)*.80
        m.bloc((x,.34,0),(.66,.09,.75),CHENE,BOIS)
        with m.repere(x,.378,0,.10*j):lantern(m,.21,.42,j)
def chevalet_vitrail(m):
    for x in (-.76,.76):
        m.poutre((x,.010,.40),(x*.72,2.21,-.08),.10,CHENE,BOIS)
        m.poutre((x,.010,-.40),(x*.72,2.21,-.08),.10,CHENE,BOIS)
    m.poutre((-.72,1.03,.22),(.72,1.03,.22),.14,CHENE,BOIS)
    with m.repere(0,1.67,.24):vitrail(m,.70,2)
    m.bloc((0,.36,0),(1.60,.085,.67),CHENE,BOIS)
    for j in range(3):
        with m.repere((j-1)*.44,.3955,0,.13*j):lantern(m,.15,.37,j+2)
def banc_repos(m):
    for x in (-.81,.81):
        for z in (-.33,.33):m.taille_douce((x,.27,z),(.14,.54,.14),CHENE,BOIS,coupe=.022)
    m.taille_douce((0,.56,0),(1.94,.18,.79),JADE,ÉTOFFE,coupe=.065)
    m.taille_douce((0,.89,-.34),(1.94,.60,.13),CHENE,BOIS,coupe=.04)
    for j in range(4):m.taille_douce(((j-1.5)*.44,.90,-.22),(.41,.44,.17),COULEURS[j],ÉTOFFE,coupe=.07)
def table_nuancier(m):
    for x in (-1.03,1.03):
        for z in (-.36,.36):m.poutre((x,.025,z),(x,.82,z),.12,CHENE,BOIS)
    m.taille_douce((0,.85,0),(2.48,.14,1.00),CHENE,BOIS,coupe=.04)
    for i in range(6):
        x=(i-2.5)*.34
        m.taille_douce((x,.9525,.20),(.29,.067,.25),COULEURS[i],ÉMAIL,coupe=.025)
    with m.repere(-.65,.913,-.20,.38):lantern(m,.18,.36,3)
    with m.repere(.62,.909,-.20,-.26):vase(m,.18,.48,1)
    m.bloc((0,.31,0),(2.15,.095,.72),CHENE,BOIS)
    for i in range(3):m.taille_douce(((i-1)*.64,.49,0),(.55,.28,.56),NOIR,BOIS,coupe=.04)
def four_decor(m):
    # Foyer imaginaire non fonctionnel, gueule sombre, briques et halo orange.
    m.taille_douce((0,.19,0),(2.39,.38,1.29),NOIR,GRÈS,coupe=.055)
    for s in (-1,1):m.taille_douce((s*.82,1.03,-.05),(.58,1.48,1.17),"a2927a",GRÈS,coupe=.042)
    n=12;r=.68
    for i in range(n):
        a=i*pi/n;b=(i+1)*pi/n
        for z in (-.55,.55):m.face([(r*cos(a),1.49+r*sin(a),z),(r*cos(b),1.49+r*sin(b),z),((r+.32)*cos(b),1.49+(r+.32)*sin(b),z),((r+.32)*cos(a),1.49+(r+.32)*sin(a),z)],"a79378" if i%2 else "bbab91",GRÈS)
        m.face([(r*cos(a),1.49+r*sin(a),.55),(r*cos(b),1.49+r*sin(b),.55),(r*cos(b),1.49+r*sin(b),-.55),(r*cos(a),1.49+r*sin(a),-.55)],NOIR,GRÈS)
    m.bloc((0,1.07,-.57),(1.35,1.37,.11),NOIR,GRÈS)
    m.bloc((0,.43,-.025),(1.22,.13,.98),"c98051",GRÈS)
    for j in range(7):m.taille_douce(((j-3)*.153,.54,.11*cos(j)),(.12,.14,.30),"d09d64" if j%2 else "a45e40",ÉMAIL,coupe=.03)
    m.taille_douce((0,2.51,-.06),(1.14,.36,1.05),NOIR,GRÈS,coupe=.066)
    m.fut((0,2.70,-.06),(0,2.95,-.06),.37,.28,NOIR,FER,16)
def lit_sauge(m):
    for x in (-.66,.66):
        for z in (-1.01,1.01):m.taille_douce((x,.38,z),(.14,.76,.14),CHENE,BOIS,coupe=.026)
    m.taille_douce((0,.34,0),(1.53,.20,2.17),CHENE,BOIS,coupe=.04)
    m.taille_douce((0,.53,0),(1.48,.20,2.10),CREME,ÉTOFFE,coupe=.06)
    m.taille_douce((0,.67,.24),(1.47,.15,1.50),JADE,ÉTOFFE,coupe=.055)
    for j in range(5):
        z=-.34+j*.26
        for i in (-1,0,1):m.face([(i*.35-.13,.752,z),(i*.35,.752,z+.09),(i*.35+.13,.752,z),(i*.35,.752,z-.09)],LAIT,ÉTOFFE)
    for x in (-.31,.31):m.taille_douce((x,.66,-.59),(.56,.19,.42),CREME,ÉTOFFE,coupe=.07)
    m.taille_douce((0,.92,-1.03),(1.42,.65,.13),CHENE,BOIS,coupe=.04)
    for j in range(6):m.poutre(((j-2.5)*.22,.74,-.94),((j-2.5)*.22,1.17,-.94),.045,LAIT,BOIS)
def tapis_aurore(m,x,y,z,w,l):
    m.taille_douce((x,y+.016,z),(w,.032,l),INDIGO,ÉTOFFE,coupe=.028)
    for s in (-1,1):m.bloc((x+s*(w*.5-.07),y+.036,z),(.044,.009,l-.10),LAIT,ÉTOFFE)
    for i in range(7):
        zz=z+(i-3)*l*.12
        for j in range(5):
            xx=x+(j-2)*w*.15;m.face([(xx-.10,y+.04,zz),(xx,y+.04,zz+.12),(xx+.10,y+.04,zz),(xx,y+.04,zz-.12)],COULEURS[(i+j)%6],ÉTOFFE)
def vitrage(m,w,h,typ,ton,ep):
    croisee(m,w,h,"vue",ton,ep)
    for i in range(3):m.bloc((0,(i-1)*h/3,-.049),(w,h/3,.019),("b4c6bf","b1c9d1","d5c7aa")[i],VITRE)
class BaieAurore(Baie):
    def poser(self,d,origine,a,ep):
        if self.type!="depoli":return super().poser(d,origine,a,ep)
        d.serie("Croisee"+self.modele,point(origine,a,self.u,self.y,0),a,vitrage,self.w,self.h,self.type,self.couleur,ep)
def construire():
    d=Interieur(ID,"Verrerie des aurores","Porte de la verrerie",SEUIL,DEHORS,ambiance="boutique",recul=1.80)
    d.plan.update(superpose=True,court="Verrerie",largeur_entree=1.56,largeur_sortie=1.56,portee=3.48,accueil=1.43,eclairage={"fond":"9ab2c0","ambiant":"ccd4db","energie":.30,"brume":"aeb8bf","densite":.002,"lueur":.34})
    for niveau,y,ht,col,lambris in ((0,0,H-.22,"cdcbbd",.91),(1,H,U-.19,"d4c7b7",.77)):
        sx=2.180899967/2.26;sz=11.634758632/10.24;fy=H/4.031
        def baies(j,n,w,e):
            res=[]
            for i in range(n):
                u=-(i+.5-n/2)*w/n
                if j==0 and niveau==0 and i==n//2:
                    res.append(huis(0,2.180899967,3.169343460,ferme=True,couleur="a13d39",modele="PorteAurore"));continue
                typ="clos" if (i+10*4+j*5+niveau*3)%11==3 else "depoli"
                res.append(BaieAurore(u,min(1.37*e,w/n*.426),(1.548 if niveau else 1.937)*fy,(1.376 if niveau else 1.481)*fy,typ,f"Aurore{niveau}{int(j%2)}"+typ.title(),CHENE))
            return res
        mur(d,0,R,2*B,ht,y=y,a=pi,baies=baies(0,5,16.057599756,sx),ton=col,lambris=lambris,bois=CHENE)
        mur(d,0,F,2*B,ht,y=y,baies=baies(2,4,16.057599756,sx),ton=col,lambris=lambris,bois=CHENE)
        for s,j in ((-1,3),(1,1)):mur(d,s*B,(F+R)/2,R-F,ht,y=y,a=s*pi/2,baies=baies(j,2,11.634758632,sz),ton=col,lambris=lambris,bois=CHENE)
    # Local finish-only chaux caps close the measured upper wall/ceiling joint.
    # Separate butt-jointed strips, preserve wall/baies, collision and roof geometry.
    m=d.lot("Pans");low=H+U-.19-.002;high=H+U-.152+.005;ep=.244
    for z in (F,R):m.bloc((0,(low+high)*.5,z),(2*B+ep,high-low,ep),"d4c7b7",CHAUX)
    for x in (-B,B):m.bloc((x,(low+high)*.5,(F+R)*.5),(ep,high-low,R-F-ep),"d4c7b7",CHAUX)
    sol(d,-B,B,F,R,mat=GRÈS,teintes=("9daca9","b9bbaf","b3a997","9fa9a7"),module=(.67,.67),joindre=.008)
    adr=SimpleNamespace(emprise=(B,F,R),front=SimpleNamespace(rez=H),etage=U,nom=d.plan["nom"])
    galerie(d,adr,(-4.37,4.37,-8.92,1.61),teinte=CHENE,lames=("a6a18c","b5a68b","908c78","a79c86"))
    def meuble(n,xyz,a,f,dim,station):
        d.serie(n,xyz,a,f);x,y,z=xyz;w,ht,l=dim
        if abs(abs(a)-pi/2)<.01:w,l=l,w
        d.bloc((x,y+ht*.5,z),(w,ht,l));d.repere(station[0],station[1],station[2],y)
    meuble("ArmoireVases",(-6.48,0,-3.15),-pi/2,armoire_vases,(2.86,2.52,.74),("Vases",-5.0,-3.15))
    meuble("ArmoireLanternes",(6.48,0,-3.18),pi/2,armoire_lanternes,(2.57,2.52,.75),("Lanternes",5.0,-3.18))
    meuble("IlotPrismes",(0,0,-3.22),0,ilot_prismes,(3.08,1.62,1.26),("Prismes",0,-1.81))
    meuble("ChevaletVitrail",(-3.43,0,-6.32),0,chevalet_vitrail,(1.66,2.39,.85),("Rosace",-3.43,-5.01))
    meuble("ChevaletVitrail",(3.43,0,-6.35),0,chevalet_vitrail,(1.66,2.39,.85),("Vitrail",3.43,-5.04))
    meuble("BancRepos",(-6.32,0,-6.37),-pi/2,banc_repos,(2.0,1.23,.84),("Attente",-5.0,-6.37))
    meuble("BancRepos",(6.32,0,-6.37),pi/2,banc_repos,(2.0,1.23,.84),("Salon",5.0,-6.37))
    m=d.lot("TapisAccueil");tapis_aurore(m,0,0,-1.4,2.40,1.72)
    m=d.lot("TapisVitraux");tapis_aurore(m,-3.43,0,-5.8,2.2,2.72);tapis_aurore(m,3.43,0,-5.8,2.2,2.72)
    # Atelier de modelage esthetique, sans procedes techniques reels.
    meuble("FourDecor",(-5.09,H,-5.18),0,four_decor,(2.43,2.98,1.34),("Foyer",-5.09,-3.77))
    meuble("TableNuancier",(-1.6,H,-3.28),0,table_nuancier,(2.53,1.44,1.05),("Nuancier",-1.6,-2.14))
    meuble("ArmoireVases",(-6.49,H,-2.34),-pi/2,armoire_vases,(2.86,2.52,.74),("Reserve",-5.02,-2.34))
    meuble("ArmoireLanternes",(6.44,H,-6.27),pi/2,armoire_lanternes,(2.57,2.52,.75),("Finitions",5.02,-6.27))
    meuble("LitSauge",(5.42,H,-3.04),0,lit_sauge,(1.56,1.28,2.21),("Logis",3.94,-3.04))
    meuble("BancRepos",(2.14,H,-5.93),0,banc_repos,(2.0,1.23,.84),("Repos",2.14,-4.75))
    meuble("ChevaletVitrail",(-1.60,H,-6.30),0,chevalet_vitrail,(1.66,2.39,.85),("Assemblage",-1.6,-5.0))
    tapis_aurore(d.lot("TapisAtelier"),-1.60,H,-3.28,3.03,2.53)
    tapis_aurore(d.lot("TapisLogis"),4.15,H,-3.04,1.25,2.75)
    for y,ceil,poses in ((0,H-.27,((-5.1,-3.20,1.45),(0,-3.21,1.57),(5.1,-3.16,1.45),(-3.43,-6.0,1.3),(3.43,-6.0,1.3),(0,-6.25,1.12))), (H,H+U-.25,((-3.21,-4.9,1.6),(-1.62,-3.23,1.44),(-1.7,-6.14,1.31),(3.7,-3.5,1.12),(5.3,-6.1,1.24)))):
        for x,z,e in poses:suspension(d,x,z,ceil-.60,ceil+(.098 if y else 0.),taille=.43,teinte="f8dfaa" if y else "e9eddf",niveau=e,rayon=5.0)
    d.vue("entree",(0,1.67,-1.50),(-3.70,1.45,-3.40),68)
    d.vue("vases",(-5.00,1.67,-3.15),(-6.48,1.45,-3.15),62)
    d.vue("lanternes",(5.00,1.67,-3.18),(6.48,1.43,-3.18),62)
    d.vue("prismes",(0,1.67,-1.81),(0,1.22,-3.22),64)
    d.vue("rosace",(-3.43,1.67,-5.01),(-3.43,1.66,-6.32),62)
    d.vue("vitrail",(3.43,1.67,-5.04),(3.43,1.66,-6.35),62)
    d.vue("contrechamp",(0,1.67,-5.38),(0,1.2,-2.6),70)
    d.vue("foyer",(-5.09,H+1.67,-3.77),(-5.09,H+1.40,-5.18),65,1)
    d.vue("nuancier",(-1.60,H+1.67,-2.14),(-1.60,H+1.1,-3.28),63,1)
    d.vue("reserve",(-5.02,H+1.67,-2.34),(-6.49,H+1.43,-2.34),62,1)
    d.vue("assemblage",(-1.60,H+1.67,-5.0),(-1.60,H+1.61,-6.30),62,1)
    d.vue("logis",(3.94,H+1.67,-3.04),(5.42,H+.72,-3.04),63,1)
    d.vue("finitions",(5.02,H+1.67,-6.27),(6.44,H+1.46,-6.27),62,1)
    d.plan["vues"]["montee"][0]=-4.37-.936;d.plan["vues"]["descente"][0]=4.37+.966
    d.plan["parcours"]=[[0,-1.81],[-3.4,-1.81],[-5,-1.81],[-5,-3.15],[-5,-4.55],[-3.43,-5.01],[-5,-5.01],[-5,-6.37],[-5.306,-7.2],[-5.306,-8.92],[-4.37,-8.92],[4.37,-8.92,H],[5.336,-8.92,H],[5.336,-7.55,H],[5.02,-6.27,H],[4.02,-5.2,H],[3.94,-3.04,H],[3.94,-2.10,H],[-1.60,-2.14,H],[-5.02,-2.34,H],[-5.09,-3.77,H],[-3.52,-3.77,H],[-3.52,-5.0,H],[-1.60,-5.0,H],[.03,-5.0,H],[2.14,-4.75,H],[4.02,-5.2,H],[5.336,-7.55,H],[5.336,-8.92,H],[4.37,-8.92,H],[-4.37,-8.92],[-5.306,-8.92],[-5.306,-7.2],[-5,-5.01],[-2.2,-5.01],[0,-5.01],[3.43,-5.04],[5,-5.04],[5,-6.37],[5,-4.58],[5,-3.18],[5,-1.81],[3.4,-1.81],[0,-1.43]]
    return d
def main():
    sortie=Path(sys.argv[sys.argv.index("--")+1])
    mats=preparer();piece=construire();ident=piece.plan["id"]
    try:piece.plan["id"]=1099;piece.verifier()
    finally:piece.plan["id"]=ident
    from tremies import verifier as degagement
    objets=[o.finir(mats) for o in piece.lots.values()]
    exemplaires(objets,piece.plan)
    print("Sondes de volée",degagement(piece.plan["volees"]),flush=True)
    SCENES[SCENE]="interieurs_001"
    livrer(SCENE,"interieurs_001",{CLE:objets},(0,5.1,7.0),13.1,masques=("Appuis",))
    verifier_surfaces(sortie/"jeu/art/interieurs_001"/(CLE+".glb"))
    fragment=sortie/"jeu/monde/interieurs_001_additions"/(CLE+".json");fragment.parent.mkdir(parents=True,exist_ok=True)
    fragment.write_text(json.dumps(piece.plan,ensure_ascii=False,allow_nan=False,indent=2)+"\n","utf-8",newline="\n")
    print(CLE,len(objets),"maillages",sum(len(o.faces) for o in piece.lots.values()),"faces",flush=True)
if __name__=="__main__":main()
