"""E00127 - Maison des veilleurs nocturnes, invention non canonique."""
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
KEY="e00127";ID=100127;SCENE="E00127";NOM="Maison des veilleurs nocturnes"
W,D=22.084977763,11.431724117;H,H2=3.892764688,3.371344522
ANCHOR=(3219.338637085,1265.546561890);NORMAL=(-.388641555,.921389028)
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
    m=d.lot("BalustresVeilleurs","Charpente")
    for z in (z0,z1):
        with m.repere((x0+x1)/2,y,z):garde(m,x1-x0,haut=1.02,barre=MAUVE,ornes=False)
        d.bloc(((x0+x1)/2,y+.49,z),(x1-x0,.96,.095),plan=False)
    pied=x0 if y==H else x1
    with m.repere(pied,y,(z0+z1)/2,pi/2):garde(m,z1-z0-.22,haut=1.02,barre=MAUVE,ornes=False)
    d.bloc((pied,y+.49,(z0+z1)/2),(.10,.96,z1-z0),plan=False)




LAGON="88644e";EAU="80b1b2";LIN="e3d6b8";BRUN="775447";TERRE="ad7965";MIEL="ceab73";PIERRE="d0c7b1";SAUGE="78927f"
A=-5.0;B=5.1;ZA=-9.44;ZB=-5.86;E=.89;U=H+H2
AMBRE="d7a35f";PRUNE="79536d";PAPYRUS="f1ddb0";SAUGE="878b76";NOYER="644f46";IVOIRE="eee4ce";LIN="dbc59e";TERRE="b57b4d"
OLIVE="737746";PAILLE="d8c38c";LIN="ead8b8";BRUN="695246";PIERRE="d0c7ae";TERRE="b57d5a";NOYER="715746";FEUILLES=("617c44","74904c","88a45b","9bb76b","50763b")
AZUR="4b8ea9";EMERAUDE="4e967d";AMBRE="d3a252";SABLE="eadbc1";NOYER="6f5042";LIN="e8d4b0";CUIVRE="bd9560";CIEL="c6d9d4";TERRE="b87a4d";VERRES=(AZUR,EMERAUDE,AMBRE,"b78a94")
NUIT="3c4e6a";OCRE="b6a36b";OLIVE="667c80";LIN="daccbf";NOYER="524640";PIN="b7a89c";SABLE="dcdde0";TERRE="9d7363";CUIVRE="c4a26a"
def architecture(d):
    x=W/2-.12;a=-.10;b=-D+.12
    for n,y in enumerate(ETAGES):
        ht=H if n==0 else H2
        for cote in range(4):
            span=W if cote%2==0 else D;nb=(5,2,4,2)[cote]
            baies=[fenetre(n,cote,i,span,nb) for i in range(nb) if not(cote==0 and n==0 and i==2)]
            if cote==0 and n==0:baies.append(huis(0,2.999522220,2.972420154,ferme=True,modele="Veilleurs",couleur=NUIT))
            ox,oz,largeur,angle=((0,a,W-.24,pi),(x,(a+b)/2,D-.43,pi/2),(0,b,W-.24,0),(-x,(a+b)/2,D-.43,-pi/2))[cote]
            mur(d,ox,oz,largeur,ht,y=y,a=angle,baies=baies,ton=SABLE,bois=NOYER if n==0 else OLIVE,lambris=1.02 if n==0 else .82,ep=.19)
    sol(d,X0,0,Z1,Z0,teintes=("bc9b71","c4ab80","b79665","c9ac85","bfa47b"))
    sol(d,0,X1,Z1,Z0,teintes=("b49b87","baa58e","c5ae98","bd9d85","ac917d"),mat=GRÈS,module=(.49,.47))
    tremie(d,H,A,B,ZA-E,ZA+E,PLANCHES)
    escalier(d,A,B,ZA,1.58,H,n=21,ouvert=False,retour=None,couleur=OCRE)
    tremie(d,U,A,B,ZB-E,ZB+E,PLANCHES)
    escalier(d,B,A,ZB,1.58,U,bas=H,n=18,ouvert=False,retour=None,couleur=NUIT)
    poutres(d,X0,X1,ZA+E+.15,Z0,H-.34,fermer=False,ton=NOYER,portee=1.94,aisseliers=True)
    poutres(d,X0,X1,ZB+E+.15,Z0,U-.31,fermer=False,ton=NOYER,portee=1.79,aisseliers=False)
    poutres(d,X0,X1,Z1,Z0,U+H2-.18,fermer=True,ton=NOYER,portee=1.67,aisseliers=False)
    for y in (H,U):
        for xw in (-3.15,3.15):
            mur(d,xw,-1.785,3.20,H2-.20,y=y,a=pi/2,cloison=True,ep=.18,bois=NUIT,lambris=.66,
                baies=[huis(-.03,1.74,2.29,modele=f"AlcoveVeilleurs{int(y>H)}{int(xw>0)}")])
    m=d.lot("FriseCyclesNocturnes","Ornement")
    for x,z,y,hh in [(A+1.6,ZA+.888,0,H),(A+3.45,ZA+.888,0,H),(A+5.25,ZA+.888,0,H),(A+7.0,ZA+.888,0,H),
       (B-1.6,ZB+.888,H,H2),(B-3.45,ZB+.888,H,H2),(B-5.3,ZB+.888,H,H2),(B-7.5,ZB+.888,H,H2)]:
        t=abs(x-(A if y==0 else B))/(B-A);yy=y+.20+hh*t*.30
        m.taille_douce((x,yy,z),(.68,.35,.035),NUIT,BOIS,coupe=.019)
        for k in (-1,0,1):
            u=x+k*.18;m.face([(u-.045,yy,z+.022),(u,yy+.096,z+.022),(u+.045,yy,z+.022),(u,yy-.096,z+.022)],LIN,BOIS)
