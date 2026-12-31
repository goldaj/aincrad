"""E00013 : le logis de l'herbier, invention résidentielle du 001.
Aucun commerce ni lieu connu : plantes décoratives et archives personnelles.
Blender --background --factory-startup --threads 1 --python-exit-code 1 --python interieur_e00013.py -- RACINE_SORTIE
"""
import sys,json,os
from pathlib import Path
from math import pi,tau,cos,sin,ceil
ICI=Path(__file__).resolve().parent
sys.path.insert(0,str(ICI))
if os.getenv("AINCRAD_RECETTES"): sys.path.append(os.environ["AINCRAD_RECETTES"])
import interieurs_001_blender as atelier
from interieurs_001_blender import Interieur,profil,cercle,cadre,losange,flamme
from ensembles_blender import SCENES
from charpente_logis import Baie,mur,huis,sol,poutres,garde,escalier,suspension,place
from mobilier_interieur import lame, cierge, parchemin, vase
from objets_logis import panier, linge
from maillage import BOIS,CHAUX,BLOC,GRÈS,FER,LAITON,ÉTOFFE,ÉMAIL,PLEIN,TERRE,LIMBE,PETALE,VITRE,V,melange

KEY="e00013"; ID=100013; SCENE="E00013"; NOM="Logis de l'herbier"
W,D=14.180977592,9.498482849; H,H2=4.331396127,3.518057444
ANCHOR=(2877.246343994,1185.326312866); NORMAL=(.304531826,-.952502161)
X0,X1=-W/2+.24,W/2-.24
Z0,Z1=-.15,-D+.24
MOUSSE="596b38"; VERT="76954a"; FEUILLE="3f723e"; OCRE="ab7752"; TERRECUITE="b96343"
BLANC="e0d6b8"; LIN="d0c599"; PIERRE="bbad91"; SOMBRE="503e27"; BOISCLAIR="ac8854"; OR="b1a061"
PAVES=("d3c4a4","c3b38f","d4c6a9","baac91","bcb095")
PLANCHES=("ad8957","b99861","b18a58","a28257","c19d6b")

class Maison(Interieur):
    def verifier(self):
        assert self.plan["id"]==ID
        self.plan["id"]=1099
        try: super().verifier()
        finally: self.plan["id"]=ID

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

def architecture(d):
    sx,sz,sy=W/16.64,D/10.24,H/3.829
    front=-.10; back=-D+.12; x=W/2-.12
    for level,y,ht in ((0,0,H),(1,H,H2)):
        for cote in range(4):
            span=W if cote%2==0 else D
            nb=(5,2,4,2)[cote]
            baies=[]
            for i in range(nb):
                if cote==0 and level==0 and i==2:continue
                u=-span*((i+.5)/nb-.5)
                width=min(1.37,(16.64 if cote%2==0 else 10.24)/nb*.426)*(sx if cote%2==0 else sz)
                typ="clos" if (i+cote*5+level*3)%11==3 else "jour"
                if typ=="jour" and (level,cote,i) in {(0,0,4),(0,0,1),(0,2,3),(0,3,1),(1,0,3)}:typ="journu"
                baies.append(Baie(u,width,(1.937 if level==0 else 1.548)*sy,
                    (1.481 if level==0 else 1.376)*sy,typ,
                    f"{'Avant' if cote%2==0 else 'Pignon'}{level}{typ.capitalize()}",MOUSSE))
            if cote==0 and level==0:
                baies.append(huis(0,1.926022197,3.101772833,ferme=True,modele="Herbier",couleur=MOUSSE))
            ox,oz,largeur,angle=((0,front,W-.24,pi),(x,(front+back)/2,D-.43,pi/2),
                (0,back,W-.24,0),(-x,(front+back)/2,D-.43,-pi/2))[cote]
            mur(d,ox,oz,largeur,ht,y=y,a=angle,baies=baies,ton=BLANC if level==0 else "dde0c4",
                bois=MOUSSE if level==0 else OCRE,lambris=.86 if level==0 else .69,ep=.19)
    sol(d,X0,-2.05,Z1,Z0,teintes=PLANCHES)
    sol(d,-2.05,2.0,Z1,Z0,teintes=PAVES,mat=GRÈS,module=(.66,.52))
    sol(d,2.0,X1,Z1,Z0,teintes=("b76e48","c98253","c69466","ad7452"),mat=GRÈS,module=(.47,.36))
    mur(d,-2.05,(Z1+Z0)/2,Z0-Z1,H-.34,a=pi/2,cloison=True,ep=.17,bois=MOUSSE,lambris=.76,
        baies=[huis(2.12,1.65,2.53,modele="CabinetHerbier"),huis(-2.02,1.65,2.50,modele="Sechoir")])
    # Une séparation de réserve laisse l'espace de travail et les bouquets respirer.
    mur(d,(X0-2.05)/2,-5.58,-2.05-X0,H-.34,cloison=True,ep=.18,bois=MOUSSE,lambris=.72,
        baies=[huis(.93,1.63,2.48,modele="ReserveHerbier")])
    pied=-1.40; sommet=5.28; z=-7.65; e=.83
    sol(d,X0,X1,z+e,Z0,y=H,teintes=("b68e59","bd9d6d","a78e64","c29b69"))
    sol(d,X0,pied,z-e,z+e,y=H,teintes=PLANCHES)
    sol(d,sommet,X1,z-e,z+e,y=H,teintes=PLANCHES)
    sol(d,X0,X1,Z1,z-e,y=H,teintes=PLANCHES)
    poutres(d,X0,X1,z+e+.16,Z0,H-.32,fermer=False,ton=SOMBRE,portee=2.0,aisseliers=False)
    escalier(d,pied,sommet,z,1.48,H,n=22,ouvert=False,retour=None,couleur=MOUSSE)
    m=d.lot("GardeCorpsRamures","Charpente")
    for bord in (z-e,z+e):
        with m.repere((pied+sommet)/2,H,bord): garde(m,sommet-pied,haut=1.03,barre=MOUSSE,ornes=False)
        d.bloc(((pied+sommet)/2,H+.51,bord),(sommet-pied,.99,.09),plan=False)
    with m.repere(pied,H,z,pi/2): garde(m,2*e-.22,haut=1.03,barre=MOUSSE,ornes=False)
    d.bloc((pied,H+.51,z),(.11,.99,2*e),plan=False)
    mur(d,-2.30,(Z1+Z0)/2,Z0-Z1,H2-.20,y=H,a=pi/2,cloison=True,ep=.19,bois=OCRE,lambris=.67,
        baies=[huis(1.32,1.63,2.34,modele="ChambreHerbier"),huis(-1.81,1.52,2.30,modele="LingeHerbier")])
    poutres(d,X0,X1,Z1,Z0,H+H2-.18,ton=SOMBRE,portee=1.64,aisseliers=False)

