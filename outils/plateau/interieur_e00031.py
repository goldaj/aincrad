"""E00031 - Maison des faïences peintes, invention non canonique."""
import sys,json,os
from pathlib import Path
from math import pi,tau,sin,cos,atan2
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
if os.getenv("AINCRAD_RECETTES"):sys.path.append(os.environ["AINCRAD_RECETTES"])
import interieurs_001_blender as atelier
from interieurs_001_blender import Interieur,profil,cercle,cadre,losange,flamme
from ensembles_blender import SCENES
from charpente_logis import Baie as _Baie,mur,huis,sol,poutres,garde,escalier,suspension,place,croisee,point
from mobilier_interieur import lame,cierge,vase
from objets_logis import panier,linge
from maillage import BOIS,CHAUX,GRÈS,BLOC,FER,LAITON,ÉTOFFE,ÉMAIL,PLEIN,VITRE,melange
KEY="e00031";ID=100031;SCENE="E00031";NOM="Maison des faïences peintes"
W,D=23.998577492,10.884413941;H,H2=3.770665615,3.062619500
ANCHOR=(3275.963651733,1212.794371948);NORMAL=(-.309846826,.950786487)
X0,X1=-W/2+.24,W/2-.24;Z0,Z1=-.15,-D+.24
# Anciennes cotes de cloison et mobilier intactes ; surfaces jointives prolongées derrière biseau.
XF0,XF1=-W/2+.18,W/2-.18;ZF1=-D+.18
IVOIRE="eee4ce";COBALT="355783";BLEUCLAIR="6e92b1";TERRE="b2694b";PIN="c49c64";NOYER="775039";MIEL="cfad68";FEUILLE="778557";LIN="ded1b1";FERNOIR="44413f";PIERRE="c4b197"
PLANCHES=("bc9b71","c4ab80","b79665","c9ac85","bfa47b")
DALLES=("c2b49d","d7c6ab","cbbda3","c5af91","ceb89e")
def croisee_nue(m,w,h,typ,ton,ep):
    croisee(m,w,h,"vue",ton,ep);m.bloc((0,0,-.049),(w,h,.019),"f4d18c",VITRE)
class Baie(_Baie):
    def poser(self,d,origine,a,ep):
        if self.type!="journu":return super().poser(d,origine,a,ep)
        d.serie("Croisee"+self.modele,point(origine,a,self.u,self.y,0),a,croisee_nue,self.w,self.h,self.type,self.couleur,ep)
class Maison(Interieur):
    def verifier(self):
        assert self.plan["id"]==ID
        self.plan["id"]=1099
        try:super().verifier()
        finally:self.plan["id"]=ID

def fenetre(n,cote,i,span,nb):
    sx,sz,sy=W/16.64,D/10.24,H/3.829
    u=-span*((i+.5)/nb-.5)
    w=min(1.37,(16.64 if cote%2==0 else 10.24)/nb*.426)*(sx if cote%2==0 else sz)
    typ="clos" if (i+32+cote*5+n*3)%11==3 else "jour"
    if typ=="jour" and ((cote,n,i) in {(0,0,0),(0,0,4),(2,0,0),(2,0,3),(3,0,1),(3,0,0),(0,1,1),(0,1,3),(2,1,3),(2,1,0),(1,1,0),(1,0,1)}):
        typ="journu"
    return Baie(u,w,(1.937 if n==0 else 1.548)*sy,(1.481 if n==0 else 1.376)*sy,typ,
          f"{'Avant' if cote%2==0 else 'Pignon'}{int(n>0)}{typ.capitalize()}",
          COBALT if n==0 else TERRE)
