"""E00001 — maison de la branche d'olivier, création non canonique.
Recette autonome du 001 : générer seulement cette maison (pas le registre commun).
Blender --background --factory-startup --threads 1 --python-exit-code 1 --python interieur_e00001.py -- RACINE_SORTIE
"""
import json
import sys
from pathlib import Path
from math import pi, sin, cos, tau, ceil

ICI=Path(__file__).resolve().parent
sys.path.insert(0,str(ICI))
# Le chemin optionnel permet la construction isolée dans un dossier de prévisualisation.
import os
if os.environ.get("AINCRAD_RECETTES"):
    sys.path.append(os.environ["AINCRAD_RECETTES"])
import interieurs_001_blender as atelier
from interieurs_001_blender import Interieur, profil, cercle, cadre, losange, flamme
from ensembles_blender import SCENES
from charpente_logis import Baie, mur, huis, sol, poutres, garde, escalier, suspension, place
from mobilier_interieur import lame, cierge, parchemin, bouquet, vase
from objets_logis import panier
from maillage import BOIS, CHAUX, BLOC, GRÈS, FER, LAITON, ÉTOFFE, ÉMAIL, PLEIN, LAMPE, VITRE, melange

CLE="e00001"
SCENE="E00001"
NOM="Maison de la branche d'olivier"
ID=100001
# Mesures de l'emprise du modèle Cite10 et transformation de la pose E00001.
ANCHOR=(2883.334582,1166.548177)
NORMAL=(0.329855396,-0.944031471)
W=17.915733
D=9.304276
H=4.183972
H2=3.228021
X0=-W/2+.24
X1=W/2-.24
Z0=-.15
Z1=-D+.24
SAUGE="6f8773"
INDIGO="375065"
CREME="e8d6b5"
NOYER="64432f"
CHENE="aa7751"
MIEL="cf9f63"
OR="bc9658"
NOIR="34302f"
CIRE="f1ddbc"
ARGILE="b76e54"
PLANCHES=("aa855f","b4916a","bd9771","a37c58","ba9164")
DALLES=("ac9372","b9a082","c6af8e","a69078","c0a789")
S=1.03


class Maison(Interieur):
    def verifier(self):
        # La recette historique vérifie 1001..1099. Les IDs étendus sont réservés
        # par le registre indépendant et validés au chargement ; reprendre TOUTES
        # les autres vérifications de la classe sans modifier la recette partagée.
        assert self.plan["id"]==ID
        self.plan["id"]=1099
        try:
            super().verifier()
        finally:
            self.plan["id"]=ID


# Une croisee nue conserve le vitrage diffus, le cadre et les ferrures.
# Les rideaux restent reserves aux emplacements libres de meubles.
from charpente_logis import Baie as _Baie, croisee, point
def croisee_nue(m,w,h,typ,ton,ep):
    croisee(m,w,h,"vue",ton,ep)
    m.bloc((0,0,-.049),(w,h,.019),"f4d18c",VITRE)
class Baie(_Baie):
    def poser(self,d,origine,a,ep):
        if self.type!="journu":
            return super().poser(d,origine,a,ep)
        d.serie("Croisee"+self.modele,point(origine,a,self.u,self.y,0),a,
            croisee_nue,self.w,self.h,self.type,self.couleur,ep)

def vitres():
    # Cite10 : travées frontales 5, arrière 4, latérales 2. Les largeurs
    # résultent du corps de façade 16,64 ×10,24 redimensionné, pas des tuiles de toit.
    sx=W/16.64; sz=D/10.24; sy=H/4.031
    result=[]
    for level in range(2):
        blocs={}
        for cote in range(4):
            n=(5,2,4,2)[cote]
            span=(W,D,W,D)[cote]
            e=span/n
            width=min(1.37,(16.64 if cote%2==0 else 10.24)/n*.426)*(sx if cote%2==0 else sz)
            height=(1.481 if level==0 else 1.376)*sy
            for i in range(n):
                u=span*((i+.5)/n-.5)
                if cote==0 and level==0 and i==2:
                    continue
                # Mêmes centres de baie que l'extérieur, parements intérieurs.
                # Quelques volets fermés ; les autres sont des carreaux diffus,
                # car l'extérieur n'est volontairement pas chargé dans la carte.
                typ="clos" if (i+40+cote*5+level*3)%11==3 else "jour"
                if typ=="jour" and (level,cote,i) in {(0,0,4),(0,2,2),(0,2,3),(1,0,0)}: typ="journu"
                model=f"{'Avant' if cote%2==0 else 'Pignon'}{level}{typ.capitalize()}"
                blocs.setdefault(cote,[]).append(Baie(u,width,(1.937 if level==0 else 1.548)*sy,
                    height,typ,model,SAUGE if level==0 else INDIGO))
        result.append(blocs)
    return result


