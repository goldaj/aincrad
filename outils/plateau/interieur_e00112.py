"""E00112 - Maison des petits conteurs, invention non canonique."""
import sys,json,os
from pathlib import Path
from math import pi,tau,sin,cos
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
if os.getenv("AINCRAD_RECETTES"):sys.path.append(os.environ["AINCRAD_RECETTES"])
import interieurs_001_blender as atelier
from interieurs_001_blender import Interieur,profil,cercle,cadre,losange
from ensembles_blender import SCENES
from charpente_logis import Baie as _Baie,mur,huis,sol,poutres,garde,escalier,suspension,place,croisee,point
from mobilier_interieur import lame,cierge,vase,parchemin
from objets_logis import panier,linge
from maillage import BOIS,CHAUX,GRÈS,BLOC,FER,LAITON,ÉTOFFE,ÉMAIL,PLEIN,VITRE,melange
KEY="e00112";ID=100112;SCENE="E00112";NOM="Maison des petits conteurs"
W,D=18.054399345,8.809930985;H,H2=3.448225288,2.986349386
ANCHOR=(2725.422500458,1250.907762756);NORMAL=(.307024443,-.951701629)
ETAGES=(0,H,H+H2)
X0,X1=-W/2+.24,W/2-.24;Z0,Z1=-.15,-D+.24
IVOIRE="e6dfc9";MAUVE="88644e";PRUNE="76574c";PIN="c49c64";NOYER="775039";CUIVRE="bf8953";CORDE="d0b38c";LIN="e1cfae";TERRE="b79259";FERNOIR="44413f";PIERRE="c7b49e"
PLANCHES=("bc9b71","c4ab80","b79665","c9ac85","bfa47b")
DALLES=("b49b87","baa58e","c5ae98","bd9d85","ac917d")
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
    sx,sz,sy=W/16.64,D/10.24,H/3.591
    u=-span*((i+.5)/nb-.5)
    w=min(1.37,(16.64 if cote%2==0 else 10.24)/nb*.426)*(sx if cote%2==0 else sz)
    typ="clos" if (i+44+cote*5+n*3)%11==3 else "jour"
    if typ=="jour" and (cote in (0,1,3) or n>0):
        typ="journu"
    return Baie(u,w,(1.937 if n==0 else 1.548)*sy,(1.481 if n==0 else 1.376)*sy,typ,
          f"{'Avant' if cote%2==0 else 'Pignon'}{int(n>0)}{typ.capitalize()}",
          MAUVE if n==0 else TERRE)
def tremie(d,y,x0,x1,z0,z1,ton):
    sol(d,X0,X1,z1,Z0,y=y,teintes=ton)
    sol(d,X0,x0,z0,z1,y=y,teintes=ton)
    sol(d,x1,X1,z0,z1,y=y,teintes=ton)
    sol(d,X0,X1,Z1,z0,y=y,teintes=ton)
    m=d.lot("BalustresConteurs","Charpente")
    for z in (z0,z1):
        with m.repere((x0+x1)/2,y,z):garde(m,x1-x0,haut=1.02,barre=MAUVE,ornes=False)
        d.bloc(((x0+x1)/2,y+.49,z),(x1-x0,.96,.095),plan=False)
    pied=x0 if y==H else x1
    with m.repere(pied,y,(z0+z1)/2,pi/2):garde(m,z1-z0-.22,haut=1.02,barre=MAUVE,ornes=False)
    d.bloc((pied,y+.49,(z0+z1)/2),(.10,.96,z1-z0),plan=False)