def lanterne(m,v=0):
    ton=CUIVRE if v==0 else NOYER
    m.fut((0,0,0),(0,.065,0),.146,.146,ton,LAITON,8)
    m.fut((0,.065,0),(0,.29,0),.108,.104,"e1c98d",VITRE,8)
    for i in range(8):
        a=i*tau/8;m.poutre((.124*cos(a),.045,.124*sin(a)),(.119*cos(a),.305,.119*sin(a)),.017,NOYER,FER)
    m.fut((0,.29,0),(0,.38,0),.146,.069,ton,LAITON,8)
    m.courbe([(.065*cos(pi*j/16),.37+.065*sin(pi*j/16),0) for j in range(17)],.012,NOYER,FER,8)

def manteau(m,v):
    ton=(NUIT,OLIVE,TERRE)[v%3]
    m.taille_douce((0,.02,0),(.38,.08,.08),PIN,BOIS,coupe=.022)
    # Volume fermé? Four pans de tissu drapé, silhouette non humaine et hauteurs irrégulières.
    a=[(-.23,-.04,.02),(-.34,-.24,.15),(-.29,-.62,.16),(-.31,-.92,.17),(-.04,-.99,.23),(.27,-.94,.15),(.30,-.60,.14),(.34,-.24,.15),(.23,-.04,.02)]
    m.face(a,ton,ÉTOFFE)
    b=[(-.23,-.04,-.04),(-.30,-.24,-.02),(-.27,-.73,-.03),(-.29,-.92,-.02),(.02,-.99,.04),(.24,-.94,-.02),(.27,-.60,-.04),(.30,-.24,-.02),(.23,-.04,-.04)]
    m.face(b,ton,ÉTOFFE)
    for left,right in zip(range(8),range(1,9)):m.face([a[left],a[right],b[right],b[left]],ton,ÉTOFFE)
    m.face([a[0],b[0],b[-1],a[-1]],LIN,ÉTOFFE)
    for y in (-.20,-.36,-.52):m.boule((.014,y,.19),(.018,.021,.013),CUIVRE,LAITON,12,6)