def feuille_rubanee(m,origine,angle,longueur,largeur,ton,hauteur=.40):
    """Lame nervurée en cinq sections, asymétrie naturelle et bout courbé."""
    base=V(origine)
    avan=V((cos(angle),0,sin(angle)))
    cote=V((-sin(angle),0,cos(angle)))
    prec=None
    for k in range(7):
        t=k/6
        centre=base+avan*(longueur*t)+V((0,hauteur*(sin(t*pi*.75)-.23*t),0))
        w=largeur*(.05+sin(t*pi)**.77)
        bord1=centre+cote*w-V((0,.026*sin(t*pi),0))
        bord2=centre-cote*w-V((0,.043*sin(t*pi),0))
        if prec:
            m.face([prec[0],prec[1],centre,bord1],ton,LIMBE,tons=[ton,melange(ton,1.13),melange(ton,1.22),ton])
            m.face([prec[1],prec[2],bord2,centre],melange(ton,.85),LIMBE)
        prec=(bord1,centre,bord2)
    m.poutre(base,base+avan*(.48*longueur)+V((0,hauteur*.65,0)),.005,OR,LIMBE)

def pot_cannelures(m,h,r,ton):
    """Terracotta à cannelures verticales et anneau de glaçure."""
    profil(m,0,0,0,[(0,r*.58),(.04*h,r*.67),(.19*h,r*.72),(.68*h,r*.94),(.86*h,r*.90),(.94*h,r), (h,r*.96)],ton,ÉMAIL,18)
    cercle(m,(0,.91*h,0),(1,0,0),(0,0,1),r*.975,.010,BLANC,ÉMAIL,20)
    m.couronne(0,h+.003,0,r*.84,.012,"55432e",TERRE,18)
    for k in range(10):
        a=k*tau/10
        m.poutre((r*.72*cos(a),.21*h,r*.72*sin(a)),(r*.88*cos(a),.79*h,r*.88*sin(a)),.013,melange(ton,.82),ÉMAIL)