def architecture(d):
    x=W/2-.12;a=-.10;b=-D+.12
    for n,y in enumerate((0,H)):
        ht=H if n==0 else H2
        for cote in range(4):
            span=W if cote%2==0 else D;nb=(5,2,4,2)[cote]
            baies=[fenetre(n,cote,i,span,nb) for i in range(nb) if not(cote==0 and n==0 and i==2)]
            if cote==0 and n==0:baies.append(huis(0,3.259422183,2.700225938,ferme=True,modele="Faiences",couleur=COBALT))
            ox,oz,largeur,angle=((0,a,W-.24,pi),(x,(a+b)/2,D-.43,pi/2),(0,b,W-.24,0),(-x,(a+b)/2,D-.43,-pi/2))[cote]
            mur(d,ox,oz,largeur,ht,y=y,a=angle,baies=baies,ton=IVOIRE,bois=COBALT if n==0 else TERRE,lambris=.86 if n==0 else .70,ep=.19)
    sol(d,XF0,-3.6,ZF1,Z0,teintes=DALLES,mat=GRÈS,module=(.60,.55))
    sol(d,-3.6,3.7,ZF1,Z0,teintes=PLANCHES)
    sol(d,3.7,XF1,ZF1,Z0,teintes=("b49b77","c4ae8a","bb9e7a","c7b698"))
    mid=(Z1+Z0)/2;dl=Z0-Z1
    # Une cloison pleine à droite seulement ; pièce maîtresse à l'ouest en volume ouvert.
    mur(d,3.7,mid,dl,H-.29,a=pi/2,cloison=True,ep=.18,bois=COBALT,lambris=.77,
        baies=[huis(2.07,1.96,2.45,modele="Repas"),huis(-2.10,1.85,2.43,modele="Cuisine")])
    # Deux piliers et poutres assurent le seuil visuel du coin peinture.
    m=d.lot("PiliersPeintsColombage","Architecture")
    for z in (-1.25,-5.65):
        m.taille_douce((-3.75,H*.46,z),(.39,H*.92,.40),PIN,BOIS,coupe=.048)
        m.taille_douce((-3.75,.18,z),(.53,.36,.53),TERRE,BOIS,coupe=.026)
        m.taille_douce((-3.75,H-.27,z),(.58,.27,.54),COBALT,BOIS,coupe=.018)
        d.bloc((-3.75,H*.45,z),(.42,H*.90,.42))
    m.bloc((-3.75,H-.46,-3.45),(.38,.31,4.92),NOYER,BOIS)
    pied=2.20;sommet=-7.20;z=-8.66;e=.93
    sol(d,XF0,XF1,z+e,Z0,y=H,teintes=PLANCHES)
    sol(d,XF0,sommet,z-e,z+e,y=H,teintes=PLANCHES);sol(d,pied,XF1,z-e,z+e,y=H,teintes=PLANCHES)
    sol(d,XF0,XF1,ZF1,z-e,y=H,teintes=PLANCHES)
    escalier(d,pied,sommet,z,1.65,H,n=20,ouvert=False,retour=None,couleur=COBALT)
    m=d.lot("BalustresFaiencesEtBois","Charpente")
    for bord in (z-e,z+e):
        with m.repere((pied+sommet)/2,H,bord):garde(m,pied-sommet,haut=1.02,barre=COBALT,ornes=False)
        d.bloc(((pied+sommet)/2,H+.51,bord),(pied-sommet,1.02,.09),plan=False)
    with m.repere(pied,H,z,pi/2):garde(m,2*e-.22,haut=1.02,barre=COBALT,ornes=False)
    d.bloc((pied,H+.51,z),(.11,1.02,2*e),plan=False)
    poutres(d,XF0,XF1,z+e+.16,Z0,H-.31,fermer=False,ton=NOYER,portee=1.94,aisseliers=True)
    poutres(d,XF0,XF1,ZF1,Z0,H+H2-.18,fermer=True,ton=NOYER,portee=1.80,aisseliers=False)
    # Chambre ouest et salon privé est, le grand palier reste aéré.
    mur(d,-3.7,-3.88,7.46,H2-.175,y=H,a=pi/2,cloison=True,ep=.18,bois=TERRE,lambris=.69,
        baies=[huis(.61,1.75,2.31,modele="Chambre"),huis(-2.57,1.70,2.31,modele="Linge")])
    mur(d,3.8,-2.61,4.86,H2-.175,y=H,a=pi/2,cloison=True,ep=.18,bois=TERRE,lambris=.69,
        baies=[huis(-.32,1.70,2.31,modele="Intimite")])

def fleur_plane(m,x,y,z,r,ton,variant):
    # Motif décoratif original dessiné en relief mince, non issu d'une peinture existante.
    for j in range(5+variant):
        a=j*tau/(5+variant)
        pts=[(x,y,z),(x+r*.62*cos(a-.39),y+r*.62*sin(a-.39),z+.001),
             (x+r*cos(a),y+r*sin(a),z+.003),(x+r*.62*cos(a+.39),y+r*.62*sin(a+.39),z+.001)]
        m.face(pts,ton,ÉMAIL)
    m.boule((x,y,z+.004),(r*.22,r*.22,.009),MIEL,ÉMAIL,10,5)
