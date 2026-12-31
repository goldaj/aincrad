"""E00014, logement communautaire original ; aucune prétention canonique."""
import sys,json,os
from pathlib import Path
from math import pi,tau,sin,cos
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
if os.getenv("AINCRAD_RECETTES"):sys.path.append(os.environ["AINCRAD_RECETTES"])
import interieurs_001_blender as atelier
from interieurs_001_blender import Interieur, profil,cercle,cadre,losange,flamme
from ensembles_blender import SCENES
from charpente_logis import Baie as _Baie,mur,huis,sol,poutres,garde,escalier,suspension,place,croisee,point
from mobilier_interieur import lame,cierge,vase,parchemin
from objets_logis import panier,linge
from maillage import BOIS,CHAUX,GRÈS,BLOC,FER,LAITON,ÉTOFFE,ÉMAIL,PLEIN,VITRE,melange
KEY="e00014";ID=100014;SCENE="E00014";NOM="Logis des trois cheminées"
W,D=20.310045182,12.596964913; H,H2=3.695880610,3.075779689
ANCHOR=(2680.330475159,1188.764345703);NORMAL=(.320778293,-.947154310)
ETAGES=(0,H,H+H2)
X0,X1=-W/2+.24,W/2-.24;Z0,Z1=-.15,-D+.24
CHAU="e6dfc7";PIN="c3a375";NOYER="6b5140";BLEU="657d86";NUIT="3e535c";OLIVE="77834d";LIN="ddd0b6";ROUILLE="a5684e";LIMON="b9a966";CUIVRE="bf9053";FERNOIR="343a37"
PAVES=("c5bea7","c7c1af","b2b5a4","c0bba4","d2c8a9")
PLANCHES=("bc9b71","c4ab80","b79665","c9ac85","bfa47b")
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
    sx,sz,sy=W/16.64,D/10.24,H/3.737
    u=-span*((i+.5)/nb-.5)
    w=min(1.37,(16.64 if cote%2==0 else 10.24)/nb*.426)*(sx if cote%2==0 else sz)
    typ="clos" if (i+4+cote*5+n*3)%11==3 else "jour"
    if typ=="jour" and ((cote,n,i) in {(0,0,0),(0,0,1),(0,0,3),(0,0,4),(2,0,0),(2,0,3),(3,0,1),(3,0,0),(0,1,1),(0,2,3),(2,1,3),(2,2,0)}):
        typ="journu"
    return Baie(u,w,(1.937 if n==0 else 1.548)*sy,(1.481 if n==0 else 1.376)*sy,typ,
          f"{'Avant' if cote%2==0 else 'Pignon'}{int(n>0)}{typ.capitalize()}{'Chaud' if n==0 else 'Haut'}",
          OLIVE if n==0 else BLEU)

def tremie(d,y,x0,x1,z0,z1,ton):
    sol(d,X0,X1,z1,Z0,y=y,teintes=ton)
    sol(d,X0,x0,z0,z1,y=y,teintes=ton);sol(d,x1,X1,z0,z1,y=y,teintes=ton)
    sol(d,X0,X1,Z1,z0,y=y,teintes=ton)
    m=d.lot("BalustresJeunesPousses","Charpente")
    for z in (z0,z1):
        with m.repere((x0+x1)/2,y,z):garde(m,x1-x0,haut=.99,barre=BLEU,ornes=False)
        d.bloc(((x0+x1)/2,y+.49,z),(x1-x0,.96,.095),plan=False)
    pied=x0 if y==H else x1
    with m.repere(pied,y,(z0+z1)/2,pi/2):garde(m,z1-z0-.22,haut=.99,barre=BLEU,ornes=False)
    d.bloc((pied,y+.49,(z0+z1)/2),(.10,.96,z1-z0),plan=False)

