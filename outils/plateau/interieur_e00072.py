"""E00072 - Maison des ondes tranquilles, invention non canonique."""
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
KEY="e00072";ID=100072;SCENE="E00072";NOM="Maison des ondes tranquilles"
W,D=18.100622322,10.531310255;H,H2=4.232605309,3.522451836
ANCHOR=(2786.878464661,1240.451545715);NORMAL=(-.340215444,.940347516)
ETAGES=(0,H,H+H2)
X0,X1=-W/2+.24,W/2-.24;Z0,Z1=-.15,-D+.24
IVOIRE="e6dfc9";MAUVE="4f8e93";PRUNE="76574c";PIN="c49c64";NOYER="775039";CUIVRE="bf8953";CORDE="d0b38c";LIN="e1cfae";TERRE="b57b5f";FERNOIR="44413f";PIERRE="c4b197"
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
    sx,sz,sy=W/16.64,D/10.24,H/3.737
    u=-span*((i+.5)/nb-.5)
    w=min(1.37,(16.64 if cote%2==0 else 10.24)/nb*.426)*(sx if cote%2==0 else sz)
    typ="clos" if (i+20+cote*5+n*3)%11==3 else "jour"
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
    m=d.lot("BalustresOndes","Charpente")
    for z in (z0,z1):
        with m.repere((x0+x1)/2,y,z):garde(m,x1-x0,haut=1.02,barre=MAUVE,ornes=False)
        d.bloc(((x0+x1)/2,y+.49,z),(x1-x0,.96,.095),plan=False)
    pied=x0 if y==H else x1
    with m.repere(pied,y,(z0+z1)/2,pi/2):garde(m,z1-z0-.22,haut=1.02,barre=MAUVE,ornes=False)
    d.bloc((pied,y+.49,(z0+z1)/2),(.10,.96,z1-z0),plan=False)




LAGON="4f8e93";EAU="80b1b2";LIN="e3d6b8";BRUN="775447";TERRE="ad7965";MIEL="ceab73";PIERRE="d0c7b1";SAUGE="78927f"
A=-3.6;B=5.5;ZA=-9.00;ZB=-6.14;E=.89;U=H+H2
def architecture(d):
    x=W/2-.12;a=-.10;b=-D+.12
    for n,y in enumerate(ETAGES):
        ht=H if n==0 else H2
        for cote in range(4):
            span=W if cote%2==0 else D;nb=(5,2,4,2)[cote]
            baies=[fenetre(n,cote,i,span,nb) for i in range(nb) if not(cote==0 and n==0 and i==2)]
            if cote==0 and n==0:baies.append(huis(0,2.458377791,3.105647246,ferme=True,modele="Ondes",couleur=LAGON))
            ox,oz,largeur,angle=((0,a,W-.24,pi),(x,(a+b)/2,D-.43,pi/2),(0,b,W-.24,0),(-x,(a+b)/2,D-.43,-pi/2))[cote]
            mur(d,ox,oz,largeur,ht,y=y,a=angle,baies=baies,ton=IVOIRE,bois=LAGON if n!=1 else TERRE,lambris=.92 if n==0 else .78,ep=.19)
    sol(d,X0,-3.15,Z1,Z0,teintes=DALLES,mat=GRÈS,module=(.56,.54))
    sol(d,-3.15,3.15,Z1,Z0,teintes=PLANCHES)
    sol(d,3.15,X1,Z1,Z0,teintes=("bfcac3","adbbb7","c7d0c4","bac6c2"),mat=GRÈS,module=(.48,.46))
    tremie(d,H,A,B,ZA-E,ZA+E,PLANCHES)
    escalier(d,A,B,ZA,1.58,H,n=22,ouvert=False,retour=None,couleur=LAGON)
    tremie(d,U,A,B,ZB-E,ZB+E,PLANCHES)
    escalier(d,B,A,ZB,1.58,U,bas=H,n=19,ouvert=False,retour=None,couleur=TERRE)
    poutres(d,X0,X1,ZA+E+.15,Z0,H-.34,fermer=False,ton=BRUN,portee=1.89,aisseliers=True)
    poutres(d,X0,X1,ZB+E+.15,Z0,U-.31,fermer=False,ton=BRUN,portee=1.79,aisseliers=False)
    poutres(d,X0,X1,Z1,Z0,U+H2-.18,fermer=True,ton=BRUN,portee=1.70,aisseliers=False)
    # Salle d'eau indépendante au rez-de-chaussée, deux portes de la cuisine à l'ouest.
    mid=(-8.0+Z0)/2;dl=Z0+8.0
    mur(d,3.15,mid,dl,H-.29,a=pi/2,cloison=True,ep=.18,bois=LAGON,lambris=.96,
        baies=[huis(.895,1.88,2.54,modele="Toilette"),huis(-2.855,1.75,2.48,modele="ReserveEau")])
    for n,y in ((1,H),(2,U)):
        ht=H2
        for xw in (-3.15,3.15):
            mur(d,xw,-2.36,4.35,ht-.20,y=y,a=pi/2,cloison=True,ep=.18,bois=TERRE if n==1 else LAGON,lambris=.71,
                baies=[huis(.13,1.75,2.40,modele=f"AlcoveOndes{n}{int(xw>0)}")])
    m=d.lot("PanneauxOndulationsFlanc","Charpente")
    for x,z,y,hh in [(A+1.6,ZA+.888,0,H),(A+3.45,ZA+.888,0,H),(A+5.25,ZA+.888,0,H),(A+7.0,ZA+.888,0,H),(A+8.1,ZA+.888,0,H),
       (B-2.0,ZB+.888,H,H2),(B-4.1,ZB+.888,H,H2),(B-6.5,ZB+.888,H,H2)]:
        t=abs(x-(A if y==0 else B))/(B-A);yy=y+.22+hh*t*.30
        m.taille_douce((x,yy,z),(.68,.35,.035),LAGON,BOIS,coupe=.019)
        for k in (-1,1):
            m.courbe([(x-.28+i*.056,yy+k*.065+.05*sin(i*.80+k),z+.025)for i in range(11)],.014,LIN,BOIS,6)
