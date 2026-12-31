"""E00018 - Maison des veines de pierre, invention non canonique."""
import sys,json,os
from pathlib import Path
from math import pi,tau,sin,cos
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
if os.getenv("AINCRAD_RECETTES"):sys.path.append(os.environ["AINCRAD_RECETTES"])
import interieurs_001_blender as atelier
from interieurs_001_blender import Interieur,profil,cercle,cadre,losange,flamme
from ensembles_blender import SCENES
from charpente_logis import Baie as _Baie,mur,huis,sol,poutres,garde,escalier,suspension,place,croisee,point
from mobilier_interieur import lame,cierge,vase,parchemin
from objets_logis import panier,linge
from maillage import BOIS,CHAUX,GRÈS,BLOC,FER,LAITON,ÉTOFFE,ÉMAIL,PLEIN,VITRE,melange
KEY="e00018";ID=100018;SCENE="E00018";NOM="Maison des veines de pierre"
W,D=20.088177859,11.308138038;H,H2=3.672813044,3.180854516
ANCHOR=(2895.612398682,1202.904733276);NORMAL=(-.287862002,.957671900)
ETAGES=(0,H,H+H2)
X0,X1=-W/2+.24,W/2-.24;Z0,Z1=-.15,-D+.24
IVOIRE="ddd5bd";ARDOISE="65737b";OMBRE="484d4e";PIN="c19861";NOYER="75543d";OR="c29b59";OCRE="b27b43";LIN="d6c6a9";FERNOIR="343735";VERT="537069"
PIERRES=("7c8a93","a9a2a3","9e846e","a3a99b","71868c")
PLANCHES=("927254","ab895f","aa8059","b79b72","997c5c")
PAVES=("999e9e","a9aaa3","bfc0b6","8e999c")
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
    typ="clos" if (i+28+cote*5+n*3)%11==3 else "jour"
    if typ=="jour" and ((cote,n,i) in {(0,0,0),(0,0,4),(1,0,0),(1,0,1),(3,0,0),(3,0,1),(2,0,0),(2,0,3),(0,1,1),(0,2,3),(2,1,0),(2,2,3)}):
        typ="journu"
    return Baie(u,w,(1.937 if n==0 else 1.548)*sy,(1.481 if n==0 else 1.376)*sy,typ,
          f"{'Avant' if cote%2==0 else 'Pignon'}{int(n>0)}{typ.capitalize()}{'Bas' if n==0 else 'Haut'}",
          ARDOISE if n==0 else OCRE)

def tremie(d,y,x0,x1,z0,z1,ton):
    sol(d,X0,X1,z1,Z0,y=y,teintes=ton)
    sol(d,X0,x0,z0,z1,y=y,teintes=ton);sol(d,x1,X1,z0,z1,y=y,teintes=ton)
    sol(d,X0,X1,Z1,z0,y=y,teintes=ton)
    m=d.lot("BalustresFerEtOr","Charpente")
    for z in (z0,z1):
        with m.repere((x0+x1)/2,y,z):garde(m,x1-x0,haut=1.02,barre=ARDOISE,ornes=False)
        d.bloc(((x0+x1)/2,y+.49,z),(x1-x0,.96,.095),plan=False)
    pied=x1 if y==H else x0
    with m.repere(pied,y,(z0+z1)/2,pi/2):garde(m,z1-z0-.22,haut=1.02,barre=ARDOISE,ornes=False)
    d.bloc((pied,y+.49,(z0+z1)/2),(.10,.96,z1-z0),plan=False)
def architecture(d):
    x=W/2-.12;a=-.10;b=-D+.12
    for n,y in enumerate(ETAGES):
        ht=H if n==0 else H2
        for cote in range(4):
            span=W if cote%2==0 else D;nb=(5,2,4,2)[cote]
            baies=[fenetre(n,cote,i,span,nb) for i in range(nb) if not(cote==0 and n==0 and i==2)]
            if cote==0 and n==0:baies.append(huis(0,2.728322233,2.804470445,ferme=True,modele="Pierre",couleur=ARDOISE))
            ox,oz,largeur,angle=((0,a,W-.24,pi),(x,(a+b)/2,D-.43,pi/2),(0,b,W-.24,0),(-x,(a+b)/2,D-.43,-pi/2))[cote]
            mur(d,ox,oz,largeur,ht,y=y,a=angle,baies=baies,ton=IVOIRE if n else "d3cec0",bois=ARDOISE if n==0 else OCRE,lambris=.86 if n==0 else .70,ep=.19)
    sol(d,X0,-2.5,Z1,Z0,teintes=PLANCHES)
    sol(d,-2.5,3.0,Z1,Z0,teintes=PAVES,mat=GRÈS,module=(.74,.50))
    sol(d,3.0,X1,Z1,Z0,teintes=("a7a5a0","938e87","b3ada5","a7a096"),mat=GRÈS,module=(.46,.46))
    mid=(Z1+Z0)/2;dl=Z0-Z1
    mur(d,3.0,mid,dl,H-.25,a=pi/2,cloison=True,ep=.18,bois=ARDOISE,lambris=.73,
        baies=[huis(2.40,1.94,2.46,modele="Cabinet"),huis(-2.20,1.88,2.41,modele="Vitrine")])
    pied=1.6;sommet=-7.20;ZA=-9.16;ZB=-6.42;e=.87
    tremie(d,H,sommet,pied,ZA-e,ZA+e,PLANCHES)
    escalier(d,pied,sommet,ZA,1.54,H,n=20,ouvert=False,retour=None,couleur=ARDOISE)
    tremie(d,H+H2,sommet,pied,ZB-e,ZB+e,PLANCHES)
    escalier(d,sommet,pied,ZB,1.54,H+H2,bas=H,n=18,ouvert=False,retour=None,couleur=OCRE)
    poutres(d,X0,X1,ZA+e+.15,Z0,H-.30,fermer=False,ton=NOYER,portee=1.95,aisseliers=False)
    poutres(d,X0,X1,ZB+e+.15,Z0,H+H2-.30,fermer=False,ton=NOYER,portee=1.92,aisseliers=False)
    poutres(d,X0,X1,Z1,Z0,H+2*H2-.17,fermer=True,ton=NOYER,portee=1.83,aisseliers=False)
    for n,y in ((1,H),(2,H+H2)):
        # L'est répartit les espaces personnels et les archives, l'ouest reste salle de passage.
        mur(d,3.0,mid,dl,H2-.20,y=y,a=pi/2,cloison=True,ep=.18,bois=OCRE,lambris=.67,
            baies=[huis(2.34,1.70,2.34,modele=f"Repos{n}"),huis(-2.05,1.70,2.34,modele=f"Archives{n}")])
        mur(d,(3.0+X1)/2,-5.5,X1-3.0,H2-.20,y=y,cloison=True,ep=.18,bois=OCRE,lambris=.67,
            baies=[huis(1.30,1.65,2.34,modele=f"EntrePieces{n}")])
        # Petit salon haut en avant, suffisamment loin de la première trémie.
        mur(d,-3.15,-2.48,4.55,H2-.2,y=y,a=pi/2,cloison=True,ep=.18,bois=ARDOISE,lambris=.65,
            baies=[huis(-.57,1.62,2.30,modele=f"Lecture{n}")])

