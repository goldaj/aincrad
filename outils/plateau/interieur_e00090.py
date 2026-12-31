"""E00090 : papeterie artisanale et logis, invention non canonique."""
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
CLE="e00090";SCENE="E00090";ID=100090
H=4.006396105;U=3.254085110;B=6.76;F=-8.43;R=-.19
SEUIL=(2193.456201019,1241.329841309);DEHORS=(.522498553,-.852640171)
OAK="846b50";MAPLE="c2a67b";DARK="5a534a";MOSS="81946f";JADE="5c817b";IVORY="e6ddc8";SEPIA="c0aa8c";INDIGO="586a82";CLAY="a7745c";GOLD="c3a36a";FIBRE="c7c2a2"
PAPERS=(IVORY,SEPIA,"d7ccb2","e1d1b3","bfcab4")
def feuilles(m,w=.49,d=.35,n=6,k=0):
    for j in range(n):
        shift=.010*cos(j*2.7);shiftz=.007*sin(j*2.3)
        m.taille_douce((shift,.010+j*.013,shiftz),(w,.012,d),PAPERS[(j+k)%5],ÉTOFFE,coupe=.004)
    # Motifs marbrés originaux : courbes et bandes discrètes calculées, sans texte.
    yy=.017+n*.013
    for i in range(5):
        z=(i-2)*d*.15
        pts=[(-w*.44+j*w*.88/12,yy,z+d*.05*sin(j*.80+i*.8+k)) for j in range(13)]
        m.courbe(pts,.007,(JADE,INDIGO,CLAY,GOLD,MOSS)[(i+k)%5],ÉTOFFE,5)
    # marques de fabrication abstraites sur feuilles vierges, pas de texte.
    for j in range(3):m.bloc((w*.32,.015+n*.013,d*.28+j*.025),(.075,.004,.014),JADE,ÉTOFFE)
def cadre_tamis(m,w=.72,d=.54):
    # Cadre de séchage de papier décoré, motifs non figuratifs.
    for s in (-1,1):
        m.taille_douce((s*(w*.5-.035),.06,0),(.07,.12,d),OAK,BOIS,coupe=.012)
        m.taille_douce((0,.06,s*(d*.5-.035)),(w-.14,.12,.07),MAPLE,BOIS,coupe=.012)
    m.bloc((0,.067,0),(w-.12,.022,d-.12),IVORY,ÉTOFFE)
    for i in range(5):
        z=(i-2)*d*.12
        m.courbe([(-w*.35+j*w*.70/12,.084,z+d*.045*sin(j*.8+i)) for j in range(13)],.009,(JADE,INDIGO,GOLD,CLAY,MOSS)[i],ÉTOFFE,6)
    for x in (-w*.5,w*.5):
        m.courbe([(x,.10,-.13),(x+(-1 if x<0 else 1)*.07,.10,0),(x,.10,.13)],.024,DARK,BOIS,7)
def rayon_feuilles(m):
    # Rayonnage de feuilles en vente, formats irréguliers et paquets ficelés.
    for x in (-1.20,1.20):
        m.taille_douce((x,1.36,0),(.16,2.72,.72),OAK,BOIS,coupe=.030)
        m.taille_douce((x,.13,0),(.25,.23,.79),DARK,BOIS,coupe=.029)
    m.bloc((0,1.36,-.33),(2.32,2.63,.07),JADE,BOIS)
    for row,y in enumerate((.17,.77,1.36,1.95,2.68)):
        m.taille_douce((0,y,0),(2.56,.12,.79),MAPLE,BOIS,coupe=.036)
        if row<4:
            for i,x in enumerate((-.78,0,.78)):
                w=.53+.04*((i+row)%3);d=.40+.06*(i%2);n=4+(i+row)%5
                with m.repere(x,y+.07,0,.05*(i-1)):feuilles(m,w,d,n,i+row)
                if (i+row)%3==0:
                    m.courbe([(x-w*.5,y+.08,0),(x-w*.5,y+.08+n*.014,0),(x+w*.5,y+.08+n*.014,0),(x+w*.5,y+.08,0)],.008,OAK,ÉTOFFE,6)
    for j in range(7):m.disque((j-3)*.33,2.66,.42,.035,GOLD,LAITON,10,.018)