def architecture(d):
    x=W/2-.12;a=-.10;b=-D+.12
    for n,y in enumerate(ETAGES):
        ht=H if n==0 else H2
        for cote in range(4):
            span=W if cote%2==0 else D;nb=(5,2,4,2)[cote]
            baies=[fenetre(n,cote,i,span,nb) for i in range(nb) if not(cote==0 and n==0 and i==2)]
            if cote==0 and n==0:baies.append(huis(0,2.758455656,2.711828909,ferme=True,modele="Familles",couleur=OLIVE))
            ox,oz,largeur,angle=((0,a,W-.24,pi),(x,(a+b)/2,D-.43,pi/2),(0,b,W-.24,0),(-x,(a+b)/2,D-.43,-pi/2))[cote]
            mur(d,ox,oz,largeur,ht,y=y,a=angle,baies=baies,ton=CHAU if n==0 else "dddacb",bois=OLIVE if n==0 else BLEU,lambris=.78 if n==0 else .60,ep=.19)
    sol(d,X0,-3.3,Z1,Z0,teintes=PAVES,mat=GRÈS,module=(.51,.55))
    sol(d,-3.3,X1,Z1,Z0,teintes=PLANCHES)
    # Cuisine ouest fermable, grande salle commune au sud et palier arrière.
    mid=(Z1+Z0)/2;dl=Z0-Z1
    mur(d,-3.3,mid,dl,H-.25,a=pi/2,cloison=True,ep=.18,bois=OLIVE,lambris=.72,
        baies=[huis(2.40,1.94,2.45,modele="Cuisine"),huis(-2.50,1.88,2.42,modele="Vaisselle")])
    pied=-1.60;sommet=7.20;ZA=-10.10;ZB=-7.65;e=.87
    tremie(d,H,pied,sommet,ZA-e,ZA+e,PLANCHES)
    escalier(d,pied,sommet,ZA,1.54,H,n=20,ouvert=False,retour=None,couleur=OLIVE)
    tremie(d,H+H2,pied,sommet,ZB-e,ZB+e,PLANCHES)
    escalier(d,sommet,pied,ZB,1.54,H+H2,bas=H,n=17,ouvert=False,retour=None,couleur=BLEU)
    poutres(d,X0,X1,ZA+e+.15,Z0,H-.30,fermer=False,ton=NOYER,portee=1.96,aisseliers=False)
    poutres(d,X0,X1,ZB+e+.15,Z0,H+H2-.30,fermer=False,ton=NOYER,portee=1.92,aisseliers=False)
    poutres(d,X0,X1,Z1,Z0,H+2*H2-.17,fermer=True,ton=NOYER,portee=1.86,aisseliers=False)
    # Deux niveaux d'habitation familiale, zones distinctes des ouvertures de volée.
    for n,y in ((1,H),(2,H+H2)):
        mur(d,-3.3,mid,dl,H2-.20,y=y,a=pi/2,cloison=True,ep=.18,bois=BLEU,lambris=.63,
            baies=[huis(2.48,1.70,2.31,modele=f"Alcove{n}"),huis(-2.55,1.70,2.31,modele=f"Repos{n}")])
        mur(d,(X0-3.3)/2,-6.2,-3.3-X0,H2-.20,y=y,cloison=True,ep=.18,bois=BLEU,lambris=.63,
            baies=[huis(1.58,1.55,2.30,modele=f"EntreChambres{n}")])
        mur(d,3.00,-2.95,5.55,H2-.20,y=y,a=pi/2,cloison=True,ep=.18,bois=OLIVE,lambris=.63,
            baies=[huis(-.32,1.68,2.33,modele=f"FamilleEst{n}")])
        mur(d,(3.0+X1)/2,-5.7,X1-3.0,H2-.20,y=y,cloison=True,ep=.18,bois=OLIVE,lambris=.63,
            baies=[huis(1.83,1.65,2.31,modele=f"LingeEst{n}")])

def bol(m,r=.18,ton=ÉMAIL):
    profil(m,0,0,0,[(0,r*.58),(.04,r*.7),(.105,r),(.12,r*.96),(.13,r*.81),(.14,r*.55)],ton,ÉMAIL,18)
def tabouret(m,ton,forme):
    for i in range(3):
        a=i*tau/3 + forme
        m.poutre((.19*cos(a),.02,.19*sin(a)),(.14*cos(a),.40,.14*sin(a)),.067,NOYER,BOIS)
        b=a+tau/3
        m.poutre((.15*cos(a),.19,.15*sin(a)),(.15*cos(b),.19,.15*sin(b)),.024,PIN,BOIS)
    profil(m,0,.40,0,[(0,.22),(.053,.28),(.087,.245)],ton,BOIS,15)
def banc(m,w,ton):
    for s in (-1,1):
        m.taille_douce((s*(w*.5-.19),.24,0),(.20,.46,.54),NOYER,BOIS,coupe=.048)
        m.poutre((s*(w*.5-.16),.45,-.20),(s*(w*.5-.14),.91,-.22),.085,NOYER)
    m.bloc((0,.24,0),(w-.26,.095,.105),NOYER,BOIS)
    m.taille_douce((0,.47,0),(w,.14,.56),PIN,BOIS,coupe=.026)
    m.taille_douce((0,.78,-.235),(w-.08,.37,.09),ton,BOIS,coupe=.03)
    for i in range(round(w/.31)):
        x=(i-(round(w/.31)-1)*.5)*.31
        m.boule((x,.89,-.177),(.105,.066,.032),LIN,ÉTOFFE,14,7)
def table_collective(d,x,z,angle,n=0):
    m=d.lot("TableConvivesGradins","Mobilier")
    with place(d,m,x,z,0,4.35,1.48,.89,angle):
        for s in (-1,1):
            m.taille_douce((s*1.72,.38,0),(.25,.68,1.19),NOYER,BOIS,coupe=.053)
            for k in (-1,1):
                m.poutre((s*1.81,.06,k*.52),(s*1.50,.70,k*.27),.106,PIN)
            m.taille_douce((s*1.72,.08,0),(.40,.16,1.33),PIN,BOIS,coupe=.044)
        m.bloc((0,.38,0),(3.36,.16,.18),NOYER,BOIS)
        for j in range(6):
            zz=(j-2.5)*.232
            m.taille_douce((0,.78,zz),(4.33,.16,.229),melange(PIN,.89+.105*sin(j*1.8+n)),BOIS,coupe=.016,k=2)
        m.bloc((0,.868,.01),(3.78,.023,.47),BLEU if n else OLIVE,ÉTOFFE)
        for j in range(5):
            u=(j-2)*.75
            for z0 in (-.48,.48):
                with m.repere(u,.873,z0):bol(m,.155,LIN)
                m.bloc((u+.20,.876,z0),(.042,.026,.26),NOYER,BOIS)
        for s in (-1,1):
            vase(m,s*1.28,.877,.02,.26,ROUILLE if n else LIMON,anse=True)
        with m.repere(0,.873,0):panier(m,.32,.50,anse=True,charge="pommes",teinte="be945a")
    # Bancs additionnels, leurs silhouettes restent ouvertes à la circulation.
    for q,a in ((-1.10,0),(1.10,pi)):
        xx=x-q*sin(angle);zz=z+q*cos(angle)
        m=d.lot("BancConvivesTreillis","Mobilier")
        with place(d,m,xx,zz,0,3.70,.57,.97,angle+a):banc(m,3.70,BLEU if n else OLIVE)