def cristaux(m,ton,variant):
    # Cristaux modelés par anneaux irréguliers facettés, pentagonaux et hexagonaux,
    # silhouette non copiée; pointes et matrice de la roche en volume.
    m.boule((0,.07,0),(.20,.095,.17),melange(ton,.62),GRÈS,9,5)
    for j in range(5):
        a=j*tau/5+variant*.53
        x=.095*cos(a);z=.095*sin(a);r=.044+.009*(j%3);h=.13+.028*((j+variant)%4)
        n=5+(j%2)
        A=[];B=[];C=[]
        for i in range(n):
            angle=i*tau/n+variant*.44
            A.append((x+r*.82*cos(angle),.10,z+r*.82*sin(angle)))
            B.append((x+r*cos(angle)+.035*cos(a),.10+h*.76,z+r*sin(angle)+.034*sin(a)))
        C=(x+.051*cos(a),.10+h,z+.055*sin(a))
        for i in range(n):
            k=(i+1)%n
            col=melange(ton,.84+.28*(i%3)/2)
            m.face([A[i],A[k],B[k],B[i]],col,GRÈS)
            m.face([B[i],B[k],C],melange(ton,1.16),GRÈS)
        m.face(list(reversed(A)),melange(ton,.65),GRÈS)
def plaque_strates(m,ton,variant):
    # Échantillon construit en six couches à texture géométrique.
    for i in range(6):
        w=.33-.015*(i%3);z=.22+.013*sin(i)
        m.taille_douce((.018*sin(i*1.1),.027+i*.028,.012*cos(i)),(w,.033,z),melange(ton,.76+.14*((i+variant)%4)),GRÈS,coupe=.019,k=1)
    for j in range(4):
        m.boule(((j-1.5)*.064,.197,.025*sin(j)),(.044,.018,.036),OR,GRÈS,9,5)
def fossile(m,ton,variant):
    # Relief imaginaire en trajet spiralé sculpté, pas animal identifié.
    m.taille_douce((0,.064,0),(.42,.12,.34),ton,GRÈS,coupe=.047,k=2)
    pts=[]
    for j in range(56):
        t=j/55;a=t*4.8*pi
        r=.012+t*.127
        pts.append((.90*r*cos(a),.133+.013*sin(a*.5),.69*r*sin(a)))
    m.courbe(pts,.012,melange(ton,1.42),GRÈS,5)
    for i in range(8):
        a=i*tau/8;r=.13
        m.poutre((r*.77*cos(a),.131,.69*r*.77*sin(a)),(r*cos(a),.133,.69*r*sin(a)),.009,melange(ton,1.32),GRÈS)

def vitrine(d,x,z,y,a,theme=0):
    m=d.lot("VitrineRochesAnneaux","Mobilier")
    with place(d,m,x,z,y,3.65,.90,2.54,a):
        m.taille_douce((0,.34,0),(3.62,.65,.85),NOYER,BOIS,coupe=.04)
        m.bloc((0,1.55,-.39),(3.48,1.80,.08),OMBRE,BOIS)
        for k in (-1,1):
            m.taille_douce((k*1.75,1.54,0),(.15,1.79,.88),NOYER,BOIS,coupe=.032)
            m.poutre((k*1.74,.66,.42),(k*1.74,2.41,.42),.042,OR,LAITON)
        for h in (.69,1.26,1.83,2.42):
            m.taille_douce((0,h,0),(3.61,.12,.89),PIN,BOIS,coupe=.018)
            m.bloc((0,h,.455),(3.53,.031,.023),OR,LAITON)
        for j in range(5):
            u=(j-2)*.67
            m.taille_douce((u,.34,.443),(.63,.45,.06),ARDOISE,BOIS,coupe=.019)
            cercle(m,(u,.39,.485),(1,0,0),(0,1,0),.044,.009,OR,LAITON,12)
        for j in range(5):
            u=(j-2)*.67
            m.poutre((u-.29,.68,.44),(u-.29,2.42,.44),.024,NOYER,BOIS)
        # Porte vitrée figurée par les montants et petits carreaux dans les bords,
        # ouverture centrale sans transparence superposée à la roche.
        for k in (-1,1):
            cadre(m,k*1.53,1.555,.47,.33,1.69,.048,OR,profondeur=.033)
            m.bloc((k*1.53,1.555,.456),(.23,1.57,.013),"96b8b2",VITRE)
    def world(u,v,w):return (x+u*cos(a)-w*sin(a),y+v,z+u*sin(a)+w*cos(a))
    for j in range(5):
        for k in range(3):
            u=(j-2)*.67;zz=.02+.07*sin(j+k)
            ton=PIERRES[(j+2*k+theme)%5]
            typ=(j+k+theme)%3;variant=(j+k)%2
            f=(cristaux,plaque_strates,fossile)[typ];nom=("Cristaux","Strates","Fossile")[typ]+ton+str(variant)
            # Une identité stable par type, couleur et relief; même géométrie instanciée.
            d.serie(nom,world(u,.755+k*.57+(.027 if typ==0 else 0),zz),a+.38*sin(j*1.2+k),f,ton,variant)