def comptoir_registre(m):
    for x in (-1.10,1.10):
        for z in (-.37,.37):m.poutre((x,.025,z),(x*.95,.83,z),.14,OAK,BOIS)
    m.bloc((0,.46,-.36),(2.12,.70,.11),JADE,BOIS)
    m.taille_douce((0,.85,0),(2.48,.19,1.01),MAPLE,BOIS,coupe=.045)
    for x in (-.31,.31):
        with m.repere(x,.95,.05,.12*x):feuilles(m,.53,.42,5,int(x>0))
    m.fut((-.91,.95,-.20),(-.91,1.09,-.20),.065,.047,DARK,ÉMAIL,16)
    m.poutre((-.91,1.10,-.20),(-.74,1.34,.04),.011,OAK,BOIS)
    m.taille_douce((.82,.972,.17),(.48,.04,.30),SEPIA,ÉTOFFE,coupe=.012)
    for j in range(4):m.bloc((.82,1.00,(j-1.5)*.045+.17),(.36,.006,.010),INDIGO,BOIS)
def cuve_tamis(m):
    # Bac creux décoratif à tamis posé sur deux traverses.
    for x in (-.68,.68):
        for z in (-.50,.50):m.taille_douce((x,.32,z),(.15,.64,.15),OAK,BOIS,coupe=.032)
    m.bloc((0,.65,0),(1.60,.14,1.25),OAK,BOIS)
    for x in (-.75,.75):m.taille_douce((x,.91,0),(.14,.43,1.25),MAPLE,BOIS,coupe=.028)
    for z in (-.56,.56):m.taille_douce((0,.91,z),(1.57,.43,.14),MAPLE,BOIS,coupe=.028)
    m.bloc((0,.90,0),(1.35,.034,1.03),JADE,VITRE)
    for i in range(7):
        z=(i-3)*.116
        m.courbe([(-.61+j*1.22/16,.923,z+.045*sin(j*.7+i)) for j in range(17)],.021,(INDIGO,IVORY,CLAY,GOLD,MOSS)[i%5],VITRE,6)
    for i in range(8):
        a=i*tau/8;cercle(m,(.40*cos(a),.925,.28*sin(a)),(1,0,0),(0,0,1),.065,.011,IVORY,VITRE,12)
    with m.repere(-.27,1.14,0,.12):cadre_tamis(m,.76,.58)
    m.poutre((.67,.83,.44),(.67,1.16,.44),.06,GOLD,LAITON)
def boite_decoree(m,w=.36,d=.26,h=.18,k=0):
    m.taille_douce((0,h*.46,0),(w,h*.92,d),PAPERS[k%5],BOIS,coupe=.018)
    m.taille_douce((0,h*.96,0),(w*1.04,.046,d*1.04),JADE if k%2 else INDIGO,BOIS,coupe=.017)
    for i in range(3):
        zz=(i-1)*d*.24
        m.courbe([(-w*.44+j*w*.88/8,h+0.026,zz+.022*sin(j*1.1+k)) for j in range(9)],.008,GOLD if k%2 else IVORY,ÉTOFFE,5)
    m.bloc((0,h*.53,d*.51),(w*.24,.065,.016),GOLD,BOIS)