def fourneau(d):
    m=d.lot("FourneauTroisBouches","Mobilier")
    with place(d,m,-8.60,-5.05,0,3.75,1.64,2.90,-pi/2):
        m.taille_douce((0,.16,0),(3.70,.32,1.63),"a99a81",GRÈS,coupe=.04)
        m.taille_douce((0,.75,-.10),(3.52,1.18,1.41),"c19e79",BLOC,coupe=.05)
        for i in (-1,0,1):
            x=i*1.08
            m.bloc((x,.61,.654),(.88,.70,.06),FERNOIR,FER)
            m.taille_douce((x,.60,.699),(.75,.54,.08),NOYER,FER,coupe=.072,k=2)
            m.poutre((x-.22,.67,.759),(x+.22,.67,.759),.037,CUIVRE,LAITON)
            for k in (-1,1):m.bloc((x+k*.36,.57,.739),(.07,.31,.06),FERNOIR,FER)
            profil(m,x,1.38,.05,[(0,.39),(.035,.43),(.05,.34)],FERNOIR,FER,22)
        m.bloc((0,1.36,-.03),(3.58,.13,1.44),FERNOIR,FER)
        for s in (-1,1):
            profil(m,s*1.08,1.47,.05,[(0,.22),(.15,.31),(.35,.34),(.38,.30),(.40,.26)],FERNOIR,FER,18)
            m.courbe([(s*1.08-.30,1.70,.05),(s*1.08,1.96,.05),(s*1.08+.30,1.70,.05)],.021,FERNOIR,FER,8)
        m.taille_douce((0,2.48,-.55),(3.29,.50,.53),"a49a87",GRÈS,coupe=.048)
        for s in (-1,1):m.bloc((s*1.45,1.96,-.55),(.24,.56,.45),"b6a58e",GRÈS)
    d.lumiere((-7.55,1.8,-5.0),"ffd7a3",3.1,.80)

def garde_manger(d):
    m=d.lot("GardeMangerAjours","Mobilier")
    with place(d,m,-6.93,-10.65,0,3.52,1.10,2.30,0):
        for s in (-1,1):
            m.taille_douce((s*1.57,1.10,-.41),(.18,2.19,.18),NOYER,BOIS,coupe=.027)
            m.taille_douce((s*1.57,1.10,.41),(.18,2.19,.18),NOYER,BOIS,coupe=.027)
        for y in (.22,.84,1.42,2.19):
            m.taille_douce((0,y,0),(3.40,.13,1.02),PIN,BOIS,coupe=.017)
        for s in (-1,1):
            for i in range(7):
                m.poutre((s*1.62,.92,(i-3)*.131),(s*1.62,2.12,(i-3)*.131),.032,NOYER)
        for i in range(3):
            x=(i-1)*1.03
            with m.repere(x,.907,0):panier(m,.35,.37,anse=True,charge="pommes",teinte="bc9a65")
            vase(m,x,1.49,.02,.29,OLIVE if i%2 else BLEU,anse=True)
            with m.repere(x,.287,-.1):linge(m,.72,.44,3)
    m=d.lot("IlotPreparations","Mobilier")
    with place(d,m,-5.93,-2.84,0,3.72,1.34,.93,pi/2):
        for s in (-1,1):
            for k in (-1,1):
                m.taille_douce((s*1.61,.39,k*.48),(.18,.76,.19),NOYER,BOIS,coupe=.03)
        m.bloc((0,.25,0),(3.39,.12,1.15),PIN,BOIS)
        m.taille_douce((0,.86,0),(3.71,.15,1.33),PIN,BOIS,coupe=.026)
        m.bloc((.71,.95,0),(.91,.065,.63),NOYER,BOIS)
        for i in range(3):
            with m.repere(-1.3+i*.55,.943,-.18):bol(m,.21,LIN if i%2 else LIMON)
        for s in (-1,1):
            with m.repere(s*1.04,.318,.19):panier(m,.25,.27,anse=True,charge="pommes",teinte="bb934f")
        m.bloc((.71,.99,.02),(.51,.035,.075),FERNOIR,FER)

def coin_jeux(d,x,z,y):
    m=d.lot("TableJeuxMosaique","Mobilier")
    with place(d,m,x,z,y,1.40,1.40,.73,0):
        for i in range(4):
            a=i*tau/4+.4
            m.courbe([(.48*cos(a),.05,.48*sin(a)),(.25*cos(a),.27,.25*sin(a)),(.46*cos(a),.65,.46*sin(a))],.075,NOYER,BOIS,7)
        m.taille_douce((0,.66,0),(1.37,.14,1.37),PIN,BOIS,coupe=.045)
        for q in (-.46,.46):
            m.bloc((q,.76,0),(.055,.041,.96),NOYER,BOIS);m.bloc((0,.76,q),(.86,.041,.055),NOYER,BOIS)
        for i in range(6):
            for j in range(6):
                m.bloc(((i-2.5)*.139,.758,(j-2.5)*.139),(.138,.025,.138),OLIVE if (i+j)%2 else LIN,BOIS)
        for i,j,c in ((1,1,ROUILLE),(2,1,ROUILLE),(3,3,LIN),(4,3,LIN),(1,4,ROUILLE),(0,3,LIN)):
            profil(m,(i-2.5)*.139,.773,(j-2.5)*.139,[(0,.047),(.04,.053),(.067,.041)],c,BOIS,12)
    for i,(dx,dz) in enumerate(((-1.14,0),(0,-1.13),(.98,.28))):
        xx=x+dx;zz=z+dz
        d.serie("TabouretIvoire" if i%2 else "TabouretOlive",(xx,y,zz),.28*i,tabouret,LIN if i%2 else OLIVE,.15 if i%2 else 0)
        d.pilier(xx,zz,.29,.49,y=y,n=10)