def vestiaire(d,x,z,y,a,w=2.88):
    m=d.lot('VestiaireDesRondes','Mobilier')
    with place(d,m,x,z,y,w,.67,2.1,a):
        for u in (-w*.45,w*.45):m.taille_douce((u,1.04,0),(.13,2.08,.61),NOYER,BOIS,coupe=.025)
        m.taille_douce((0,2.04,0),(w,.12,.67),PIN,BOIS,coupe=.022)
        m.taille_douce((0,1.84,-.19),(w-.15,.17,.12),NOYER,BOIS,coupe=.024)
        for i in range(3):
            with m.repere((i-1)*w*.28,1.82,-.05):manteau(m,i)
        m.taille_douce((0,.64,0),(w,.12,.67),PIN,BOIS,coupe=.025)
        for u in (-w*.29,0,w*.29):
            for k in (-1,1):
                x1=u+k*.14
                m.taille_douce((x1,.08,.08),(.20,.15,.41),NOYER,BOIS,coupe=.039)
                m.taille_douce((x1,.27,-.04),(.19,.28,.22),TERRE,ÉTOFFE,coupe=.038)
                m.bloc((x1,.31,.079),(.19,.032,.02),CUIVRE,BOIS)

def registre(d,x,z,y,a):
    m=d.lot('BureauRegistreRondes','Mobilier')
    with place(d,m,x,z,y,2.77,1.25,1.02,a):
        for u in (-1.13,1.13):
            m.taille_douce((u,.36,0),(.22,.72,1.10),NOYER,BOIS,coupe=.04)
            m.poutre((u,.18,-.46),(u,.61,.45),.072,PIN,BOIS)
        m.taille_douce((0,.87,0),(2.77,.16,1.25),PIN,BOIS,coupe=.051)
        m.taille_douce((-.37,.972,0),(.79,.055,.55),NUIT,BOIS,coupe=.021)
        for u in (-.56,-.18):
            m.taille_douce((u,1.009,0),(.36,.036,.52),LIN,ÉTOFFE,coupe=.015)
            for j in range(5):m.bloc((u,1.03,-.17+j*.068),(.24,.007,.013),NOYER,BOIS)
        m.poutre((.08,.981,.18),(.37,1.03,-.06),.011,NOYER,BOIS)
        with m.repere(.95,.951,-.20):lanterne(m,0)
        m.taille_douce((.45,.99,-.29),(.34,.075,.22),TERRE,BOIS,coupe=.026)

def buffet(d,x,z,y,a,w=2.30,v=0):
    m=d.lot('BuffetReposVeilleurs','Mobilier')
    with place(d,m,x,z,y,w,.67,1.04,a):
        m.taille_douce((0,.45,0),(w-.05,.81,.62),NOYER,BOIS,coupe=.044)
        m.taille_douce((0,.93,0),(w,.15,.67),PIN,BOIS,coupe=.041)
        for u in (-w*.26,w*.26):
            m.taille_douce((u,.46,.32),(w*.43,.69,.048),NUIT if v==0 else OLIVE,BOIS,coupe=.032)
            m.boule((u,.46,.36),(.053,.042,.034),CUIVRE,LAITON,14,7)
        if v==0:
            with m.repere(-w*.26,1.015,0):lanterne(m,1)
            m.taille_douce((w*.19,1.09,0),(.42,.14,.27),LIN,ÉTOFFE,coupe=.037)
        elif v==1:
            m.fut((-.31,1.015,0),(-.31,1.17,0),.16,.19,TERRE,ÉMAIL,16);m.boule((-.31,1.17,0),(.18,.062,.18),OCRE,BOIS,18,8)
            m.bloc((.30,1.09,0),(.35,.15,.24),LIN,ÉTOFFE)
        else:
            m.bloc((-.27,1.06,0),(.34,.09,.24),TERRE,BOIS);m.bloc((-.28,1.14,0),(.31,.07,.22),LIN,BOIS)
            m.boule((.34,1.14,0),(.11,.12,.09),OLIVE,ÉMAIL,18,8)