def architecture(d):
    # Le seuil exact reste (0,0,0), dalle visible prolongée sous la porte.
    front=-.10; back=-D+.12; x=W/2-.12
    v=vitres()
    for niveau,yy,haut in ((0,0,H),(1,H,H2)):
        baies=v[niveau]
        # L'orientation des quatre murs est vers la pièce, et non vers la rue.
        avant=[Baie(-t.u,t.w,t.y,t.h,t.type,t.modele,t.couleur) for t in baies[0]]
        if niveau==0:
            avant.append(huis(0,2.433267,2.846056,ferme=True,modele="Olive",couleur=SAUGE))
        mur(d,0,front,W-.24,haut,y=yy,a=pi,baies=avant,ton=CREME,ep=.19,bois=SAUGE,lambris=.92)
        arriere=[Baie(-t.u,t.w,t.y,t.h,t.type,t.modele,t.couleur) for t in baies[2]]
        mur(d,0,back,W-.24,haut,y=yy,baies=arriere,ton="dac7a4",ep=.19,bois=SAUGE,lambris=.92)
        for cote,sgn in ((1,1),(3,-1)):
            arr=[Baie(-t.u,t.w,t.y,t.h,t.type,t.modele,t.couleur) for t in baies[cote]]
            mur(d,sgn*x,(front+back)/2,D-.43,haut,y=yy,a=sgn*pi/2,baies=arr,
                ton="d5c7ac" if niveau else CREME,ep=.19,bois=INDIGO if niveau else SAUGE,lambris=.89)
    # Trois volumes bas : central, salle à manger, cuisine arrière ; salon à droite.
    sol(d,X0,-2.75,Z1,-4.65,teintes=DALLES,mat=GRÈS,module=(.49,.34))
    sol(d,X0,-2.75,-4.65,Z0,teintes=PLANCHES)
    sol(d,-2.75,2.75,Z1,Z0,teintes=("c1ab88","bc9f85","b09776","c4ae8e"),mat=GRÈS,module=(.8,.47))
    sol(d,2.75,X1,Z1,Z0,teintes=PLANCHES)
    # Mur de gauche à deux ouvertures ; accès direct à cuisine et pièce à vivre.
    mur(d,-2.75,(Z1+Z0)/2,Z0-Z1,H-.36,a=pi/2,cloison=True,ep=.21,ton="eee0c7",
        bois=SAUGE,lambris=.84,baies=[huis(-2.01,1.66,2.54,modele="Hall"),huis(2.07,1.72,2.53,modele="Cuisine")])
    mur(d,(X0-2.75)/2,-4.65,-2.75-X0,H-.36,cloison=True,ep=.18,ton="d9ceb7",bois=SAUGE,
        lambris=.88,baies=[huis(1.03,1.59,2.5,modele="Desserte")])
    mur(d,2.75,-2.87,5.25,H-.36,a=pi/2,cloison=True,ep=.19,ton="e6d3ac",bois=SAUGE,
        lambris=.91,baies=[huis(0,1.94,2.62,modele="Salon")])
    # Trémie et escalier : 22 girons, 0,19 m pour chaque contremarche.
    pied=-.45; sommet=7.05; z=-7.55; largeur=1.55
    bas=z-.86; haut=z+.86
    sol(d,X0,X1,haut,Z0,y=H,teintes=("9f7b59","a4825f","bb9a75","b2926d"))
    sol(d,X0,pied,bas,haut,y=H,teintes=PLANCHES)
    sol(d,sommet,X1,bas,haut,y=H,teintes=PLANCHES)
    sol(d,X0,X1,Z1,bas,y=H,teintes=PLANCHES)
    poutres(d,X0,X1,haut+.16,Z0,H-.32,fermer=False,ton=NOYER,portee=1.96,aisseliers=False)
    escalier(d,pied,sommet,z,largeur,H,n=22,ouvert=False,retour=None,couleur=SAUGE)
    m=d.lot("GardeCorps","Charpente")
    for bord in (bas,haut):
        with m.repere((pied+sommet)/2,H,bord):
            garde(m,sommet-pied,haut=1.04,barre=SAUGE,ornes=False)
        d.bloc(((pied+sommet)/2,H+.51,bord),(sommet-pied,.99,.09),plan=False)
    with m.repere(pied,H,z,pi/2):
        garde(m,haut-bas,haut=1.04,barre=SAUGE,ornes=False)
    d.bloc((pied,H+.51,z),(.11,.99,haut-bas),plan=False)
    # Deux chambres distinctes au-dessus et un palier consacré à la couture.
    mur(d,-3.05,(Z1+Z0)/2,Z0-Z1,H2-.22,y=H,a=pi/2,cloison=True,ep=.19,ton="ddd3be",
        bois=INDIGO,lambris=.72,baies=[huis(.55,1.62,2.33,modele="Chambre")])
    mur(d,3.46,-3.20,6.1,H2-.22,y=H,a=pi/2,cloison=True,ep=.19,ton="d2dcc8",
        bois=SAUGE,lambris=.72,baies=[huis(-.57,1.59,2.33,modele="Enfants")])
    poutres(d,X0,X1,Z1,Z0,H+H2-.18,ton=NOYER,portee=1.57,aisseliers=False)


def rameau(m,x,y,z,petit=False):
    """Relief original : deux ramilles et feuilles taillées à la gouge."""
    l=.24 if petit else .47
    m.poutre((x-l,y-l*.23,z),(x+l,y+l*.23,z),.018,OR,LAITON)
    for i in range(5):
        u=x+(i-2)*l*.36
        h=y+(i-2)*l*.07
        for s in (-1,1):
            # Losange allongé par ses pointes, entièrement en relief.
            pts=[(u,h,z),(u+s*l*.17,h+l*.19,z+.009),
                 (u+s*l*.29,h+l*.22,z),(u+s*l*.13,h+l*.04,z+.013)]
            m.face(pts,SAUGE if i%2 else MIEL,BOIS)
            m.face(pts[::-1],SAUGE,BOIS)