def table_examen(d):
    m=d.lot("TableExamenOctogone","Mobilier")
    with place(d,m,6.37,-4.65,0,2.30,2.30,1.04,0):
        for i in range(4):
            a=i*tau/4+.37
            x=.85*cos(a);z=.85*sin(a)
            m.courbe([(x,.035,z),(.64*x,.35,.64*z),(.88*x,.66,.88*z),(x,.83,z)],.104,NOYER,BOIS,9)
            m.boule((x,.065,z),(.15,.071,.15),PIN,BOIS,12,6)
        profil(m,0,.81,0,[(0,1.04),(.10,1.13),(.15,1.11)],NOYER,BOIS,8)
        m.bloc((0,.97,0),(1.54,.034,1.42),LIN,ÉTOFFE)
        for i,(x,z) in enumerate(((-.43,-.33),(.45,-.28),(-.21,.43))):
            with m.repere(x,.998,z,.38*i):
                (cristaux,plaque_strates,fossile)[i](m,PIERRES[i],i)
        # Loupe privée sur socle et poignée en laiton, posée à côté des roches.
        m.poutre((.54,1.005,.42),(.76,1.005,.67),.038,NOYER,BOIS)
        with m.repere(.47,1.035,.33):
            cercle(m,(0,0,0),(1,0,0),(0,0,1),.18,.018,OR,LAITON,24)
            m.fut((0,-.006,0),(0,.006,0),.141,.141,"b0cdc8",VITRE,21)
        for j in range(3):
            m.poutre((-.72,1.02,.16+j*.07),(-.44,1.03,.16+j*.07),.016,FERNOIR,FER)
    m=d.lot("SiegeEtudeBas","Mobilier")
    with place(d,m,6.37,-6.20,0,.67,.67,.76,0):
        for i in range(4):
            a=i*tau/4+.45
            m.poutre((.255*cos(a),.025,.255*sin(a)),(.22*cos(a),.53,.22*sin(a)),.055,NOYER)
        profil(m,0,.52,0,[(0,.27),(.055,.34),(.11,.29)],ARDOISE,BOIS,12)
        m.boule((0,.672,-.06),(.28,.11,.25),LIN,ÉTOFFE,16,8)

def lanterne(m,ton,forme):
    profil(m,0,0,0,[(0,.105),(.045,.15),(.07,.135)],NOYER,BOIS,8)
    for i in range(6):
        a=i*tau/6
        m.poutre((.112*cos(a),.066,.112*sin(a)),(.095*cos(a),.30+.055*forme,.095*sin(a)),.014,OR,LAITON)
    profil(m,0,.32+.055*forme,0,[(0,.14),(.045,.10),(.10,.037)],ton,FER,8)
    m.boule((0,.18,0),(.078,.08,.08),"f1c57b",VITRE,12,7)
    m.courbe([(-.046,.43+.055*forme,0),(0,.49+.055*forme,0),(.046,.43+.055*forme,0)],.011,OR,LAITON,7)
def console_lanternes(d,x,z,y,a):
    m=d.lot("ConsoleLanternesCourbes","Mobilier")
    with place(d,m,x,z,y,2.63,.66,1.04,a):
        for s in (-1,1):
            m.courbe([(s*1.15,.03,0),(s*1.07,.42,.12),(s*1.19,.84,0)],.107,NOYER,BOIS,8)
            m.bloc((s*1.14,.085,0),(.19,.17,.57),PIN,BOIS)
        m.taille_douce((0,.91,0),(2.62,.20,.64),PIN,BOIS,coupe=.034,k=2)
        m.bloc((0,.28,0),(2.31,.10,.55),ARDOISE,BOIS)
    for j in range(5):
        u=(j-2)*.47
        xx=x+u*cos(a);zz=z+u*sin(a)
        ton=(ARDOISE,OCRE,OMBRE)[j%3]
        d.serie("LanterneMinerale"+ton+str(j%2),(xx,y+1.02,zz),a+.12*j,lanterne,ton,j%2)
    d.lumiere((x,y+1.27,z),"ffd58b",3.0,.62)