def modele_coffre(m,ton):
    m.taille_douce((0,.29,0),(1.34,.53,.63),PIN,BOIS,coupe=.035,k=2)
    m.taille_douce((0,.585,0),(1.38,.12,.66),ton,BOIS,coupe=.035)
    for s in (-1,1):
        m.bloc((s*.44,.33,.324),(.07,.56,.035),NOYER,BOIS)
        m.bloc((s*.44,.65,0),(.074,.023,.65),NOYER,BOIS)
    losange(m,0,.35,.337,.24,.21,CUIVRE,LAITON,.03)
    m.poutre((-.10,.35,.36),(.10,.35,.36),.022,FERNOIR,FER)
def coffre(d,x,z,y,a,ton):
    w,prof,h=1.37,.65,.69;c,s=abs(cos(a)),abs(sin(a))
    d.bloc((x,y+h*.5,z),(w*c+prof*s,h,w*s+prof*c))
    d.serie("CoffreFamille"+ton,(x,y,z),a,modele_coffre,ton)

def modele_lit(m,grand,ton,variante):
    w=1.78 if grand else 1.13;L=2.15 if grand else 1.94
    haut=2.19 if variante==1 else 2.13 if variante==5 else 1.28
    # Géométrie propre à l'usage, pas de simple variante chromatique.
    if variante==1:
        # Lit parental à quatre colonnes et ciel textile festonné.
        for u in (-w*.49,w*.49):
            for z in (-L*.47,L*.47):
                profil(m,u,.03,z,[(0,.068),(.24,.081),(.46,.052),(.95,.067),(1.54,.050),(1.92,.075),(2.07,.062)],NOYER,BOIS,14)
            m.taille_douce((u,2.04,0),(.09,.12,L),PIN,BOIS,coupe=.022)
        for z in (-L*.47,L*.47):m.taille_douce((0,2.04,z),(w+.06,.12,.10),PIN,BOIS,coupe=.024)
        for j in range(6):
            zz=((j+.5)/6-.5)*L*.96
            m.taille_douce((0,2.12,zz),(w+.05,.06,L*.16),LIN,ÉTOFFE,coupe=.018)
            for u in (-w*.50,w*.50):m.boule((u,1.98,zz),(.029,.11,L*.080),ton,ÉTOFFE,12,6)
    elif variante==5:
        # Deux couchages étagés dans la chambre des enfants.
        for u in (-w*.49,w*.49):
            for z in (-L*.47,L*.47):m.taille_douce((u,1.02,z),(.14,2.02,.15),NOYER,BOIS,coupe=.03)
        for u in (-w*.49,w*.49):
            m.taille_douce((u,1.35,0),(.12,.19,L),PIN,BOIS,coupe=.023)
            m.taille_douce((u,1.81,0),(.08,.14,L),ton,BOIS,coupe=.02)
        m.bloc((0,1.43,0),(w-.12,.17,L-.14),CHAU,ÉTOFFE)
        m.taille_douce((0,1.57,.14),(w-.19,.065,L*.62),ton,ÉTOFFE,coupe=.021)
        m.boule((0,1.58,-L*.27),(w*.38,.10,.245),LIN,ÉTOFFE,16,8)
        for z in (-.58,-.16):
            m.poutre((w*.44,.03,z),(w*.44,1.78,z),.052,PIN,BOIS)
        for j in range(4):m.poutre((w*.44,.27+j*.32,-.58),(w*.44,.27+j*.32,-.16),.035,NOYER,BOIS)
    elif variante in (2,3,7):
        # Petits lits bas et jour, avec une extrémité pleine ou arrondie.
        for u in (-w*.45,w*.45):
            for z in (-L*.44,L*.44):
                m.taille_douce((u,.26,z),(.14,.46,.15),NOYER,BOIS,coupe=.025)
        if variante==2:
            m.bloc((0,.70,-L*.46),(w+.07,.70,.13),PIN,BOIS)
            m.courbe([(u,.98+.16*(1-(u/(w*.5))**2),-L*.46+.067)for u in (-w*.45,-w*.30,-w*.15,0,w*.15,w*.30,w*.45)],.029,ton,BOIS,6)
        elif variante==3:
            m.taille_douce((0,.57,-L*.44),(w,.45,.17),NOYER,BOIS,coupe=.052,k=2)
            m.taille_douce((0,.49,L*.44),(w,.29,.12),NOYER,BOIS,coupe=.036)
            for u in (-w*.40,w*.40):m.boule((u,.85,-L*.44),(.10,.10,.09),PIN,BOIS,12,6)
        else:
            for j in range(5):
                u=(j-2)*w*.16
                m.taille_douce((u,.70,-L*.45),(.16,.65,.11),NOYER,BOIS,coupe=.034,k=2)
    else:
        for u in (-w*.49,w*.49):
            for z in (-L*.47,L*.47):
                h=1.26 if z<0 else .79
                m.taille_douce((u,h*.5,z),(.14,h,.15),NOYER,BOIS,coupe=.034)
                m.boule((u,h+.04,z),(.09,.10,.08),PIN,BOIS,13,7)
        if variante==4:
            for j in range(7):
                u=(j-3)*w*.127
                m.poutre((u,.66,-L*.47),(u,1.19-.11*abs(j-3)/3,-L*.47),.043,PIN,BOIS)
            m.taille_douce((0,.96,-L*.47),(w,.10,.12),ton,BOIS,coupe=.027)
        else:
            m.taille_douce((0,.87,-L*.46),(w+.03,.61,.12),NOYER,BOIS,coupe=.043,k=2)
            for j in range(5):
                u=(j-2)*w*.16
                m.face([(u-.04,.88,-L*.46+.069),(u,1.11,-L*.46+.069),(u+.04,.88,-L*.46+.069),(u,.70,-L*.46+.069)],CUIVRE,BOIS)
        m.taille_douce((0,.55,L*.47),(w+.03,.25,.12),ton,BOIS,coupe=.026)
    for u in (-w*.49,w*.49):m.taille_douce((u,.32,0),(.14,.22,L),PIN,BOIS,coupe=.02)
    m.bloc((0,.465,0),(w-.10,.22,L-.15),LIN,ÉTOFFE)
    # Couvertures adaptées à chaque personne : plis, carreaux et bandes.
    if variante in (2,5):
        m.taille_douce((0,.625,L*.17),(w-.14,.10,L*.55),ton,ÉTOFFE,coupe=.033,k=2)
        for i in range(4):m.bloc((0,.685,(i-1.5)*L*.12+.10),(w-.18,.014,.024),CHAU,ÉTOFFE)
    elif variante in (3,7):
        m.taille_douce((0,.615,L*.24),(w-.14,.08,L*.46),ton,ÉTOFFE,coupe=.040,k=2)
        m.taille_douce((0,.69,L*.39),(w-.20,.08,.28),CHAU,ÉTOFFE,coupe=.024)
    else:
        for j in range(7):
            xx=((j+.5)/7-.5)*w*.91
            m.boule((xx,.60,L*.20),(w*.068,.082,L*.25),melange(ton,.90+.13*sin(j*1.3)),ÉTOFFE,14,7)
    if grand:
        for u in (-w*.218,w*.218):m.boule((u,.64,-L*.26),(w*.205,.11,.235),CHAU,ÉTOFFE,17,9)
    else:m.boule((0,.64,-L*.26),(w*.39,.105,.225),CHAU,ÉTOFFE,17,9)
    if variante==2:
        # Un petit jouet en bois posé sur la couverture.
        m.taille_douce((.13,.73,L*.31),(.26,.13,.12),PIN,BOIS,coupe=.023)
        for u in (-.06,.06):m.boule((.13+u,.73,L*.31+.08),(.043,.043,.029),NOYER,BOIS,12,6)