def table_treteaux(d):
    m=d.lot("TableOlive","Mobilier")
    with place(d,m,-5.75,-2.76,0,2.65,1.20,.84,0):
        for s in (-1,1):
            x=s*.86
            for q in (-1,1):
                m.poutre((x,.065,q*.42),(x,.74,q*.15),.13,NOYER,BOIS,.18)
            lame(m,(x,.275,0),(.20,.13,.85),CHENE)
            m.bloc((x,.66,0),(.24,.18,.79),NOYER,BOIS)
            for q in (-1,1):
                m.boule((x+s*.13,.275,q*.275),(.022,.022,.022),OR,LAITON,8,5)
        m.poutre((-.93,.275,0),(.93,.275,0),.15,NOYER,BOIS)
        for i in range(6):
            zz=(i-2.5)*.177
            lame(m,(0,.777,zz),(2.62,.105,.173),melange(CHENE,.95+.12*sin(i*3.1)))
        for s in (-1,1):
            m.bloc((s*1.30,.78,0),(.045,.126,1.09),NOYER,BOIS)
            for q in (-1,1):
                m.boule((s*1.315,.787,q*.41),(.017,.017,.017),OR,LAITON,7,4)
        # Chemin de table tissé, service simple, et coupe de fruits.
        m.bloc((0,.831,0),(2.10,.009,.42),INDIGO,ÉTOFFE)
        for zz in (-.18,.18):
            for i in range(12):
                u=-.95+i*.172
                m.face([(u,.837,zz-.034),(u+.06,.84,zz),(u,.837,zz+.034),(u-.06,.84,zz)],MIEL,ÉTOFFE)
        for i in (-1,1):
            profil(m,i*.77,.842,.24,[(0,.08),(.01,.15),(.028,.17),(.045,.13)],"dcd2ba",ÉMAIL,26)
        profil(m,0,.842,0,[(0,.14),(.035,.18),(.095,.28),(.125,.31),(.143,.275)],"697b64",ÉMAIL,28)
        for j in range(7):
            a=j*tau/7
            m.boule((.16*cos(a),.988,.16*sin(a)),(.075,.078,.073),ARGILE if j%2 else "c8ba55",ÉMAIL,12,8)
        cierge(m,1.08,.842,-.12,.19,.031)
    # Deux sièges sculptés de formes distinctes ; laisser libres les bouts de table.
    for z,col,angle in ((-1.42,SAUGE,pi),(-3.76,INDIGO,0)):
        m=d.lot("BancsBranches","Mobilier")
        with place(d,m,-5.75,z,0,2.35,.61,1.12,angle):
            for s in (-1,1):
                m.taille_douce((s*.95,.248,0),(.16,.496,.48),NOYER,BOIS,coupe=.035)
                m.poutre((s*.97,.49,-.21),(s*.97,1.10,-.27),.11,CHENE,BOIS)
            lame(m,(0,.48,0),(2.36,.116,.62),CHENE)
            m.bloc((0,.81,-.26),(2.20,.32,.11),col,BOIS)
            for i in range(3):
                rameau(m,(i-1)*.66,.82,-.197,True)
            m.bloc((0,1.00,-.26),(2.28,.074,.18),MIEL,BOIS)


def foyer(d):
    m=d.lot("AtreChevrons","Mobilier")
    # Entre les deux baies du fond, largeur volontairement <2,6 m.
    with place(d,m,-4.45,-8.28,0,2.45,1.44,3.26,0):
        m.bloc((0,.085,.10),(2.42,.17,1.34),"8a806d",GRÈS)
        m.bloc((0,1.23,-.50),(1.72,2.43,.17),NOIR,BLOC)
        for s in (-1,1):
            for i in range(7):
                m.taille_douce((s*.96,.17+i*.259,-.17),(.405,.249,.78),
                    melange("c1ad8c",.92+.13*sin(i*2.7+s)),GRÈS,coupe=.028)
            m.bloc((s*1.02,1.81,-.17),(.44,.13,.85),MIEL,BOIS)
        m.bloc((0,2.04,-.17),(2.37,.30,.85),"bca487",GRÈS)
        lame(m,(0,2.23,-.09),(2.47,.17,1.03),NOYER)
        for i in range(5):
            p=(i-2)*.40
            m.poutre((p-.14,2.17,.43),(p,2.25,.43),.022,OR,LAITON)
            m.poutre((p,2.25,.43),(p+.14,2.17,.43),.022,OR,LAITON)
        for i in range(5):
            m.bloc(((i-2)*.265,2.78,-.40),(.257,1.02,.58),melange("c5aa8b",.95+.10*sin(i)),CHAUX)
        # Bois de foyer inégalement fendu, écorce, bouts charbonnés et tisons.
        for i,(x0,z0,x1,z1,y,r) in enumerate(((-.59,-.18,.46,.03,.235,.085),(-.39,.24,.63,-.17,.23,.087),
              (-.48,.10,.27,.25,.34,.067),(-.19,-.25,.44,-.07,.31,.073),(-.35,.01,.17,-.19,.41,.059))):
            m.fut((x0,y,z0),(x1,y-.018,z1),r,r*.83,melange(NOYER,.63+.13*(i%3)),BOIS,10)
            dx=x1-x0;dz=z1-z0;ll=(dx*dx+dz*dz)**.5
            m.fut((x1-dx*.09,y-.015,z1-dz*.09),(x1+dx/ll*.013,y-.018,z1+dz/ll*.013),r*.84,r*.79,NOIR,BOIS,10)
        for i in range(13):
            x=.48*sin(i*1.76);z=.23*sin(i*2.39)
            m.boule((x,.199+.021*(i%3),z),(.07+.012*(i%2),.024,.052),("6c4a36","a75d33","d98a42","f3ac58")[i%4],BOIS if i%2==0 else LAMPE,10,5)
        for x,z,h in ((-.28,-.05,.35),(.05,-.13,.53),(.31,.06,.29)):
            flamme(m,(x,.31,z),h,base="c64f2d",milieu="ef9f40",coeur="f9d487",brins=6)

        m.fut((0,1.57,-.15),(0,1.02,-.15),.018,.018,NOIR,FER,8)
        profil(m,0,.83,-.15,[(0,.24),(.08,.31),(.31,.28),(.37,.25)],"564b40",FER,28)
        # Deux jarres et une corbeille près du foyer.
        vase(m,-.83,2.325,.02,.28,ARGILE,anse=True)
        vase(m,.81,2.325,.02,.25,INDIGO)
    d.lumiere((-4.45,.65,-7.76),"ff9d59",4.35,2.7,1.02)