def ondulation(m,w,h,variant,ton):
    m.taille_douce((0,0,-.038),(w,h,.075),BRUN,BOIS,coupe=.026,k=2)
    m.bloc((0,0,.011),(w-.095,h-.095,.022),ton,BOIS)
    for j in range(4):
        vv=(j-1.5)*h*.17
        m.courbe([((k/14-.5)*w*.83,vv+.055*sin(k*.65+j+variant),.029)for k in range(15)],.016,LIN if j%2 else EAU,BOIS,6)
    for u in (-w*.32,w*.32):m.boule((u,h*.31,.039),(.04,.04,.019),MIEL,BOIS,12,6)
def panneau(d,x,y,z,a,w,h,v):
    m=d.lot("PanneauxOndesPaisibles","Ornement")
    with m.repere(x,y,z,a):ondulation(m,w,h,v,LAGON if v%2 else TERRE)
def baignoire(d,x,z,y,a,v):
    m=d.lot("CuvesOvaleEauStatique","Mobilier")
    w,l,h=(1.74,2.14,.86) if v==0 else (1.35,1.50,.65)
    with place(d,m,x,z,y,w+.12,l+.10,h,a):
        # Douves réelles sur deux anneaux elliptiques, eau plane opaque sans simulation.
        n=22
        for k in range(n):
            angle=k*tau/n;b=(k+1)*tau/n
            p=[(w*.39*cos(angle),.10,l*.39*sin(angle)),(w*.39*cos(b),.10,l*.39*sin(b)),(w*.49*cos(b),h,l*.49*sin(b)),(w*.49*cos(angle),h,l*.49*sin(angle))]
            m.face(p,melange(PIN,.87+.11*(k%3)),BOIS)
            m.face([(w0*.94,v0,l0*.94)for w0,v0,l0 in reversed(p)],BRUN,BOIS)
            m.poutre(p[0],p[3],.019,BRUN,BOIS)
        for yy,r in ((.20,.42),(h-.12,.485)):
            m.courbe([(w*r*cos(k*tau/32),yy,l*r*sin(k*tau/32))for k in range(33)],.042,FERNOIR,FER,8)
        m.courbe([(w*.49*cos(k*tau/32),h,l*.49*sin(k*tau/32))for k in range(33)],.052,BRUN,BOIS,8)
        m.face([(w*.44*cos(k*tau/32),h-.12,l*.44*sin(k*tau/32))for k in range(32)],EAU,ÉMAIL)
        for j in range(3):
            r=.14+.11*j
            m.courbe([(r*cos(k*tau/24),h-.114,r*.64*sin(k*tau/24))for k in range(25)],.012,"bbd6cb",ÉMAIL,5)