def lit(d,x,z,y,a,grand,ton,variante):
    w=1.78 if grand else 1.13;L=2.15 if grand else 1.94
    w,prof,h=w+.16,L+.16,2.20 if variante==1 else 2.13 if variante==5 else 1.35;c,s=abs(cos(a)),abs(sin(a))
    d.bloc((x,y+h*.5,z),(w*c+prof*s,h,w*s+prof*c))
    d.serie("LitFamille"+str(variante)+str(int(grand))+ton,(x,y,z),a,modele_lit,grand,ton,variante)

def chevet(d,x,z,y,a,v):
    m=d.lot("ChevetsFamillesTroisUsages","Mobilier")
    with place(d,m,x,z,y,.84,.64,.96,a):
        if v==0:
            m.taille_douce((0,.31,0),(.78,.56,.58),NOYER,BOIS,coupe=.028)
            m.taille_douce((0,.63,0),(.84,.14,.64),PIN,BOIS,coupe=.027)
            m.taille_douce((0,.36,.30),(.64,.36,.045),OLIVE,BOIS,coupe=.022)
            m.boule((0,.37,.339),(.044,.033,.019),CUIVRE,LAITON,10,5)
            parchemin(m,-.16,.706,0,.32,.28,ouvert=False,teinte=BLEU)
            cierge(m,.21,.705,0,.24,allume=True)
        elif v==1:
            for u in (-.31,.31):m.taille_douce((u,.30,0),(.12,.58,.57),NOYER,BOIS,coupe=.021)
            m.taille_douce((0,.63,0),(.84,.14,.64),PIN,BOIS,coupe=.028)
            m.bloc((0,.19,0),(.72,.10,.56),PIN,BOIS)
            with m.repere(0,.706,0):linge(m,.54,.39,3)
            m.boule((.23,.77,-.16),(.055,.055,.055),ROUILLE,ÉTOFFE,13,6)
        else:
            # Chevet de voyage : caisse d'usage et petit flacon avec carnet.
            m.taille_douce((0,.30,0),(.81,.55,.61),PIN,BOIS,coupe=.035,k=2)
            for u in (-.32,.32):
                m.bloc((u,.30,.311),(.09,.52,.025),NOYER,BOIS)
            m.taille_douce((0,.63,0),(.84,.13,.64),NOYER,BOIS,coupe=.024)
            vase(m,.20,.697,0,.24,BLEU,anse=True)
            parchemin(m,-.18,.697,0,.30,.25,ouvert=True,teinte=ROUILLE)

def cadre_famille(d,x,y,z,a,w,h,v):
    m=d.lot("PanneauxSouvenirsFamilles","Ornement")
    with m.repere(x,y,z,a):
        m.taille_douce((0,0,-.031),(w,h,.065),NOYER,BOIS,coupe=.025)
        m.bloc((0,0,.009),(w-.085,h-.085,.018),LIN if v%2 else BLEU,ÉTOFFE)
        if v%3==0:
            for k in range(3):
                u=(k-1)*w*.22
                m.face([(u-w*.078,-h*.23,.024),(u-w*.078,h*.02,.024),(u,h*.24,.024),(u+w*.078,h*.02,.024),(u+w*.078,-h*.23,.024)],PIN,BOIS)
        elif v%3==1:
            for j in range(5):
                u=(j-2)*w*.13
                m.face([(u-w*.04,-h*.14,.024),(u,h*.28,.024),(u+w*.04,-h*.14,.024)],OLIVE,ÉTOFFE)
        else:
            for k in range(3):
                u=(k-1)*w*.22
                m.boule((u,0,.028),(w*.075,h*.15,.013),ROUILLE,BOIS,12,6)

