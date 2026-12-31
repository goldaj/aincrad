"""E00008 : maison-atelier des cartes célestes (invention du jeu).
Blender --background --factory-startup --threads 1 --python-exit-code 1 --python interieur_e00008.py -- RACINE_SORTIE
"""
import sys,json,os
from pathlib import Path
from math import pi,tau,sin,cos,ceil
ICI=Path(__file__).resolve().parent
sys.path.insert(0,str(ICI))
if os.getenv("AINCRAD_RECETTES"): sys.path.append(os.environ["AINCRAD_RECETTES"])
import interieurs_001_blender as atelier
from interieurs_001_blender import Interieur, profil, cercle, cadre, losange
from ensembles_blender import SCENES
from charpente_logis import Baie,mur,huis,sol,poutres,garde,escalier,suspension,place
from mobilier_interieur import lame, cierge, parchemin, vase, bouquet
from objets_logis import panier
from maillage import BOIS,CHAUX,BLOC,GRÈS,FER,LAITON,ÉTOFFE,ÉMAIL,PLEIN,VITRE,melange,V

KEY="e00008"
ID=100008
SCENE="E00008"
NOM="Maison des cartes célestes"
W,D=20.337778139,10.955034719
H,H2=3.770135447,3.265140975
ETAGES=(0,H,H+H2)
ANCHOR=(2593.896471601,1191.567380981)
NORMAL=(-.006108614,.999981342)
X0,X1=-W/2+.24,W/2-.24
Z0,Z1=-.15,-D+.24
BLEU="395c72"
NUIT="283c51"
IVOIRE="e3d8bd"
CERISE="8e4a42"
BOIS_SOMBRE="5d3d34"
CHATAIGNE="996251"
CUIVRE="bd935b"
LAIT="c4b8a1"
GRIS="778595"
OCHRE="c7a36f"
LIN="cfc4a5"
PAVES=("818c95","92a0a9","abbaae","778794","9a9b91")
PLANCHES=("ad8965","9b7357","b38d6e","967451","c2a184")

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

def fenetre(n,cote,i,span,nb):
    # Cite3: mesurer le corps d'origine 16,64 ×10,24, rez 3,591.
    sx,sz,sy=W/16.64,D/10.24,H/3.591
    u=span*((i+.5)/nb-.5)
    w=min(1.37,(16.64 if cote%2==0 else 10.24)/nb*.426)*(sx if cote%2==0 else sz)
    typ="clos" if (i+3*4+cote*5+n*3)%11==3 else "jour"
    if typ=="jour" and (n,cote,i) in {(0,0,3),(0,3,1),(1,0,0),(1,0,1),(1,0,3),(2,0,1)}:typ="journu"
    cle=f"{'Avant' if cote%2==0 else 'Pignon'}{int(n>0)}{typ.capitalize()}"
    return Baie(-u,w,(1.937 if n==0 else 1.548)*sy,(1.481 if n==0 else 1.376)*sy,typ,cle,BLEU)

def trémie(d,y,x0,x1,z0,z1,ton):
    sol(d,X0,X1,z1,Z0,y=y,teintes=ton)
    sol(d,X0,x0,z0,z1,y=y,teintes=ton)
    sol(d,x1,X1,z0,z1,y=y,teintes=ton)
    sol(d,X0,X1,Z1,z0,y=y,teintes=ton)
    m=d.lot("GardeCorpsCarte","Charpente")
    for z in (z0,z1):
        with m.repere((x0+x1)/2,y,z): garde(m,x1-x0,haut=.99,barre=BLEU,ornes=False)
        d.bloc(((x0+x1)/2,y+.49,z),(x1-x0,.96,.095),plan=False)
    # Garder le bord du sommet ouvert (x1 pour la première, x0 pour la seconde).
    pied=x0 if y==H else x1
    with m.repere(pied,y,(z0+z1)/2,pi/2): garde(m,z1-z0-.22,haut=.99,barre=BLEU,ornes=False)
    d.bloc((pied,y+.49,(z0+z1)/2),(.10,.96,z1-z0),plan=False)