def plat_pendu(m,r,ton,variant):
    # Disque émaillé galbé et pied annulaire au dos, fleur et frise peints en relief.
    # Axe Y vertical local, face vers +Z.
    m.disque(0,0,0,r,IVOIRE,ÉMAIL,28,.060)
    cercle(m,(0,0,.033),(1,0,0),(0,1,0),r*.92,.014,ton,ÉMAIL,28)
    cercle(m,(0,0,.041),(1,0,0),(0,1,0),r*.65,.011,ton,ÉMAIL,28)
    fleur_plane(m,0,0,.049,r*.36,ton,variant)
    for j in range(7):
        a=j*tau/7
        fleur_plane(m,r*.77*cos(a),r*.77*sin(a),.044,r*.09,ton,0)
    # Pied de suspension masqué, deux petits montants.
    m.bloc((0,0,-.04),(.22,.10,.045),NOYER,BOIS)
def vase_peint(m,ton,forme):
    r=.15+.025*forme;h=.34+.055*forme
    profil(m,0,0,0,[(0,r*.58),(.04,r*.75),(h*.42,r),(h*.69,r*.74),(h*.86,r*.38),(h*.97,r*.45),(h,r*.50)],IVOIRE,ÉMAIL,18)
    # Motif le long d'une bande à la surface du galbe.
    for j in range(8):
        a=j*tau/8;r0=r*.91
        x=r0*cos(a);z=r0*sin(a)
        # petits pétales en géométrie colorée le long du contour, sans traverser la terre.
        m.boule((x,h*.47,z),(.020,.025,.020),ton,ÉMAIL,9,5)
        for k in (-1,1):
            aa=a+k*.11
            m.boule((r0*cos(aa),h*.52,r0*sin(aa)),(.013,.015,.013),ton,ÉMAIL,8,4)
    for y,rr in ((h*.12,r*.83),(h*.89,r*.44)):
        pts=[(rr*cos(i*tau/24),y,rr*sin(i*tau/24)) for i in range(25)]
        m.courbe(pts,.008,ton,ÉMAIL,5,cap=False)
def poterie_bol(m,ton,forme):
    r=.13+.028*forme
    profil(m,0,0,0,[(0,r*.56),(.035,r*.7),(.078,r),(.092,r*.96),(.102,r*.80)],IVOIRE,ÉMAIL,20)
    pts=[(r*.89*cos(i*tau/24),.093,r*.89*sin(i*tau/24)) for i in range(25)]
    m.courbe(pts,.010,ton,ÉMAIL,5,cap=False)
    for j in range(6):
        a=j*tau/6
        m.boule((r*.68*cos(a),.106,r*.68*sin(a)),(.018,.008,.018),ton,ÉMAIL,8,4)

def vaisselier(d,x,z,y,a,ton):
    m=d.lot("VitrineFamilialeAjoursBleus","Mobilier")
    with place(d,m,x,z,y,3.10,.81,2.50,a):
        m.taille_douce((0,.28,0),(3.10,.54,.79),NOYER,BOIS,coupe=.044)
        m.bloc((0,1.46,-.36),(2.93,1.89,.075),PIN,BOIS)
        for s in (-1,1):
            for zz in (-.34,.34):
                m.taille_douce((s*1.44,1.47,zz),(.15,1.96,.14),COBALT,BOIS,coupe=.021)
        for h in (.56,1.22,1.85,2.41):
            m.taille_douce((0,h,0),(3.09,.11,.80),PIN,BOIS,coupe=.021)
            m.bloc((0,h,.40),(3.0,.034,.029),COBALT,BOIS)
        for j in range(4):
            u=(j-1.5)*.69
            m.taille_douce((u,.26,.407),(.65,.39,.052),ton,BOIS,coupe=.02)
            cercle(m,(u,.26,.445),(1,0,0),(0,1,0),.043,.010,MIEL,LAITON,12)
        for s in (-1,1):
            cadre(m,s*1.32,1.52,.40,.37,1.76,.054,COBALT,profondeur=.033)
    def world(u,v,w):return (x+u*cos(a)-w*sin(a),y+v,z+u*sin(a)+w*cos(a))
    for j in range(5):
        u=(j-2)*.55
        d.serie("VasePeint"+ton+str(j%2),world(u,.621,-.03),a+.38*j,vase_peint,ton,j%2)
        d.serie("VasePeint"+TERRE+str((j+1)%2),world(u,1.281,-.03),a+.22*j,vase_peint,TERRE,(j+1)%2)
        d.serie("BolPeint"+ton+str(j%2),world(u,1.912,.07),a+.1*j,poterie_bol,ton,j%2)