def flanc_famille(d):
    m=d.lot("FriseFlancTroisFoyers","Ornement")
    for x0,z0,y,ht,a,b in ((-1.60,-10.10,0,H,-1.60,7.20),(7.20,-7.65,H,H2,7.20,-1.60)):
        for f in (.20,.37,.54,.71,.88):
            x=a+(b-a)*f;yy=y+.22+ht*f*.31;z=z0+.868
            m.taille_douce((x,yy,z),(.72,.37,.029),BLEU,BOIS,coupe=.019)
            for k in (-1,0,1):
                u=x+k*.18
                m.face([(u-.045,yy-.075,z+.018),(u-.045,yy+.022,z+.018),(u,yy+.108,z+.018),(u+.045,yy+.022,z+.018),(u+.045,yy-.075,z+.018)],LIN if k else LIMON,BOIS)

def jeu_anneaux(d,x,z,y):
    # Jeu familial haut distinct : anneaux colorés et piste radiale, aucune règle interactive.
    m=d.lot("TableJeuAnneauxRadiaux","Mobilier")
    with place(d,m,x,z,y,1.40,1.40,.73,0):
        profil(m,0,.02,0,[(0,.50),(.10,.36),(.19,.17),(.57,.16),(.66,.32)],NOYER,BOIS,18)
        profil(m,0,.62,0,[(0,.64),(.06,.70),(.13,.67)],PIN,BOIS,24)
        for r in (.19,.34,.50):
            m.courbe([(r*cos(k*tau/32),.758,r*sin(k*tau/32))for k in range(33)],.015,BLEU,BOIS,6)
        for i in range(9):
            a=i*tau/9
            m.poutre((.19*cos(a),.757,.19*sin(a)),(.51*cos(a),.757,.51*sin(a)),.012,NOYER,BOIS)
        for i in range(3):
            a=i*tau/3 + .3;xx=.37*cos(a);zz=.37*sin(a)
            profil(m,xx,.758,zz,[(0,.04),(.13,.034),(.17,.028)],NOYER,BOIS,11)
            for r,hh in ((.09,.79),(.065,.82)):
                m.courbe([(xx+r*cos(k*tau/20),hh,zz+r*sin(k*tau/20))for k in range(21)],.024,(ROUILLE,LIN,OLIVE)[i],BOIS,6)
    # Même assises et emprise que le jeu du rez; trajectoires inchangées.
    for i,(dx,dz) in enumerate(((-1.14,0),(0,-1.13),(.98,.28))):
        xx=x+dx;zz=z+dz
        d.serie("TabouretIvoire" if i%2 else "TabouretOlive",(xx,y,zz),.28*i,tabouret,LIN if i%2 else OLIVE,.15 if i%2 else 0)
        d.pilier(xx,zz,.29,.49,y=y,n=10)
def patere(d,x,y,z,a,ton):
    m=d.lot("PatereTissusFamiliaux","Décors")
    with m.repere(x,y,z,a):
        m.taille_douce((0,0,0),(1.42,.19,.09),PIN,BOIS,coupe=.025)
        for i in range(4):
            u=(i-1.5)*.32
            m.courbe([(u,0,.032),(u,-.09,.12),(u,.04,.17)],.031,FERNOIR,FER,8)
            if i%2==0:
                for j in range(5):
                    m.boule((u+(j-2)*.061,-.35,.20+.013*sin(j)),(.04,.31,.036),melange(ton,.88+.1*sin(j)),ÉTOFFE,12,6)

def tissage_sol(d,x,z,y,w,l,ton):
    m=d.lot("TissagesEpisEtChevrons","Textiles")
    with m.repere(x,y+.008,z):
        m.bloc((0,.012,0),(w,.024,l),LIN,ÉTOFFE)
        for k in (-1,1):
            m.bloc((k*(w*.5-.062),.033,0),(.052,.012,l-.06),ton,ÉTOFFE)
            m.bloc((0,.033,k*(l*.5-.06)),(w-.16,.012,.055),ton,ÉTOFFE)
        for i in range(5):
            z0=((i+.5)/5-.5)*l*.87
            for k in (-1,1):
                m.face([(0,.041,z0-.12),(k*w*.33,.041,z0+.05),(k*w*.33,.041,z0+.16),(0,.041,z0+.02)],ton,ÉTOFFE)
                for j in range(3):
                    u=k*(j+.5)*w*.09
                    m.face([(u-.04,.042,z0+.22),(u+.05,.042,z0+.17),(u+.06,.042,z0+.30),(u-.04,.042,z0+.32)],LIMON,ÉTOFFE)
        for k in (-1,1):
            for i in range(20):
                u=((i+.5)/20-.5)*w*.93
                m.poutre((u,.022,k*l*.47),(u+.009*sin(i),.023,k*(l*.5+.045)),.009,LIN,ÉTOFFE)