def banc(d,x,z,y,a,w,v=0):
    m=d.lot('BancPleinVeilleurs','Mobilier')
    with place(d,m,x,z,y,w,.73,.92,a):
        m.taille_douce((0,.27,0),(w,.50,.66),NOYER,BOIS,coupe=.052)
        m.taille_douce((0,.53,0),(w,.12,.72),PIN,BOIS,coupe=.035)
        m.taille_douce((0,.62,.03),(w-.13,.09,.56),NUIT if v==0 else LIN if v==1 else TERRE,ÉTOFFE,coupe=.035)
        for u in (-w*.43,w*.43):m.poutre((u,.55,-.26),(u,.94,-.31),.079,NOYER,BOIS)
        m.taille_douce((0,.89,-.30),(w-.13,.16,.085),NOYER,BOIS,coupe=.032)
        for i in (-1,0,1):m.face([(i*w*.22-.05,.30,.336),(i*w*.22,.38,.336),(i*w*.22+.05,.30,.336),(i*w*.22,.23,.336)],PIN,BOIS)

def repas(d,x,z,y):
    m=d.lot('TableSoupeRetour','Mobilier')
    with place(d,m,x,z,y,3.0,1.30,.85,0):
        for u in (-1.22,1.22):m.taille_douce((u,.34,0),(.23,.68,1.14),NOYER,BOIS,coupe=.046)
        m.taille_douce((0,.78,0),(3.0,.14,1.30),PIN,BOIS,coupe=.045)
        m.fut((0,.851,0),(0,1.08,0),.22,.28,TERRE,ÉMAIL,24)
        m.boule((0,1.081,0),(.29,.064,.29),NOYER,BOIS,24,8)
        m.boule((0,1.15,0),(.053,.041,.051),CUIVRE,LAITON,12,6)
        for u in (-.84,.84):
            for t in (-.38,.38):
                m.fut((u,.852,t),(u,.94,t),.107,.145,LIN,ÉMAIL,18)
                m.poutre((u+.22,.86,t-.07),(u+.24,.86,t+.09),.015,NOYER,BOIS)

def lit(d,x,z,y,a,v):
    w,l=(1.87,2.18) if v==0 else (1.25,2.05)
    m=d.lot('LitsReposNocturne','Mobilier')
    with place(d,m,x,z,y,w,l,.92,a):
        for u in (-w*.41,w*.41):
            for t in (-l*.43,l*.43):m.taille_douce((u,.23,t),(.15,.46,.15),NOYER,BOIS,coupe=.03)
        m.taille_douce((0,.47,0),(w,.17,l),PIN,BOIS,coupe=.045)
        m.taille_douce((0,.63,0),(w-.065,.15,l-.07),LIN,ÉTOFFE,coupe=.045)
        m.taille_douce((0,.72,l*.17),(w-.14,.068,l*.67),NUIT if v==0 else TERRE if v==1 else OLIVE,ÉTOFFE,coupe=.028)
        for u in ((-w*.23,w*.23) if v==0 else (0,)):m.boule((u,.78,-l*.28),(w*(.18 if v==0 else .36),.079,.23),LIN,ÉTOFFE,18,9)
        if v==0:
            m.taille_douce((0,.96,-l*.44),(w-.06,.43,.09),NOYER,BOIS,coupe=.056)
            for u in (-w*.28,0,w*.28):m.boule((u,.98,-l*.44+.046),(.047,.054,.014),CUIVRE,LAITON,12,6)
        elif v==1:
            for i in range(4):m.taille_douce(((i-1.5)*w*.21,.92,-l*.44),(.15,.33,.083),NOYER,BOIS,coupe=.028)
        else:
            m.taille_douce((0,.88,-l*.44),(w-.08,.25,.085),NOYER,BOIS,coupe=.035)
            m.poutre((-w*.41,1.01,-l*.44),(w*.41,1.01,-l*.44),.07,PIN,BOIS)