def architecture(d):
    x=W/2-.12; a=-.10;b=-D+.12
    for n,y in enumerate(ETAGES):
        ht=H if n==0 else H2
        for cote in range(4):
            span=W if cote%2==0 else D
            nb=(5,2,4,2)[cote]
            baies=[fenetre(n,cote,i,span,nb) for i in range(nb) if not (cote==0 and n==0 and i==2)]
            if cote==0 and n==0:
                baies.append(huis(0,2.762222271,2.878783457,ferme=True,modele="Astres",couleur=BLEU))
            ox,oz,largeur,angle=((0,a,W-.24,pi),(x,(a+b)/2,D-.43,pi/2),(0,b,W-.24,0),(-x,(a+b)/2,D-.43,-pi/2))[cote]
            mur(d,ox,oz,largeur,ht,y=y,a=angle,baies=baies,ton=IVOIRE if n!=1 else "ccd0c4",
                bois=BLEU if n!=2 else CERISE,lambris=.98 if n==0 else .76,ep=.19)
    sol(d,X0,-2.70,Z1,Z0,teintes=PLANCHES)
    sol(d,-2.70,2.8,Z1,Z0,teintes=PAVES,mat=GRÈS,module=(.83,.56))
    sol(d,2.8,X1,Z1,Z0,teintes=("b49b78","c0a885","ac8f72","af9479"),mat=GRÈS,module=(.66,.44))
    # Les deux bureaux du rez communiquent avec le hall par de larges chambranles.
    mur(d,-2.70,(Z1+Z0)/2,Z0-Z1,H-.28,a=pi/2,cloison=True,ep=.18,bois=BLEU,lambris=.80,
        baies=[huis(-1.66,1.83,2.51,modele="Depot"),huis(2.72,1.82,2.53,modele="Cabinet")])
    mur(d,(X0-2.70)/2,-5.85,-2.70-X0,H-.28,cloison=True,ep=.19,bois=BLEU,lambris=.78,
        baies=[huis(1.65,1.80,2.53,modele="Archives")])
    # Deux cages distinctes : le plafond reste absent au-dessus de chaque montée.
    pied=-1.60; sommet=7.20; ZA=-8.65; ZB=-6.10; e=.87
    trémie(d,H,pied,sommet,ZA-e,ZA+e,PLANCHES)
    escalier(d,pied,sommet,ZA,1.55,H,n=20,ouvert=False,retour=None,couleur=BLEU)
    trémie(d,H+H2,pied,sommet,ZB-e,ZB+e,("a99175","b9a284","8e7965","c1aa89"))
    escalier(d,sommet,pied,ZB,1.55,H+H2,bas=H,n=18,ouvert=False,retour=None,couleur=CERISE)
    poutres(d,X0,X1,ZA+e+.15,Z0,H-.31,fermer=False,ton=BOIS_SOMBRE,portee=1.92,aisseliers=False)
    poutres(d,X0,X1,ZB+e+.15,Z0,H+H2-.31,fermer=False,ton=BOIS_SOMBRE,portee=1.84,aisseliers=False)
    poutres(d,X0,X1,Z1,Z0,H+2*H2-.17,fermer=True,ton=BOIS_SOMBRE,portee=1.8,aisseliers=False)
    # Palier intermédiaire, bibliothèque privée et salle de repas.
    mur(d,-3.18,(Z1+Z0)/2,Z0-Z1,H2-.20,y=H,a=pi/2,cloison=True,ep=.17,bois=BLEU,
        baies=[huis(2.24,1.68,2.36,modele="Bibliotheque"),huis(-2.01,1.58,2.36,modele="Office")])
    # Le dernier niveau accueille la chambre et un cabinet de lecture, distincts des ateliers.
    mur(d,-3.18,(Z1+Z0)/2,Z0-Z1,H2-.22,y=H+H2,a=pi/2,cloison=True,ep=.19,bois=CERISE,
        baies=[huis(2.23,1.68,2.33,modele="ChambreCarte"),huis(-2.15,1.58,2.33,modele="Linge")])
    mur(d,3.32,-2.61,4.84,H2-.22,y=H+H2,a=pi/2,cloison=True,ep=.19,bois=BLEU,
        baies=[huis(-.57,1.61,2.33,modele="Lecteur")])

def carte(m,w=1.64,h=1.10,theme=0):
    """Plan imaginaire original : lignes topographiques, méridiens, points et rose."""
    cadre(m,0,0,0,w+.12,h+.12,.057,BOIS_SOMBRE,profondeur=.087)
    m.bloc((0,0,.048),(w,h,.033),LIN,ÉTOFFE)
    for i in range(1,7):
        x=w*(i/7-.5)
        m.poutre((x,-h*.47,.071),(x,h*.47,.071),.009,"b1a181",ÉTOFFE)
    for j in range(1,5):
        y=h*(j/5-.5)
        m.poutre((-w*.47,y,.072),(w*.47,y,.072),.008,"b1a181",ÉTOFFE)
    if theme%3==0:
        # Courbes topographiques concentrées autour de deux reliefs fictifs.
        for k in range(4):
            pts=[]
            for j in range(24):
                a=tau*j/23;r=.12+.047*k+.012*sin(3*a+theme)+.012*cos(5*a+2*theme)
                pts.append((.04*w+r*w*cos(a),-.02*h+r*h*sin(a),.081))
            m.courbe(pts,.012,BLEU if k%2 else GRIS,ÉTOFFE,5,cap=True)
        for j in range(7):
            x=-w*.32+w*.64*j/6;y=-h*.27+h*.49*(.47+.4*sin(j*1.6+theme))
            m.boule((x,y,.087),(.031,.029,.012),CERISE,ÉMAIL,10,5)
    elif theme%3==1:
        # Itinéraire de voyage inventé : route brisée, cols, étendues d'eau et repères.
        points=[(-w*.39,-h*.23,.085),(-w*.21,h*.08,.085),(-w*.01,-h*.05,.085),
                (w*.12,h*.18,.085),(w*.35,h*.26,.085)]
        m.courbe(points,.017,CERISE,ÉTOFFE,6)
        for i,p in enumerate(points):
            m.boule(p,(.030,.029,.012),CUIVRE,ÉMAIL,12,6)
            m.bloc((p[0],p[1]-.063,.085),(.11,.022,.01),NUIT,ÉTOFFE)
        for k in range(2):
            u=(-.19+k*.37)*w;v=(.24-k*.44)*h
            pts=[(u+w*.09*cos(i*tau/18),v+h*.08*sin(i*tau/18),.083) for i in range(19)]
            m.courbe(pts,.010,BLEU,ÉTOFFE,5,cap=False)
    else:
        # Ciel fictif : constellation géométrique originale, pas notation ni source protégée.
        pp=[(-w*.36,-h*.18,.085),(-w*.23,h*.19,.085),(-w*.01,h*.08,.085),
            (w*.11,h*.31,.085),(w*.28,-h*.14,.085),(w*.39,h*.16,.085)]
        for a,b in zip(pp,pp[1:]):m.poutre(a,b,.010,NUIT,ÉTOFFE)
        for j,p in enumerate(pp):
            m.boule(p,(.023+.005*(j%3),.023+.005*(j%3),.014),CUIVRE,ÉMAIL,10,5)
        for r in (.16,.25):
            pts=[(.13*w+r*w*cos(i*tau/28),-.06*h+r*h*sin(i*tau/28),.081) for i in range(29)]
            m.courbe(pts,.008,GRIS,ÉTOFFE,5,cap=False)
    for j in range(8):
        a=j*tau/8;r=h*.11
        x=-w*.30;y=h*.31
        pts=[(x,y,.084),(x+r*.23*cos(a-.69),y+r*.23*sin(a-.69),.084),
            (x+r*cos(a),y+r*sin(a),.088),(x+r*.23*cos(a+.69),y+r*.23*sin(a+.69),.084)]
        m.face(pts,NUIT if j%2 else CUIVRE,ÉTOFFE)