def console_linge(d,x,z,y,a):
    m=d.lot("ConsoleLingePaniers","Mobilier")
    with place(d,m,x,z,y,1.96,.70,.84,a):
        for k in (-1,1):
            m.taille_douce((k*.83,.405,0),(.14,.81,.65),NOYER,BOIS,coupe=.053)
        m.taille_douce((0,.76,0),(1.96,.16,.70),PIN,BOIS,coupe=.028)
        m.bloc((0,.20,0),(1.85,.13,.61),PIN,BOIS)
        for k in (-1,1):
            with m.repere(k*.53,.272,0):panier(m,.28,.29,anse=True,charge="pommes",teinte="c0a475")
            with m.repere(k*.46,.852,0):linge(m,.54,.39,3)
def construire(cle=KEY):
    assert cle==KEY
    d=Maison(ID,NOM,"Logis des trois cheminées, E00014",ANCHOR,NORMAL,ambiance="ferme",recul=2.12)
    d.plan.update(court="Trois cheminées",superpose=True,orientation_accueil=-1.294,largeur_entree=1.13,largeur_sortie=1.08,portee=3.02,accueil=2.10,
        axe=[[0,0],[0,-2.1],[0,-5.1]],eclairage={"fond":"d8d5be","ambiant":"e1dec9","energie":.45,"brume":"c5c6b7","densite":.0024,"lueur":.35})
    architecture(d)
    flanc_famille(d)
    fourneau(d);garde_manger(d)
    tissage_sol(d,0,-3.3,0,2.4,4.2,OLIVE)
    tissage_sol(d,5.35,-3.62,0,4.70,3.8,BLEU)
    table_collective(d,5.35,-3.62,0,0)
    # Deuxième zone conviviale, banc courbe joue et table de jeu en retrait.
    m=d.lot("BancRetraitPousses","Mobilier")
    with place(d,m,8.75,-8.25,0,2.68,.64,1.0,pi/2):banc(m,2.68,BLEU)
    coin_jeux(d,5.8,-7.35,0)
    patere(d,-3.18,1.97,-1.55,-pi/2,OLIVE)
    patere(d,-3.18,1.97,-6.10,-pi/2,BLEU)
    # Chambre ouest avant, chambre arrière; famille est, espace de linge.
    for n,y in ((1,H),(2,H+H2)):
        lit(d,-6.6,-2.02,y,pi,True,OLIVE if n==1 else BLEU,1 if n==1 else 4)
        coffre(d,-8.55,-4.75,y,-pi/2,BLEU if n==1 else LIN)
        lit(d,-7.60,-8.62,y,pi,False,BLEU if n==1 else ROUILLE,5 if n==1 else 2)
        lit(d,-5.95,-10.47,y,0,False,LIN if n==1 else OLIVE,2 if n==1 else 3)
        coffre(d,-8.77,-11.15,y,-pi/2,OLIVE)
        lit(d,6.85,-1.94,y,pi,True,BLEU if n==1 else OLIVE,6 if n==1 else 7)
        coffre(d,9.18,-4.20,y,pi/2,LIN)
        patere(d,-3.51,y+1.98,-1.55,pi/2,ROUILLE if n==2 else OLIVE)
        chevet(d,-8.10,-1.18,y,pi,0 if n==1 else 2)
        chevet(d,-7.78,-10.31,y,0,1 if n==1 else 2)
        chevet(d,8.52,-1.12,y,pi,2 if n==1 else 0)
        cadre_famille(d,-6.15,y+2.42,-.30,pi,.76,.61,n)
        cadre_famille(d,6.15,y+2.01,-.30,pi,.76,.72,n+2)
        cadre_famille(d,-9.82,y+2.06,-5.35,-pi/2,.83,.76,n+1)
        cadre_famille(d,9.82,y+2.06,-6.45,pi/2,.83,.76,n+3)
        cadre_famille(d,-5.1,y+2.05,-D+.30,0,.73,.75,n)
        # Les linges peuvent se ranger sans marcher sur la volée.
        tissage_sol(d,0,-3.35,y,2.25,4.37,BLEU if n==1 else OLIVE)
        tissage_sol(d,-5.7,-4.50,y,2.8,1.63,OLIVE if n==1 else BLEU)
        if n==1:console_linge(d,5.40,-4.85,y,0)
        if n==2:jeu_anneaux(d,7.8,-9.6,y)
    # Lumières de zone, plus claires que les précédents logis, galerie froide et chaleur cuisine.
    for x,z,y,plafond,ton,r,energie in [
        (-6.5,-3.2,0,H,"f4e2be",5.2,1.70),(-6.9,-8.2,0,H,"ffd6a2",5.2,1.79),
        (0,-3.3,0,H,"f5e5c4",5.7,1.82),(5.5,-3.9,0,H,"f0e2c1",5.4,1.80),
        (5.55,-7.85,0,H,"ffe0ac",4.8,1.55),(0,-7.0,0,H,"ebead5",4.8,1.52),
        (-6.5,-3.6,H,H+H2,"f0e5c5",4.5,1.58),(-6.7,-8.2,H,H+H2,"e4e6d8",4.8,1.54),
        (0,-3.1,H,H+H2,"e3e5d7",5.1,1.52),(6.1,-3.2,H,H+H2,"f3dfb9",4.8,1.57),
        (-6.6,-3.7,H+H2,H+2*H2,"f3e4bf",4.7,1.61),(-6.9,-9.4,H+H2,H+2*H2,"e4e6d8",4.7,1.52),
        (0,-3.4,H+H2,H+2*H2,"e6e9d8",5.5,1.54),(6.0,-3.4,H+H2,H+2*H2,"f4dfb9",4.8,1.57),
        (7.2,-9.7,H+H2,H+2*H2,"e7dfc8",4.3,1.52)]:
        suspension(d,x,z,plafond-.84,plafond-.20,taille=.43,rayon=r,niveau=energie,teinte=ton,mouvement=.42)
    stations=[("Entrée",0,-2.10,0),("Cuisine",-4.65,-4.0,0),("Fourneau",-6.5,-5.05,0),
      ("Réserve",-6.5,-8.78,0),("Convives",2.78,-3.65,0),("Jeux",4.02,-7.35,0),
      ("Pied volée",-2.25,-10.1,0),("Palier",8.13,-10.10,H),
      ("Chambre Ouest",-4.93,-3.70,H),("Dormeurs",-4.80,-9.4,H),("Chambre Est",4.75,-3.58,H),
      ("Seconde volée",8.13,-7.65,H),("Galerie haute",-2.4,-7.65,H+H2),
      ("Chambre haute",-4.93,-3.70,H+H2),("Dormeurs haut",-4.8,-9.4,H+H2),
      ("Repos Est",4.75,-3.58,H+H2),("Jeu haut",5.92,-9.6,H+H2)]
    for nom,x,z,y in stations:d.repere(nom,x,z,y)
    vues=[("entree",0,-2.1,0,5.35,1.35,-3.62,73),("cuisine",-4.65,-4,0,-5.93,1.1,-2.84,72),
      ("fourneau",-6.5,-5.05,0,-8.6,1.4,-5.05,70),("reserve",-6.5,-8.78,0,-6.93,1.15,-10.65,73),
      ("convives",2.78,-3.65,0,5.35,.95,-3.65,75),("jeux",4.02,-7.35,0,5.80,.85,-7.35,69),
      ("palier",8.13,-10.1,H,4.2,H+1.3,-7.65,76),("chambre-ouest",-4.93,-3.7,H,-6.6,H+1.05,-2.02,73),
      ("dormeurs",-4.8,-9.4,H,-7.60,H+1.05,-8.62,72),("chambre-est",4.75,-3.58,H,6.85,H+1.1,-1.94,73),
      ("montee-haute",8.13,-7.65,H,1,H+2.25,-7.65,73),("galerie-haute",-2.4,-7.65,H+H2,0,H+H2+1.25,-3.2,72),
      ("chambre-haute",-4.93,-3.7,H+H2,-6.6,H+H2+1.05,-2.02,74),
      ("dormeurs-haut",-4.8,-9.4,H+H2,-7.60,H+H2+1.05,-8.62,73),("repos-est",4.75,-3.58,H+H2,6.85,H+H2+1.10,-1.94,73),("jeu-haut",5.92,-9.6,H+H2,7.8,H+H2+.86,-9.6,73),("sortie",0,-3.4,0,0,1.3,-.1,70)]
    for nom,x,z,y,tx,ty,tz,f in vues:d.vue(nom,(x,y+1.67,z),(tx,ty,tz),f)
    d.plan["parcours"]=[[0,-2.1],[-1.95,-3.85],[-4.65,-3.85],[-4.65,-5.4],[-6.5,-5.05],[-4.65,-5.4],[-4.65,-8.8],[-6.5,-8.78],[-4.65,-8.8],[-1.95,-8.8],
       [0,-5.0],[2.78,-3.65],[2.78,-5.9],[4.02,-7.35],[2.78,-5.9],[0,-7.0],[-2.25,-7.0],[-2.25,-10.1],[-1.6,-10.1,0],[7.2,-10.1,H],
       [8.13,-10.1,H],[8.13,-7.65,H],[8.13,-3.48,H],[4.75,-3.48,H],[2.25,-3.48,H],[-2.2,-3.9,H],[-4.93,-3.7,H],[-2.2,-3.9,H],[-2.2,-8.8,H],[-4.8,-8.8,H],[-4.80,-9.4,H],[-2.2,-8.8,H],[-2.2,-3.9,H],[2.25,-3.48,H],[8.13,-3.48,H],[8.13,-7.65,H],[7.2,-7.65,H],[-1.6,-7.65,H+H2],
       [-2.4,-7.65,H+H2],[-2.2,-3.9,H+H2],[-4.93,-3.7,H+H2],[-2.2,-3.9,H+H2],[-2.2,-8.8,H+H2],[-4.80,-8.8,H+H2],[-4.8,-9.4,H+H2],[-2.2,-8.8,H+H2],[-2.2,-3.9,H+H2],[2.25,-3.48,H+H2],[4.75,-3.48,H+H2],[2.25,-3.48,H+H2],[-2.2,-3.9,H+H2],[-2.4,-7.65,H+H2],[-2.4,-9.6,H+H2],[5.92,-9.6,H+H2],[-2.4,-9.6,H+H2],[-2.4,-7.65,H+H2],[-1.6,-7.65,H+H2],[7.2,-7.65,H],[8.13,-7.65,H],[8.13,-10.1,H],[7.2,-10.1,H],[-1.6,-10.1,0],[-2.25,-10.1],[-2.25,-7.0],[0,-5.2],[0,-2.1]]
    return d

def lancer():
    if "--" not in sys.argv:raise SystemExit("Indiquer RACINE_SORTIE après --")
    sortie=Path(sys.argv[sys.argv.index("--")+1])
    atelier.RECETTES[KEY]=(SCENE,"interieur_e00014");SCENES[SCENE]="interieurs_001"
    plan=atelier.fabriquer(KEY,sortie)
    dossier=sortie/"jeu/monde/interieurs_001_additions";dossier.mkdir(parents=True,exist_ok=True)
    (dossier/(KEY+".json")).write_text(json.dumps(plan,sort_keys=True,ensure_ascii=False,allow_nan=False,separators=(",",":"))+"\n",encoding="utf-8",newline="\n")
if __name__=="__main__":lancer()