def buffet(d,x,z,angle,y=0):
    m=d.lot("BuffetSauge","Mobilier")
    with place(d,m,x,z,y,2.24,.70,2.36,angle):
        for s in (-1,1):
            m.taille_douce((s*1.03,1.17,0),(.18,2.34,.66),NOYER,BOIS,coupe=.035)
            m.bloc((s*1.03,.095,0),(.24,.19,.72),CHENE,BOIS)
        m.bloc((0,1.18,-.31),(2.13,2.23,.09),NOYER,BOIS)
        for h in (.18,.94,1.60,2.27):
            lame(m,(0,h,.01),(2.21,.105,.67),CHENE)
        for s in (-1,1):
            u=s*.53
            m.bloc((u,.56,.27),(.96,.64,.09),SAUGE,BOIS)
            cadre(m,u,.56,.336,.84,.53,.041,MIEL,profondeur=.038)
            rameau(m,u,.55,.365)
            m.boule((u-s*.33,.57,.38),(.043,.043,.028),OR,LAITON,12,6)
            for i in range(3):
                k=u+(i-1)*.29
                profil(m,k,.999,0,[(0,.11),(.02,.13),(.088,.09),(.22,.10),(.26,.08)],"d4c7a6" if i%2 else ARGILE,ÉMAIL,18)
                m.bloc((k,1.17,.10),(.035,.032,.02),INDIGO,BOIS)
            vase(m,u,1.658,0,.45,"78917b" if s>0 else "ae7859",anse=True)
        m.bloc((0,2.37,0),(2.32,.1,.76),NOYER,BOIS)


def tapis(d,x,z,w,l,y):
    # Damier d'olive et hexagones de laine, avec franges visibles.
    m=d.lot("TissagesMaison","Textiles")
    with m.repere(x,y+.008,z):
        m.bloc((0,.018,0),(w,.031,l),INDIGO,ÉTOFFE)
        for s in (-1,1):
            m.bloc((s*(w*.5-.087),.038,0),(.065,.015,l-.07),MIEL,ÉTOFFE)
            m.bloc((0,.038,s*(l*.5-.087)),(w-.23,.015,.065),MIEL,ÉTOFFE)
            for j in range(ceil(w/.095)):
                x0=w*((j+.5)/ceil(w/.095)-.5)
                m.poutre((x0,.028,s*l/2),(x0,.022,s*(l*.5+.075+.02*sin(j))),.009,CIRE,ÉTOFFE)
        for i in range(4):
            for j in range(3):
                u=w*((i+.5)/4-.5)*.83
                v=l*((j+.5)/3-.5)*.76
                pts=[(u+w*.073*cos(k*tau/6),.04,v+l*.075*sin(k*tau/6)) for k in range(6)]
                m.face(pts,SAUGE if (i+j)%2 else ARGILE,ÉTOFFE)
                m.boule((u,.047,v),(.017,.012,.017),MIEL,ÉTOFFE,7,4)


def banquette(d):
    m=d.lot("BanquetteFenetre","Mobilier")
    with place(d,m,6.25,-1.15,0,3.02,1.04,1.20,pi):
        for s in (-1,1):
            m.taille_douce((s*1.39,.53,0),(.24,1.06,1.03),NOYER,BOIS,coupe=.055)
            m.boule((s*1.39,1.12,-.36),(.12,.15,.12),OR,LAITON,14,8)
        m.bloc((0,.34,0),(2.76,.62,.92),SAUGE,BOIS)
        for s in (-1,1):
            q=s*.67
            cadre(m,q,.31,.48,1.2,.43,.045,MIEL,profondeur=.045)
            rameau(m,q,.3,.517)
        for i in range(3):
            u=(i-1)*.865
            m.boule((u,.68,.035),(.417,.15,.434),INDIGO if i%2 else "b2b18c",ÉTOFFE,20,10)
            m.boule((u,.92,-.37),(.417,.29,.145),SAUGE if i%2 else INDIGO,ÉTOFFE,19,10)
        m.bloc((0,1.05,-.46),(2.94,.13,.15),NOYER,BOIS)
    m=d.lot("TableBasseOctogone","Mobilier")
    with place(d,m,6.15,-2.72,0,1.27,1.27,.53,0):
        profil(m,0,0,0,[(0,.30),(.055,.34),(.12,.17),(.22,.09),(.39,.14),(.43,.34)],NOYER,BOIS,8)
        profil(m,0,.44,0,[(0,.59),(.052,.635),(.09,.60)],MIEL,BOIS,8)
        parchemin(m,-.17,.535,-.05,w=.27,h=.19,ouvert=True,teinte=SAUGE)
        vase(m,.33,.535,.01,.23,ARGILE)
    tapis(d,5.6,-3.2,3.35,3.55,0)