def carte_mur(d,x,y,z,a,w,h,theme):
    with d.lot("CartesRelief","Cartes originales").repere(x,y,z,a):
        carte(d.lots["CartesRelief"],w,h,theme)

def rouleau(m,r=.045,l=.39,ton=LIN,corde=CERISE):
    # Cylindre véritable à bobine, couture et enveloppe roulée.
    m.fut((0,0,-l*.5),(0,0,l*.5),r,r,ton,ÉTOFFE,14)
    for s in (-1,1):
        m.fut((0,0,s*l*.5),(0,0,s*(l*.5+.013)),r*.88,r*.82,"d4c3a2",ÉTOFFE,14)
        m.fut((0,0,s*(l*.5+.014)),(0,0,s*(l*.5+.026)),r*.43,r*.39,BOIS_SOMBRE,BOIS,10)
    cercle(m,(0,0,0),(1,0,0),(0,1,0),r*1.028,.009,corde,ÉTOFFE,16)
    m.poutre((0,r+.01,0),(r*.65,r*.35,.035),.009,corde,ÉTOFFE)
    m.poutre((0,r+.01,0),(-r*.57,r*.38,-.036),.009,corde,ÉTOFFE)

def atlas(m,w=.26,h=.36,d=.038,ton=BLEU):
    m.bloc((0,h*.5,0),(w,h,d),ton,BOIS)
    m.bloc((.015,h*.51,d*.51),(w-.035,h-.039,.009),LIN,ÉTOFFE)
    for t in (.15,.45,.82):
        m.bloc((-.5*w,h*t,.007),(.023,h*.078,d+.015),CUIVRE,LAITON)
    m.bloc((.04,h*.69,d*.64),(w*.47,.055,.009),CUIVRE,ÉTOFFE)

def armoire_cartes(d,x,z,y,a,typ="rouleaux"):
    m=d.lot("CartonnierCellules" if typ=="rouleaux" else "BibliothequeAtlas","Mobilier")
    w=2.86;h=2.48;prof=.73
    with place(d,m,x,z,y,w,prof,h,a):
        m.bloc((0,h*.5,-prof*.46),(w-.09,h-.03,.09),BOIS_SOMBRE,BOIS)
        for s in (-1,1):
            m.taille_douce((s*(w*.5-.08),h*.5,0),(.16,h,prof),CHATAIGNE,BOIS,coupe=.041)
        for v in (.18,.64,1.12,1.59,2.06,2.41):
            lame(m,(0,v,0),(w-.09,.095,prof),CHATAIGNE)
        for j in range(7):
            u=(j-3)*.365
            m.bloc((u,.395,.33),(.33,.31,.095),BLEU if j%2 else NUIT,BOIS)
            m.boule((u,.395,.388),(.042,.027,.039),CUIVRE,LAITON,10,6)
            m.bloc((u,.48,.388),(.113,.041,.009),LIN,ÉTOFFE)
        for j in range(6):
            u=(j-2.5)*.443
            m.bloc((u,1.49,0),(.047,1.73,prof-.11),BOIS_SOMBRE,BOIS)
        m.bloc((0,2.48,0),(w+.11,.12,prof+.07),CUIVRE,BOIS)
    def world(u,v,w): return (x+u*cos(a)-w*sin(a),y+v,z+u*sin(a)+w*cos(a))
    # Cinq cellules centrales réellement libres entre six séparateurs.
    # Les cellules latérales étroites restent vides (pas d'objets à travers la menuiserie).
    for j in range(5):
        u=(j-2)*.443
        for k,plancher in enumerate((.6875,1.1675,1.6375,2.1075)):
            if typ=="rouleaux":
                for t in range(2):
                    v=u+(-.08 if t==0 else .08)
                    key="RouleauAz" if (j+k+t)%3 else "RouleauOc"
                    rr=.042 if key=="RouleauAz" else .038
                    d.serie(key,world(v,plancher+rr+.015,.06),a,rouleau,rr,
                        .39 if key=="RouleauAz" else .35,LIN if key=="RouleauAz" else "c3ad89",
                        BLEU if key=="RouleauAz" else CERISE)
            else:
                for t in range(3):
                    v=u+(t-1)*.112
                    base="AtlasMarine" if (j+k+t)%3 else "AtlasCerise"
                    key=base+("Court" if k==3 else "Haut")
                    d.serie(key,world(v,plancher+.009,.025),a+pi*.5,atlas,.23,.22 if k==3 else .34,.061,
                        BLEU if base=="AtlasMarine" else CERISE)