LAGON="88644e";EAU="80b1b2";LIN="e3d6b8";BRUN="775447";TERRE="ad7965";MIEL="ceab73";PIERRE="d0c7b1";SAUGE="78927f"
A=-4.3;B=4.4;ZA=-7.20;ZB=-4.72;E=.89;U=H+H2
AMBRE="d7a35f";PRUNE="79536d";PAPYRUS="f1ddb0";SAUGE="878b76";NOYER="644f46";IVOIRE="eee4ce";LIN="dbc59e";TERRE="b57b4d"
OLIVE="737746";PAILLE="d8c38c";LIN="ead8b8";BRUN="695246";PIERRE="d0c7ae";TERRE="b57d5a";NOYER="715746";FEUILLES=("617c44","74904c","88a45b","9bb76b","50763b")
AZUR="4b8ea9";EMERAUDE="4e967d";AMBRE="d3a252";SABLE="eadbc1";NOYER="6f5042";LIN="e8d4b0";CUIVRE="bd9560";CIEL="c6d9d4";TERRE="b87a4d";VERRES=(AZUR,EMERAUDE,AMBRE,"b78a94")
NUIT="485e75";OCRE="c18450";OLIVE="778557";LIN="e7d4b0";NOYER="654b3e";PIN="c6a579";SABLE="eee2c9";TERRE="b57d5f";CUIVRE="ba955b"
def architecture(d):
    x=W/2-.12;a=-.10;b=-D+.12
    for n,y in enumerate(ETAGES):
        ht=H if n==0 else H2
        for cote in range(4):
            span=W if cote%2==0 else D;nb=(5,2,4,2)[cote]
            baies=[fenetre(n,cote,i,span,nb) for i in range(nb) if not(cote==0 and n==0 and i==2)]
            if cote==0 and n==0:baies.append(huis(0,2.452099911,2.632980713,ferme=True,modele="Conteurs",couleur=NUIT))
            ox,oz,largeur,angle=((0,a,W-.24,pi),(x,(a+b)/2,D-.43,pi/2),(0,b,W-.24,0),(-x,(a+b)/2,D-.43,-pi/2))[cote]
            mur(d,ox,oz,largeur,ht,y=y,a=angle,baies=baies,ton=SABLE,bois=NUIT if n==0 else OLIVE,lambris=.74 if n==0 else .60,ep=.19)
    sol(d,X0,0,Z1,Z0,teintes=("bc9b71","c4ab80","b79665","c9ac85","bfa47b"))
    sol(d,0,X1,Z1,Z0,teintes=("b49b87","baa58e","c5ae98","bd9d85","ac917d"),mat=GRÈS,module=(.49,.47))
    tremie(d,H,A,B,ZA-E,ZA+E,PLANCHES)
    escalier(d,A,B,ZA,1.58,H,n=19,ouvert=False,retour=None,couleur=OCRE)
    tremie(d,U,A,B,ZB-E,ZB+E,PLANCHES)
    escalier(d,B,A,ZB,1.58,U,bas=H,n=16,ouvert=False,retour=None,couleur=NUIT)
    poutres(d,X0,X1,ZA+E+.15,Z0,H-.34,fermer=False,ton=NOYER,portee=1.94,aisseliers=True)
    poutres(d,X0,X1,ZB+E+.15,Z0,U-.31,fermer=False,ton=NOYER,portee=1.79,aisseliers=False)
    poutres(d,X0,X1,Z1,Z0,U+H2-.18,fermer=True,ton=NOYER,portee=1.67,aisseliers=False)
    for y in (H,U):
        for xw in (-3.15,3.15):
            mur(d,xw,-1.785,3.20,H2-.20,y=y,a=pi/2,cloison=True,ep=.18,bois=NUIT,lambris=.66,
                baies=[huis(-.03,1.74,2.29,modele=f"AlcoveConteurs{int(y>H)}{int(xw>0)}")])
    m=d.lot("FriseHistoiresEscalier","Ornement")
    for x,z,y,hh in [(A+1.6,ZA+.888,0,H),(A+3.45,ZA+.888,0,H),(A+5.25,ZA+.888,0,H),(A+7.0,ZA+.888,0,H),
       (B-1.6,ZB+.888,H,H2),(B-3.45,ZB+.888,H,H2),(B-5.3,ZB+.888,H,H2),(B-7.5,ZB+.888,H,H2)]:
        t=abs(x-(A if y==0 else B))/(B-A);yy=y+.20+hh*t*.30
        m.taille_douce((x,yy,z),(.68,.35,.035),NUIT,BOIS,coupe=.019)
        for k in (-1,0,1):
            u=x+k*.18;m.face([(u-.045,yy,z+.022),(u,yy+.096,z+.022),(u+.045,yy,z+.022),(u,yy-.096,z+.022)],LIN,BOIS)