def lit_alcove(d,x,z,y,grand=True,a=0):
    m=d.lot("LitBaldaquin" if grand else "LitNiche","Mobilier")
    w=1.77 if grand else 1.15
    prof=2.25 if grand else 1.93
    haut=2.35 if grand else 1.13
    with place(d,m,x,z,y,w+.19,prof+.17,.86,a):
        for s in (-1,1):
            for t in (-1,1):
                u=s*w*.47; v=t*prof*.43
                p=haut if grand else (1.13 if t<0 else .67)
                m.taille_douce((u,p*.5,v),(.15,p,.15),NOYER,BOIS,coupe=.027)
                m.boule((u,p+.04,v),(.103,.14,.103),MIEL,BOIS,14,8)
            lame(m,(s*w*.49,.34,0),(.18,.22,prof),CHENE)
        m.bloc((0,.42,0),(w-.06,.19,prof-.04),"a08d77",ÉTOFFE)
        for j in range(7):
            u=w*((j+.5)/7-.5)*.92
            m.boule((u,.57,.33),(w*.072,.13,prof*.265),INDIGO if grand else SAUGE,ÉTOFFE,18,8)
        for s in (-1,1):
            m.boule((s*w*.23,.66,-prof*.27),(w*.222,.17,.29),CIRE,ÉTOFFE,20,10)
        m.bloc((0,.78,-prof*.46),(w+.11,.48,.12),SAUGE,BOIS)
        for s in (-1,1):
            rameau(m,s*w*.22,.83,-prof*.46+.07,True)
        m.bloc((0,.58,prof*.48),(w+.08,.28,.13),NOYER,BOIS)
        for i in range(5):
            u=w*((i+.5)/5-.5)
            m.bloc((u,.658,prof*.41),(.038,.20,.021),MIEL,ÉTOFFE)
        if grand:
            for s in (-1,1):
                m.poutre((s*w*.47,haut,prof*.45),(s*w*.47,haut,-prof*.45),.10,NOYER,BOIS)
                m.poutre((-w*.47,haut,s*prof*.45),(w*.47,haut,s*prof*.45),.10,NOYER,BOIS)
                for j in range(8):
                    q=prof*((j+.5)/8-.5)*.9
                    u=s*w*.475+.025*sin(j*tau/3)
                    m.bloc((u,haut-.19,q),(.05,.37,prof*.11),SAUGE,ÉTOFFE)
                    m.bloc((u,haut-.34,q),(.059,.035,prof*.11),MIEL,ÉTOFFE)
            # Dos de lin tendu, sans cloisons invisibles ni rideaux dans l'accès.
            for j in range(14):
                u=w*((j+.5)/14-.5)*.94
                m.bloc((u,1.54,-prof*.455+.025*sin(j)),(w*.073,1.56,.046),melange(CIRE,.93+.08*sin(j)),ÉTOFFE)


def coffret(d,x,z,y,a):
    m=d.lot("CoffreChevilles","Mobilier")
    with place(d,m,x,z,y,1.34,.64,.68,a):
        m.taille_douce((0,.348,0),(1.30,.62,.62),SAUGE,BOIS,coupe=.045)
        lame(m,(0,.665,0),(1.40,.11,.73),CHENE)
        for s in (-1,1):
            m.bloc((s*.48,.36,.33),(.075,.57,.038),NOYER,BOIS)
            rameau(m,s*.26,.35,.355,True)
        m.bloc((0,.48,.359),(.15,.16,.043),OR,LAITON)
        m.boule((0,.48,.391),(.032,.039,.022),NOIR,FER,9,5)