def paravent(d,x,z,y,a):
    m=d.lot("ParaventLattesOndes","Mobilier")
    with place(d,m,x,z,y,2.24,.40,1.90,a):
        for s in (-1,1):
            m.taille_douce((s*1.04,.97,0),(.13,1.92,.17),BRUN,BOIS,coupe=.028)
            m.bloc((s*1.04,.11,0),(.28,.14,.40),LAGON,BOIS)
        for u in (-.70,0,.70):
            m.taille_douce((u,.98,0),(.63,1.65,.085),LIN,ÉTOFFE,coupe=.015)
            for k in (-1,1):
                m.bloc((u+k*.32,.98,.054),(.04,1.73,.039),PIN,BOIS)
            for j in range(5):m.bloc((u,.32+j*.29,.055),(.63,.027,.039),LAGON,BOIS)
        m.bloc((0,1.83,0),(2.24,.12,.17),BRUN,BOIS)
def tabouret(d,x,z,y,ton):
    m=d.lot("TabouretsOndesBas","Mobilier")
    with place(d,m,x,z,y,.66,.66,.48,0):
        for i in range(3):
            a=i*tau/3;m.poutre((.27*cos(a),.04,.27*sin(a)),(.18*cos(a),.40,.18*sin(a)),.067,BRUN,BOIS)
        profil(m,0,.40,0,[(0,.29),(.04,.33),(.09,.29)],(LAGON,TERRE)[ton],BOIS,16)
def buffet(d,x,z,y,a,w,usage):
    m=d.lot("CommodeServiettesOndes","Mobilier")
    with place(d,m,x,z,y,w,.67,.91,a):
        m.taille_douce((0,.39,0),(w-.05,.75,.64),BRUN,BOIS,coupe=.037)
        for j in range(3):
            u=((j+.5)/3-.5)*(w-.13)
            m.taille_douce((u,.41,.327),((w-.23)/3,.49,.055),LAGON if j%2 else TERRE,BOIS,coupe=.022)
            for k in (-1,1):
                m.courbe([(u-.17+i*.034,.40+k*.055+.023*sin(i*.76),.365)for i in range(11)],.011,LIN,BOIS,5)
            m.boule((u,.56,.365),(.034,.026,.018),MIEL,BOIS,10,5)
        m.taille_douce((0,.84,0),(w,.14,.67),PIN,BOIS,coupe=.025,k=2)
        if usage==0:
            with m.repere(-w*.24,.912,0):linge(m,.54,.42,3)
            vase(m,w*.24,.911,.01,.27,LAGON,anse=True)
        elif usage==1:
            cierge(m,-w*.22,.912,.02,.22,allume=True)
            parchemin(m,w*.19,.912,0,.50,.40,ouvert=False,teinte=TERRE)
        else:
            with m.repere(-w*.24,.912,0):panier(m,.23,.20,anse=False,charge="pommes",n=14)
            vase(m,w*.19,.911,.0,.27,TERRE,anse=True)
def banc(d,x,z,y,a,w,v):
    m=d.lot("BanquettesOndesAssises","Mobilier")
    with place(d,m,x,z,y,w,.77,1.08,a):
        for u in (-w*.5+.15,w*.5-.15):
            m.taille_douce((u,.23,0),(.18,.44,.72),BRUN,BOIS,coupe=.028)
            m.poutre((u,.45,-.28),(u,1.05,-.33),.069,BRUN,BOIS)
        m.taille_douce((0,.47,0),(w,.14,.77),PIN,BOIS,coupe=.027)
        m.taille_douce((0,.80,-.31),(w-.08,.43,.09),LAGON,BOIS,coupe=.027)
        for i in range(4):
            u=((i+.5)/4-.5)*w*.84
            m.boule((u,.61,.03),(w*.113,.080,.29),(LIN,SAUGE,TERRE)[(i+v)%3],ÉTOFFE,17,8)
            m.boule((u,.82,-.253),(w*.08,.137,.026),LIN if i%2 else EAU,ÉTOFFE,16,8)