def tableau_faience(d,x,y,z,a,w,h,ton,theme):
    m=d.lot("PanneauxFaiencesPeintes","Décors")
    with m.repere(x,y,z,a):
        cadre(m,0,0,0,w,h,.063,NOYER,profondeur=.065)
        m.bloc((0,0,.036),(w-.15,h-.15,.025),IVOIRE,ÉMAIL)
        if theme==0:
            for j in range(3):
                u=(j-1)*w*.26;v=(j%2-.5)*h*.13
                m.courbe([(u,-h*.31,.052),(u-.045,-.02,.052),(u,v,.054)],.011,FEUILLE,ÉMAIL,6)
                fleur_plane(m,u,v,.056,h*.13,ton,j%2)
        elif theme==1:
            for j in range(7):
                a=j*tau/7;u=w*.28*cos(a);v=h*.24*sin(a)
                fleur_plane(m,u,v,.056,h*.088,ton,j%2)
            fleur_plane(m,0,0,.057,h*.18,TERRE,1)
        else:
            # silhouette de colline et soleil inventé, sans source ou lieu attesté.
            pts=[(-w*.39+j*w*.078,-h*.17+h*.12*sin(j*.7),.051) for j in range(11)]
            m.courbe(pts,.016,ton,ÉMAIL,6)
            m.courbe([(u,v+.061,.054) for u,v,_ in pts],.010,FEUILLE,ÉMAIL,5)
            m.disque(w*.18,h*.19,.053,h*.095,MIEL,ÉMAIL,18,.006)
def assiette_mur(d,x,y,z,a,r,ton,theme):
    # Tailles discrètes, montants fixés devant mur (pas de fenêtre).
    d.serie("PlatPend"+ton+str(theme)+str(int(r*100)),(x,y,z),a,plat_pendu,r,ton,theme)
def table_peinture(d):
    m=d.lot("TablePeinturePlateauxFaience","Mobilier")
    with place(d,m,-7.42,-3.15,0,3.71,1.48,.98,0):
        for s in (-1,1):
            for k in (-1,1):
                m.taille_douce((s*1.56,.425,k*.53),(.22,.84,.19),NOYER,BOIS,coupe=.037)
        m.bloc((0,.28,0),(3.45,.12,1.20),NOYER,BOIS)
        m.taille_douce((0,.89,0),(3.70,.17,1.47),PIN,BOIS,coupe=.031,k=2)
        m.bloc((-.65,.985,0),(1.27,.028,.75),LIN,ÉTOFFE)
        for i in range(3):
            with m.repere(-1.35+i*.41,1.007,-.06):poterie_bol(m,COBALT if i%2 else TERRE,i%2)
        # Petite palette et pinceaux de forme originale.
        m.boule((.68,1.008,-.15),(.39,.036,.25),PIN,BOIS,19,7)
        for i,t in enumerate((COBALT,TERRE,MIEL,FEUILLE)):
            m.boule((.50+i*.10,1.048,-.13+.05*sin(i)),(.045,.018,.048),t,ÉMAIL,10,5)
        for i in range(3):
            u=.57+i*.23
            m.poutre((u,.998,.36),(u-.15,.998,.10),.014,NOYER,BOIS)
            m.fut((u-.15,.998,.10),(u-.20,.998,.03),.023,.008,LIN,ÉTOFFE,8)
        m.bloc((1.37,.99,-.29),(.41,.052,.55),COBALT,BOIS)
        m.bloc((1.37,1.021,-.29),(.36,.014,.49),IVOIRE,ÉTOFFE)
        with m.repere(-.65,.346,0):panier(m,.30,.31,anse=True,charge="pommes",teinte="be955e")
    m=d.lot("TabouretPeintureFleur","Mobilier")
    with place(d,m,-7.42,-4.75,0,.67,.67,.63,0):
        for i in range(4):
            a=i*tau/4+.48
            m.poutre((.25*cos(a),.02,.25*sin(a)),(.22*cos(a),.48,.22*sin(a)),.067,NOYER,BOIS)
        profil(m,0,.48,0,[(0,.25),(.068,.31),(.10,.29)],COBALT,BOIS,15)
        for j in range(5):
            a=j*tau/5
            m.boule((.15*cos(a),.593,.15*sin(a)),(.071,.014,.071),IVOIRE,ÉMAIL,10,5)