def foyer(d):
    m=d.lot("AtreStratesArdoise","Mobilier")
    with place(d,m,-8.70,-6.78,0,3.25,1.65,2.93,-pi/2):
        m.bloc((0,.11,.09),(3.21,.22,1.58),OMBRE,GRÈS)
        m.bloc((0,1.02,-.58),(2.83,1.9,.18),"413c35",BLOC)
        for s in (-1,1):
            for j in range(6):
                m.taille_douce((s*(1.09+.025*sin(j)),.36+j*.29,0),(.72,.286,1.31),PIERRES[(j+int(s))%5],GRÈS,coupe=.031)
        m.taille_douce((0,2.06,0),(3.13,.21,1.47),ARDOISE,GRÈS,coupe=.044,k=2)
        for j in range(4):
            m.taille_douce((0,2.24+j*.16,-.35),(2.71-.28*j,.158,.77),PIERRES[(j+1)%5],GRÈS,coupe=.022)
        m.taille_douce((0,2.93,-.40),(1.72,.40,.74),"9c9587",GRÈS,coupe=.025)
        for i in range(5):
            m.poutre((-.56+i*.24,.28,-.21+.035*i),(-.36+i*.15,.35+.025*(i%3),.12+.09*sin(i)),.076+.008*(i%2),NOYER,BOIS)
        for i in range(11):
            m.boule(((i-5)*.095,.27+.018*(i%3),.08*sin(i*1.25)),(.065,.037,.06),("b44d29" if i%3 else "5d4237"),GRÈS,9,5)
        for u in (-.57,.54):
            m.poutre((u,.23,-.33),(u,.23,.36),.047,FERNOIR,FER)
            m.poutre((u,.23,.29),(u,.49,.29),.045,FERNOIR,FER)
        for x,z,h in ((-.28,.01,.25),(-.05,.14,.38),(.23,-.06,.22)):
            flamme(m,(x,.39,z),h,base="953f24",milieu="df8b38",coeur="f7ce81",brins=5)
        for s in (-1,1):
            with m.repere(s*1.13,2.20,.12):plaque_strates(m,PIERRES[int(s)+1],1)
    d.lumiere((-7.48,1.15,-6.78),"ffc58b",4.0,1.75)
def fauteuil(m,ton):
    for x in (-.43,.43):
        for z in (-.34,.34):
            m.taille_douce((x,.24,z),(.12,.48,.12),NOYER,BOIS,coupe=.024)
        m.courbe([(x,.46,.38),(x,.68,.31),(x,.76,-.28)],.073,NOYER,BOIS,8)
    m.taille_douce((0,.46,0),(.95,.18,.81),NOYER,BOIS,coupe=.045)
    m.boule((0,.60,.015),(.42,.13,.35),ton,ÉTOFFE,18,8)
    for s in (-1,1):
        m.poutre((s*.43,.44,-.34),(s*.43,1.22,-.44),.068,NOYER,BOIS)
    m.boule((0,.92,-.37),(.43,.34,.13),ton,ÉTOFFE,20,10)
    for i in range(5):
        m.boule(((i-2)*.15,.92,-.225),(.023,.031,.016),OR,BOIS,10,5)
def siege(d,x,z,y,a,ton):
    d.bloc((x,y+.56,z),(1.06,1.12,1.06))
    d.serie("FauteuilBoutons"+ton,(x,y,z),a,fauteuil,ton)
def salon(d):
    siege(d,-6.49,-1.74,0,pi,ARDOISE)
    siege(d,-7.22,-4.31,0,0,OCRE)
    siege(d,-4.53,-3.10,0,pi/2,VERT)
    m=d.lot("TableChesneFeston","Mobilier")
    with place(d,m,-6.45,-3.05,0,1.26,1.26,.68,0):
        for i in range(3):
            a=i*tau/3+.26
            m.courbe([(.43*cos(a),.04,.43*sin(a)),(.27*cos(a),.26,.27*sin(a)),(.36*cos(a),.59,.36*sin(a))],.078,NOYER,BOIS,8)
        profil(m,0,.55,0,[(0,.60),(.083,.65),(.12,.60)],PIN,BOIS,14)
        with m.repere(0,.67,0):panier(m,.24,.31,anse=True,charge="pommes",teinte="ad8251")
        with m.repere(.36,.67,.02):plaque_strates(m,PIERRES[1],1)

def lit(d,x,z,y,a,ton,large=True):
    m=d.lot("LitTeteAilesDePierre","Mobilier")
    w=1.79 if large else 1.21;L=2.14 if large else 1.94
    with place(d,m,x,z,y,w+.16,L+.14,1.31,a):
        for s in (-1,1):
            m.taille_douce((s*w*.49,.29,0),(.15,.27,L),NOYER,BOIS,coupe=.03)
            for k in (-1,1):
                ht=1.3 if k<0 else .62
                m.taille_douce((s*w*.48,ht*.5,k*L*.47),(.14,ht,.15),PIN,BOIS,coupe=.035)
        m.bloc((0,.41,0),(w-.10,.22,L-.15),LIN,ÉTOFFE)
        for j in range(6):
            u=((j+.5)/6-.5)*w*.92
            m.boule((u,.55,L*.21),(w*.082,.074,L*.24),melange(ton,.87+.19*sin(j)),ÉTOFFE,17,7)
        for s in (-1,1):
            m.boule((s*w*.22,.59,-L*.27),(w*.205,.13,.26),IVOIRE,ÉTOFFE,17,9)
        m.taille_douce((0,.83,-L*.47),(w+.05,.63,.125),ARDOISE,BOIS,coupe=.045,k=2)
        for i in range(7):
            x=((i+.5)/7-.5)*w*.92
            for s in (-1,1):
                m.poutre((x,.74,-L*.47+.07),(x+s*.083,.99,-L*.47+.072),.015,OR,LAITON)
        m.bloc((0,.57,L*.48),(w+.07,.28,.11),NOYER,BOIS)
def commode(d,x,z,y,a):
    m=d.lot("CommodeEcaillesEtPoignees","Mobilier")
    with place(d,m,x,z,y,1.94,.72,1.19,a):
        m.taille_douce((0,.53,0),(1.88,.96,.68),NOYER,BOIS,coupe=.042)
        m.taille_douce((0,1.08,0),(1.96,.21,.71),PIN,BOIS,coupe=.025)
        for i in range(3):
            h=.30+i*.28
            for s in (-1,1):
                m.taille_douce((s*.44,h,.348),(.84,.24,.06),ARDOISE,BOIS,coupe=.029)
                cercle(m,(s*.44,h,.399),(1,0,0),(0,1,0),.044,.01,OR,LAITON,12)
        with m.repere(-.51,1.19,0):linge(m,.6,.35,3)
        vase(m,.56,1.185,0,.22,OCRE,anse=True)