def table_cartographe(d):
    m=d.lot("TablePlanInclinee","Mobilier")
    with place(d,m,-6.41,-3.12,0,3.27,1.72,1.29,0):
        for s in (-1,1):
            u=s*1.28
            for k in (-1,1):
                m.poutre((u,.03,k*.57),(u,.93,k*.29),.16,BOIS_SOMBRE,BOIS,.18)
            m.poutre((u-.24,.51,-.49),(u+.24,.51,.49),.081,CUIVRE,BOIS)
        m.poutre((-1.29,.43,0),(1.29,.43,0),.14,CHATAIGNE)
        for u in (-1.24,0,1.24):
            m.poutre((u,.73,-.60),(u,1.09,.60),.13,BOIS_SOMBRE)
        a=.205
        ax=(V((1,0,0)),V((0,cos(a),-sin(a))),V((0,sin(a),cos(a))))
        m.bloc((0,1.035,0),(3.25,.126,1.68),CHATAIGNE,BOIS,ax)
        def p(x,z,y=.072):return (x,1.035+z*sin(a)+y*cos(a),z*cos(a)-y*sin(a))
        m.face([p(-1.40,-.66),p(-1.40,.63),p(1.40,.63),p(1.40,-.66)],LIN,ÉTOFFE)
        # Côtes imaginaires, traits de compas et quadrillage original sur le plan incliné.
        for j in range(4):
            for i in range(7):
                x=-1.27+.38*i; z=-.57+.36*j
                m.poutre(p(x,z,.080),p(x+.3,z,.080),.009,GRIS,ÉTOFFE)
                m.poutre(p(x,z,.081),p(x,z+.20,.081),.007,GRIS,ÉTOFFE)
        for k in range(4):
            pts=[]
            for j in range(25):
                q=tau*j/24;r=.26+k*.087+.036*sin(q*3)+.022*cos(q*5)
                pts.append(p(.22+r*1.3*cos(q),-.04+r*.65*sin(q),.091))
            m.courbe(pts,.017,BLEU if k%2 else CERISE,ÉTOFFE,5,cap=True)
        for s in (-1,1):
            m.poutre(p(s*1.38,-.71,.12),p(s*1.38,.71,.12),.065,BOIS_SOMBRE,BOIS)
        m.poutre(p(-1.53,-.71,.12),p(1.53,-.71,.12),.072,CUIVRE,BOIS)
        # Compas en laiton véritable et plume à côté de la carte.
        m.poutre(p(-.88,-.25,.12),p(-.61,.14,.12),.03,CUIVRE,LAITON)
        m.poutre(p(-.61,.14,.12),p(-.38,-.21,.12),.03,CUIVRE,LAITON)
        m.boule(p(-.61,.14,.14),(.049,.04,.05),NUIT,FER,10,7)
        m.fut(p(1.12,-.36,.09),p(1.12,-.36,.24),.075,.061,NUIT,ÉMAIL,14)
        m.poutre(p(1.12,-.36,.23),p(.85,.06,.12),.013,BOIS_SOMBRE,BOIS)
        m.face([p(.85,.06,.12),p(.81,.23,.17),p(.93,.18,.18),p(.98,.06,.133)],IVOIRE,ÉTOFFE)
    d.lumiere((-6.4,2.22,-3.1),"dce7ed",4.2,1.63)

def rose(m,r,y=.02,ton=NUIT,clair=CUIVRE):
    """Rose des directions incrustée, entièrement originale sans carte canonique."""
    for k in range(16):
        a=k*tau/16
        points=[(0,y,0),(r*.42*cos(a+tau/32),y,r*.42*sin(a+tau/32)),
            (r*(1 if k%2==0 else .69)*cos(a),y,r*(1 if k%2==0 else .69)*sin(a)),
            (r*.42*cos(a-tau/32),y,r*.42*sin(a-tau/32))]
        m.face(points,ton if k%2 else clair,GRÈS)
    cercle(m,(0,y+.004,0),(1,0,0),(0,0,1),r*.98,.018,clair,LAITON,40)