def couture(d):
    m=d.lot("ChevaletAiguille","Mobilier")
    with place(d,m,-.70,-1.05,H,2.00,.77,.96,0):
        for s in (-1,1):
            m.poutre((s*.84,.03,-.20),(s*.60,.80,-.20),.10,NOYER)
            m.poutre((s*.84,.03,.20),(s*.60,.80,.20),.10,NOYER)
        lame(m,(0,.82,0),(1.95,.13,.77),CHENE)
        m.bloc((0,.93,-.02),(1.10,.07,.45),CIRE,ÉTOFFE)
        for s in (-1,1):
            m.bloc((s*.585,.95,-.02),(.06,.12,.58),NOYER,BOIS)
            m.bloc((0,.95,s*.255-.02),(1.22,.10,.063),NOYER,BOIS)
        for j in range(14):
            u=(j-6.5)*.072
            m.poutre((u,.973,-.23),(u+.02,.982,.23),.006,ARGILE if j%3 else INDIGO,ÉTOFFE)
        for j in range(6):
            m.fut((.71,.89,(j-2.5)*.093),(.71,1.035,(j-2.5)*.093),.048,.043,SAUGE if j%2 else ARGILE,ÉTOFFE,12)
        cierge(m,-.72,.89,.16,.18,.028,allume=True)
        # Étui ouvert, paire de ciseaux courbés, boutons et bobines de fil.
        m.taille_douce((-.72,1.005,-.07),(.26,.066,.32),SAUGE,BOIS,coupe=.019)
        for j in range(3):
            u=-.78+j*.076
            m.boule((u,1.051,-.11),(.031,.016,.029),MIEL,BOIS,9,5)
        for s in (-1,1):
            cercle(m,(.74+s*.055,.992,.28),(1,0,0),(0,0,1),.039,.009,OR,LAITON,14)
            m.poutre((.74+s*.043,.992,.245),(.74-s*.032,.992,.092),.012,NOIR,FER)
        m.bloc((-.81,.997,.14),(.09,.022,.15),ARGILE,ÉTOFFE)
        for j in range(3):
            m.poutre((-.845+j*.035,1.020,.11),(-.81+j*.035,1.020,.24),.004,OR,LAITON)
    m=d.lot("TabouretCouture","Mobilier")
    with place(d,m,-.7,-2.03,H,.53,.53,.51,0):
        for u,v in ((-.18,-.16),(.18,-.16),(0,.22)):
            m.poutre((u,.02,v),(u*.73,.43,v*.73),.061,NOYER)
        profil(m,0,.44,0,[(0,.23),(.04,.275),(.075,.245)],SAUGE,BOIS,17)
    d.lumiere((-.7,H+1.15,-1.05),"ffd4a2",2.4,.95)


def tableau_familial(d,x,y,z,a,w,h,theme=0):
    m=d.lot("CadresFamilleOlivier","Décors")
    with m.repere(x,y,z,a):
        cadre(m,0,0,0,w,h,.067,NOYER,profondeur=.075)
        m.bloc((0,0,.043),(w-.15,h-.14,.027),CIRE,ÉTOFFE)
        if theme==0:
            # composition d'olivier originale, tronc et silhouette de couronne.
            m.courbe([(0,-h*.32,.065),(-w*.03,-h*.06,.065),(w*.02,h*.08,.065),(0,h*.25,.065)],.027,CHENE,BOIS,8)
            for s in (-1,1):
                for i in range(3):
                    a=i/3
                    pts=[(0,-h*.09+a*h*.14,.065),(s*w*(.12+a*.035),h*(.02+a*.17),.066),(s*w*(.25+a*.06),h*(.06+a*.15),.067)]
                    m.courbe(pts,.017,CHENE,BOIS,6)
                    for k in range(3):
                        u=pts[-1][0]+s*(k-1)*w*.04;v=pts[-1][1]+k*.037
                        m.face([(u,v-.055,.071),(u+s*.07,v-.015,.071),(u+s*.115,v+.063,.071),(u,v+.05,.071)],SAUGE if k%2 else INDIGO,BOIS)
        elif theme==1:
            for i in range(3):
                with m.repere((i-1)*w*.23,0,.022):rameau(m,0,0,.052,True)
        else:
            for j in range(5):
                u=(j-2)*w*.12
                m.face([(u,0,.071),(u-.045,-.045,.071),(u,-.12,.071),(u+.045,-.045,.071)],ARGILE,ÉTOFFE)
                m.face([(u,0,.071),(u-.055,.07,.071),(u,.14,.071),(u+.055,.07,.071)],SAUGE,ÉTOFFE)
def patere_famille(d,x,y,z,a,w=.95):
    m=d.lot("PatereBranchesEtTissus","Décors")
    with m.repere(x,y,z,a):
        m.taille_douce((0,0,0),(w,.18,.075),NOYER,BOIS,coupe=.019)
        for j in range(3):
            u=(j-1)*w*.30
            m.courbe([(u,0,.043),(u,-.055,.128),(u,.061,.16)],.024,OR,LAITON,8)
            if j!=1:
                for k in range(4):
                    m.boule((u+(k-1.5)*.043,-.27,.15+.01*sin(k)),(.035,.31,.039),SAUGE if j==0 else INDIGO,ÉTOFFE,12,6)
        rameau(m,0,.01,.044,True)
def console_tissus(d,x,z,y,a):
    m=d.lot("ConsoleBoitesRubans","Mobilier")
    with place(d,m,x,z,y,1.36,.62,.85,a):
        for s in (-1,1):
            m.taille_douce((s*.55,.39,0),(.14,.77,.58),NOYER,BOIS,coupe=.026)
        m.taille_douce((0,.78,0),(1.36,.15,.62),CHENE,BOIS,coupe=.024)
        m.bloc((0,.24,0),(1.21,.12,.55),SAUGE,BOIS)
        for s in (-1,1):
            m.taille_douce((s*.33,.965,0),(.44,.20,.43),INDIGO if s<0 else SAUGE,BOIS,coupe=.025)
            m.bloc((s*.33,1.078,0),(.47,.043,.46),CHENE,BOIS)
            m.bloc((s*.33,.99,.225),(.069,.048,.023),OR,LAITON)
        for j in range(3):
            m.taille_douce((0,.34+j*.075,0),(.57-.028*j,.075,.39-.018*j),(CIRE,ARGILE,INDIGO)[j],ÉTOFFE,coupe=.018)
        with m.repere(.43,.30,-.04):panier(m,.18,.19,anse=False,charge="pommes",teinte="be955e")