def tapis(d,x,z,y,w,l,ton):
    m=d.lot("TapisStratesBrodees","Textiles")
    with m.repere(x,y+.008,z):
        m.bloc((0,.013,0),(w,.026,l),LIN,ÉTOFFE)
        for s in (-1,1):
            m.bloc((s*(w*.5-.06),.033,0),(.045,.012,l-.05),ton,ÉTOFFE)
            m.bloc((0,.033,s*(l*.5-.06)),(w-.15,.012,.05),ton,ÉTOFFE)
        for j in range(7):
            v=((j+.5)/7-.5)*l*.88
            for i in range(8):
                u=((i+.5)/8-.5)*w*.89
                k=.05*sin(i*1.7+j)
                m.face([(u-.04,.041,v-.09+k),(u+.06,.041,v-.06+k),(u+.055,.041,v+.065+k),(u-.04,.041,v+.035+k)],PIERRES[(i+j)%5],ÉTOFFE)

def carte_gisement(m,w,h,variant,ton):
    m.taille_douce((0,0,-.045),(w+.075,h+.075,.082),NOYER,BOIS,coupe=.022)
    m.bloc((0,0,.011),(w,h,.026),LIN,ÉTOFFE)
    for j in range(4):
        vv=(j-1.5)*h*.18
        pts=[((i/12-.5)*w*.85,vv+.046*sin(i*.82+variant*.8+j),.029)for i in range(13)]
        m.courbe(pts,.014,PIERRES[(j+variant)%5],GRÈS,6)
    for i in range(5):
        x=(i-2)*w*.16;y0=.13*h*cos(i*1.1+variant)
        m.boule((x,y0,.049),(.029,.029,.016),OR if i%2 else ton,GRÈS,9,5)
def panneau_gisement(d,x,y,z,a,w,h,v):
    m=d.lot("CartesGisementReleves","Ornement")
    with m.repere(x,y,z,a):carte_gisement(m,w,h,v,ARDOISE)
def flanc_pierre(d):
    m=d.lot("EchantillonsFlancVeines","Charpente")
    for j,x in enumerate((-5.85,-4.05,-2.25,-.53)):
        ht=H*(1.6-x)/8.8
        yy=.22+ht*.37
        m.taille_douce((x,yy,-8.28),(.86,.43,.075),ARDOISE,BOIS,coupe=.026,k=2)
        for s in (-1,1):m.bloc((x+s*.30,yy,-8.348),(.08,.30,.076),NOYER,BOIS)
        for k in range(3):
            u=x+(k-1)*.23
            m.taille_douce((u,yy+.033,-8.226),(.18,.20,.039),PIERRES[(j+k)%5],GRÈS,coupe=.020,k=1)
            for i in range(3):
                m.bloc((u,yy+.016+(i-1)*.047,-8.199),(.125,.013,.012),melange(PIERRES[(j+k+i+1)%5],1.12),GRÈS)
            m.bloc((u,yy-.13,-8.224),(.14,.053,.023),LIN,ÉTOFFE)
        m.poutre((x-.35,yy+.17,-8.225),(x+.35,yy+.17,-8.225),.016,OR,LAITON)
def caisse(d,x,z,y,a,w,dep,h,variant):
    m=d.lot("CaissesReserveEtiquettes","Mobilier")
    with place(d,m,x,z,y,w,dep,h,a):
        m.taille_douce((0,h*.48,0),(w-.035,h*.93,dep-.04),PIN,BOIS,coupe=.026)
        for s in (-1,1):
            m.bloc((s*(w*.5-.06),h*.49,dep*.5-.01),(.12,h*.95,.06),ARDOISE,BOIS)
        for k in range(4):
            m.bloc((0,h*(.12+k*.23),dep*.5+.011),(w-.11,.037,.027),NOYER,BOIS)
        m.taille_douce((0,h-.006,0),(w,.068,dep),NOYER,BOIS,coupe=.026)
        u=(-.16 if variant%2 else .16)*w
        m.bloc((u,h*.65,dep*.5+.031),(.25,.13,.017),LIN,ÉTOFFE)
        for k in range(3):m.bloc((u+.018,h*.65+(k-1)*.027,dep*.5+.042),(.18,.011,.008),ARDOISE,BOIS)
def reserve(d,x,z,y,a,variant):
    m=d.lot("BuffetsArchivesEtBacs","Mobilier")
    with place(d,m,x,z,y,3.55,.89,1.42,a):
        for s in (-1,1):
            m.taille_douce((s*1.60,.62,0),(.18,1.23,.83),NOYER,BOIS,coupe=.028)
        m.taille_douce((0,.18,0),(3.50,.14,.84),PIN,BOIS,coupe=.024)
        m.taille_douce((0,.72,0),(3.50,.13,.88),PIN,BOIS,coupe=.024)
        m.taille_douce((0,1.35,0),(3.55,.14,.89),NOYER,BOIS,coupe=.032)
        for j in range(5):
            u=(j-2)*.61
            m.taille_douce((u,.48,0),(.56,.39,.78),OCRE if variant else ARDOISE,BOIS,coupe=.022)
            m.bloc((u,.51,.404),(.18,.057,.024),NOYER,BOIS)
            m.bloc((u,.40,.405),(.20,.10,.018),LIN,ÉTOFFE)
            for i in range(3):m.bloc((u,.40+(i-1)*.021,.418),(.14,.010,.008),OMBRE,BOIS)
        for j in range(3):
            u=(j-1)*1.0;hh=.39+.05*((j+variant)%2)
            m.taille_douce((u,.795+hh*.50,-.02),(.88,hh,.71),NOYER if j%2 else ARDOISE,BOIS,coupe=.026)
            m.bloc((u,.79+hh*.63,.344),(.62,.060,.033),PIN,BOIS)
            m.bloc((u,.79+hh*.34,.345),(.21,.105,.019),LIN,ÉTOFFE)
        if variant==0:
            with m.repere(-.95,1.422,0):plaque_strates(m,PIERRES[2],1)
            parchemin(m,0,1.422,.05,.80,.49,ouvert=True,teinte=ARDOISE)
            with m.repere(1.05,1.421,0):fossile(m,PIERRES[3],1)
        else:
            parchemin(m,-.80,1.421,0,.58,.41,ouvert=False,teinte=VERT)
            with m.repere(.15,1.423,0):linge(m,.54,.42,3)
            vase(m,1.05,1.421,.0,.27,OCRE,anse=True)