def instruments(d):
    m=d.lot("TableInstrumentsRonds","Mobilier")
    with place(d,m,6.15,-4.24,0,2.58,1.35,1.06,0):
        for s in (-1,1):
            u=s*1.09
            for k in (-1,1):
                m.poutre((u,.06,k*.49),(u*.83,.91,k*.34),.104,BOIS_SOMBRE)
            lame(m,(u,.36,0),(.20,.12,1.04),CHATAIGNE)
        for j in range(6):
            lame(m,(0,.97,(j-2.5)*.208),(2.58,.13,.20),CHATAIGNE)
        # Instrument sphérique : cercles gradués et pivot porté sur socle.
        for x,z in ((-.64,0),(.55,.05)):
            profil(m,x,1.05,z,[(0,.18),(.05,.23),(.1,.11),(.34,.09),(.39,.15)],BOIS_SOMBRE,BOIS,16)
            m.boule((x,1.63,z),(.11,.11,.11),BLEU,ÉMAIL,18,8)
            for u,v in (((1,0,0),(0,1,0)),((0,0,1),(0,1,0)),((1,0,0),(0,0,1))):
                cercle(m,(x,1.63,z),u,v,.245,.023,CUIVRE,LAITON,32)
            for j in range(12):
                a=tau*j/12
                m.poutre((x+.231*cos(a),1.63+.231*sin(a),z+.025),(x+.255*cos(a),1.63+.255*sin(a),z+.025),.012,NUIT,FER)
        parchemin(m,0,1.052,-.37,w=.26,h=.19,ouvert=True,teinte=CERISE,enluminure=True)
        cierge(m,1.05,1.052,-.35,.20,.030)

def pupitre(d,x,z,y,a=0):
    m=d.lot("PupitreArc","Mobilier")
    with place(d,m,x,z,y,1.22,.75,1.23,a):
        for s in (-1,1):
            m.poutre((s*.48,.045,-.26),(s*.31,1.02,-.16),.104,BOIS_SOMBRE)
            m.poutre((s*.48,.045,.26),(s*.31,1.02,.16),.104,BOIS_SOMBRE)
            m.poutre((s*.43,.24,-.26),(s*.43,.24,.26),.072,CUIVRE,BOIS)
        m.poutre((-.5,.255,0),(.5,.255,0),.091,CHATAIGNE)
        m.bloc((0,1.08,-.06),(1.22,.13,.76),BLEU,BOIS)
        m.bloc((0,1.16,.27),(1.22,.08,.08),CUIVRE,BOIS)
        parchemin(m,0,1.152,-.05,w=.53,h=.34,ouvert=True,teinte=NUIT,enluminure=False)

def banc_lecture(d,x,z,y,a=0):
    m=d.lot("BancLectureEnveloppant","Mobilier")
    with place(d,m,x,z,y,2.62,.92,1.25,a):
        for s in (-1,1):
            m.poutre((s*1.18,.03,-.33),(s*1.18,1.16,-.37),.12,BOIS_SOMBRE)
            m.poutre((s*1.18,.03,.33),(s*1.18,.67,.33),.13,BOIS_SOMBRE)
            m.courbe([(s*1.18,.67,.33),(s*1.18,.8,.18),(s*1.18,1.0,-.08),(s*1.18,1.08,-.36)],.071,CUIVRE,BOIS,8)
        m.bloc((0,.31,0),(2.37,.50,.81),BOIS_SOMBRE,BOIS)
        for j in range(3):
            u=(j-1)*.79
            m.boule((u,.63,0),(.39,.135,.365),CERISE,ÉTOFFE,18,9)
            m.boule((u,.88,-.34),(.39,.32,.16),NUIT,ÉTOFFE,18,10)
            for k in range(3):
                m.bloc((u+(k-1)*.22,.765,.298),(.029,.044,.035),CUIVRE,ÉTOFFE)
        for s in (-1,1):
            m.bloc((s*1.20,.57,.01),(.12,.078,.82),CHATAIGNE,BOIS)

def lit_horizon(d,x,z,y,grand=True,a=0):
    m=d.lot("LitChevetCretes" if grand else "LitVoyageur","Mobilier")
    w=1.88 if grand else 1.17
    L=2.20 if grand else 1.93
    with place(d,m,x,z,y,w+.12,L+.15,.86,a):
        for s in (-1,1):
            m.taille_douce((s*w*.49,.29,0),(.14,.37,L),BOIS_SOMBRE,BOIS,coupe=.03,k=2)
            for t in (-1,1):
                h=1.36 if t<0 else .78
                m.taille_douce((s*w*.48,h*.5,t*L*.47),(.158,h,.16),CHATAIGNE,BOIS,coupe=.035)
                m.boule((s*w*.48,h+.065,t*L*.47),(.10,.12,.10),CUIVRE,BOIS,10,6)
        m.bloc((0,.40,0),(w-.12,.19,L-.17),LIN,ÉTOFFE)
        m.bloc((0,.59,L*.20),(w-.14,.13,L*.53),BLEU,ÉTOFFE)
        for i in range(8):
            u=w*((i+.5)/8-.5)*.9
            m.boule((u,.64,L*.20),(w*.068,.065,L*.26),NUIT if i%2 else BLEU,ÉTOFFE,12,7)
        for s in (-1,1):
            m.boule((s*w*.22,.60,-L*.25),(w*.206,.125,.30),IVOIRE,ÉTOFFE,18,9)
        m.bloc((0,.91,-L*.47),(w+.06,.57,.14),CERISE,BOIS)
        for j in range(6):
            u=w*((j+.5)/6-.5)*.92
            h=.973+.19*sin(j*1.62)**2
            m.poutre((u-.12,.87,-L*.47+.083),(u,h,-L*.47+.083),.025,CUIVRE,LAITON)
            m.poutre((u,h,-L*.47+.083),(u+.12,.87,-L*.47+.083),.025,CUIVRE,LAITON)
        m.bloc((0,.61,L*.49),(w+.06,.28,.14),BOIS_SOMBRE,BOIS)
        for j in range(7):
            u=w*((j+.5)/7-.5)
            m.poutre((u,.57,L*.49+.08),(u,.69,L*.49+.08),.018,CUIVRE,LAITON)