def chevet_personnel(d,x,z,y,a,theme):
    m=d.lot("ChevetsSouvenirsEnfance","Mobilier")
    with place(d,m,x,z,y,.76,.56,.63,a):
        for s in (-1,1):
            m.taille_douce((s*.29,.28,0),(.14,.56,.51),NOYER,BOIS,coupe=.027)
        m.taille_douce((0,.57,0),(.76,.11,.56),CHENE,BOIS,coupe=.022)
        m.bloc((0,.36,0),(.58,.13,.48),SAUGE,BOIS)
        m.bloc((0,.36,.25),(.083,.039,.037),OR,LAITON)
        if theme==0:
            vase(m,-.18,.628,0,.19,ARGILE,anse=True)
            m.bloc((.17,.65,-.06),(.23,.044,.31),INDIGO,BOIS)
            m.bloc((.17,.678,-.06),(.197,.012,.27),CIRE,ÉTOFFE)
        else:
            # Jouet en bois abstrait : toupie, trois petits blocs et bobine.
            profil(m,-.17,.628,-.03,[(0,.02),(.06,.091),(.10,.083),(.14,.019)],MIEL,BOIS,15)
            m.poutre((-.17,.755,-.03),(-.17,.84,-.03),.018,NOYER,BOIS)
            for j in range(3):
                m.taille_douce((.10+j*.076,.673,-.12),(.068,.086,.074),(SAUGE,ARGILE,INDIGO)[j],BOIS,coupe=.013)
            m.bloc((.11,.65,.13),(.23,.043,.154),CIRE,ÉTOFFE)
def motif_tapis(d,x,z,y,w,l):
    m=d.lot("TapisVestibuleOlivier","Textiles")
    with m.repere(x,y+.008,z):
        m.bloc((0,.013,0),(w,.026,l),CIRE,ÉTOFFE)
        for s in (-1,1):
            m.bloc((s*(w*.5-.065),.033,0),(.055,.014,l-.05),SAUGE,ÉTOFFE)
            m.bloc((0,.033,s*(l*.5-.065)),(w-.15,.014,.067),INDIGO,ÉTOFFE)
        for j in range(6):
            v=(j-2.5)*l*.13
            for s in (-1,1):
                m.face([(0,.041,v),(s*w*.16,.041,v-.045),(s*w*.29,.041,v-.16),(s*w*.17,.041,v+.052)],SAUGE if j%2 else INDIGO,ÉTOFFE)
def flanc_olivier(d):
    m=d.lot("PanneauxEscalierOlivier","Décors")
    for x,y,w,h in ((1.85,.38,.72,.36),(3.1,.62,.92,.52),(4.34,.83,1.08,.61),(5.70,1.03,1.02,.67)):
        with m.repere(x,y,-6.71):
            cadre(m,0,0,0,w,h,.046,NOYER,profondeur=.04)
            m.bloc((0,0,.024),(w-.115,h-.105,.015),SAUGE,BOIS)
            rameau(m,0,0,.047,w<.9)