def figurine(m,v):
    # Petits personnages fictifs et non animés, silhouettes de jouets sculptés.
    ton=(OCRE,NUIT,OLIVE)[v]
    if v==0:
        # Renard de conte : museau et deux oreilles triangulaires bois.
        m.boule((0,.17,0),(.098,.14,.064),ton,BOIS,14,8)
        m.boule((0,.30,.015),(.089,.070,.078),OCRE,BOIS,14,8)
        for u in (-.062,.062):
            m.face([(u-.043,.31,.016),(u,.43,.018),(u+.038,.31,.016)],NOYER,BOIS)
        m.boule((0,.288,.084),(.035,.025,.039),LIN,BOIS,12,6)
        m.boule((0,.288,.113),(.015,.012,.012),NOYER,BOIS,10,5)
    elif v==1:
        # Voyageur miniature entièrement inventé.
        m.taille_douce((0,.15,0),(.15,.26,.12),ton,BOIS,coupe=.023)
        m.boule((0,.31,0),(.067,.07,.061),LIN,BOIS,15,8)
        profil(m,0,.365,0,[(0,.092),(.025,.092),(.076,.056),(.084,.048)],OCRE,BOIS,13)
        for u in (-.10,.10):m.poutre((u*.55,.23,0),(u,.12,.02),.038,NOYER,BOIS)
    else:
        # Hibou de bois, ailes gravées et grands yeux de perles.
        m.boule((0,.18,0),(.10,.16,.075),ton,BOIS,16,8)
        for u in (-.065,.065):
            m.boule((u,.21,.03),(.052,.105,.043),NOYER,BOIS,13,7)
            m.boule((u*.63,.29,.067),(.038,.041,.016),LIN,BOIS,12,6)
            m.boule((u*.63,.29,.080),(.013,.015,.008),NUIT,BOIS,11,6)
        m.face([(-.025,.264,.075),(0,.224,.098),(.025,.264,.075)],OCRE,BOIS)
    for u in (-.045,.045):m.bloc((u,.025,.018),(.064,.05,.077),NOYER,BOIS)
def theatre(d,x,z,y,a):
    m=d.lot("PetitTheatreFamilialConteurs","Mobilier")
    with place(d,m,x,z,y,2.55,.97,2.10,a):
        m.taille_douce((0,.32,0),(2.55,.56,.87),NOYER,BOIS,coupe=.045,k=2)
        m.taille_douce((0,.64,0),(2.55,.14,.97),PIN,BOIS,coupe=.038)
        for u in (-1.20,1.20):
            m.taille_douce((u,1.36,-.22),(.16,1.48,.54),NOYER,BOIS,coupe=.032)
        m.taille_douce((0,2.02,-.16),(2.55,.16,.66),NOYER,BOIS,coupe=.030)
        m.bloc((0,1.38,-.40),(2.39,1.34,.08),NUIT,BOIS)
        # Paysage de conte sur planches séparées en arrière de la scène.
        for u in (-.74,.10,.64):
            m.face([(u-.25,.76,-.348),(u,1.43,-.348),(u+.25,.76,-.348)],OLIVE,BOIS)
            m.face([(u-.19,.76,-.342),(u,1.26,-.342),(u+.19,.76,-.342)],OCRE,BOIS)
        m.boule((.62,1.68,-.333),(.14,.14,.014),LIN,BOIS,16,8)
        # Drapés internes minces, éloignés de toute croisée et des jouets.
        for u in (-.94,.94):
            for i in range(6):
                xx=u+(i-2.5)*.068
                m.boule((xx,1.38,.29),(.046,.55,.031),melange(OCRE,.93+.09*sin(i)),ÉTOFFE,14,7)
        for u in (-.65,0,.65):
            with m.repere(u,.715,.07):figurine(m,0 if u<0 else 1 if u==0 else 2)
        for u in (-.73,0,.73):
            m.taille_douce((u,.32,.449),(.44,.24,.046),NUIT,BOIS,coupe=.024)
            m.face([(u-.08,.32,.477),(u,.43,.477),(u+.08,.32,.477),(u,.21,.477)],LIN,BOIS)