def plante(m,forme=0):
    """Trois portées végétales originales, fixes : feuillage, floraison, tiges."""
    r=(.17,.145,.16)[forme];h=(.225,.25,.19)[forme]
    pot_cannelures(m,h,r,(TERRECUITE,"927d55","d6b482")[forme])
    base=(0,h+.013,0)
    if forme==0:
        for i in range(14):
            a=i*2.399
            feuille_rubanee(m,base,a,.30+.073*sin(i*1.7),.060+.018*cos(i),MOUSSE if i%2 else VERT,.24+.035*sin(i))
    elif forme==1:
        for i in range(8):
            a=i*2.40; x=.118*cos(a);z=.118*sin(a);ht=.39+.09*sin(i*1.62)
            m.fut(base,(x,h+ht,z),.010,.007,FEUILLE,LIMBE,7)
            for k in (-1,1):
                feuille_rubanee(m,(x*.5,h+.13,z*.5),a+k*1.11,.16,.032,VERT,.10)
            for j in range(6):
                a2=tau*j/6
                m.boule((x+.036*cos(a2),h+ht,z+.036*sin(a2)),(.038,.024,.038),"d6c674" if i%2 else "c3a0c2",PETALE,8,5)
            m.boule((x,h+ht+.017,z),(.027,.018,.027),OR,PETALE,9,5)
    else:
        for i in range(9):
            a=i*2.399;x=.15*cos(a);z=.15*sin(a);ht=.35+.05*sin(i)
            m.fut(base,(x,h+ht,z),.009,.006,FEUILLE,LIMBE,6)
            for j in range(3):
                q=(x*(j+1)/4,h+.09+j*.076,z*(j+1)/4)
                for k in (-1,1):
                    feuille_rubanee(m,q,a+k*1.46,.16-.02*j,.027,FEUILLE if j%2 else VERT,.035)
            m.boule((x,h+ht,z),(.024,.033,.024),"91ad53",PETALE,8,4)

def champignon(m,forme=0):
    h=(.19,.13,.23)[forme]
    r=(.075,.104,.062)[forme]
    pied=("aa8d69","e0d0a6","d5c1a0")[forme]
    chapeau=("b66a43","8b6a48","c4ae80")[forme]
    profil(m,0,0,0,[(0,.020),(.045*h,.031),(.70*h,.022),(.95*h,.027),(h,.026)],pied,ÉTOFFE,13)
    # L'envers a des lamelles en relief ; l'enveloppe ne répète pas la forme des pots.
    m.boule((0,h,0),(r,.040 if forme!=2 else .057,r),chapeau,ÉMAIL,16,8)
    for i in range(15):
        a=i*tau/15
        m.poutre((.024*cos(a),h-.022,.024*sin(a)),(.86*r*cos(a),h-.009,.86*r*sin(a)),.004,pied,ÉTOFFE)
    if forme==0:
        for i in range(7):
            a=i*2.39;u=r*.56*cos(a);v=r*.56*sin(a)
            m.boule((u,h+.032,v),(.010,.006,.010),BLANC,ÉMAIL,8,4)

def cabinet_herbier(d,x,z,y,a):
    m=d.lot("TiroirsHerbier","Mobilier")
    with place(d,m,x,z,y,2.30,.64,2.14,a):
        m.bloc((0,1.05,-.27),(2.18,2.10,.09),SOMBRE,BOIS)
        for k in (-1,1):
            m.taille_douce((k*1.08,1.05,0),(.16,2.10,.62),BOISCLAIR,BOIS,coupe=.035)
        m.bloc((0,.18,0),(2.22,.31,.64),MOUSSE,BOIS)
        for j in range(7):
            h=.42+j*.219
            for i in (-1,1):
                u=i*.52
                m.taille_douce((u,h,.19),(1.00,.195,.28),MOUSSE if j%3 else OCRE,BOIS,coupe=.015)
                cadre(m,u,h,.344,.91,.15,.018,BOISCLAIR,profondeur=.019)
                m.bloc((u,h+.013,.361),(.15,.077,.016),LIN,ÉTOFFE)
                cercle(m,(u+.32,h,.367),(1,0,0),(0,1,0),.035,.010,OR,LAITON,12)
        lame(m,(0,2.08,0),(2.37,.13,.70),BOISCLAIR)
        # Compartiment de planches à sécher au-dessus, avec couvertures rigides.
        for s in (-1,1):
            m.bloc((s*.78,2.19,0),(.42,.12,.43),TERRECUITE if s>0 else VERT,ÉTOFFE)
            m.bloc((s*.78,2.26,0),(.44,.037,.45),BLANC,ÉTOFFE)

def bureau(d):
    m=d.lot("TableHerbierRacines","Mobilier")
    with place(d,m,-4.65,-.84,0,2.64,.86,.89,pi):
        # Pieds irréguliers en branches, assemblages noueux et plateau de lames.
        for s in (-1,1):
            for k in (-1,1):
                u=s*1.05;v=k*.34
                m.courbe([(u,.045,v),(u*s*.02+u,.24,v*.92),(u*.94,.50,v*.98),(u,.78,v*.88)],
                    [.087,.077,.085,.064],SOMBRE,BOIS,9)
                m.boule((u*.99,.28,v*.94),(.11,.09,.092),BOISCLAIR,BOIS,9,5)
            m.poutre((s*1.05,.46,-.30),(s*.82,.70,.30),.071,OCRE)
        for j in range(5):
            lame(m,(0,.81,(j-2)*.164),(2.63,.13,.159),melange(BOISCLAIR,.91+.11*sin(j*2.2)))
        for s in (-1,1):
            m.bloc((s*1.29,.82,0),(.062,.092,.84),SOMBRE,BOIS)
        parchemin(m,0,.881,0,w=.53,h=.34,ouvert=True,teinte=MOUSSE,enluminure=True)
        for i in range(4):
            u=.54+i*.12
            m.fut((u,.882,-.21),(u,.97,-.21),.029,.026,OCRE,ÉMAIL,10)
        vase(m,-.95,.881,-.13,.32,TERRECUITE)
        m.poutre((.68,.884,.24),(.89,.895,.15),.015,SOMBRE,BOIS)
        m.face([(.89,.895,.15),(.96,.905,.075),(1.05,.891,.065),(.99,.88,.18)],BLANC,ÉTOFFE)