def repas(d):
    m=d.lot("TableRepasPiedsCourbes","Mobilier")
    with place(d,m,-6.65,-7.75,H,2.40,1.38,.85,0):
        for s in (-1,1):
            for k in (-1,1):
                u=s*.94;v=k*.51
                m.courbe([(u,.045,v),(u*.88,.28,v*.83),(u*.96,.56,v*.96),(u,.74,v)],.081,BOIS_SOMBRE,BOIS,9)
        m.bloc((0,.77,0),(2.39,.17,1.38),CHATAIGNE,BOIS)
        m.bloc((0,.858,0),(1.86,.014,.61),LIN,ÉTOFFE)
        for s in (-1,1):
            profil(m,s*.66,.865,0,[(0,.11),(.022,.18),(.045,.15)],IVOIRE,ÉMAIL,20)
            cierge(m,s*.90,.865,-.36,.23,.028)
        vase(m,0,.861,0,.33,BLEU,anse=True)
        for u in (-.68,.68):
            for zz in (-.43,.43):
                profil(m,u,.867,zz,[(0,.13),(.029,.18),(.052,.15)],IVOIRE,ÉMAIL,18)
                m.bloc((u+.20,.877,zz),(.038,.022,.18),BOIS_SOMBRE,BOIS)
    for z,a in ((-6.64,pi),(-8.88,0)):
        m=d.lot("BancSalleHaute","Mobilier")
        with place(d,m,-6.65,z,H,2.22,.56,.63,a):
            for s in (-1,1):
                m.poutre((s*.90,.04,-.20),(s*.81,.48,-.10),.12,BOIS_SOMBRE)
                m.poutre((s*.90,.04,.20),(s*.81,.48,.10),.12,BOIS_SOMBRE)
            m.bloc((0,.50,0),(2.23,.15,.57),CHATAIGNE,BOIS)
            for j in range(4):
                m.boule(((j-1.5)*.53,.61,0),(.258,.061,.245),BLEU,ÉTOFFE,12,6)

def console_cartes(d,x,z,y,a,ton=BLEU):
    m=d.lot("ConsoleReleveEtInstruments","Mobilier")
    with place(d,m,x,z,y,1.48,.65,.90,a):
        for s in (-1,1):
            m.taille_douce((s*.60,.40,0),(.14,.79,.60),BOIS_SOMBRE,BOIS,coupe=.041)
        m.taille_douce((0,.82,0),(1.48,.16,.65),CHATAIGNE,BOIS,coupe=.026)
        m.bloc((0,.24,0),(1.34,.10,.55),ton,BOIS)
        for j in range(3):
            with m.repere(-.48+j*.235,.906,-.06,.04*j):atlas(m,.21,.08,.28,ton if j%2 else CERISE)
        # Règle, rapporteur et compas plié, en volume sur la table.
        m.bloc((.25,.913,.15),(.47,.032,.073),CHATAIGNE,BOIS)
        for j in range(8):
            m.bloc((.06+j*.056,.933,.15),(.008,.009,.042 if j%2 else .062),CUIVRE,LAITON)
        cercle(m,(.40,.926,-.15),(1,0,0),(0,0,1),.115,.012,CUIVRE,LAITON,18)
        m.poutre((.39,.936,-.15),(.27,.936,-.30),.017,BOIS_SOMBRE,BOIS)
        m.poutre((.39,.936,-.15),(.55,.936,-.25),.017,BOIS_SOMBRE,BOIS)
        m.boule((.39,.949,-.15),(.032,.015,.032),CUIVRE,LAITON,10,5)
        with m.repere(.0,.30,-.04):panier(m,.25,.24,anse=False,charge="pommes",teinte="bd995f")
def banc_galerie(d,x,z,y,a,ton):
    m=d.lot("BancGalerieChevilles","Mobilier")
    with place(d,m,x,z,y,1.36,.62,.64,a):
        for s in (-1,1):
            m.taille_douce((s*.54,.24,0),(.18,.46,.53),BOIS_SOMBRE,BOIS,coupe=.023)
        m.taille_douce((0,.51,0),(1.37,.15,.61),CHATAIGNE,BOIS,coupe=.027)
        m.boule((0,.689,0),(.61,.11,.26),ton,ÉTOFFE,16,8)
        m.bloc((0,.24,0),(1.2,.09,.13),CUIVRE,BOIS)