def meuble_livres(d,x,z,y,a,w,v):
    m=d.lot("BibliothequesConteursChantsBois","Mobilier")
    with place(d,m,x,z,y,w,.67,1.92,a):
        for u in (-w*.5+.07,w*.5-.07):m.taille_douce((u,.93,0),(.14,1.86,.65),NOYER,BOIS,coupe=.027)
        m.bloc((0,.89,-.30),(w-.16,1.63,.065),NUIT,BOIS)
        for j in range(3):
            yy=.20+j*.51
            m.taille_douce((0,yy,0),(w,.115,.67),PIN,BOIS,coupe=.027)
            for k in range(4):
                u=((k+.5)/4-.5)*w*.78
                if j==2 and k%2==1:
                    d.serie("FigurineConteur"+str((k+v)%3),point((x,y,z),a,u,yy+.064,0),a,figurine,(k+v)%3)
                else:
                    for q in range(3):
                        uu=u+(q-1)*.105;hh=.28+.035*((q+k)%3)
                        m.taille_douce((uu,yy+.062+hh/2,0),(.098,hh,.36),(OLIVE,NUIT,TERRE)[(q+j+v)%3],BOIS,coupe=.013)
        m.taille_douce((0,1.84,0),(w+.04,.14,.67),NOYER,BOIS,coupe=.025)
def banc(d,x,z,y,a,w,v):
    m=d.lot("BanquettesConteursCoussins","Mobilier")
    with place(d,m,x,z,y,w,.80,1.03,a):
        m.taille_douce((0,.26,0),(w,.43,.74),NOYER,BOIS,coupe=.038,k=2)
        m.taille_douce((0,.48,0),(w,.16,.80),PIN,BOIS,coupe=.035)
        m.taille_douce((0,.77,-.32),(w-.05,.47,.12),NOYER,BOIS,coupe=.027)
        for j in range(4):
            u=((j+.5)/4-.5)*w*.84
            m.boule((u,.60,.03),(w*.10,.075,.28),(OCRE,LIN,NUIT,OLIVE)[(j+v)%4],ÉTOFFE,17,8)
            m.boule((u,.82,-.24),(w*.078,.13,.029),LIN if j%2 else NUIT,ÉTOFFE,16,9)
def table(d,x,z,y,a,w):
    m=d.lot("TableConteursTressesBois","Mobilier")
    with place(d,m,x,z,y,w,1.22,.96,a):
        for u in (-w*.39,w*.39):
            for zz in (-.45,.45):
                m.poutre((u,.03,zz),(u*.83,.39,zz*.85),.09,NOYER,BOIS)
                m.poutre((u*.83,.39,zz*.85),(u,.78,zz),.083,NOYER,BOIS)
        m.taille_douce((0,.84,0),(w,.14,1.22),PIN,BOIS,coupe=.037,k=2)
        m.bloc((0,.916,0),(w*.77,.024,.35),NUIT,ÉTOFFE)
        for u in (-w*.29,w*.29):
            profil(m,u,.935,.28,[(0,.12),(.04,.17),(.069,.183)],SABLE,ÉMAIL,17)
            m.boule((u,.997,.28),(.10,.039,.096),OCRE,GRÈS,14,7)
        vase(m,0,.933,-.10,.32,OLIVE,anse=True)
def console(d,x,z,y,a,w,v):
    m=d.lot("ConsolesConteursCarnetsEtBoites","Mobilier")
    with place(d,m,x,z,y,w,.69,.92,a):
        m.taille_douce((0,.41,0),(w,.79,.64),NOYER,BOIS,coupe=.035)
        m.taille_douce((0,.84,0),(w,.14,.69),PIN,BOIS,coupe=.027)
        for i in range(3):
            u=(i-1)*w*.28
            m.taille_douce((u,.44,.328),(w*.25,.50,.044),OLIVE if i%2 else NUIT,BOIS,coupe=.027)
            m.boule((u,.46,.36),(.032,.024,.016),CUIVRE,LAITON,12,5)
        parchemin(m,-w*.22,.914,0,.49,.33,ouvert=True,teinte=NUIT)
        with m.repere(w*.26,.914,0):figurine(m,v%3)