def chaise_feuilles(d,x,z,y,a=0):
    m=d.lot("FauteuilFeuilles","Mobilier")
    with place(d,m,x,z,y,.84,.83,1.31,a):
        for s in (-1,1):
            for t in (-1,1):
                m.poutre((s*.31,.04,t*.31),(s*.26,.48,t*.24),.066,SOMBRE,BOIS)
            m.courbe([(s*.30,.49,-.29),(s*.34,.83,-.32),(s*.31,1.25,-.28)],.074,BOISCLAIR,BOIS,8)
            m.courbe([(s*.33,.78,.28),(s*.35,.87,.13),(s*.34,.88,-.08),(s*.31,.89,-.29)],.047,OCRE,BOIS,8)
        m.taille_douce((0,.50,0),(.75,.16,.71),BOISCLAIR,BOIS,coupe=.035)
        m.boule((0,.62,.014),(.347,.128,.314),MOUSSE,ÉTOFFE,18,8)
        for i in range(5):
            u=(i-2)*.129
            m.poutre((u,.68,-.31),(u*.7,1.16,-.31),.039,BOISCLAIR,BOIS)
            m.face([(u,.73,-.267),(u-.041,.92,-.263),(u,.995,-.248),(u+.041,.89,-.263)],OR,BOIS)
        m.courbe([(-.35,1.21,-.29),(0,1.32,-.29),(.35,1.21,-.29)],.072,SOMBRE,BOIS,8)

def herbier_mural(d,x,y,z,a,theme):
    m=d.lot("SpecimensEncadres","Décor")
    with m.repere(x,y,z,a):
        w,h=.78,1.03
        cadre(m,0,0,0,w,h,.066,BOISCLAIR,profondeur=.086)
        m.bloc((0,0,.048),(w-.12,h-.12,.034),LIN,ÉTOFFE)
        for j in range(3):
            u=(j-1)*.177;ht=.47+.12*sin(j*2.4+theme)
            m.poutre((u,-.36,.083),(u+.04,ht-.32,.089),.015,SOMBRE,LIMBE)
            for k in range(4):
                t=k/4;v=-.25+t*ht*.77;u2=u+.04*t
                for s in (-1,1):
                    pts=[(u2,v,.093),(u2+s*.044,v+.035,.098),(u2+s*.1,v+.07+.02*sin(k+theme),.091),
                         (u2+s*.031,v-.003,.095)]
                    m.face(pts,MOUSSE if theme%2 else "927b45",ÉTOFFE)
        m.bloc((0,-.415,.082),(.29,.084,.013),BLANC,ÉTOFFE)

def sechoir(d):
    m=d.lot("SechoirSuspenduHerbes","Mobilier")
    # Sous les solives, aucun bouquet ne touche le gabarit d'une personne debout.
    with m.repere(-4.65,2.86,-7.76):
        for s in (-1,1):
            m.poutre((s*1.47,.05,-.45),(s*1.47,.05,.45),.10,BOISCLAIR)
            for k in (-1,1):
                m.poutre((s*1.47,.05,k*.45),(s*1.22,1.18,k*.45),.041,SOMBRE)
        for j in range(5):
            v=(j-2)*.20
            m.poutre((-1.54,.045,v),(1.54,.045,v),.048,SOMBRE)
        for j in range(10):
            u=(j-4.5)*.291;v=.18*sin(j*1.4)
            m.poutre((u,.057,v),(u,-.13,v),.012,LIN,ÉTOFFE)
            for k in range(5):
                a=tau*k/5; end=(u+.18*cos(a),-.46-.14*sin(j+k),v+.15*sin(a))
                m.poutre((u,-.09,v),end,.008,"856f48",BOIS)
                for t in range(3):
                    f=(t+1)/4;xx=u+(end[0]-u)*f;yy=-.09+(end[1]+.09)*f;zz=v+(end[2]-v)*f
                    feuille_rubanee(m,(xx,yy,zz),a+.7*t,.11,.025,"9a915a" if j%2 else "74774b",-.035)
            cercle(m,(u,-.13,v),(1,0,0),(0,0,1),.065,.01,LIN,ÉTOFFE,14)
    # Table de réserve : boîtes, linge, petites corbeilles de collection personnelle.
    m=d.lot("TableReserveHerbes","Mobilier")
    with place(d,m,-4.75,-8.50,0,2.5,.76,.88,0):
        for s in (-1,1):
            m.taille_douce((s*1.03,.44,0),(.19,.87,.67),SOMBRE,BOIS,coupe=.042)
            m.poutre((s*1.05,.42,-.22),(s*.72,.73,.22),.082,BOISCLAIR)
        for j in range(4):
            lame(m,(0,.81,(j-1.5)*.18),(2.5,.14,.177),BOISCLAIR)
        with m.repere(-.60,.883,0):panier(m,.23,.27,anse=True,charge="pommes",teinte="ad8651")
        with m.repere(.50,.883,-.1):linge(m,.54,.32,3)
        for s in (-1,1):vase(m,s*.95,.883,0,.24,TERRECUITE)