def assembleur_boites(m):
    # Établi de cartonnage : formes décoratives et boîtes finies, pas une presse.
    for x in (-.68,.68):
        for z in (-.44,.44):m.poutre((x,.025,z),(x,.81,z),.14,OAK,BOIS)
    m.taille_douce((0,.85,0),(1.68,.18,1.19),MAPLE,BOIS,coupe=.045)
    m.bloc((0,.40,0),(1.47,.10,.88),OAK,BOIS)
    for i,x in enumerate((-.48,.02,.51)):
        with m.repere(x,.95,-.10,.09*i):boite_decoree(m,.40,.34,.20,i)
    m.taille_douce((-.45,.952,.37),(.64,.035,.28),IVORY,ÉTOFFE,coupe=.021)
    for j in range(5):m.bloc((-.65+j*.10,.975,.37),(.065,.008,.18),CLAY if j%2 else JADE,ÉTOFFE)
    with m.repere(.47,.95,.32):cadre_tamis(m,.50,.31)
    for i,x in enumerate((-.43,0,.43)):
        with m.repere(x,.46,0,.08*i):boite_decoree(m,.40,.42,.25,i+1)
def portique_sechage(m):
    for x in (-1.35,1.35):
        m.taille_douce((x,1.23,0),(.15,2.46,.16),OAK,BOIS,coupe=.026)
        m.poutre((x,.08,-.42),(x,.08,.42),.095,OAK,BOIS)
        m.poutre((x,.12,-.37),(x,.87,0),.058,MAPLE,BOIS)
    for y in (1.14,2.36):m.poutre((-1.35,y,0),(1.35,y,0),.052,MAPLE,BOIS)
    for row,y in enumerate((1.14,2.36)):
        for i in range(4):
            x=(i-1.5)*.58;w=.46+.04*(i%2);h=.68+.10*((i+row)%3)
            for k in range(6):
                a=x-w/2+k*w/6;b=a+w/6;za=.027*sin(k*pi/2);zb=.027*sin((k+1)*pi/2)
                m.face([(a,y,0),(b,y,0),(b,y-h,zb),(a,y-h,za)],PAPERS[(row+i)%5],ÉTOFFE)
                m.face([(a,y-h+.05,za+.004),(b,y-h+.05,zb+.004),(b,y-h+.065,zb+.004),(a,y-h+.065,za+.004)],SEPIA,ÉTOFFE)
                for q in range(3):
                    yy=y-h*(.24+.21*q)+.028*sin(k*1.1+q)
                    yb=y-h*(.24+.21*q)+.028*sin((k+1)*1.1+q)
                    m.face([(a,yy,za+.005),(b,yb,zb+.005),(b,yb+.021,zb+.005),(a,yy+.021,za+.005)],(JADE,CLAY,INDIGO)[(q+i)%3],ÉTOFFE)
            for s in (-1,1):m.taille_douce((x+s*w*.33,y,.016),(.047,.105,.05),OAK,BOIS,coupe=.009)
def stock_tamis(m):
    # Réserve de formes plates et rouleaux, non clone du rayon vente.
    for x in (-1.23,1.23):m.taille_douce((x,1.24,0),(.15,2.48,.71),OAK,BOIS,coupe=.025)
    m.bloc((0,1.25,-.33),(2.38,2.40,.07),JADE,BOIS)
    for y in (.16,.86,1.63,2.44):m.taille_douce((0,y,0),(2.61,.12,.79),MAPLE,BOIS,coupe=.027)
    for i,x in enumerate((-.78,0,.78)):
        m.taille_douce((x,.42,0),(.67,.37,.60),DARK,BOIS,coupe=.026)
        m.disque(x,.42,.312,.035,GOLD,LAITON,10,.017)
        for j in range(3):
            with m.repere(x,.93+j*.13,0):cadre_tamis(m,.63,.53)
        for j in range(3):
            xx=x+(j-1)*.19
            m.fut((xx,1.70,0),(xx,2.25,0),.082,.082,PAPERS[(i+j)%5],ÉTOFFE,14)
            cercle(m,(xx,2.18,0),(1,0,0),(0,0,1),.082,.012,JADE,ÉTOFFE,14)