def table_repas(d,x,z,y):
    m=d.lot("TableRepasOndesPiedsCourbes","Mobilier")
    with place(d,m,x,z,y,2.98,1.28,.91,0):
        for u in (-1.22,1.22):
            for v in (-.43,.43):m.courbe([(u,.04,v),(u*.94,.34,v*.82),(u,.78,v)],.083,BRUN,BOIS,8)
        m.taille_douce((0,.84,0),(2.98,.14,1.28),PIN,BOIS,coupe=.031,k=2)
        m.bloc((0,.915,0),(2.63,.023,.34),LAGON,ÉTOFFE)
        for u in (-.92,0,.92):
            profil(m,u,.93,.12,[(0,.12),(.025,.17),(.062,.185)],IVOIRE,ÉMAIL,16)
            m.boule((u,.997,.12),(.116,.046,.10),"ba8648",GRÈS,14,7)
        vase(m,-.44,.929,-.14,.33,LAGON,anse=True)
        with m.repere(.49,.929,-.14):panier(m,.20,.18,anse=False,charge="pommes",n=14)
def foyer(d,x,z,y,a):
    m=d.lot("PoeleOndesTerre","Mobilier")
    with place(d,m,x,z,y,1.42,.84,2.23,a):
        m.taille_douce((0,.18,0),(1.42,.36,.83),PIERRE,GRÈS,coupe=.036)
        m.taille_douce((0,.75,0),(1.32,.75,.74),TERRE,GRÈS,coupe=.042,k=2)
        m.taille_douce((0,1.15,0),(1.40,.14,.83),FERNOIR,FER,coupe=.024)
        m.taille_douce((0,.72,.382),(.64,.48,.045),FERNOIR,FER,coupe=.026)
        m.poutre((-.14,.78,.411),(.14,.78,.411),.027,MIEL,LAITON)
        profil(m,.24,1.23,.02,[(0,.15),(.035,.22),(.20,.24),(.25,.15)],BRUN,FER,17)
        m.courbe([(.03,1.37,.02),(.0,1.54,.02),(.24,1.61,.02),(.47,1.54,.02),(.45,1.37,.02)],.020,BRUN,BOIS,8)
        profil(m,-.37,1.23,-.22,[(0,.108),(.10,.09),(.86,.09),(.99,.106)],FERNOIR,FER,16)
def lit(d,x,z,y,a,grand,v):
    m=d.lot("LitTeteOndes" if grand else "LitBanquetteCalme","Mobilier")
    w=1.89 if grand else 1.33;L=2.21 if grand else 2.03;ton=(LAGON,SAUGE,TERRE)[v]
    with place(d,m,x,z,y,w+.14,L+.15,1.30,a):
        for u in (-w*.48,w*.48):
            for k in (-1,1):
                ht=1.21 if k<0 else .72
                m.taille_douce((u,ht*.5,k*L*.47),(.15,ht,.15),BRUN,BOIS,coupe=.029)
            m.bloc((u,.30,0),(.16,.27,L),BRUN,BOIS)
        m.bloc((0,.45,0),(w-.13,.23,L-.18),LIN,ÉTOFFE)
        for j in range(7 if grand else 5):
            u=((j+.5)/(7 if grand else 5)-.5)*w*.87
            m.boule((u,.61,L*.19),(w*(.075 if grand else .096),.086,L*.249),melange(ton,.90+.12*(j%3)),ÉTOFFE,16,8)
        for u in ((-w*.22,w*.22) if grand else (0,)):
            m.boule((u,.625,-L*.27),(w*(.19 if grand else .33),.12,.22),IVOIRE,ÉTOFFE,18,8)
        m.taille_douce((0,.92,-L*.47),(w-.11,.52,.12),ton,BOIS,coupe=.036)
        for k in (-1,1):m.courbe([((i/14-.5)*w*.76,.91+k*.066+.045*sin(i*.75),-L*.47+.069)for i in range(15)],.014,MIEL,BOIS,6)
        m.bloc((0,.59,L*.48),(w-.10,.27,.12),BRUN,BOIS)
        if not grand:m.taille_douce((0,.63,L*.30),(w*.77,.09,.43),TERRE,ÉTOFFE,coupe=.027)