def poele(d):
    m=d.lot("PoeleFaienceTerre","Mobilier")
    with place(d,m,6.05,-4.34,0,1.52,1.21,3.44,pi/2):
        m.bloc((0,.10,0),(1.50,.20,1.18),PIERRE,GRÈS)
        m.taille_douce((0,.65,0),(1.26,.93,1.01),TERRECUITE,ÉMAIL,coupe=.06)
        for k in range(4):
            h=.27+k*.21
            for j in range(5):
                u=(j-2)*.236
                m.bloc((u,h,.522),(.222,.198,.044),melange(TERRECUITE,.89+.12*sin(j+k*1.8)),ÉMAIL)
        m.taille_douce((0,1.18,0),(1.40,.17,1.11),PIERRE,GRÈS,coupe=.04)
        m.bloc((0,.72,.554),(.72,.50,.078),SOMBRE,FER)
        cadre(m,0,.71,.606,.72,.48,.062,OR,FER,profondeur=.041)
        for s in (-1,1):
            m.poutre((s*.21,.48,.647),(s*.21,.90,.647),.022,OR,FER)
        m.boule((.29,.735,.668),(.045,.045,.029),OR,LAITON,10,6)
        for s in (-1,1):
            profil(m,s*.39,1.27,-.03,[(0,.13),(.035,.18),(.16,.18),(.20,.145)],"7b5c3a",ÉMAIL,16)
        m.fut((0,1.34,-.32),(0,3.42,-.32),.157,.143,SOMBRE,FER,14)
        for y in (1.55,2.11,2.76,3.40):
            cercle(m,(0,y,-.32),(1,0,0),(0,0,1),.164,.026,OR,FER,18)
    d.lumiere((5.56,.75,-4.34),"ffbc7d",3.1,1.0,.41)

def table_rustique(d):
    m=d.lot("TableRondeRacines","Mobilier")
    with place(d,m,4.73,-2.32,0,1.38,1.38,.75,0):
        for j in range(3):
            a=tau*j/3
            m.courbe([(.55*cos(a),.028,.55*sin(a)),(.37*cos(a),.19,.37*sin(a)),(.19*cos(a),.57,.19*sin(a))],
                [.073,.092,.105],SOMBRE,BOIS,9)
        profil(m,0,.64,0,[(0,.60),(.046,.69),(.103,.66)],BOISCLAIR,BOIS,25)
        for i in range(7):
            q=(i-3)*.153
            l=2*(.64*.64-q*q)**.5
            m.poutre((-l*.5,.746,q),(l*.5,.746,q),.008,OCRE,BOIS)
        vase(m,.25,.748,0,.22,TERRECUITE)
        cierge(m,-.34,.748,.25,.195,.029)
        parchemin(m,-.23,.749,-.29,w=.23,h=.15,ouvert=False,teinte=MOUSSE)
    # Deux sièges différents évitent la répétition de la première maison.
    chaise_feuilles(d,4.73,-.95,0,pi)
    chaise_feuilles(d,4.65,-3.50,0,0)