def table_finition(m):
    for x in (-1.10,1.10):
        for z in (-.39,.39):m.poutre((x,.025,z),(x,.77,z),.13,OAK,BOIS)
    m.taille_douce((0,.82,0),(2.55,.18,1.10),MAPLE,BOIS,coupe=.045)
    m.bloc((0,.40,0),(2.30,.11,.84),OAK,BOIS)
    for i,x in enumerate((-.75,-.08,.74)):
        with m.repere(x,.92,.05,.04*(i-1)):boite_decoree(m,.58,.52,.24,i)
    m.poutre((-.62,.99,-.43),(.52,.99,-.43),.039,JADE,BOIS)
    for i in range(5):m.bloc((-.42+i*.18,1.01,-.43),(.018,.009,.040),IVORY,BOIS)
    for i in range(3):
        with m.repere((i-1)*.68,.46,0,.1*i):feuilles(m,.55,.44,8,i+1)
def panneau_formes(m):
    m.taille_douce((0,1.22,0),(2.57,1.72,.12),OAK,BOIS,coupe=.037)
    m.bloc((0,1.22,.072),(2.36,1.52,.04),MAPLE,BOIS)
    for i in range(3):
        x=(i-1)*.72;m.taille_douce((x,1.43,.102),(.63,.80,.024),PAPERS[i],ÉTOFFE,coupe=.015)
        for j in range(4):m.bloc((x,1.16+j*.07,.117),(.40,.010,.008),INDIGO,BOIS)
        m.bloc((x,1.76,.12),(.23,.075,.011),JADE,BOIS)
    for i in range(5):m.taille_douce(((i-2)*.40,.60,.106),(.31,.18,.029),PAPERS[i],ÉTOFFE,coupe=.011)
def lit_papetier(m):
    for x in (-.62,.62):
        for z in (-1.0,1.0):m.taille_douce((x,.39,z),(.14,.78,.14),OAK,BOIS,coupe=.027)
    m.taille_douce((0,.35,0),(1.43,.20,2.18),OAK,BOIS,coupe=.039)
    m.taille_douce((0,.54,0),(1.40,.21,2.12),IVORY,ÉTOFFE,coupe=.060)
    m.taille_douce((0,.70,.24),(1.41,.16,1.50),JADE,ÉTOFFE,coupe=.061)
    for j in range(6):m.bloc((0,.787,-.35+j*.25),(1.28,.012,.035),IVORY,ÉTOFFE)
    for x in (-.31,.31):m.taille_douce((x,.70,-.60),(.52,.18,.42),IVORY,ÉTOFFE,coupe=.061)
    m.taille_douce((0,.98,-1.03),(1.34,.66,.13),OAK,BOIS,coupe=.041)
    for i in range(4):m.taille_douce(((i-1.5)*.25,.99,-.96),(.16,.42,.024),MAPLE,BOIS,coupe=.021)
def chevet(m):
    for x in (-.29,.29):
        for z in (-.23,.23):m.poutre((x,.025,z),(x,.55,z),.082,OAK,BOIS)
    m.taille_douce((0,.49,0),(.79,.24,.55),MAPLE,BOIS,coupe=.030)
    m.taille_douce((0,.65,0),(.84,.12,.60),OAK,BOIS,coupe=.039)
    m.disque(0,.49,.292,.035,GOLD,LAITON,12,.020)
    m.fut((-.17,.72,0),(-.17,.79,0),.12,.13,JADE,ÉMAIL,16)
    m.poutre((-.17,.79,0),(-.17,1.06,0),.038,GOLD,LAITON)
    m.fut((-.17,1.06,0),(-.17,1.30,0),.16,.11,IVORY,ÉTOFFE,18)
    m.taille_douce((.18,.75,.03),(.28,.055,.22),INDIGO,BOIS,coupe=.016)