def ecritoire(d,x,z,y,a,variant):
    m=d.lot("EcritoireCarnetsMineraux","Mobilier")
    with place(d,m,x,z,y,2.63,.66,1.04,a):
        for u in (-1.13,1.13):
            m.taille_douce((u,.46,0),(.18,.92,.59),NOYER,BOIS,coupe=.026)
        m.taille_douce((0,.91,0),(2.62,.20,.64),PIN,BOIS,coupe=.034,k=2)
        m.bloc((0,.27,0),(2.31,.10,.55),ARDOISE,BOIS)
        for i in range(5):
            u=-.91+i*.16
            hh=.22+.035*((i+variant)%4)
            m.taille_douce((u,.324+hh*.5,0),(.125,hh,.36),PIERRES[(i+variant)%5],BOIS,coupe=.010)
            m.bloc((u,.324+hh*.62,.189),(.087,.054,.014),OR,BOIS)
        with m.repere(.69,.324,0):linge(m,.64,.40,2)
        parchemin(m,-.20,1.013,0,.80,.49,ouvert=True,teinte=VERT if variant else ARDOISE)
        parchemin(m,-.85,1.013,-.02,.52,.33,ouvert=False,teinte=OCRE)
        cierge(m,.85,1.013,.02,.28,allume=True)
        if variant==0:
            with m.repere(.37,1.014,.06):plaque_strates(m,PIERRES[4],1)
        else:
            vase(m,.32,1.012,.03,.19,VERT,anse=True)
def table_lecture(d,x,z,y,variant):
    m=d.lot("GueridonsLectureDifferents","Mobilier")
    with place(d,m,x,z,y,.78,.72,.72,0):
        for i in range(3):
            a=i*tau/3+.3
            m.poutre((.30*cos(a),.04,.28*sin(a)),(.22*cos(a),.60,.22*sin(a)),.067,NOYER,BOIS)
        if variant:
            m.taille_douce((0,.663,0),(.76,.11,.70),PIN,BOIS,coupe=.08,k=2)
        else:profil(m,0,.62,0,[(0,.35),(.07,.38),(.10,.35)],PIN,BOIS,14)
        parchemin(m,-.09,.724,0,.49,.34,ouvert=True,teinte=ARDOISE if variant else OCRE)
        cierge(m,.24,.724,-.14,.20,allume=True)
def lit_personnel(d,x,z,y,a,ton,variant):
    # Deux lits différents de celui à ailes minérales ; mêmes emprises réservées.
    grand=variant==1;w=1.79 if grand else 1.21;L=2.14 if grand else 1.94
    m=d.lot("LitDrapCouvertEtTraverse" if grand else "LitEtroitBanquetteVoyage","Mobilier")
    with place(d,m,x,z,y,w+.16,L+.14,2.18 if grand else 1.03,a):
        if grand:
            for u in (-w*.48,w*.48):
                for v in (-L*.47,L*.47):
                    m.taille_douce((u,1.02,v),(.145,2.04,.15),NOYER,BOIS,coupe=.038)
                    m.boule((u,2.065,v),(.082,.10,.082),PIN,BOIS,12,7)
                m.bloc((u,2.03,0),(.105,.10,L),ARDOISE,BOIS)
            m.bloc((0,2.03,-L*.46),(w,.11,.14),NOYER,BOIS)
            m.bloc((0,2.03,L*.46),(w,.11,.14),NOYER,BOIS)
            # Une seule bande textile au-dessus de la tête, entrée et côtés ouverts.
            for j in range(5):
                u=(j-2)*w*.165
                m.boule((u,1.86,-L*.46),(w*.093,.13,.067),ton,ÉTOFFE,14,7)
        else:
            for u in (-w*.47,w*.47):
                m.taille_douce((u,.32,0),(.14,.52,L),NOYER,BOIS,coupe=.027)
            m.taille_douce((0,.71,-L*.46),(w+.03,.61,.13),VERT,BOIS,coupe=.035,k=2)
            m.bloc((0,.52,L*.47),(w+.01,.29,.12),NOYER,BOIS)
            m.bloc((0,.19,0),(w,.34,L-.22),ARDOISE,BOIS)
            m.bloc((0,.20,L*.37),(w-.13,.14,.09),PIN,BOIS)
        m.bloc((0,.42,0),(w-.13,.22,L-.18),LIN,ÉTOFFE)
        # Couverture réellement distincte : patchwork plat à bord festonné pour double, traversin unique et jeté plié pour simple.
        for j in range(5 if grand else 4):
            u=((j+.5)/(5 if grand else 4)-.5)*w*.87
            m.boule((u,.565,L*.19),(w*(.089 if grand else .109),.077,L*.248),melange(ton,.90+.12*(j%3)),ÉTOFFE,16,8)
        if grand:
            for u in (-w*.22,w*.22):
                m.boule((u,.60,-L*.258),(w*.18,.109,.195),IVOIRE,ÉTOFFE,16,8)
            m.taille_douce((0,.91,-L*.47),(w-.11,.58,.125),OCRE,BOIS,coupe=.038)
            for k in range(5):m.bloc(((k-2)*w*.16,.92,-L*.47+.07),(.06,.29-.04*abs(k),.016),OR,BOIS)
        else:
            m.boule((0,.59,-L*.25),(w*.37,.12,.19),IVOIRE,ÉTOFFE,18,8)
            m.taille_douce((0,.60,L*.32),(w*.77,.09,.43),ARDOISE,ÉTOFFE,coupe=.028)