def lit(d,x,z,y,a,grand,v):
    m=d.lot("LitConteursArcheTilleul" if grand else "LitConteursEnfantNuit","Mobilier")
    w,l=(1.87,2.21) if grand else (1.38,2.10)
    with place(d,m,x,z,y,w,l,1.24,a):
        for u in (-w*.45,w*.45):
            for zz in (-l*.44,l*.44):
                h=1.17 if zz<0 else .71
                m.taille_douce((u,h/2,zz),(.12,h,.13),NOYER,BOIS,coupe=.023)
        m.taille_douce((0,.37,0),(w,.26,l),NOYER,BOIS,coupe=.034)
        m.taille_douce((0,.58,0),(w-.17,.18,l-.16),IVOIRE,ÉTOFFE,coupe=.044,k=2)
        m.taille_douce((0,.706,.23),(w-.21,.086,l*.65),NUIT if v==0 else OCRE,ÉTOFFE,coupe=.034)
        if grand:
            for u in (-w*.22,w*.22):m.boule((u,.77,-l*.28),(w*.20,.09,.26),LIN,ÉTOFFE,18,8)
            m.taille_douce((0,.96,-l*.44),(w-.10,.35,.075),NOYER,BOIS,coupe=.034)
            for u in (-w*.28,0,w*.28):m.face([(u-.055,.96,-l*.44+.046),(u,1.10,-l*.44+.046),(u+.055,.96,-l*.44+.046),(u,.81,-l*.44+.046)],LIN,BOIS)
        else:
            m.boule((0,.77,-l*.28),(w*.39,.09,.24),LIN,ÉTOFFE,18,8)
            for i in range(5):
                u=(i-2)*w*.16
                m.taille_douce((u,.92,-l*.44),(.165,.33+.15*(1-abs(i-2)/2),.08),NOYER,BOIS,coupe=.031,k=2)
            with m.repere(.12,.77,l*.31):figurine(m,0)
def panneau(d,x,y,z,a,w,h,v):
    m=d.lot("TableauxContesFictifs","Ornement")
    with m.repere(x,y,z,a):
        m.taille_douce((0,0,-.035),(w,h,.065),NOYER,BOIS,coupe=.026)
        m.bloc((0,0,.007),(w-.08,h-.08,.02),NUIT if v%2 else LIN,ÉTOFFE)
        for k in range(3):
            u=(k-1)*w*.24
            m.face([(u-w*.09,-h*.23,.025),(u,h*.27,.025),(u+w*.09,-h*.23,.025)],OLIVE if v%2 else OCRE,ÉTOFFE)
        m.boule((w*.31,h*.28,.027),(.049,.054,.013),LIN if v%2 else OCRE,BOIS,12,6)
def tapis(d,x,z,y,w,l,v):
    m=d.lot("TapisContesMontagnes","Textiles")
    ton=(OLIVE,NUIT,OCRE)[v]
    with m.repere(x,y+.008,z):
        m.bloc((0,.014,0),(w,.028,l),ton,ÉTOFFE)
        for u in (-w*.46,w*.46):m.bloc((u,.031,0),(.05,.013,l-.05),LIN,ÉTOFFE)
        for k in range(6):
            zz=((k+.5)/6-.5)*l*.82
            for u in (-w*.24,w*.24):
                m.face([(u-.11,.039,zz+.05),(u,.039,zz-.095),(u+.11,.039,zz+.05)],LIN,ÉTOFFE)