def tapis_carte(d,x,z,y,w,l,ton):
    m=d.lot("TapisMeridiens","Textiles")
    with m.repere(x,y+.008,z):
        m.bloc((0,.012,0),(w,.024,l),LIN,ÉTOFFE)
        for s in (-1,1):
            m.bloc((s*(w*.5-.06),.033,0),(.048,.014,l-.05),ton,ÉTOFFE)
            m.bloc((0,.033,s*(l*.5-.06)),(w-.15,.014,.067),ton,ÉTOFFE)
        for i in range(4):
            for j in range(5):
                u=(i-1.5)*w*.19;v=(j-2)*l*.18
                pts=[(u+.11*cos(k*tau/10),.042,v+.09*sin(k*tau/10)) for k in range(11)]
                m.courbe(pts,.010,ton,ÉTOFFE,5)
        for i in range(3):
            m.bloc(((i-1)*w*.22,.042,0),(.013,.009,l*.85),CUIVRE,ÉTOFFE)
def decor_escalier(d):
    # Reliefs plaqués devant les panneaux bois du flanc, hors volume de montée.
    m=d.lot("FlancEscalierCarnets","Décors")
    for x,y,w,h,t in ((1.6,.37,.70,.38,1),(3.1,.60,.94,.52,2),(4.65,.88,1.07,.67,0),(6.0,1.13,.91,.72,1)):
        with m.repere(x,y,-7.78,0):carte(m,w,h,t)