def coffre_linge(m):
    m.taille_douce((0,.32,0),(1.24,.63,.70),OAK,BOIS,coupe=.036)
    m.taille_douce((0,.67,0),(1.30,.10,.75),MAPLE,BOIS,coupe=.035)
    for x in (-.43,.43):m.bloc((x,.34,.362),(.068,.58,.025),DARK,FER)
    for j in range(3):m.taille_douce((-.06,.75+j*.061,0),(.70,.058,.43),IVORY if j%2 else MOSS,ÉTOFFE,coupe=.022)
def table_pause(m):
    for x in (-.44,.44):
        for z in (-.30,.30):m.poutre((x,.025,z),(x,.71,z),.10,OAK,BOIS)
    m.taille_douce((0,.76,0),(1.15,.16,.85),MAPLE,BOIS,coupe=.047)
    m.taille_douce((0,.85,0),(.70,.026,.79),MOSS,ÉTOFFE,coupe=.021)
    for x in (-.28,.28):
        m.fut((x,.865,0),(x,.895,0),.12,.14,IVORY,ÉMAIL,16)
        m.fut((x,.895,0),(x,1.0,0),.057,.069,JADE,ÉMAIL,14)
def siege(m):
    for x in (-.26,.26):
        for z in (-.25,.25):m.poutre((x,.024,z),(x,.43,z),.083,OAK,BOIS)
    m.taille_douce((0,.48,0),(.70,.15,.68),MOSS,ÉTOFFE,coupe=.052)
    for i in range(3):m.bloc(((i-1)*.18,.559,0),(.038,.013,.51),IVORY,ÉTOFFE)
def tapis(m,x,y,z,w,l,col):
    m.taille_douce((x,y+.015,z),(w,.029,l),col,ÉTOFFE,coupe=.024)
    for i in range(5):
        zz=z+(i-2)*l*.18;m.bloc((x,y+.034,zz),(w*.91,.012,.055),IVORY,ÉTOFFE)
def vitrage(m,w,h,typ,ton,ep):
    croisee(m,w,h,"vue",ton,ep)
    m.bloc((0,h*.25,-.049),(w,h*.50,.019),"c5d0be",VITRE)
    m.bloc((0,-h*.25,-.049),(w,h*.50,.019),"b5c3b0",VITRE)
class BaiePapier(Baie):
    def poser(self,d,origine,a,ep):
        if self.type!="depoli":return super().poser(d,origine,a,ep)
        d.serie("Croisee"+self.modele,point(origine,a,self.u,self.y,0),a,vitrage,self.w,self.h,self.type,self.couleur,ep)