def chevet_personnel(d,x,z,y,a,variant):
    m=d.lot("ChevetsHabitesPierre","Mobilier")
    with place(d,m,x,z,y,.70,.61,.74,a):
        m.taille_douce((0,.32,0),(.67,.62,.57),NOYER,BOIS,coupe=.032)
        m.taille_douce((0,.69,0),(.70,.10,.61),PIN,BOIS,coupe=.021)
        m.bloc((0,.43,.293),(.51,.28,.05),ARDOISE if variant else OCRE,BOIS)
        m.boule((0,.49,.327),(.037,.028,.021),OR,LAITON,10,5)
        parchemin(m,-.12,.744,.01,.35,.27,ouvert=False,teinte=VERT if variant else OCRE)
        cierge(m,.20,.744,-.06,.19,allume=True)
def meuble_voyage(d,x,z,y,a):
    m=d.lot("ConsoleVoyagePierres","Mobilier")
    with place(d,m,x,z,y,2.63,.66,1.04,a):
        for u in (-1.13,1.13):m.taille_douce((u,.46,0),(.18,.92,.59),NOYER,BOIS,coupe=.026)
        m.taille_douce((0,.91,0),(2.62,.20,.64),PIN,BOIS,coupe=.034,k=2)
        m.bloc((0,.27,0),(2.31,.10,.55),ARDOISE,BOIS)
        with m.repere(-.71,.324,0):linge(m,.67,.40,3)
        m.taille_douce((.62,.54,0),(.91,.42,.44),ARDOISE,BOIS,coupe=.033)
        m.bloc((.62,.57,.239),(.82,.14,.027),PIN,BOIS)
        parchemin(m,-.81,1.012,.0,.54,.36,ouvert=False,teinte=OCRE)
        vase(m,.18,1.013,.02,.24,VERT,anse=True)
        cierge(m,.94,1.013,-.03,.27,allume=True)