def construire(cle=KEY):
    assert cle==KEY
    d=Maison(ID,NOM,"Maison de la cité, E00008",ANCHOR,NORMAL,ambiance="boutique",recul=2.18)
    d.plan.update(court="Cartes célestes",superpose=True,largeur_entree=1.12,largeur_sortie=1.08,portee=3.05,
        accueil=2.15,axe=[[0,0],[0,-2.15],[0,-4.6]],
        eclairage={"fond":"aeb5bf","ambiant":"ced9e4","energie":.39,"brume":"b8c2c8","densite":.0024,"lueur":.35})
    architecture(d)
    decor_escalier(d)
    carte_mur(d,-2.56,2.12,-4.88,-pi/2,1.63,.98,1)
    carte_mur(d,2.10,H+H2+1.94,-.27,pi,1.20,.85,2)
    carte_mur(d,5.25,H+H2+1.95,-10.65,0,1.42,.97,0)
    carte_mur(d,-3.04,H+H2+1.93,-1.28,-pi/2,1.10,.79,1)
    console_cartes(d,1.98,-1.01,H+H2,pi,CERISE)
    console_cartes(d,8.80,-9.27,H+H2,0,BLEU)
    console_cartes(d,8.75,-.91,0,pi,CERISE)
    banc_galerie(d,-1.86,-1.03,H+H2,pi,NUIT)
    console_cartes(d,-4.67,-1.16,H+H2,pi,CERISE)
    tapis_carte(d,0,-3.20,H+H2,2.44,3.60,NUIT)
    tapis_carte(d,-4.75,-3.65,H+H2,1.73,2.48,CERISE)
    tapis_carte(d,0,-3.25,0,2.18,3.8,BLEU)
    m=d.lot("RoseDesVents","Décors")
    with m.repere(0,0,-4.64): rose(m,1.60)
    with m.repere(0,H,-3.75): rose(m,1.19,ton=CERISE)
    table_cartographe(d)
    armoire_cartes(d,-8.93,-7.87,0,-pi/2)
    armoire_cartes(d,-6.88,-9.88,0,0)
    instruments(d)
    pupitre(d,5.75,-1.02,0,pi)
    banc_lecture(d,8.86,-2.80,0,pi/2)
    carte_mur(d,-7.16,2.05,-5.70,0,1.88,1.26,1)
    carte_mur(d,-9.82,2.36,-4.89,-pi/2,1.46,1.00,3)
    carte_mur(d,6.10,2.23,-.27,pi,1.33,1.30,7)
    # Fiche de route au mur droit, pas sur le battant.
    # Les cartes physiques sont sur les parois, jamais dans l'ouverture.
    armoire_cartes(d,-8.92,-3.34,H,-pi/2,"atlas")
    armoire_cartes(d,-6.10,-1.03,H,pi,"atlas")
    banc_lecture(d,-6.21,-4.96,H,0)
    repas(d)
    pupitre(d,5.55,-1.01,H,pi)
    carte_mur(d,6.10,H+1.79,-.26,pi,1.26,.94,2)
    carte_mur(d,-3.31,H+1.9,-5.20,pi/2,1.34,.88,6)
    lit_horizon(d,-6.67,-2.09,H+H2,grand=True,a=pi)
    lit_horizon(d,6.45,-1.87,H+H2,grand=False,a=pi)
    armoire_cartes(d,-8.90,-7.9,H+H2,-pi/2,"atlas")
    pupitre(d,6.73,-8.94,H+H2)
    banc_lecture(d,7.2,-4.05,H+H2,0)
    carte_mur(d,-6.10,H+H2+1.89,-.27,pi,1.40,1.03,4)
    for x,z,y,plafond,teinte,rayon in [
        (-6.5,-2.95,0,H,"e0eef4",5.2),(-6.19,-7.97,0,H,"ffd6a8",5.6),(0,-3.84,0,H,"f7cf9f",5.6),
        (6.2,-4.25,0,H,"e5ecdf",4.8),(2.41,-7.96,0,H,"efd5a8",4.7),
        (-6.32,-2.7,H,H2+H,"f2d6ad",5.6),(-6.62,-7.52,H,H2+H,"ffd1a0",4.8),
        (0,-3.47,H,H2+H,"f3ddae",5.2),(6.7,-2.11,H,H2+H,"e3e3db",4.9),
        (-6.53,-3.42,H+H2,H+2*H2,"f7ceac",4.6),(.2,-3.66,H+H2,H+2*H2,"e5d7c1",4.8),
        (6.3,-2.8,H+H2,H+2*H2,"f1d2b5",4.6),(6.8,-8.55,H+H2,H+2*H2,"d6e3e3",4.1)]:
        suspension(d,x,z,plafond-.94,plafond-.20,taille=.49,teinte=teinte,rayon=rayon,niveau=1.95,mouvement=.42)
    stations=[
        ("Vestibule",0,-2.15,0),("Table à cartes",-3.63,-3.12,0),("Dépôt",-4.35,-7.15,0),
        ("Instruments",4.03,-4.24,0),("Pied première volée",-2.22,-8.65,0),("Palier intermédiaire",8.13,-8.65,H),
        ("Bibliothèque",-4.05,-3.2,H),("Repas",-4.55,-7.75,H),("Montée haute",8.20,-6.10,H),
        ("Galerie haute",-2.40,-6.1,H+H2),("Chambre",-4.35,-2.95,H+H2),
        ("Hôte",4.45,-3.18,H+H2),("Cabinet haut",6.73,-7.36,H+H2)]
    for nom,x,z,y in stations: d.repere(nom,x,z,y)
    vues=[("entree",0,-2.15,0,0,1.26,-5.6,72),("table",-3.63,-3.12,0,-6.41,1.21,-3.12,76),
        ("archives",-4.35,-7.15,0,-8.9,1.36,-7.8,70),("instruments",4.03,-4.24,0,6.15,1.53,-4.24,67),
        ("montee",-2.22,-8.65,0,4.4,2.67,-8.65,74),("palier",8.13,-8.65,H,6.6,H+1.54,-6.1,72),
        ("bibliotheque",-4.05,-3.2,H,-8.92,H+1.45,-3.34,74),
        ("repas",-4.55,-7.75,H,-6.65,H+1.10,-7.75,71),
        ("montee-haute",8.20,-6.10,H,1.0,H+2.10,-6.1,73),
        ("galerie-haute",-2.40,-6.1,H+H2,0,H+H2+1.2,-3.1,70),
        ("chambre",-4.35,-2.95,H+H2,-6.67,H+H2+1.13,-2.09,73),
        ("hote",4.45,-3.18,H+H2,6.45,H+H2+1.15,-1.87,72),
        ("cabinet",6.73,-7.36,H+H2,6.73,H+H2+1.23,-8.94,68),
        ("sortie",0,-3.75,0,0,1.41,-.1,70)]
    for nom,x,z,y,tx,ty,tz,f in vues: d.vue(nom,(x,y+1.67,z),(tx,ty,tz),f)
    d.plan["parcours"]=[[0,-2.15],[-1.95,-2.72],[-3.63,-2.72],[-3.63,-5.04],[-4.5,-5.85],
        [-4.35,-7.15],[-3.40,-7.15],[-1.95,-7.1],[2.5,-4.24],[4.03,-4.24],[2.5,-4.24],
        [0,-5.6],[-2.22,-7.1],[-2.22,-8.65],[-1.6,-8.65,0],[7.2,-8.65,H],
        [8.13,-8.65,H],[8.20,-3.2,H],[2.5,-3.2,H],[-2.3,-3.2,H],[-4.05,-3.2,H],
        [-2.3,-3.2,H],[-2.3,-7.4,H],[-4.55,-7.4,H],[-4.55,-7.75,H],[-2.3,-7.4,H],
        [-2.3,-3.2,H],[8.20,-3.2,H],[8.20,-6.1,H],[7.2,-6.1,H],[-1.6,-6.1,H+H2],
        [-2.40,-6.1,H+H2],[-2.4,-3.2,H+H2],[-4.35,-2.95,H+H2],[-2.4,-3.2,H+H2],
        [4.45,-3.18,H+H2],[9.2,-3.18,H+H2],[9.2,-7.36,H+H2],[6.73,-7.36,H+H2],[9.2,-7.36,H+H2],[9.2,-3.18,H+H2],[4.45,-3.18,H+H2],[2.4,-3.2,H+H2],[-2.4,-3.2,H+H2],[-2.40,-6.1,H+H2],
        [-1.6,-6.1,H+H2],[7.2,-6.1,H],[8.20,-6.1,H],[8.20,-8.65,H],[7.2,-8.65,H],
        [-1.6,-8.65,0],[-2.22,-8.65],[0,-4.8],[0,-2.15]]
    return d

def lancer():
    if "--" not in sys.argv: raise SystemExit("Indiquer RACINE_SORTIE après --")
    sortie=Path(sys.argv[sys.argv.index("--")+1])
    atelier.RECETTES[KEY]=(SCENE,"interieur_e00008")
    SCENES[SCENE]="interieurs_001"
    plan=atelier.fabriquer(KEY,sortie)
    dossier=sortie/"jeu/monde/interieurs_001_additions"
    dossier.mkdir(parents=True,exist_ok=True)
    (dossier/(KEY+".json")).write_text(json.dumps(plan,sort_keys=True,ensure_ascii=False,allow_nan=False,separators=(",",":"))+"\n",encoding="utf-8")
if __name__=="__main__": lancer()