def cadre_nuit(d,x,y,z,a,w,h,v):
    m=d.lot('CadresCyclesNocturnes','Ornement')
    with m.repere(x,y,z,a):
        m.taille_douce((0,0,-.035),(w,h,.065),NOYER,BOIS,coupe=.028);m.bloc((0,0,.007),(w-.08,h-.08,.02),NUIT,ÉTOFFE)
        for i in range(5):
            u=(i-2)*w*.16;rr=h*(.072+.019*(2-abs(i-2)))
            m.boule((u,h*.13,.027),(rr,rr,.013),LIN if (i+v)%2 else OCRE,ÉTOFFE,18,8)
        m.face([(-w*.42,-h*.32,.027),(-w*.2,-h*.09,.027),(0,-h*.26,.027),(w*.2,-h*.09,.027),(w*.42,-h*.32,.027)],OLIVE,ÉTOFFE)

def tapis(d,x,z,y,w,l,v):
    m=d.lot('TapisCyclesVeilleurs','Textiles')
    with m.repere(x,y+.008,z):
        m.bloc((0,.014,0),(w,.028,l),NUIT if v==0 else TERRE if v==1 else OLIVE,ÉTOFFE)
        for u in (-w*.45,w*.45):m.bloc((u,.031,0),(.055,.014,l-.06),LIN,ÉTOFFE)
        for t in (-l*.32,0,l*.32):
            for u in (-w*.22,w*.22):m.face([(u-.12,.039,t),(u,.039,t-.12),(u+.12,.039,t),(u,.039,t+.12)],OCRE,ÉTOFFE)