def daybed(d,x,z,y,a,v):
    m=d.lot("BanquettesAllongeesOndes","Mobilier")
    with place(d,m,x,z,y,2.10,.88,.84,a):
        for u in (-.86,.86):
            m.taille_douce((u,.22,0),(.18,.43,.80),BRUN,BOIS,coupe=.032)
        m.taille_douce((0,.47,0),(2.10,.15,.87),PIN,BOIS,coupe=.031)
        for i in range(7):
            u=(i-3)*.255
            m.boule((u,.61,.0),(.142,.095,.34),LAGON if v else SAUGE,ÉTOFFE,16,8)
        m.boule((-.72,.73,.02),(.34,.11,.32),LIN,ÉTOFFE,17,8)
        m.taille_douce((.72,.69,.0),(.31,.09,.60),TERRE,ÉTOFFE,coupe=.027)
        m.bloc((0,.38,-.37),(1.96,.14,.09),BRUN,BOIS)
def lecture(d,x,z,y,a,w):
    m=d.lot("TablettesLectureOndes","Mobilier")
    with place(d,m,x,z,y,w,.70,.94,a):
        for u in (-w*.5+.12,w*.5-.12):
            m.taille_douce((u,.42,0),(.16,.81,.62),BRUN,BOIS,coupe=.025)
        m.taille_douce((0,.86,0),(w,.14,.70),PIN,BOIS,coupe=.026)
        m.bloc((0,.27,0),(w-.22,.11,.58),LAGON,BOIS)
        parchemin(m,-w*.19,.935,.0,.75,.46,ouvert=True,teinte=LAGON)
        cierge(m,w*.29,.935,.03,.23,allume=True)
        for j in range(4):
            u=-w*.26+j*.13;hh=.21+.03*(j%3)
            m.taille_douce((u,.33+hh*.5,0),(.10,hh,.34),(LAGON,TERRE,SAUGE)[j%3],BOIS,coupe=.012)
def tapis(d,x,z,y,w,l,v):
    m=d.lot("TapisOndesLagon","Textiles")
    ton=(LAGON,TERRE,SAUGE)[v]
    with m.repere(x,y+.008,z):
        m.bloc((0,.014,0),(w,.028,l),ton,ÉTOFFE)
        for s in (-1,1):m.bloc((s*(w*.5-.07),.031,0),(.08,.013,l-.04),LIN,ÉTOFFE)
        for j in range(6):
            zz=((j+.5)/6-.5)*l*.76
            m.courbe([((i/18-.5)*w*.81,.041,zz+.05*sin(i*.85+j))for i in range(19)],.011,LIN,ÉTOFFE,5)