def coffre(d,x,z,y,a,ton):
    m=d.lot("CoffreFaienceBoutons","Mobilier")
    with place(d,m,x,z,y,1.72,.66,.82,a):
        m.taille_douce((0,.34,0),(1.69,.67,.64),PIN,BOIS,coupe=.041)
        m.taille_douce((0,.708,0),(1.75,.15,.68),NOYER,BOIS,coupe=.025)
        for s in (-1,1):
            m.taille_douce((s*.39,.36,.328),(.70,.47,.055),ton,BOIS,coupe=.024)
            fleur_plane(m,s*.39,.37,.365,.13,IVOIRE,0)
            cercle(m,(s*.39,.51,.377),(1,0,0),(0,1,0),.041,.010,MIEL,LAITON,12)
def banc(d,x,z,y,a,w,ton):
    m=d.lot("BancFleurPeinte","Mobilier")
    with place(d,m,x,z,y,w,.76,1.12,a):
        for s in (-1,1):
            m.taille_douce((s*(w*.5-.16),.25,0),(.20,.49,.65),NOYER,BOIS,coupe=.027)
            m.poutre((s*(w*.5-.15),.48,-.29),(s*(w*.5-.15),1.07,-.32),.077,NOYER,BOIS)
        m.taille_douce((0,.51,0),(w,.14,.75),PIN,BOIS,coupe=.027)
        m.taille_douce((0,.87,-.33),(w-.07,.42,.09),ton,BOIS,coupe=.027)
        for j in range(5):
            u=((j+.5)/5-.5)*w*.84
            m.boule((u,.653,.03),(w*.095,.076,.31),LIN if j%2 else TERRE,ÉTOFFE,15,7)
            fleur_plane(m,u,.89,-.277,.081,IVOIRE,j%2)
def table_repas(d):
    m=d.lot("TableRepasPiedsTournes","Mobilier")
    with place(d,m,7.44,-3.0,0,4.22,1.48,.90,0):
        for s in (-1,1):
            for k in (-1,1):
                profil(m,s*1.83,.045,k*.56,[(0,.10),(.1,.13),(.23,.075),(.42,.12),(.63,.078),(.76,.12)],NOYER,BOIS,14)
        m.taille_douce((0,.81,0),(4.20,.17,1.48),PIN,BOIS,coupe=.03,k=2)
        m.bloc((0,.901,0),(3.67,.019,.40),COBALT,ÉTOFFE)
        for j in range(5):
            u=(j-2)*.78
            for z0 in (-.47,.47):
                with m.repere(u,.905,z0):poterie_bol(m,COBALT if j%2 else TERRE,0)
                m.bloc((u+.22,.913,z0),(.037,.022,.23),NOYER,BOIS)
        vase(m,0,.902,0,.26,TERRE,anse=True)
    for z,a in ((-1.78,pi),(-4.22,0)):banc(d,7.44,z,0,a,3.75,COBALT)
def foyer(d):
    m=d.lot("AtreFaienceBordsMaison","Mobilier")
    with place(d,m,10.35,-7.10,0,3.26,1.44,3.15,pi/2):
        m.taille_douce((0,.12,0),(3.24,.24,1.43),PIERRE,GRÈS,coupe=.033)
        m.bloc((0,1.12,-.57),(2.86,2.11,.16),"5d5145",BLOC)
        for s in (-1,1):
            for j in range(6):
                m.taille_douce((s*1.22,.38+j*.25,0),(.68,.24,1.32),melange(PIERRE,.91+.11*(j%3)),GRÈS,coupe=.025)
        m.taille_douce((0,2.04,-.02),(3.17,.23,1.35),PIERRE,GRÈS,coupe=.031)
        for j in range(4):
            m.taille_douce((0,2.26+j*.18,-.34),(2.70-j*.29,.17,.76),PIERRE,GRÈS,coupe=.021)
        for j in range(5):
            u=(j-2)*.55
            m.bloc((u,2.04,.663),(.48,.17,.025),IVOIRE,ÉMAIL)
            fleur_plane(m,u,2.04,.686,.071,COBALT,j%2)
        for j in range(4):
            m.fut((-.5+j*.12,.25,-.11+j*.055),(.40-j*.08,.28,.16-j*.032),.077,.063,NOYER,BOIS,10)
        for x,z,h in ((-.26,-.06,.31),(.0,-.13,.53),(.28,.04,.32)):
            flamme(m,(x,.29,z),h,base="bc502c",milieu="f3a547",coeur="ffe4b1",brins=6)
        for s in (-1,1):
            vase(m,s*1.13,2.157,.15,.24,COBALT if s<0 else TERRE,anse=True)
    d.lumiere((9.15,1.2,-7.1),"ffd39f",4.45,1.59)