def construire(cle=KEY):
    assert cle==KEY
    d=Maison(ID,NOM,"Maison des veilleurs nocturnes, E00127",ANCHOR,NORMAL,ambiance="ferme",recul=2.15)
    d.plan.update(court="Veilleurs nocturnes",superpose=True,largeur_entree=1.36,largeur_sortie=1.30,portee=3.10,accueil=2.12,orientation_accueil=-1.52,
        axe=[[0,0],[0,-2.12],[0,-4.75]],eclairage={"fond":"d1d6e0","ambiant":"dbe1e6","energie":.42,"brume":"bcc7d6","densite":.0025,"lueur":.33})
    architecture(d)
    vestiaire(d,9.78,-2.55,0,pi/2,3.10);registre(d,7.40,-4.64,0,0)
    banc(d,7.40,-3.22,0,pi,2.52,0);buffet(d,7.40,-.94,0,pi,2.68,0)
    buffet(d,9.78,-7.12,0,pi/2,2.34,2);banc(d,7.66,-10.51,0,0,2.66,1)
    repas(d,-7.7,-2.75,0);banc(d,-7.7,-1.05,0,pi,2.70,0);banc(d,-7.7,-4.30,0,0,2.70,2)
    buffet(d,-9.78,-6.20,0,-pi/2,2.25,1);buffet(d,-7.66,-10.54,0,0,2.70,2);banc(d,-2.65,-.95,0,pi,1.58,2)
    cadre_nuit(d,-2.56,2.12,-.30,pi,.78,.74,0);cadre_nuit(d,2.56,2.12,-.30,pi,.78,.74,1)
    cadre_nuit(d,-10.64,2.10,-D/2,-pi/2,1.10,.81,2);cadre_nuit(d,10.64,2.10,-D/2,pi/2,1.10,.81,0)
    for i in (-1,0,1):cadre_nuit(d,i*W*.25,1.98,-D+.32,0,1.13,.85,i+1)
    tapis(d,0,-2.48,0,2.72,3.18,0);tapis(d,-7.7,-2.75,0,3.60,2.68,1)
    lit(d,-7.6,-1.79,H,pi,0);buffet(d,-5.65,-.95,H,pi,1.56,2)
    lit(d,7.61,-1.80,H,pi,1);buffet(d,5.63,-.95,H,pi,1.55,0);banc(d,0,-.96,H,pi,2.39,1)
    buffet(d,-9.79,-5.2,H,-pi/2,2.38,1);banc(d,9.80,-5.2,H,pi/2,2.35,0)
    cadre_nuit(d,-2.56,H+1.91,-.30,pi,.78,.74,1);cadre_nuit(d,2.56,H+1.91,-.30,pi,.78,.74,2)
    cadre_nuit(d,-10.64,H+1.92,-D/2,-pi/2,1.10,.81,0);cadre_nuit(d,10.64,H+1.92,-D/2,pi/2,1.10,.81,2)
    for i in (-1,0,1):cadre_nuit(d,i*W*.25,H+1.92,-D+.32,0,1.13,.85,i+1)
    tapis(d,0,-2.08,H,2.65,2.58,2)
    # Chambre de repos décalée, lecture près des lanternes et réserve saisonnière habitable.
    lit(d,-7.61,-1.80,U,pi,2);buffet(d,-5.65,-.95,U,pi,1.55,0)
    vestiaire(d,7.60,-.98,U,pi,2.86);banc(d,7.6,-3.02,U,0,2.50,2);banc(d,0,-.96,U,pi,2.35,0)
    buffet(d,-7.6,-10.55,U,0,2.75,1);registre(d,0,-9.90,U,0);vestiaire(d,7.6,-10.53,U,0,2.86)
    banc(d,-9.75,-8.16,U,-pi/2,2.35,1);banc(d,9.75,-8.16,U,pi/2,2.35,0)
    cadre_nuit(d,-2.56,U+1.91,-.30,pi,.78,.74,2);cadre_nuit(d,2.56,U+1.91,-.30,pi,.78,.74,0)
    cadre_nuit(d,-10.64,U+1.92,-D/2,-pi/2,1.10,.81,1);cadre_nuit(d,10.64,U+1.92,-D/2,pi/2,1.10,.81,0)
    for i in (-1,0,1):cadre_nuit(d,i*W*.25,U+1.92,-D+.32,0,1.13,.85,i+1)
    tapis(d,0,-2.10,U,2.64,2.58,1);tapis(d,0,-8.02,U,3.85,1.49,2)
    for x,z,p,t,r,e in [(0,-2.52,H,"e6e9e9",5.4,1.67),(-7.65,-2.70,H,"f4dfbb",5.1,1.73),(7.65,-2.70,H,"e3e7ed",5.2,1.73),(-7.65,-6.8,H,"f4debd",4.8,1.52),(7.65,-6.8,H,"e3e5e3",4.8,1.50),
        (-7.65,-2.10,U,"eee6d4",5.1,1.61),(0,-2.13,U,"d9e1eb",4.9,1.52),(7.65,-2.10,U,"f4dfc3",4.9,1.65),(-7.65,-7.1,U,"eee0c7",4.8,1.44),(7.65,-7.1,U,"dde2df",4.7,1.45),
        (-7.65,-2.1,U+H2,"eee2d1",5.0,1.64),(0,-2.1,U+H2,"dfe5ec",4.9,1.53),(7.65,-2.1,U+H2,"f4e1c3",4.9,1.60),(-7.65,-8.7,U+H2,"f4dfbf",4.8,1.53),(0,-8.6,U+H2,"e6e6e1",4.9,1.59),(7.65,-8.7,U+H2,"f4debc",4.8,1.50)]:
        suspension(d,x,z,p-.80,p-.25,taille=.38,rayon=r,niveau=e,teinte=t,mouvement=.29)
    stations=[("Entrée",0,-2.12,0),("Vestiaire",8.62,-2.43,0),("Registre",5.60,-4.64,0),("Soupe",5.70*-1,-2.75,0),("Réserve",-8.52,-6.20,0),("Pied de volée",-6.1,ZA,0),("Palier",6.2,ZA,H),("Galerie",6.2,ZB,H),("Parents",-5.92,-1.83,H),("Enfant",5.95,-1.83,H),("Palier deux",-6.1,ZB,U),("Repos",-5.95,-1.83,U),("Manteaux",7.6,-2.05,U),("Registre haut",0,-8.64,U),("Réserve haute",7.6,-9.45,U)]
    for name,x,z,y in stations:d.repere(name,x,z,y)
    vues=[("entree",0,-2.12,0,9.78,1.25,-2.55,74),("vestiaire",8.62,-2.43,0,9.78,1.27,-2.55,73),("registre",5.60,-4.64,0,7.4,1.04,-4.64,74),("soupe",-5.70,-2.75,0,-7.7,1.08,-2.75,74),("reserve",-8.52,-6.20,0,-9.78,1.10,-6.20,74),("montee",-6.1,ZA,0,0,1.96,ZA,73),
        ("palier",6.2,ZA,H,6.20,H+1.31,-3.4,74),("parents",-5.92,-1.83,H,-7.6,H+1.08,-1.79,73),("enfant",5.95,-1.83,H,7.61,H+1.08,-1.80,73),("montee2",6.2,ZB,H,0,H+1.8,ZB,75),
        ("repos",-5.95,-1.83,U,-7.61,U+1.08,-1.8,73),("manteaux",7.6,-2.05,U,7.6,U+1.28,-.98,73),("registre-haut",0,-8.64,U,0,U+1.07,-9.90,73),("reserve-haute",7.6,-9.45,U,7.6,U+1.28,-10.53,73),("sortie",0,-4.40,0,0,1.32,-.10,72)]
    for n,x,z,y,tx,ty,tz,f in vues:d.vue(n,(x,y+1.67,z),(tx,ty,tz),f)
    d.plan["parcours"]=[[0,-2.12],[8.62,-2.43],[5.60,-2.43],[5.60,-4.64],[5.6,-7.95],[0,-7.95],[-5.7,-5.6],[-5.7,-2.75],[-5.7,-5.6],[-8.52,-6.20],[-6.1,-7.95],[-6.1,ZA],[A,ZA,0],[B,ZA,H],[6.2,ZA,H],[6.2,ZB,H],[6.2,-4.0,H],[5.95,-1.83,H],[0,-1.83,H],[-5.92,-1.83,H],[0,-1.83,H],[5.95,-1.83,H],[6.2,-4.0,H],[6.2,ZB,H],[B,ZB,H],[A,ZB,U],[-6.1,ZB,U],[-6.1,-4.0,U],[-5.95,-1.83,U],[0,-1.83,U],[7.6,-2.05,U],[0,-1.83,U],[-5.95,-1.83,U],[-6.1,-4.0,U],[-6.1,ZB,U],[-6.1,-8.64,U],[0,-8.64,U],[7.6,-8.64,U],[7.6,-9.45,U],[7.6,-8.64,U],[-6.1,-8.64,U],[-6.1,ZB,U],[A,ZB,U],[B,ZB,H],[6.2,ZB,H],[6.2,ZA,H],[B,ZA,H],[A,ZA,0],[-6.1,ZA],[-6.1,-7.95],[0,-7.95],[0,-2.12]]
    return d

def lancer():
    if "--" not in sys.argv:raise SystemExit("Indiquer RACINE_SORTIE après --")
    sortie=Path(sys.argv[sys.argv.index("--")+1]);atelier.RECETTES[KEY]=(SCENE,"interieur_e00127");SCENES[SCENE]="interieurs_001"
    plan=atelier.fabriquer(KEY,sortie)
    dossier=sortie/"jeu/monde/interieurs_001_additions";dossier.mkdir(parents=True,exist_ok=True)
    (dossier/(KEY+".json")).write_text(json.dumps(plan,sort_keys=True,ensure_ascii=False,allow_nan=False,separators=(",",":"))+"\n",encoding="utf-8",newline="\n")
if __name__=="__main__":lancer()