def serre(d,x,z,y,a):
    m=d.lot("SerreInterieureCadres","Mobilier")
    with place(d,m,x,z,y,2.82,.83,2.66,a):
        for s in (-1,1):
            u=s*1.32
            for k in (-1,1):
                m.taille_douce((u,1.27,k*.36),(.12,2.54,.12),MOUSSE,BOIS,coupe=.018)
            # Verre coloré sur le côté; le volume de plante reste lisible par l'avant ouvert.
            m.bloc((u,1.52,0),(.024,1.86,.68),"aac9b5",VITRE)
        for h in (.18,.72,1.41,2.10):
            lame(m,(0,h,0),(2.76,.11,.78),OCRE)
            m.bloc((0,h+.066,.37),(2.73,.038,.06),BOISCLAIR,BOIS)
        for h in (.31,1.10,1.79,2.45):
            m.bloc((0,h,-.38),(2.69,.06,.073),MOUSSE,BOIS)
        for s in (-1,1):
            m.poutre((s*1.31,2.46,.36),(s*1.31,2.66,-.13),.096,MOUSSE,BOIS)
            m.poutre((s*1.31,2.46,-.37),(s*1.31,2.66,-.13),.096,MOUSSE,BOIS)
        m.bloc((0,2.66,-.13),(2.73,.075,.105),OCRE,BOIS)
        for i in range(6):
            u=(i-2.5)*.41
            m.poutre((u,2.46,.36),(u,2.66,-.13),.051,MOUSSE,BOIS)
            m.poutre((u,2.46,-.37),(u,2.66,-.13),.051,MOUSSE,BOIS)
    def world(u,v,w): return (x+u*cos(a)-w*sin(a),y+v,z+u*sin(a)+w*cos(a))
    # Les étagères basses accueillent des jeunes plants, pas de grandes tiges.
    # Les trois portées de plantes originales sont conservées sous deux échelles.
    for j,h in enumerate((.235,.775,1.465)):
        for i in range(4):
            u=(i-1.5)*.615
            shape=(i+j)%3
            suffix="Bas" if j==0 else "Moyen"
            scale=.52 if j==0 else .67
            d.serie(("PotRubans","PotCorolles","PotTiges")[shape]+suffix,world(u,h+.006,0),a+(i%3)*.69,plante_compacte,shape,scale)
    for i in range(5):
        u=(i-2)*.44
        d.serie("PotSemis",world(u,2.161,0),a+(i%3)*.51,semis)
def plante_compacte(m,forme,scale):
    # Le modèle canonique reste intact : instanciation d'une taille uniforme de jeune plant.
    debut=len(m.sommets)
    plante(m,forme)
    m.sommets[debut:]=[tuple(scale*v for v in q) for q in m.sommets[debut:]]
def semis(m):
    pot_cannelures(m,.145,.12,OCRE)
    for j in range(5):
        a=j*2.39
        feuille_rubanee(m,(0,.158,0),a,.104,.022,VERT,.072)