def construire(cle=KEY):
    assert cle==KEY
    d=Maison(ID,NOM,"Maison des petits conteurs, E00112",ANCHOR,NORMAL,ambiance="ferme",recul=2.09)
    d.plan.update(court="Petits conteurs",superpose=True,largeur_entree=1.10,largeur_sortie=1.05,portee=2.90,accueil=2.08,orientation_accueil=1.495,
        axe=[[0,0],[0,-2.08],[0,-4.8]],eclairage={"fond":"dfd6bf","ambiant":"e7e5d6","energie":.45,"brume":"d6d4bd","densite":.0024,"lueur":.35})
    architecture(d)
    theatre(d,-7.10,-2.62,0,-pi/2)
    banc(d,-4.45,-2.62,0,pi/2,2.52,0)
    meuble_livres(d,-8.10,-4.55,0,-pi/2,2.32,1)
    console(d,-7.45,-7.85,0,0,1.90,2)
    table(d,6.45,-2.65,0,0,2.94)
    banc(d,6.45,-.95,0,pi,2.65,1)
    banc(d,6.45,-4.18,0,0,2.65,2)
    console(d,7.00,-7.78,0,0,2.35,0)
    meuble_livres(d,8.10,-5.72,0,pi/2,1.96,2)
    console(d,2.25,-.84,0,pi,1.54,1)
    panneau(d,-2.29,1.92,-.30,pi,.64,.65,0);panneau(d,2.29,1.92,-.30,pi,.64,.65,1)
    panneau(d,-8.60,1.92,-4.35,-pi/2,.83,.68,2);panneau(d,8.60,1.92,-4.35,pi/2,.83,.68,1)
    tapis(d,0,-2.5,0,2.7,3.10,0)
    tapis(d,-5.75,-2.62,0,1.60,2.85,1)
    # Chambre des parents et chambre enfant : lit plein à arche vs lattes/figurine.
    lit(d,-6.40,-1.74,H,pi,True,0)
    console(d,-4.60,-1.12,H,pi,1.70,0)
    lit(d,6.45,-1.70,H,pi,False,1)
    console(d,4.62,-1.12,H,pi,1.62,1)
    banc(d,0,-.96,H,pi,2.20,0)
    panneau(d,-2.23,H+1.79,-.30,pi,.64,.67,0);panneau(d,2.23,H+1.79,-.30,pi,.64,.67,1)
    panneau(d,-8.60,H+1.87,-4.35,-pi/2,.83,.70,2);panneau(d,8.60,H+1.87,-4.35,pi/2,.83,.70,1)
    panneau(d,0,H+1.83,-D+.30,0,1.32,.81,2)
    tapis(d,0,-2.13,H,2.62,2.85,1)
    # Cabinet de lecture et petite collection des contes à l'étage haut.
    meuble_livres(d,-6.35,-.83,U,pi,2.70,0)
    banc(d,-6.35,-3.02,U,0,2.20,1)
    console(d,6.40,-.84,U,pi,2.80,2)
    banc(d,6.40,-3.03,U,0,2.23,0)
    banc(d,0,-.96,U,pi,2.20,2)
    meuble_livres(d,-6.50,-7.85,U,0,2.85,1)
    console(d,6.30,-7.86,U,0,2.85,0)
    console(d,0,-7.86,U,0,2.70,1)
    panneau(d,-2.23,U+1.79,-.30,pi,.64,.67,1);panneau(d,2.23,U+1.79,-.30,pi,.64,.67,0)
    panneau(d,-8.60,U+1.87,-4.35,-pi/2,.83,.70,2);panneau(d,8.60,U+1.87,-4.35,pi/2,.83,.70,1)
    panneau(d,0,U+1.83,-D+.30,0,1.32,.81,0)
    tapis(d,0,-2.2,U,2.6,2.25,2)
    tapis(d,0,-6.34,U,3.50,.95,0)
    for x,z,p,t,r,e in [(0,-2.5,H,"f4e3bf",5.2,1.76),(-6.4,-2.65,H,"f4d8aa",5.1,1.80),(6.45,-2.65,H,"f7e1b5",5.1,1.8),
       (-6.5,-5.4,H,"f3ddbb",4.7,1.52),(6.5,-5.8,H,"f4dcaa",4.7,1.58),
       (-6.4,-2.0,U,"f3e5b7",4.7,1.66),(0,-2.0,U,"e5e9d8",4.7,1.62),(6.45,-2.0,U,"f5deb9",4.7,1.66),
       (-6.35,-1.9,U+H2,"f4e3bd",4.7,1.63),(0,-1.9,U+H2,"e6e9dc",4.7,1.58),(6.4,-1.95,U+H2,"f4e1b9",4.7,1.65),
       (-6.50,-6.7,U+H2,"e6e9db",4.7,1.55),(1.6,-6.7,U+H2,"f4e4b7",4.6,1.50),(6.3,-6.7,U+H2,"f3e0c3",4.6,1.46)]:
        suspension(d,x,z,p-.80,p-.25,taille=.36,rayon=r,niveau=e,teinte=t,mouvement=.28)
    stations=[("Entrée",0,-2.08,0),("Théâtre",-5.68,-2.62,0),("Livres",-7.05,-4.85,0),("Repas",4.55,-2.65,0),("Souvenirs",6.83,-6.88,0),
       ("Pied de volée",-5.35,ZA,0),("Palier",5.45,ZA,H),("Galerie",5.45,ZB,H),("Chambre parent",-4.90,-1.82,H),("Chambre enfant",4.88,-1.82,H),
       ("Palier deux",-5.35,ZB,U),("Bibliothèque",-6.35,-2.10,U),("Histoires",6.40,-2.08,U),("Réserve",-6.5,-6.62,U),("Souvenirs haut",6.3,-6.62,U)]
    for name,x,z,y in stations:d.repere(name,x,z,y)
    vues=[("entree",0,-2.08,0,-7.10,1.35,-2.62,74),("theatre",-5.68,-2.62,0,-7.10,1.32,-2.62,73),("livres",-7.05,-4.85,0,-8.10,1.18,-4.55,73),("repas",4.55,-2.65,0,6.45,1.07,-2.65,73),("souvenirs",6.83,-6.88,0,7.0,1.1,-7.95,73),
      ("montee",-5.35,ZA,0,0,1.9,ZA,74),("palier",5.45,ZA,H,5.45,H+1.34,-3.5,74),("parents",-4.90,-1.82,H,-6.4,H+1.06,-1.74,74),("enfant",4.88,-1.82,H,6.45,H+1.06,-1.7,74),("montee2",5.45,ZB,H,0,H+1.65,ZB,75),
      ("bibliotheque",-6.35,-2.10,U,-6.35,U+1.25,-.83,73),("histoires",6.4,-2.08,U,6.4,U+1.10,-.84,73),("reserve",-6.5,-6.62,U,-6.5,U+1.28,-7.85,73),("souvenirs-haut",6.3,-6.62,U,6.3,U+1.10,-7.86,73),("sortie",0,-4.3,0,0,1.3,-.10,72)]
    for n,x,z,y,tx,ty,tz,f in vues:d.vue(n,(x,y+1.67,z),(tx,ty,tz),f)
    d.plan["parcours"]=[[0,-2.08],[4.55,-2.65],[4.55,-5.10],[6.83,-5.10],[6.83,-6.88],[5.05,-6.88],[5.05,-5.10],[4.55,-5.10],[0,-5.10],[-5.68,-4.28],[-5.68,-2.62],[-5.68,-4.28],[-5.68,-4.85],[-7.05,-4.85],[-5.68,-4.85],[-5.35,-5.85],[-5.35,ZA],[A,ZA,0],[B,ZA,H],[5.45,ZA,H],[5.45,ZB,H],[5.35,ZB,H],[5.35,-1.82,H],[4.88,-1.82,H],[0,-1.82,H],[-4.90,-1.82,H],[0,-1.82,H],[4.88,-1.82,H],[5.35,-1.82,H],[5.35,ZB,H],[5.45,ZB,H],[B,ZB,H],[A,ZB,U],[-5.35,ZB,U],[-5.35,-3.79,U],[-4.90,-3.79,U],[-4.90,-1.82,U],[-6.35,-2.10,U],[0,-1.82,U],[6.40,-2.08,U],[0,-1.82,U],[-4.90,-1.82,U],[-4.90,-3.79,U],[-5.35,-3.79,U],[-5.35,ZB,U],[-5.35,-6.62,U],[-6.5,-6.62,U],[-5.35,-6.62,U],[6.3,-6.62,U],[-5.35,-6.62,U],[-5.35,ZB,U],[A,ZB,U],[B,ZB,H],[5.45,ZB,H],[5.45,ZA,H],[B,ZA,H],[A,ZA,0],[-5.35,ZA],[-5.35,-5.85],[0,-5.85],[0,-2.08]]
    return d

def lancer():
    if "--" not in sys.argv:raise SystemExit("Indiquer RACINE_SORTIE après --")
    sortie=Path(sys.argv[sys.argv.index("--")+1])
    atelier.RECETTES[KEY]=(SCENE,"interieur_e00112");SCENES[SCENE]="interieurs_001"
    plan=atelier.fabriquer(KEY,sortie)
    dossier=sortie/"jeu/monde/interieurs_001_additions";dossier.mkdir(parents=True,exist_ok=True)
    (dossier/(KEY+".json")).write_text(json.dumps(plan,sort_keys=True,ensure_ascii=False,allow_nan=False,separators=(",",":"))+"\n",encoding="utf-8",newline="\n")
if __name__=="__main__":lancer()