def lit(d,x,z,y,a,grand,ton):
    m=d.lot("LitTeteFaiencesFlorales","Mobilier")
    w=1.81 if grand else 1.18;L=2.14 if grand else 1.94
    with place(d,m,x,z,y,w+.17,L+.15,1.39,a):
        for s in (-1,1):
            for k in (-1,1):
                h=1.24 if k<0 else .72
                m.taille_douce((s*w*.49,h*.5,k*L*.47),(.15,h,.15),NOYER,BOIS,coupe=.032)
                m.boule((s*w*.49,h+.04,k*L*.47),(.10,.12,.10),PIN,BOIS,12,7)
            m.taille_douce((s*w*.48,.32,0),(.15,.26,L),NOYER,BOIS,coupe=.03)
        m.bloc((0,.45,0),(w-.1,.22,L-.15),LIN,ÉTOFFE)
        for j in range(7):
            u=((j+.5)/7-.5)*w*.91
            m.boule((u,.60,L*.21),(w*.072,.087,L*.245),melange(ton,.89+.12*sin(j*1.2)),ÉTOFFE,16,8)
        for s in (-1,1):
            m.boule((s*w*.22,.625,-L*.27),(w*.205,.135,.26),IVOIRE,ÉTOFFE,18,9)
        m.taille_douce((0,.86,-L*.47),(w+.07,.66,.125),NOYER,BOIS,coupe=.036,k=2)
        for j in range(3):
            u=(j-1)*w*.27
            m.bloc((u,.88,-L*.47+.07),(.26,.26,.018),IVOIRE,ÉMAIL)
            fleur_plane(m,u,.88,-L*.47+.088,.10,COBALT,j%2)
        m.bloc((0,.59,L*.48),(w+.07,.28,.13),ton,BOIS)
def console(d,x,z,y,a,ton):
    m=d.lot("ConsoleChambreVases","Mobilier")
    with place(d,m,x,z,y,1.54,.66,.85,a):
        for s in (-1,1):
            m.taille_douce((s*.62,.39,0),(.14,.77,.58),NOYER,BOIS,coupe=.027)
        m.taille_douce((0,.78,0),(1.54,.15,.65),PIN,BOIS,coupe=.024)
        m.bloc((0,.24,0),(1.41,.12,.55),COBALT,BOIS)
        with m.repere(-.37,.851,0):vase_peint(m,ton,1)
        with m.repere(.24,.851,.04):poterie_bol(m,TERRE,1)
        with m.repere(0,.309,0):linge(m,.72,.44,3)
def tapis(d,x,z,y,w,l,ton):
    m=d.lot("TapisToileFleur","Textiles")
    with m.repere(x,y+.008,z):
        m.bloc((0,.013,0),(w,.026,l),LIN,ÉTOFFE)
        for s in (-1,1):
            m.bloc((s*(w*.5-.06),.033,0),(.048,.014,l-.05),ton,ÉTOFFE)
            m.bloc((0,.033,s*(l*.5-.06)),(w-.15,.014,.067),ton,ÉTOFFE)
        for i in range(3):
            for j in range(4):
                u=(i-1)*w*.28;v=(j-1.5)*l*.21
                for k in range(5):
                    a=k*tau/5
                    pts=[(u,.041,v),(u+.12*cos(a-.22),.041,v+.10*sin(a-.22)),(u+.20*cos(a),.041,v+.17*sin(a)),(u+.12*cos(a+.22),.041,v+.10*sin(a+.22))]
                    m.face(pts,ton if k%2 else TERRE,ÉTOFFE)