def bac_champignons(d,x,z,y,a):
    m=d.lot("TableBacsChampignons","Mobilier")
    with place(d,m,x,z,y,2.46,1.09,.92,a):
        for s in (-1,1):
            for k in (-1,1):
                m.poutre((s*1.08,.04,k*.42),(s*.97,.83,k*.35),.118,SOMBRE)
        m.taille_douce((0,.81,0),(2.46,.16,1.09),BOISCLAIR,BOIS,coupe=.035)
        for j in range(3):
            u=(j-1)*.75
            m.bloc((u,.925,0),(.70,.12,.87),TERRECUITE,ÉMAIL)
            m.bloc((u,.992,0),(.61,.018,.77),"6f573d",TERRE)
            for k in (-1,1):
                m.bloc((u+k*.335,1.005,0),(.044,.075,.87),BLANC,ÉMAIL)
                m.bloc((u,1.005,k*.418),(.68,.075,.044),BLANC,ÉMAIL)
    def world(u,v,w):return (x+u*cos(a)-w*sin(a),y+v,z+u*sin(a)+w*cos(a))
    for j in range(3):
        for k in range(6):
            u=(j-1)*.75+(-.148 if k%2==0 else .148)+.005*sin(k*2.4+j)
            v=(k//2-1)*.255+.005*cos(k*2.4+j)
            d.serie(("ChampignonMouche","ChampignonBrun","ChampignonPale")[(j+k)%3],world(u,1.005,v),
                a+k*1.13,champignon,(j+k)%3)

def chambre(d):
    m=d.lot("LitHerbierCouvrePatch","Mobilier")
    with place(d,m,-4.52,-1.80,H,1.73,2.25,.84,pi):
        for s in (-1,1):
            m.taille_douce((s*.78,.31,0),(.16,.35,2.21),SOMBRE,BOIS,k=2,coupe=.035)
            for k in (-1,1):
                h=1.24 if k<0 else .63
                m.taille_douce((s*.79,h*.5,k*1.02),(.15,h,.17),BOISCLAIR,BOIS,coupe=.055)
                m.boule((s*.79,h+.055,k*1.02),(.095,.12,.10),OCRE,BOIS,11,7)
        m.bloc((0,.44,0),(1.47,.22,2.04),LIN,ÉTOFFE)
        for i in range(5):
            for j in range(4):
                u=(i-2)*.286;v=(j-1.5)*.30+.31
                ton=(MOUSSE,TERRECUITE,LIN,VERT,OCRE)[(i+j*2)%5]
                m.boule((u,.598,v),(.146,.068,.174),ton,ÉTOFFE,12,6)
                m.poutre((u-.11,.665,v-.12),(u+.11,.665,v+.12),.009,BLANC,ÉTOFFE)
        for s in (-1,1):
            m.boule((s*.39,.68,-.62),(.35,.15,.27),BLANC,ÉTOFFE,16,9)
        m.bloc((0,.86,-1.035),(1.65,.53,.14),MOUSSE,BOIS)
        for i in range(7):
            u=(i-3)*.20
            pts=[(u,.75,-.943),(u-.063,.92,-.943),(u+.035,1.071,-.927),(u+.060,.88,-.943)]
            m.face(pts,OR,BOIS)
        m.bloc((0,.61,1.04),(1.65,.22,.13),BOISCLAIR,BOIS)
    # Corbeille et linge; pas de commerce ni de laboratoire.
    m=d.lot("LingeChambreHerbier","Mobilier")
    with place(d,m,-4.58,-5.6,H,1.87,.74,.94,0):
        m.taille_douce((0,.39,0),(1.77,.68,.66),OCRE,BOIS,coupe=.053)
        lame(m,(0,.79,0),(1.88,.13,.74),BOISCLAIR)
        for s in (-1,1):
            cadre(m,s*.44,.415,.356,.66,.42,.045,SOMBRE,profondeur=.04)
            cercle(m,(s*.44,.415,.401),(1,0,0),(0,1,0),.045,.011,OR,LAITON,12)
        with m.repere(0,.857,0):linge(m,.62,.36,3)

def tapis_vegetal(d,x,z,y,w,l):
    m=d.lot("TapisFeuillesBrodees","Textiles")
    with m.repere(x,y+.008,z):
        m.bloc((0,.012,0),(w,.024,l),LIN,ÉTOFFE)
        for s in (-1,1):
            m.bloc((s*(w*.5-.09),.032,0),(.045,.011,l-.08),MOUSSE,ÉTOFFE)
            m.bloc((0,.032,s*(l*.5-.09)),(w-.23,.011,.045),MOUSSE,ÉTOFFE)
        for i in range(4):
            for j in range(3):
                u=w*((i+.5)/4-.5)*.83;v=l*((j+.5)/3-.5)*.71
                a=(i+j*2)*.81;f=lambda x,z:(u+x*cos(a)-z*sin(a),.039,v+x*sin(a)+z*cos(a))
                pts=[f(0,-.21),f(-.11,-.03),f(-.06,.16),f(.08,.11),f(.13,-.04)]
                m.face(pts,MOUSSE if (i+j)%2 else TERRECUITE,ÉTOFFE)
                m.poutre(f(0,-.21),f(.04,.13),.009,BLANC,ÉTOFFE)

def construire(cle=KEY):
    assert cle==KEY
    d=Maison(ID,NOM,"Maison de la cité, E00013",ANCHOR,NORMAL,ambiance="ferme",recul=2.0)
    d.plan.update(court="Herbier",superpose=True,largeur_entree=.77,largeur_sortie=.76,portee=2.75,accueil=2.04,
        axe=[[0,0],[0,-2.04],[0,-4.6]],
        eclairage={"fond":"c0c6a9","ambiant":"e2e2c6","energie":.43,"brume":"c3ccad","densite":.0029,"lueur":.32})
    architecture(d)
    cabinet_herbier(d,-6.02,-3.10,0,-pi/2)
    bureau(d)
    chaise_feuilles(d,-4.66,-2.08,0,0)
    herbier_mural(d,-6.82,2.50,-4.2,-pi/2,1)
    herbier_mural(d,-4.25,2.30,-.27,pi,2)
    herbier_mural(d,-1.90,2.22,-1.10,-pi/2,4)
    sechoir(d)
    table_rustique(d)
    poele(d)
    herbier_mural(d,4.25,2.27,-.27,pi,3)
    tapis_vegetal(d,3.72,-2.64,0,2.65,3.47)
    # Les pots et le bac sont exclusivement à l'intérieur de cette maison.
    serre(d,5.92,-2.52,H,pi/2)
    bac_champignons(d,4.25,-5.31,H,0)
    chambre(d)
    herbier_mural(d,-6.82,H+1.86,-4.0,-pi/2,5)
    tapis_vegetal(d,-3.97,-3.45,H,2.67,1.47)
    tapis_vegetal(d,.10,-3.40,H,2.20,3.55)
    for i,(x,z) in enumerate(((.86,-.55),(1.66,-.55),(2.43,-.56))):
        d.serie(("PotRubans","PotCorolles","PotTiges")[i],(x,H,z),0,plante,i)
        d.pilier(x,z,.18,.51,y=H,n=12)
    # Diffusion douce à hauteur de fenêtre ; luminaires chauds du séjour.
    for x,z,y,plafond,teinte,rayon,energie in [(-4.54,-2.72,0,H,"e7edcc",4.55,1.49),
        (-4.65,-7.3,0,H,"ffd8a9",4.1,1.75),(0,-3.1,0,H,"f3ddba",5.2,1.73),
        (4.51,-3.40,0,H,"ffd49c",4.3,1.65),(1.7,-5.7,0,H,"ead5ad",4.0,1.38),
        (-4.45,-3.13,H,H+H2,"f3dbb6",4.5,1.61),(.4,-3.9,H,H+H2,"e6edcc",4.9,1.58),
        (4.80,-2.73,H,H+H2,"def0d3",4.0,1.50),(4.1,-5.50,H,H+H2,"e7e5cd",3.9,1.47)]:
        suspension(d,x,z,plafond-1.13,plafond-.19,taille=.43,teinte=teinte,rayon=rayon,niveau=energie,mouvement=.38)
    d.lumiere((5.52,H+1.70,-2.52),"e8f4d8",3.25,.72)
    stations=[("Accueil",0,-2.04,0),("Herbier",-3.12,-2.6,0),("Tiroirs",-4.75,-3.6,0),
        ("Réserve",-3.55,-6.85,0),("Séchoir",-4.60,-7.36,0),("Séjour",2.84,-2.32,0),
        ("Poêle",4.58,-4.38,0),("Pied de volée",-1.58,-7.65,0),("Palier",6.02,-7.65,H),
        ("Serre",4.75,-2.52,H),("Champignons",4.25,-3.97,H),("Chambre",-3.28,-3.35,H),("Linge",-3.30,-5.60,H)]
    for nom,x,z,y in stations:d.repere(nom,x,z,y)
    vues=[("entree",0,-2.04,0,0,1.40,-5.4,71),("herbier",-3.12,-2.6,0,-4.65,1.0,-.84,74),
          ("tiroirs",-4.75,-3.6,0,-6.22,1.27,-3.10,69),("reserve",-3.55,-6.85,0,-4.75,.95,-8.70,73),
          ("bouquets",-4.60,-7.36,0,-4.65,2.68,-7.76,68),("sejour",2.84,-2.32,0,4.73,1.08,-2.32,72),
          ("poele",4.58,-4.38,0,6.20,1.26,-4.34,69),("escalier",-1.58,-7.65,0,3.36,3.0,-7.65,73),
          ("palier",6.02,-7.65,H,4.1,H+1.2,-4.4,76),("serre",4.75,-2.52,H,6.12,H+1.35,-2.52,71),
          ("champignons",4.25,-3.97,H,4.25,H+1.15,-5.31,66),("chambre",-3.28,-3.35,H,-4.52,H+1.13,-1.80,73),
          ("linge",-3.30,-5.60,H,-4.58,H+.9,-5.60,70),("sortie",0,-3.45,0,0,1.4,-.1,67)]
    for nom,x,z,y,tx,ty,tz,f in vues:d.vue(nom,(x,y+1.67,z),(tx,ty,tz),f)
    d.plan["parcours"]=[[0,-2.04],[-1.40,-2.60],[-3.12,-2.60],[-3.12,-3.75],[-3.12,-5.07],
        [-3.61,-5.58],[-3.55,-6.85],[-4.60,-7.36],[-3.55,-6.60],[-1.45,-6.42],
        [0,-5.05],[2.84,-2.32],[2.84,-4.38],[4.58,-4.38],[2.84,-4.38],[0,-5.05],
        [-1.40,-6.42],[-1.58,-7.65],[-1.40,-7.65,0],[5.28,-7.65,H],[6.02,-7.65,H],
        [6.02,-6.00,H],[6.02,-4.40,H],[4.25,-4.40,H],[4.25,-3.97,H],[4.75,-2.52,H],[3.3,-2.52,H],
        [.75,-3.35,H],[-1.50,-3.35,H],[-3.28,-3.35,H],[-1.50,-3.35,H],
        [-1.5,-6.45,H],[-3.30,-6.45,H],[-3.30,-5.60,H],[-3.30,-6.45,H],[-2.75,-6.45,H],
        [-2.75,-3.35,H],[-1.5,-3.35,H],[3.3,-3.37,H],[3.3,-4.40,H],[6.02,-4.40,H],[6.02,-7.65,H],
        [5.28,-7.65,H],[-1.40,-7.65,0],[-1.58,-7.65],[-1.40,-6.42],[0,-4.8],[0,-2.04]]
    return d

def lancer():
    if "--" not in sys.argv:raise SystemExit("Indiquer RACINE_SORTIE après --")
    sortie=Path(sys.argv[sys.argv.index("--")+1])
    atelier.RECETTES[KEY]=(SCENE,"interieur_e00013");SCENES[SCENE]="interieurs_001"
    plan=atelier.fabriquer(KEY,sortie)
    dossier=sortie/"jeu/monde/interieurs_001_additions";dossier.mkdir(parents=True,exist_ok=True)
    (dossier/(KEY+".json")).write_text(json.dumps(plan,sort_keys=True,ensure_ascii=False,allow_nan=False,separators=(",",":"))+"\n",encoding="utf-8")
if __name__=="__main__":lancer()