def construire(cle=KEY):
    assert cle==KEY
    d=Maison(ID,NOM,"Maison des ondes tranquilles, E00072",ANCHOR,NORMAL,ambiance="ferme",recul=2.09)
    d.plan.update(court="Ondes tranquilles",superpose=True,largeur_entree=1.10,largeur_sortie=1.05,portee=2.90,accueil=2.08,
      axe=[[0,0],[0,-2.08],[0,-4.8]],eclairage={"fond":"d8e6e1","ambiant":"e0e9df","energie":.45,"brume":"c1d5ce","densite":.0024,"lueur":.32})
    architecture(d)
    table_repas(d,-6.05,-2.40,0)
    banc(d,-6.05,-.85,0,pi,2.50,0)
    tabouret(d,-6.75,-3.63,0,0);tabouret(d,-5.35,-3.63,0,1)
    foyer(d,-8.0,-5.25,0,-pi/2)
    buffet(d,-6.8,-9.50,0,0,2.5,2)
    baie_x=6.7
    baignoire(d,baie_x,-2.75,0,0,0)
    paravent(d,7.15,-4.38,0,0)
    buffet(d,7.15,-.87,0,pi,2.31,0)
    baignoire(d,6.65,-7.65,0,0,1)
    tabouret(d,7.85,-7.65,0,1)
    buffet(d,6.80,-9.55,0,0,2.32,0)
    panneau(d,-2.24,2.15,-.30,pi,.66,.72,0)
    panneau(d,2.24,2.15,-.30,pi,.66,.72,1)
    panneau(d,-8.74,2.14,-5.25,-pi/2,.84,.76,1)
    panneau(d,8.74,2.20,-5.25,pi/2,.84,.76,0)
    tapis(d,0,-2.41,0,2.5,3.10,0)
    banc(d,-2.21,-.86,0,pi,1.10,0)
    panneau(d,3.035,2.15,-5.05,pi/2,.83,.76,0)
    lit(d,-6.5,-1.84,H,pi,True,0)
    buffet(d,-4.55,-.84,H,pi,1.52,1)
    lecture(d,-7.25,-3.97,H,0,2.10)
    lit(d,6.7,-1.80,H,pi,False,1)
    buffet(d,4.87,-.86,H,pi,1.52,1)
    daybed(d,7.1,-3.98,H,0,1)
    banc(d,0,-.87,H,pi,2.25,1)
    panneau(d,-2.24,H+1.93,-.30,pi,.68,.77,0)
    panneau(d,2.24,H+1.93,-.30,pi,.68,.77,1)
    panneau(d,-8.74,H+2.10,-5.25,-pi/2,.84,.96,1)
    panneau(d,8.74,H+2.10,-5.25,pi/2,.84,.96,0)
    tapis(d,0,-2.7,H,2.70,2.65,1)
    lecture(d,-6.45,-.85,U,pi,2.55)
    daybed(d,-7.20,-3.80,U,0,0)
    daybed(d,6.3,-1.05,U,pi,1)
    lecture(d,7.05,-3.92,U,0,2.12)
    tapis(d,0,-2.2,U,2.60,2.80,2)
    banc(d,0,-.84,U,pi,2.25,0)
    buffet(d,2.20,-9.54,U,0,2.25,0)
    buffet(d,-6.8,-9.55,U,0,2.8,1)
    banc(d,-6.75,-7.90,U,pi,2.55,0)
    tapis(d,0,-8.42,U,3.75,1.53,0)
    lecture(d,6.48,-9.55,U,0,2.42)
    panneau(d,-2.24,U+1.93,-.30,pi,.68,.77,0)
    panneau(d,2.24,U+1.93,-.30,pi,.68,.77,1)
    panneau(d,-8.74,U+2.12,-5.25,-pi/2,.84,.90,0)
    panneau(d,8.74,U+2.12,-5.25,pi/2,.84,.90,1)
    panneau(d,0,U+2.10,-D+.30,0,1.36,.91,1)
    for x,z,p,t,r,e in [(-6.05,-2.45,H,"f4e3bf",5.2,1.80),(0,-2.60,H,"f5e6bf",5.2,1.76),(6.3,-2.7,H,"deeee5",5.0,1.75),
       (-6.7,-6.0,H,"f3ddbb",4.9,1.60),(6.65,-7.65,H,"d8e9df",4.8,1.55),
       (-6.4,-2.10,U,"f3e5b7",5.1,1.67),(0,-2.02,U,"e5e9d8",4.7,1.62),(6.3,-2.10,U,"e8eddf",5.0,1.70),
       (-6.33,-2.15,U+H2,"f4e3bd",5.0,1.69),(0,-2.0,U+H2,"e6e9dc",4.8,1.58),(6.35,-2.1,U+H2,"dfeee1",5.0,1.69),
       (-6.45,-8.3,U+H2,"e6e9db",4.9,1.59),(0,-8.6,U+H2,"e4ecdf",4.2,1.63),(6.44,-8.3,U+H2,"f3e0c3",4.9,1.56)]:
        suspension(d,x,z,p-.76,p-.23,taille=.38,rayon=r,niveau=e,teinte=t,mouvement=.38)
    stations=[("Entrée",0,-2.08,0),("Repas",-4.1,-2.4,0),("Foyer",-6.6,-5.25,0),("Salle d'eau",4.45,-3.18,0),("Réserve",4.45,-6.93,0),
      ("Pied de volée",-4.75,ZA,0),("Palier",6.47,ZA,H),("Galerie",6.47,ZB,H),
      ("Chambre couple",-4.47,-2.23,H),("Chambre veilleur",4.47,-2.23,H),("Palier second",-4.75,ZB,U),("Lecture",-6.45,-2.15,U),("Repos",6.35,-2.4,U),("Salle calme",0,-8.42,U),("Carnets",6.48,-8.18,U)]
    for name,x,z,y in stations:d.repere(name,x,z,y)
    vues=[("entree",0,-2.08,0,0,1.34,-5.05,73),("repas",-4.1,-2.40,0,-6.05,1.08,-2.40,73),("foyer",-6.6,-5.25,0,-8,1.1,-5.25,73),
      ("eau",4.45,-3.18,0,6.7,1.22,-2.75,74),("reserve",4.45,-6.93,0,6.65,.85,-7.65,74),("montee",-4.75,ZA,0,0,1.92,ZA,73),("palier",6.47,ZA,H,6.47,H+1.2,-4.4,73),
      ("couple",-4.47,-2.23,H,-6.5,H+1.05,-1.84,75),("veilleur",4.47,-2.23,H,6.7,H+1.05,-1.8,74),("montee2",6.47,ZB,H,0,H+1.75,ZB,75),
      ("lecture",-6.45,-2.15,U,-6.45,U+1.1,-.85,73),("repos",6.35,-2.4,U,6.3,U+.95,-1.05,73),("calme",0,-8.42,U,-6.75,U+1,-7.9,73),("carnets",6.48,-8.18,U,6.48,U+1.08,-9.55,74),("sortie",0,-4.3,0,0,1.3,-.10,72)]
    for n,x,z,y,tx,ty,tz,f in vues:d.vue(n,(x,y+1.67,z),(tx,ty,tz),f)
    d.plan["parcours"]=[[0,-2.08],[-4.1,-2.4],[-4.1,-5.25],[-6.6,-5.25],[-4.1,-5.25],[0,-5.25],[0,-3.18],[4.45,-3.18],[2.5,-3.18],[2.5,-6.93],[4.45,-6.93],[2.5,-6.93],[-4.75,-6.93],[-4.75,ZA],[A,ZA,0],[B,ZA,H],[6.47,ZA,H],[6.47,ZB,H],[6.47,-4.95,H],[4.47,-4.95,H],[4.47,-2.23,H],[0,-2.23,H],[-4.47,-2.23,H],[0,-2.23,H],[4.47,-2.23,H],[4.47,-4.95,H],[6.47,-4.95,H],[6.47,ZB,H],[B,ZB,H],[A,ZB,U],[-4.75,ZB,U],[-4.75,-2.15,U],[-6.45,-2.15,U],[-4.75,-2.23,U],[0,-2.23,U],[4.47,-2.23,U],[6.35,-2.4,U],[4.47,-2.23,U],[0,-2.23,U],[-4.75,-2.23,U],[-4.75,ZB,U],[-4.75,-8.42,U],[0,-8.42,U],[6.48,-8.18,U],[0,-8.42,U],[-4.75,-8.42,U],[-4.75,ZB,U],[A,ZB,U],[B,ZB,H],[6.47,ZB,H],[6.47,ZA,H],[B,ZA,H],[A,ZA,0],[-4.75,ZA],[-4.75,-6.93],[0,-6.93],[0,-2.08]]
    return d

def lancer():
    if "--" not in sys.argv:raise SystemExit("Indiquer RACINE_SORTIE après --")
    sortie=Path(sys.argv[sys.argv.index("--")+1])
    atelier.RECETTES[KEY]=(SCENE,"interieur_e00072");SCENES[SCENE]="interieurs_001"
    plan=atelier.fabriquer(KEY,sortie)
    dossier=sortie/"jeu/monde/interieurs_001_additions";dossier.mkdir(parents=True,exist_ok=True)
    (dossier/(KEY+".json")).write_text(json.dumps(plan,sort_keys=True,ensure_ascii=False,allow_nan=False,separators=(",",":"))+"\n",encoding="utf-8",newline="\n")
if __name__=="__main__":lancer()