def construire(cle=KEY):
    assert cle==KEY
    d=Maison(ID,NOM,"Maison de la cité, E00031",ANCHOR,NORMAL,ambiance="ferme",recul=2.20)
    d.plan.update(court="Faïences peintes",superpose=True,largeur_entree=1.34,largeur_sortie=1.30,portee=3.14,accueil=2.18,
        axe=[[0,0],[0,-2.18],[0,-5.2]],eclairage={"fond":"e5d8c0","ambiant":"e7e0cc","energie":.46,"brume":"d0c7b7","densite":.0024,"lueur":.35})
    architecture(d)
    table_peinture(d)
    vaisselier(d,-10.65,-7.10,0,-pi/2,COBALT)
    banc(d,-9.24,-1.06,0,pi,2.42,TERRE)
    coffre(d,-5.45,-1.03,0,pi,COBALT)
    assiette_mur(d,-3.51,2.17,-1.25,-pi/2,.14,COBALT,0)
    assiette_mur(d,-3.51,1.77,-1.25,-pi/2,.14,TERRE,1)
    tableau_faience(d,-11.72,2.14,-4.88,-pi/2,1.26,.91,COBALT,1)
    tableau_faience(d,3.57,2.16,-5.35,pi/2,1.13,.96,COBALT,2)
    assiette_mur(d,3.56,2.40,-1.45,pi/2,.27,TERRE,1)
    assiette_mur(d,3.56,1.72,-1.40,pi/2,.21,COBALT,0)
    table_repas(d);foyer(d)
    vaisselier(d,7.75,-9.62,0,0,TERRE)
    tapis(d,0,-3.45,0,2.67,4.38,COBALT)
    tapis(d,7.45,-3.05,0,4.50,3.43,COBALT)
    # Étage privé, deux chambres et un petit salon ouvert près du palier.
    lit(d,-7.42,-2.12,H,pi,True,COBALT)
    lit(d,-8.15,-6.61,H,0,False,TERRE)
    coffre(d,-10.23,-4.36,H,-pi/2,TERRE)
    console(d,-5.22,-1.08,H,pi,COBALT)
    tableau_faience(d,-3.86,H+1.86,-1.32,pi/2,1.24,.76,COBALT,0)
    console(d,1.76,-.88,H,pi,TERRE)
    banc(d,7.80,-1.10,H,pi,2.95,COBALT)
    lit(d,7.40,-3.80,H,0,True,TERRE)
    coffre(d,10.20,-2.26,H,pi/2,COBALT)
    vaisselier(d,9.40,-9.22,H,0,COBALT)
    tableau_faience(d,11.72,H+1.83,-5.05,pi/2,1.35,.86,COBALT,1)
    tableau_faience(d,-3.56,H+1.84,-4.95,-pi/2,.72,.76,TERRE,2)
    tapis(d,-5.44,-3.82,H,2.66,2.06,TERRE)
    tapis(d,0,-3.55,H,2.72,4.22,COBALT)
    # Décors et lumière au flanc de la volée, sans saillie dans le gabarit.
    for x,y in ((-1.65,.48),(-3.18,.74),(-4.72,.93),(-6.07,1.20)):
        tableau_faience(d,x,y,-7.73,0,.71,.46,COBALT,0)
    for x,z,y,plafond,ton,r,energie in [(-7.43,-3.3,0,H,"e8eddf",5.5,1.84),(-9.03,-7.05,0,H,"f4e0bb",5.0,1.73),
        (0,-3.31,0,H,"efe6ca",6.0,1.87),(7.35,-3.3,0,H,"f5e1bb",5.4,1.76),(7.75,-7.58,0,H,"ffd9a8",5.1,1.74),
        (-7.15,-3.13,H,H+H2,"f3e5c7",5.20,1.72),(-8.14,-6.52,H,H+H2,"e6eddf",4.65,1.66),
        (0,-3.30,H,H+H2,"e7ede3",5.55,1.63),(7.34,-3.13,H,H+H2,"f3deba",5.15,1.72),(9.05,-6.71,H,H+H2,"e8e4d4",4.58,1.62)]:
        cap=plafond-.20
        if y==H:
            if x==0:
                # Traverse au centre : cale de bois solidaire du ciel, et cap engagé 5 mm.
                bas=plafond-.288;haut=plafond-.175
                d.lot("Solives","Charpente").taille_douce((x,(bas+haut)*.5,z),(.32,haut-bas,.32),NOYER,BOIS,k=0,coupe=.004)
                cap=bas+.004
            else:
                cap=plafond-.176
        suspension(d,x,z,plafond-.79,cap,taille=.43,rayon=r,niveau=energie,teinte=ton,mouvement=.42)
    stations=[("Entrée",0,-2.18,0),("Peinture",-5.25,-3.15,0),("Vaisselier",-9.05,-7.10,0),
      ("Repas",4.65,-3.1,0),("Foyer",8.65,-7.1,0),("Vaisselle",6.0,-8.10,0),("Pied volée",2.85,-8.66,0),
      ("Palier",-8.05,-8.66,H),("Chambre",-5.1,-3.73,H),("Repos arrière",-5.2,-6.73,H),
      ("Salon Est",5.02,-2.89,H),("Repos Est",5.20,-4.62,H),("Vaisselle haute",8.05,-7.62,H)]
    for nom,x,z,y in stations:d.repere(nom,x,z,y)
    d.plan["orientation_accueil"]=atan2(7.43,.97)
    vues=[("entree",0,-2.18,0,-7.43,1.35,-3.15,73),("peinture",-5.25,-3.15,0,-7.42,1.12,-3.15,75),
      ("vaisselier",-9.05,-7.1,0,-10.65,1.38,-7.1,71),("repas",4.65,-3.1,0,7.44,1.12,-3.0,75),
      ("foyer",8.65,-7.1,0,10.35,1.44,-7.1,68),("vaisselle",6.0,-8.1,0,7.75,1.35,-9.62,73),
      ("montee",2.85,-8.66,0,-3.5,2.75,-8.66,74),("palier",-8.05,-8.66,H,-3.2,H+1.1,-5.5,75),
      ("chambre",-5.1,-3.73,H,-7.42,H+1.09,-2.12,75),("repos-arriere",-5.2,-6.73,H,-8.15,H+1.08,-6.61,73),
      ("salon-est",5.02,-2.89,H,7.80,H+.91,-1.10,73),("repos-est",5.20,-4.62,H,7.4,H+1.07,-3.80,73),
      ("vaisselle-haute",8.05,-7.62,H,9.4,H+1.32,-9.22,72),("sortie",0,-3.5,0,0,1.3,-.10,70)]
    for nom,x,z,y,tx,ty,tz,f in vues:d.vue(nom,(x,y+1.67,z),(tx,ty,tz),f)
    d.plan["parcours"]=[[0,-2.18],[-3.0,-3.15],[-5.25,-3.15],[-5.25,-5.4],[-5.25,-7.1],[-9.05,-7.1],[-5.25,-7.1],[-3.0,-6.6],[0,-5.4],[2.65,-3.25],[4.65,-3.1],[4.65,-5.6],[5.4,-7.85],[8.65,-7.1],[6.0,-8.1],[4.9,-7.58],[2.85,-7.58],[2.85,-8.66],[2.2,-8.66,0],[-7.2,-8.66,H],[-8.05,-8.66,H],[-9.15,-8.66,H],[-9.15,-5.10,H],[-5.2,-5.10,H],[-5.2,-6.73,H],[-4.8,-6.45,H],[-2.8,-6.45,H],[-2.8,-3.27,H],[-5.1,-3.27,H],[-5.1,-3.73,H],[-5.1,-3.27,H],[-2.8,-3.27,H],[2.8,-2.95,H],[5.02,-2.89,H],[5.20,-4.62,H],[5.3,-6.67,H],[8.05,-7.62,H],[5.30,-6.67,H],[5.20,-4.62,H],[5.02,-2.89,H],[2.8,-2.95,H],[-2.8,-3.27,H],[-2.8,-6.45,H],[-4.8,-6.45,H],[-5.2,-6.73,H],[-5.2,-5.10,H],[-9.15,-5.10,H],[-9.15,-8.66,H],[-8.05,-8.66,H],[-7.2,-8.66,H],[2.2,-8.66,0],[2.85,-8.66],[2.85,-7.58],[0,-5.4],[0,-2.18]]
    return d

def lancer():
    if "--" not in sys.argv:raise SystemExit("Indiquer RACINE_SORTIE après --")
    sortie=Path(sys.argv[sys.argv.index("--")+1])
    atelier.RECETTES[KEY]=(SCENE,"interieur_e00031");SCENES[SCENE]="interieurs_001"
    plan=atelier.fabriquer(KEY,sortie)
    dossier=sortie/"jeu/monde/interieurs_001_additions";dossier.mkdir(parents=True,exist_ok=True)
    (dossier/(KEY+".json")).write_text(json.dumps(plan,sort_keys=True,ensure_ascii=False,allow_nan=False,separators=(",",":"))+"\n",encoding="utf-8",newline="\n")
if __name__=="__main__":lancer()