def construire(cle=KEY):
    assert cle==KEY
    d=Maison(ID,NOM,"Maison des veines de pierre, sortie E00018",ANCHOR,NORMAL,ambiance="ferme",recul=2.15)
    d.plan.update(court="Veines de pierre",superpose=True,largeur_entree=1.10,largeur_sortie=1.09,portee=3.02,accueil=2.12,
        axe=[[0,0],[0,-2.12],[0,-5.4]],eclairage={"fond":"a4aaa9","ambiant":"dee3dd","energie":.39,"brume":"b8c2c3","densite":.0024,"lueur":.34})
    architecture(d)
    flanc_pierre(d);panneau_gisement(d,2.821,1.93,-5.24,pi/2,1.32,.82,0)
    salon(d);foyer(d);tapis(d,-5.9,-3.15,0,4.1,3.46,ARDOISE)
    vitrine(d,8.86,-3.02,0,pi/2,0)
    reserve(d,7.23,-10.07,0,0,0)
    table_examen(d)
    console_lanternes(d,6.92,-.85,0,pi)
    # Les étages privés : bibliothèque d'objets, lecture, chambre et rangement.
    for n,y in ((1,H),(2,H+H2)):
        siege(d,-7.4,-1.85,y,pi,ARDOISE if n==1 else OCRE)
        ecritoire(d,-6.12,-4.42,y,0,n-1)
        table_lecture(d,-6.11,-1.85,y,n-1)
        panneau_gisement(d,-3.33,y+1.93,-1.16,pi/2,.84,.63,n)
        tapis(d,-6.00,-2.95,y,2.63,2.61,OCRE)
        if n==1:lit(d,6.83,-1.94,y,pi,ARDOISE,True);chevet_personnel(d,8.28,-1.70,y,pi,0)
        else:lit_personnel(d,6.83,-1.94,y,pi,OCRE,1);chevet_personnel(d,5.40,-1.73,y,pi,1)
        commode(d,8.80,-4.0,y,pi/2)
        if n==1:
            reserve(d,7.14,-10.05,y,0,1)
            meuble_voyage(d,8.83,-7.15,y,pi/2)
        else:
            lit_personnel(d,7.2,-9.6,y,0,VERT,2)
            meuble_voyage(d,8.88,-7.15,y,pi/2)
    for x,z,y,plafond,ton,r,energie in [
        (-6.5,-3.3,0,H,"ffd8a4",5.4,1.75),(-6.9,-7.2,0,H,"ffd6aa",4.8,1.55),
        (0,-3.2,0,H,"e8e5d6",5.8,1.72),(6.2,-3.5,0,H,"e2f0ef",5.0,1.65),
        (7.2,-8.5,0,H,"f3ddac",4.6,1.65),(0,-6.8,0,H,"e3e1cf",4.9,1.58),
        (-6.3,-2.8,H,H+H2,"f6deb7",4.7,1.67),(0,-3.3,H,H+H2,"e6e8df",5.1,1.55),
        (6.2,-3.2,H,H+H2,"e4e6d9",4.9,1.63),(6.5,-8.5,H,H+H2,"e3ebe9",4.9,1.63),
        (-6.3,-2.9,H+H2,H+2*H2,"e9dfc2",4.8,1.63),(0,-3.3,H+H2,H+2*H2,"e0ebeb",5.1,1.58),
        (6.3,-3.1,H+H2,H+2*H2,"f3deb7",4.7,1.65),(6.5,-8.8,H+H2,H+2*H2,"e0e5df",4.6,1.55)]:
        suspension(d,x,z,plafond-.82,plafond-.20,taille=.43,rayon=r,niveau=energie,teinte=ton,mouvement=.42)
    stations=[("Entrée",0,-2.12,0),("Salon",-3.63,-3.23,0),("Foyer",-6.6,-6.78,0),
      ("Cabinet",4.44,-3.46,0),("Vitrine",7.3,-3.02,0),("Archives",5.15,-8.40,0),
      ("Départ volée",2.3,-9.16,0),("Palier",-8.05,-9.16,H),("Lecture",-5.25,-3.10,H),
      ("Chambre",4.85,-3.35,H),("Réserve",5.18,-8.6,H),("Seconde volée",-8.05,-6.42,H),
      ("Galerie haute",2.28,-6.42,H+H2),("Lecture haute",-5.25,-3.10,H+H2),("Chambre haute",4.85,-3.35,H+H2),
      ("Chambre arrière",5.15,-8.7,H+H2)]
    for nom,x,z,y in stations:d.repere(nom,x,z,y)
    vues=[("entree",0,-2.12,0,0,1.40,-6.0,72),("flanc",0,-5.0,0,-2.25,1.28,-8.28,74),("salon",-3.63,-3.23,0,-6.45,.95,-3.05,75),
      ("foyer",-6.6,-6.78,0,-8.7,1.30,-6.78,70),("cabinet",4.44,-3.46,0,6.37,1.03,-4.65,72),
      ("vitrine",7.3,-3.02,0,8.86,1.48,-3.02,72),("archives",5.15,-8.4,0,7.23,1.45,-10.07,72),
      ("palier",-8.05,-9.16,H,-4.2,H+1.2,-6.42,76),("lecture",-5.25,-3.10,H,-6.55,H+1.05,-2.65,74),
      ("ecritoire",-5.25,-3.10,H,-6.12,H+1.11,-4.42,72),("chambre",4.85,-3.35,H,6.83,H+1.12,-1.94,74),("reserve",5.18,-8.6,H,7.14,H+1.5,-10.05,73),
      ("montee",-8.05,-6.42,H,-.7,H+2.10,-6.42,74),("galerie-haute",2.28,-6.42,H+H2,0,H+H2+1.25,-3.0,73),
      ("lecture-haute",-5.25,-3.10,H+H2,-6.55,H+H2+1.05,-2.65,74),
      ("ecritoire-haut",-5.25,-3.10,H+H2,-6.12,H+H2+1.10,-4.42,72),("chambre-haute",4.85,-3.35,H+H2,6.83,H+H2+1.12,-1.94,74),
      ("chambre-arriere",5.15,-8.7,H+H2,7.2,H+H2+1.04,-9.6,73),("sortie",0,-3.5,0,0,1.32,-.1,70)]
    for nom,x,z,y,tx,ty,tz,f in vues:d.vue(nom,(x,y+1.67,z),(tx,ty,tz),f)
    d.plan["parcours"]=[[0,-2.12],[-3.63,-3.23],[-3.63,-5.4],[-6.6,-6.78],[-3.63,-5.4],[0,-5.0],[2.25,-3.23],[4.44,-3.23],[4.44,-2.50],[7.3,-2.50],[7.3,-3.02],[7.3,-2.50],[4.44,-2.50],[2.25,-3.23],[2.25,-7.7],[5.15,-7.7],[5.15,-8.4],[2.25,-7.7],[2.3,-9.16],[1.6,-9.16,0],[-7.2,-9.16,H],[-8.05,-9.16,H],[-8.05,-6.42,H],[-8.05,-3.22,H],[-5.25,-3.10,H],[-4.0,-3.10,H],[-2.25,-3.10,H],[2.2,-3.24,H],[4.85,-3.35,H],[2.2,-3.24,H],[2.2,-7.58,H],[5.18,-7.58,H],[5.18,-8.6,H],[2.2,-7.58,H],[2.2,-3.24,H],[-2.25,-3.1,H],[-8.05,-3.22,H],[-8.05,-6.42,H],[-7.2,-6.42,H],[1.6,-6.42,H+H2],[2.28,-6.42,H+H2],[2.2,-3.24,H+H2],[4.85,-3.35,H+H2],[2.2,-3.24,H+H2],[2.2,-7.58,H+H2],[5.15,-7.58,H+H2],[5.15,-8.7,H+H2],[2.2,-7.58,H+H2],[2.2,-3.24,H+H2],[-2.25,-3.1,H+H2],[-4.0,-3.1,H+H2],[-5.25,-3.1,H+H2],[-4.0,-3.1,H+H2],[-2.25,-3.1,H+H2],[2.2,-3.24,H+H2],[2.28,-6.42,H+H2],[1.6,-6.42,H+H2],[-7.2,-6.42,H],[-8.05,-6.42,H],[-8.05,-9.16,H],[-7.2,-9.16,H],[1.6,-9.16,0],[2.3,-9.16],[0,-5.0],[0,-2.12]]
    return d

def lancer():
    if "--" not in sys.argv:raise SystemExit("Indiquer RACINE_SORTIE après --")
    sortie=Path(sys.argv[sys.argv.index("--")+1])
    atelier.RECETTES[KEY]=(SCENE,"interieur_e00018");SCENES[SCENE]="interieurs_001"
    plan=atelier.fabriquer(KEY,sortie)
    dossier=sortie/"jeu/monde/interieurs_001_additions";dossier.mkdir(parents=True,exist_ok=True)
    (dossier/(KEY+".json")).write_text(json.dumps(plan,sort_keys=True,ensure_ascii=False,allow_nan=False,separators=(",",":"))+"\n",encoding="utf-8",newline="\n")
if __name__=="__main__":lancer()