def construire():
    d=Interieur(ID,"Atelier des papiers marbrés","Porte des papiers décorés",SEUIL,DEHORS,ambiance="boutique",recul=1.44)
    d.plan.update(superpose=True,court="Papiers décorés",largeur_entree=1.15,largeur_sortie=1.15,portee=2.69,accueil=1.26,eclairage={"fond":"bec8af","ambiant":"d8d1b3","energie":.29,"brume":"b8c5bd","densite":.002,"lueur":.32})
    for niveau,y,ht,col,lambris in ((0,0,H-.22,"cbd3bc",.86),(1,H,U-.19,"e3d6b9",.76)):
        sx=1.980011167/2.26;sz=9.171862002/10.24;fy=H/3.829
        def baies(j,n,w,e):
            res=[]
            for i in range(n):
                u=-(i+.5-n/2)*w/n
                if j==0 and niveau==0 and i==n//2:
                    res.append(huis(0,1.980011167,2.869035811,ferme=True,couleur=JADE,modele="PortePapier"));continue
                typ="clos" if (i+4*4+j*5+niveau*3)%11==3 else "depoli"
                res.append(BaiePapier(u,min(1.37*e,w/n*.426),(1.548 if niveau else 1.937)*fy,(1.376 if niveau else 1.481)*fy,typ,f"Papier{niveau}{int(j%2)}"+typ.title(),JADE))
            return res
        mur(d,0,R,2*B,ht,y=y,a=pi,baies=baies(0,5,14.578489299,sx),ton=col,lambris=lambris,bois=OAK)
        mur(d,0,F,2*B,ht,y=y,baies=baies(2,4,14.578489299,sx),ton=col,lambris=lambris,bois=OAK)
        for s,j in ((-1,3),(1,1)):mur(d,s*B,(F+R)/2,R-F,ht,y=y,a=s*pi/2,baies=baies(j,2,9.171862002,sz),ton=col,lambris=lambris,bois=OAK)
    sol(d,-B,B,F,R,mat=GRÈS,teintes=("a6b0a7","b2b6ab","9aaca3","b4b8a8"),module=(.76,.68),joindre=.011)
    adr=SimpleNamespace(emprise=(B,F,R),front=SimpleNamespace(rez=H),etage=U,nom=d.plan["nom"])
    galerie(d,adr,(-3.90,3.90,-6.91,1.56),teinte=OAK,lames=("b2a488","bcaf92","a59477","bda58b"))
    def meuble(n,xyz,a,f,dim,station):
        d.serie(n,xyz,a,f);x,y,z=xyz;w,ht,l=dim
        if abs(abs(a)-pi/2)<.01:w,l=l,w
        d.bloc((x,y+ht*.5,z),(w,ht,l));d.repere(station[0],station[1],station[2],y)
    meuble("RayonFeuilles",(-5.55,0,-2.61),-pi/2,rayon_feuilles,(2.60,2.75,.83),("Feuilles",-4.10,-2.61))
    meuble("ComptoirRegistre",(0,0,-2.84),0,comptoir_registre,(2.52,1.36,1.06),("Commande",0,-1.70))
    meuble("BassinMarbrure",(-5.28,0,-4.62),0,cuve_tamis,(1.66,1.28,1.31),("Marbrures",-3.88,-4.62))
    meuble("AssembleurBoites",(4.93,0,-2.84),0,assembleur_boites,(1.76,1.30,1.25),("Boîtes",3.55,-2.84))
    meuble("PortiqueSechage",(5.18,0,-5.18),pi/2,portique_sechage,(2.86,2.48,.92),("Séchage",3.79,-5.18))
    d.serie("PanneauFormes",(.32,.08,-5.90),0,panneau_formes)
    m=d.lot("TapisVente");tapis(m,0,0,-2.84,3.10,2.04,JADE);tapis(m,2.48,0,-4.75,1.35,1.70,INDIGO)
    meuble("StockTamis",(-5.45,H,-3.02),-pi/2,stock_tamis,(2.65,2.50,.83),("Réserve",-4.10,-3.02))
    meuble("TableFinition",(-1.04,H,-3.17),0,table_finition,(2.61,1.15,1.14),("Finition",-1.04,-2.03))
    meuble("LitPapetier",(4.43,H,-2.92),0,lit_papetier,(1.48,1.35,2.22),("Logis",3.13,-2.92))
    meuble("Chevet",(5.69,H,-3.87),0,chevet,(.88,1.33,.64),("Chevet",5.69,-2.45))
    meuble("CoffreLinge",(-4.83,H,-1.12),0,coffre_linge,(1.34,.96,.79),("Linge",-3.65,-1.12))
    meuble("TablePause",(1.80,H,-4.94),0,table_pause,(1.19,1.04,.89),("Repas",1.80,-3.82))
    meuble("Siege",(.32,H,-4.95),0,siege,(.74,.58,.72),("Siège",.32,-5.72))
    m=d.lot("TapisHaut");tapis(m,3.25,H,-2.92,1.16,2.55,JADE);tapis(m,1.05,H,-4.94,2.74,1.62,MOSS)
    for y,ceil,poses in ((0,H-.26,((-4.90,-2.61,1.47),(0,-2.84,1.61),(-4.55,-4.62,1.42),(3.86,-2.84,1.45),(3.79,-5.18,1.42))), (H,H+U-.25,((-4.10,-3.02,1.41),(-1.04,-3.17,1.53),(4.43,-2.92,1.12),(1.80,-4.94,1.35),(-4.83,-1.12,1.13)))):
        for x,z,e in poses:suspension(d,x,z,ceil-.52,ceil,taille=.38,teinte="f0e2c4",niveau=e,rayon=4.9)
    for n,pos,target,fov,level in (("entree",(-1.4,1.67,-1.34),(-3.2,1.28,-3.18),70,0),("feuilles",(-4.10,1.67,-2.61),(-5.55,1.37,-2.61),62,0),("commande",(0,1.67,-1.70),(0,1.06,-2.84),62,0),("marbrures",(-3.88,1.67,-4.62),(-5.28,1.04,-4.62),62,0),("boites",(3.55,1.67,-2.84),(4.93,1.07,-2.84),63,0),("sechage",(3.79,1.67,-5.18),(5.18,1.60,-5.18),62,0),("formats",(.32,1.67,-4.95),(.32,1.40,-5.90),62,0),("reserve",(-4.10,H+1.67,-3.02),(-5.45,H+1.36,-3.02),61,1),("finition",(-1.04,H+1.67,-2.03),(-1.04,H+1.06,-3.17),63,1),("logis",(3.13,H+1.67,-2.92),(4.43,H+.85,-2.92),64,1),("chevet",(5.69,H+1.67,-2.45),(5.69,H+.66,-3.53),62,1),("linge",(-3.65,H+1.67,-1.12),(-4.83,H+.80,-1.12),62,1),("repas",(1.80,H+1.67,-3.82),(1.80,H+.85,-4.94),62,1)):
        d.vue(n,pos,target,fov,level)
    d.plan["vues"]["montee"][0]=-4.836;d.plan["vues"]["descente"][0]=4.866
    d.plan["parcours"]=[[0,-1.70],[-4.10,-1.70],[-4.10,-2.61],[-3.88,-4.62],[-3.70,-5.70],[-4.836,-5.70],[-4.836,-6.91],[-3.90,-6.91],[3.90,-6.91,H],[4.866,-6.91,H],[4.866,-5.72,H],[3.13,-5.72,H],[3.13,-2.92,H],[3.13,-1.64,H],[-1.04,-1.64,H],[-1.04,-2.03,H],[-1.04,-1.64,H],[-3.65,-1.64,H],[-4.10,-2.24,H],[-4.10,-3.02,H],[-4.10,-2.24,H],[-3.65,-1.64,H],[-1.04,-1.64,H],[3.13,-1.64,H],[3.13,-3.82,H],[1.80,-3.82,H],[3.13,-3.82,H],[3.13,-5.72,H],[.32,-5.72,H],[3.13,-5.72,H],[4.866,-5.72,H],[4.866,-6.91,H],[3.90,-6.91,H],[-3.90,-6.91],[-4.836,-6.91],[-4.836,-5.70],[-3.70,-5.70],[-3.88,-4.62],[-1.93,-4.62],[.32,-4.95],[3.79,-5.18],[3.45,-4.32],[3.45,-2.84],[3.55,-2.84],[3.55,-1.70],[0,-1.26]]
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
    livrer(SCENE,"interieurs_001",{CLE:objets},(0,4.7,4.9),10.8,masques=("Appuis",))
    verifier_surfaces(sortie/"jeu/art/interieurs_001"/(CLE+".glb"))
    fragment=sortie/"jeu/monde/interieurs_001_additions"/(CLE+".json");fragment.parent.mkdir(parents=True,exist_ok=True)
    fragment.write_text(json.dumps(piece.plan,ensure_ascii=False,allow_nan=False,indent=2)+"\n","utf-8",newline="\n")
    print(CLE,len(objets),"maillages",sum(len(o.faces) for o in piece.lots.values()),"faces",flush=True)
if __name__=="__main__":main()