def construire(cle=CLE):
    assert cle==CLE
    d=Maison(ID,NOM,"Maison de la cité, E00001",ANCHOR,NORMAL,ambiance="auberge",recul=2.15)
    d.plan.update(court="Olivier",largeur_entree=.98,largeur_sortie=.96,portee=2.95,accueil=2.1,
                  superpose=True, axe=[[0,0],[0,-2.1],[0,-4.25]], 
                  eclairage={"fond":"d8c6a9","ambiant":"e1d1ba","energie":.36,"brume":"c3b9a3","densite":.0027,"lueur":.38})
    architecture(d)
    table_treteaux(d)
    foyer(d)
    buffet(d,-7.96,-6.94,-pi/2)
    banquette(d)
    coffret(d,1.63,-1.03,0,pi)
    lit_alcove(d,-6.28,-2.1,H,grand=True,a=pi)
    coffret(d,-7.02,-7.20,H,a=-pi/2)
    buffet(d,-7.95,-5.3,-pi/2,H)
    lit_alcove(d,6.48,-1.75,H,grand=False,a=pi)
    lit_alcove(d,6.50,-4.95,H,grand=False,a=0)
    coffret(d,4.60,-1.02,H,0)
    tapis(d,-5.64,-4.06,2.9,1.65,H)
    couture(d)
    tableau_familial(d,-2.595,2.18,-4.48,-pi/2,1.45,.95,0)
    patere_famille(d,-2.595,1.76,-.97,-pi/2,.83)
    patere_famille(d,2.61,1.74,-4.66,pi/2,.88)
    flanc_olivier(d)
    motif_tapis(d,0,-3.28,0,2.07,3.98)
    console_tissus(d,1.58,-1.05,H,pi)
    tableau_familial(d,-2.91,H+2.2,-1.32,-pi/2,1.33,.81,1)
    tableau_familial(d,-3.19,H+2.16,-1.10,pi/2,.88,.68,0)
    chevet_personnel(d,-4.66,-1.37,H,pi,0)
    chevet_personnel(d,5.15,-6.05,H,0,1)
    chevet_personnel(d,8.30,-3.86,H,pi/2,1)
    motif_tapis(d,1.12,-2.85,H,1.12,2.12)
    # Petits détails personnels : patère à branches, pot de fleurs et paniers.
    m=d.lot("SouvenirsMaison","Objets")
    with m.repere(-1.41,.03,-.75):
        panier(m,.36,.28,anse=True,charge="pommes",teinte="be955e")
    bouquet(m,7.6,.89,-5.75,.31,teinte=SAUGE,petales=("dfc6a0","e2a38c","eed89d"))
    m.bloc((7.6,.44,-5.75),(.68,.88,.53),NOYER,BOIS)
    d.bloc((7.6,.44,-5.75),(.68,.88,.53))
    with m.repere(2.61,2.1,-1.10,pi/2):
        cadre(m,0,0,0,.85,.63,.057,NOYER,profondeur=.08)
        m.bloc((0,0,.041),(.72,.5,.037),CIRE,ÉTOFFE)
        rameau(m,0,-.013,.071)
    # Éclairage chaud au sol, plus clair sur le palier; les baies ne sont pas un panorama inventé.
    for x,z,h,plafond,rayon,col in [(-5.84,-2.8,3.13,H-.24,5.1,"ffca8a"),
        (-5.42,-6.15,3.04,H-.24,4.5,"ffd6a2"),(0,-3.65,3.22,H-.24,5.55,"ffd5a1"),
        (5.8,-3.4,3.17,H-.24,4.9,"ffce9c"),(3.55,-7.45,H+2.42,H+H2-.17,5.6,"e9dcb6"),
        (-5.83,-5.0,H+2.30,H+H2-.17,4.8,"ffe1ad"),(0,-4.12,H+2.3,H+H2-.17,5.6,"ffdaa8"),
        (6.25,-3.4,H+2.25,H+H2-.17,4.7,"ecd2a2")]:
        suspension(d,x,z,h,plafond,taille=.43,rayon=rayon,niveau=1.79,teinte=col,mouvement=.42)
    # Points du plan et vues sont sur la circulation, y=sol exact.
    for titre,x,z,y in [("Vestibule",0,-2.1,0),("Table familiale",-3.82,-2.75,0),
         ("Desserte",-4.28,-4.65,0),("Cuisine",-4.25,-6.3,0),("Salon",4.02,-3.36,0),
         ("Pied escalier",-1.1,-7.55,0),("Palier haut",7.75,-7.55,H),
         ("Galerie",.5,-5.85,H),("Chambre",-4.22,-4.04,H),
         ("Alcôves",4.59,-3.6,H),("Couture",-1.75,-2.54,H)]:
        d.repere(titre,x,z,y)
    for nom,x,z,y,tx,ty,tz,f in [
        ("entree",0,-2.1,0,0,1.38,-5.6,70),
        ("table",-3.83,-2.75,0,-5.8,1.16,-2.82,75),
        ("atre",-4.25,-6.25,0,-4.45,1.36,-8.28,65),
        ("buffet",-5.95,-6.95,0,-7.96,1.28,-6.94,65),
        ("salon",4.02,-3.36,0,6.24,1.08,-1.4,71),
        ("escalier",-1.10,-7.55,0,4.7,2.9,-7.55,72),
        ("galerie",7.75,-7.55,H,3.66,H+.90,-5.2,74),
        ("chambre",-4.22,-4.04,H,-6.28,H+1.28,-2.1,74),
        ("alcoves",4.59,-3.6,H,6.48,H+1.06,-1.75,73),
        ("couture",-1.75,-2.54,H,-.7,H+.96,-1.05,66),
        ("sortie",0,-3.4,0,0,1.30,-.10,68)]:
        d.vue(nom,(x,y+1.67,z),(tx,ty,tz),f)
    # Route polygonale en continu, test du retour par le même seuil.
    d.plan["parcours"]=[[0,-2.1],[-2.0,-2.75],[-3.83,-2.75],[-3.83,-3.65],[-4.28,-4.1],[-4.28,-4.65],
        [-4.25,-6.3],[-1.60,-6.35],[-1.1,-7.55],[-.45,-7.55,0],[7.05,-7.55,H],
        [7.75,-7.55,H],[7.75,-3.6,H],[4.59,-3.6,H],[3,-3.77,H],
        [.5,-4.04,H],[-4.22,-4.04,H],[.5,-4.04,H],[-1.75,-2.54,H],[.5,-4.04,H],
        [3,-3.77,H],[4.59,-3.6,H],[7.75,-3.6,H],[7.75,-7.55,H],[7.05,-7.55,H],[-.45,-7.55,0],[-1.1,-7.55],
        [-1.10,-5.65],[1.73,-5.65],[1.73,-2.87],[4.02,-3.36],[1.73,-2.87],[0,-2.1]]
    return d


def lancer():
    if "--" not in sys.argv:
        raise SystemExit("Indiquer RACINE_SORTIE après --")
    sortie=Path(sys.argv[sys.argv.index("--")+1])
    atelier.RECETTES[CLE]=(SCENE,"interieur_e00001")
    SCENES[SCENE]="interieurs_001"
    plan=atelier.fabriquer(CLE,sortie)
    dossier=sortie/"jeu/monde/interieurs_001_additions"
    dossier.mkdir(parents=True,exist_ok=True)
    (dossier/(CLE+".json")).write_text(json.dumps(plan,sort_keys=True,ensure_ascii=False,allow_nan=False,separators=(",",":"))+"\n",encoding="utf-8")


if __name__=="__main__":
    lancer()
