"""E00003: artisan cordonnier, création de jeu, non canonique.
Rejouer dans Blender, -- <racine du dépôt>. Source éditable + GLB + fragment.
"""
import json, sys, os
from pathlib import Path
from math import sin, cos, pi, tau
from types import SimpleNamespace
ICI = Path(__file__).resolve().parent
sys.path.insert(0,str(ICI))
if os.environ.get('AINCRAD_SOURCE_TOOLS'):
    sys.path.append(os.environ['AINCRAD_SOURCE_TOOLS'])
from interieurs_001_blender import Interieur, exemplaires, cadre, cercle
from ensembles_blender import preparer, livrer, SCENES
from maillage import BOIS, FER, LAITON, CHAUX, GRÈS, ÉTOFFE, ÉMAIL, LAMPE, VITRE
from charpente_logis import Baie, huis, mur, sol, suspension, croisee, point
from boutiques import galerie
from surfaces import verifier_surfaces

CLE = "e00003"
SCENE = "E00003"
ID = 100003
H = 4.016981
ETAGE = 3.099184
B = 4.77
F = -8.13
R = -.16
NOYER="64442e"
CHENE="a47549"
CUIR="9b4e39"
CENDRE="81766a"
VERT="526c60"
OR="bc9356"
FER_NOIR="383b3c"
IVOIRE="dfd0ab"
ROUGE="833a36"
D = (2655.891160,1180.047845)
ORIENTATION=(-.060525910,-.998166626)

def pied_tourne(m,x,z,h=.79,r=.074):
    for (a,b,ra,rb) in ((0,.10,r*1.25,r*.92),(.12,h*.31,r*.91,r*.80),(h*.32,h*.79,r*.80,r*1.22),(h*.80,h,r*1.22,r*.95)):
        m.fut((x,a,z),(x,b,z),ra,rb,NOYER,BOIS,10)
    m.boule((x,h*.31,z),(.14,.12,.14),CHENE,BOIS,10,5)

def chaussure(m,ton,haut=0.16,boot=False,last=False,style=0):
    """Lofts de cuir, sections différenciées talon/cambrure/avant-pied."""
    largeur=(1,.88,1.08)[style%3]
    points=[(-.191,.028,.032),(-.171,.060,.041),(-.131,.082,.059),(-.077,.085,.065),
            (-.009,.070,.083),(.053,.054,.107),(.096,.059,.101),(.142,.046,.091),(.177,.024,.066)]
    points=[(z,w*largeur,h) for z,w,h in points]
    def ring(z,w,h,sole=False):
        y=.021 if sole else .033
        height=.022 if sole else h
        return [(w*cos(i*tau/14),y+height*(sin(i*tau/14)+1)/2,z) for i in range(14)]
    for sole in (True,False):
        rings=[ring(z,w,h,sole) for z,w,h in points]
        color=NOYER if sole else ton
        for ri,(ra,rb) in enumerate(zip(rings,rings[1:])):
            for i in range(14):
                j=(i+1)%14
                m.face([ra[i],ra[j],rb[j],rb[i]],color,BOIS if last else (FER if sole else ÉTOFFE))
        m.face(rings[0][::-1],color,BOIS if last else ÉTOFFE)
        m.face(rings[-1],color,BOIS if last else ÉTOFFE)
    if not last:
        # Ouverture du soulier et paroi de botte effilée : bordure, doublure, cavité visible.
        # L'avant du pied est côté -Z, et la tige est au talon +Z.
        centre=.096
        h=haut if boot else (.154+.012*(style%2))
        rayx=.063*largeur
        rayz=.075 if boot else .066
        n=20
        def oval(i,y,rx,rz,zc):
            a=i*tau/n
            return (rx*cos(a),y,zc+rz*sin(a))
        bas=.104
        anneaux=[(bas,rayx*.89,rayz*.88,centre),(.13,rayx*.97,rayz*.94,centre)]
        if boot:
            anneaux.extend(((h*.67,rayx*.93,rayz*.90,centre+.008),(h,rayx*1.10,rayz,centre+.012)))
        else:
            anneaux.append((h,rayx,rayz,centre))
        for ra,rb in zip(anneaux,anneaux[1:]):
            for i in range(n):
                j=(i+1)%n
                m.face([oval(i,*ra),oval(j,*ra),oval(j,*rb),oval(i,*rb)],ton,ÉTOFFE)
        outer=anneaux[-1]
        inner=(h-.007,outer[1]-.010,outer[2]-.010,outer[3])
        floor=(max(bas,h-.047),inner[1]*.92,inner[2]*.94,inner[3])
        for i in range(n):
            j=(i+1)%n
            m.face([oval(i,*outer),oval(j,*outer),oval(j,*inner),oval(i,*inner)],NOYER,ÉTOFFE)
            m.face([oval(i,*inner),oval(j,*inner),oval(j,*floor),oval(i,*floor)],CUIR,ÉTOFFE)
            m.face([(0,floor[0],floor[3]),oval(j,*floor),oval(i,*floor)],"30241c",ÉTOFFE)
        # Trois formes de fermeture : lacets, croisée, bride avec boucle.
        if style%3==2:
            m.taille_douce((0,.112,-.018),(.137,.012,.035),NOYER,ÉTOFFE,coupe=.004)
            m.taille_douce((.045,.121,-.018),(.028,.012,.036),OR,LAITON,coupe=.003)
        else:
            for i in range(4):
                z=-.063+.025*i
                y=.097+.008*i
                points_lace=[(-.033*largeur,y,z),(.001,y+.009,z-.007 if style%3 else z),(.033*largeur,y,z+.006)]
                m.courbe(points_lace,.0035,IVOIRE,ÉTOFFE,6)
                for side in (-1,1):
                    m.boule((side*.035*largeur,y,z),(.007,.005,.007),OR,LAITON,8,4)
        for side in (-1,1):
            for i in range(13):
                z=-.127+i*.021
                x=(.069 if i<6 else .053)*side*largeur
                m.poutre((x,.056,z),(x*.99,.058,z+.008),.003,IVOIRE,ÉTOFFE)
    else:
        m.boule((0,.109,.106),(.11,.058,.115),CHENE,BOIS,12,5)

def meuble_etabli(m,w,prof):
    for x in (-w*.40,w*.40):
        for z in (-prof*.34,prof*.34):
            pied_tourne(m,x,z)
    m.taille_douce((0,.78,0),(w,.14,prof),CHENE,BOIS,coupe=.035)
    for k in (-1,1):
        m.bloc((k*w*.40,.37,0),(.09,.12,prof*.83),NOYER,BOIS)
    m.taille_douce((0,.37,0),(w*.8,.102,.11),NOYER,BOIS)
    for i in range(3):
        x=(i-1)*.52
        m.bloc((x,.649,.38),(0.447,.20,.061),CUIR,BOIS)
        m.boule((x,.652,.427),(.071,.064,.067),OR,LAITON,10,5)
    arena=[(-.57,.86,-.18),(-.26,.86,-.22),(.08,.86,-.2)]
    for i,(x,y,z) in enumerate(arena):
        with m.repere(x,y,z,-.11+.18*i): chaussure(m,CHENE,last=True)
    # Outils authentiques de travail manuel : alène, petit maillet, pince de couture, bobines.
    for i in range(3):
        with m.repere(.47+i*.17,.87,-.18+.055*i,.35+i*.21):
            m.fut((0,0,0),(0,0,.13),.025,.018,NOYER,BOIS,10)
            m.fut((0,0,.13),(0,0,.23),.008,.003,FER_NOIR,FER,8)
    with m.repere(.6,.865,.21,.65):
        m.fut((0,0,-.13),(0,0,.119),.024,.019,CHENE,BOIS,10)
        m.taille_douce((0,.02,-.114),(.13,.075,.07),FER_NOIR,FER,coupe=.008)
    for j in range(3):
        x=-.9+.3*j
        m.fut((x,.87,.28),(x,.93,.28),.042,.042,NOYER,BOIS,14)
        m.fut((x,.88,.28),(x,.927,.28),.047,.047,("e1c591","994e3a","5b524d")[j],ÉTOFFE,16)
    # Un patron épais et des pièces de cuir posées à plat, bords arrondis.
    m.bloc((.34,.862,.19),(.30,.012,.22),"b67b50",ÉTOFFE)
    m.bloc((.73,.861,.01),(.28,.011,.19),CUIR,ÉTOFFE)

def meuble_finition(m,w,prof):
    # Table de finition oblongue sur tréteaux assemblés, cirages et brosses.
    for x in (-w*.37,w*.37):
        for z in (-prof*.32,prof*.32):
            m.poutre((x,.03,z*1.17),(x,.74,z*.71),.093,NOYER)
        m.taille_douce((x,.19,0),(.127,.12,prof*.87),CHENE,BOIS)
        m.taille_douce((x,.68,0),(.18,.16,prof*.79),NOYER,BOIS)
    m.taille_douce((0,.41,0),(w*.83,.115,.15),CHENE,BOIS)
    m.taille_douce((0,.78,0),(w,.122,prof),NOYER,BOIS,coupe=.07)
    for i,(x,z) in enumerate(((-.88,-.23),(-.68,-.075),(-.27,-.28),(.23,-.21))):
        color=("a78355","694438","7c5235","3e534c")[i]
        m.fut((x,.85,z),(x,.96+.018*(i%2),z),.10-.014*(i%2),.096,color,ÉMAIL,16)
        m.fut((x,.965+.018*(i%2),z),(x,.993+.018*(i%2),z),.103,.1,OR,LAITON,16)
    for i,(x,z,a) in enumerate(((-.28,.26,-.37),(.06,.13,.81),(.40,.29,-.06))):
        with m.repere(x,.86,z,a):
            m.taille_douce((0,.055,0),(.092,.075,.22),CHENE,BOIS,coupe=.025)
            for k in range(4):
                for j in range(5):
                    m.fut((.06*(k/3-.5),.016,.031*(j-2)),(.06*(k/3-.5),-.025,.031*(j-2)),.008,.005,NOYER,ÉTOFFE,6)
    with m.repere(.70,.85,.07,pi/2):
        chaussure(m,"96503c",haut=.25,boot=True)
    with m.repere(-.78,.856,.21,-.19):
        m.taille_douce((0,0,0),(.48,.018,.27),IVOIRE,ÉTOFFE,coupe=.007)
        m.taille_douce((.025,.018,.012),(.38,.022,.20),"c9b68c",ÉTOFFE,coupe=.012)
    with m.repere(.27,.86,-.05,-.56):
        m.fut((0,0,-.12),(0,0,.03),.02,.024,CHENE,BOIS,10)
        m.taille_douce((0,.018,.082),(.07,.031,.13),FER_NOIR,FER,coupe=.012)

def tablette_finition(m):
    # Etroite étagère murale : stockage au-dessus de la table, sans empiéter sur le passage.
    m.taille_douce((0,.34,-.065),(1.05,.72,.07),NOYER,BOIS,coupe=.024)
    m.taille_douce((0,.06,.03),(1.13,.09,.24),CHENE,BOIS,coupe=.015)
    m.taille_douce((0,.58,.035),(1.10,.10,.27),CHENE,BOIS,coupe=.017)
    for x in (-.43,.43):
        m.poutre((x,.12,-.01),(x,-.12,.09),.049,NOYER)
    for i,(x,h,col) in enumerate(((-.36,.18,"6a8270"),(-.10,.13,"bf915d"),(.19,.21,"9d5842"))):
        m.fut((x,.63,.03),(x,.63+h,.03),.074,.064,col,ÉMAIL,14)
        m.fut((x,.63+h,.03),(x,.65+h,.03),.076,.071,OR,LAITON,12)
    m.poutre((-.43,.39,.015),(.43,.39,.015),.045,CHENE)
    for x in (-.33,-.12,.13,.34):
        m.fut((x,.38,.015),(x,.38,.093),.017,.010,OR,LAITON,10)
    with m.repere(-.27,.20,.09,.22):
        m.taille_douce((0,.04,0),(.115,.12,.08),CHENE,BOIS,coupe=.027)
        m.fut((0,.16,0),(0,-.07,0),.018,.011,NOYER,BOIS,10)
    with m.repere(.14,.15,.105,-.18):
        m.taille_douce((0,.02,0),(.13,.25,.045),CUIR,ÉTOFFE,coupe=.014)
        m.bloc((0,-.055,.028),(.11,.022,.015),OR,ÉTOFFE)
    with m.repere(.37,.22,.11,.08):
        m.poutre((0,-.09,0),(0,.14,0),.029,FER_NOIR,FER)
        m.boule((0,.14,0),(.042,.041,.045),NOYER,BOIS,14,6)


def rayonnage(m):
    # Présentoir haut à paires de chaussures : front en +z.
    for x in (-1.25,1.25):
        m.taille_douce((x,1.22,0),(.135,2.44,.50),NOYER,BOIS)
        m.boule((x,2.48,0),(.16,.18,.16),OR,BOIS,10,5)
    for y in (.22,.63,1.05,1.52,2.02):
        m.taille_douce((0,y,0),(2.62,.08,.56),CHENE,BOIS,coupe=.02)
        m.bloc((0,y-.045,.282),(2.60,.045,.045),OR,BOIS)
    m.bloc((0,1.24,-.246),(2.57,2.22,.034),ROUGE,BOIS)
    for k,y in enumerate((.27,.68,1.10,1.57,2.07)):
        for j in range(4):
            x=-.88+j*.58
            for s in (-1,1):
                with m.repere(x+.10*s,y,.005,pi+(.12*(j%3-1))-s*.10):
                    chaussure(m,("a56a45","723f2e","3f514c","b18157","843d3e")[(k+j)%5],haut=.27+.08*(j%2)+.02*(k%2),boot=(k%2==1),style=(k+j)%3)
    # Corniche et marque d'atelier : motifs incrustés, sans texte canonique.
    m.taille_douce((0,2.38,.021),(2.72,.13,.61),NOYER,BOIS,coupe=.035)
    for i in range(9):
        x=(i-4)*.26
        m.disque(x,2.38,.34,.031,OR,LAITON,8,.014)

def banc(m,w=1.42,prof=.49):
    for k in (-1,1):
        m.taille_douce((k*w*.39,.23,0),(.16,.46,prof*.82),NOYER,BOIS,coupe=.035)
        m.poutre((k*w*.33,.12,0),(0,.43,0),.08,CHENE)
    m.taille_douce((0,.48,0),(w,.13,prof),CHENE,BOIS,coupe=.035)
    for i in range(3):
        m.taille_douce(((i-1)*w*.30,.56,0),(w*.28,.08,prof*.9),VERT,ÉTOFFE,coupe=.018)
    m.bloc((0,.24,0),(w*.70,.07,.07),NOYER,BOIS)

def lit(m):
    for s in (-1,1):
        for z in (-.88,.94):
            pied_tourne(m,s*.60,z,1.06 if z<0 else .60,r=.093)
    m.bloc((0,.30,0),(1.4,.15,2.05),NOYER,BOIS)
    m.taille_douce((0,.43,0),(1.36,.18,2.01),IVOIRE,ÉTOFFE,coupe=.08)
    m.taille_douce((0,.58,.25),(1.39,.14,1.49),VERT,ÉTOFFE,coupe=.07)
    for i in range(10):
        z=-.34+i*.14
        m.bloc((0,.652,z),(1.31,.008,.018),"aabb8d" if i%2 else "3e534c",ÉTOFFE)
    for s in (-1,1):
        # Dimensions, non rayons : respecte les montants et la tête à z=-.92.
        m.taille_douce((s*.30,.585,-.57),(.54,.18,.37),IVOIRE,ÉTOFFE,coupe=.080)
        m.taille_douce((s*.30,.66,-.57),(.49,.047,.32),"f0dfbf",ÉTOFFE,coupe=.021)
        m.poutre((s*.30-.21,.64,-.51),(s*.30+.21,.64,-.51),.008,"b7a785",ÉTOFFE)
    for y in (.61,.84):
        m.taille_douce((0,y,-.92),(1.31,.16,.12),NOYER,BOIS,coupe=.021)
    for i in range(7):
        x=(i-3)*.17
        m.disque(x,.85,-.849,.034,OR,LAITON,6,.01)

def coffre(m):
    m.taille_douce((0,.31,0),(1.0,.62,.56),CHENE,BOIS,coupe=.035)
    for x in (-.37,.37):
        m.bloc((x,.31,.287),(.057,.61,.028),FER_NOIR,FER)
        m.bloc((x,.637,0),(.057,.029,.56),FER_NOIR,FER)
        for y in (.13,.37,.57):
            m.disque(x,y,.31,.021,OR,LAITON,9,.014)
    m.taille_douce((0,.648,0),(1.02,.08,.60),NOYER,BOIS,coupe=.022)
    m.bloc((0,.51,.31),(.16,.14,.054),OR,LAITON)

def peau(m):
    # Découpe en peau tannée drapée et suspendue sur quatre chevilles.
    n=24; cx=0; cy=.82
    for i in range(n):
        a=tau*i/n; b=tau*(i+1)/n
        def p(t):
            r=1+.088*sin(5*t)+.06*cos(7*t)
            return (.41*r*cos(t),cy+.77*r*sin(t),.018+.022*cos(4*t))
        m.face([(cx,cy,.065),p(a),p(b)],"c78f62",ÉTOFFE)
        m.face([(cx,cy,.055),p(b),p(a)],"b17b51",ÉTOFFE)
    for x in (-.22,.22):
        m.poutre((x,1.55,0),(x,1.68,0),.028,NOYER)

def tapis(m,x,y,z,w,l,base):
    m.taille_douce((x,y+.018,z),(w,.032,l),base,ÉTOFFE,coupe=.01)
    for s in (-1,1):
        m.bloc((x+s*(w*.5-.068),y+.036,z),(.045,.008,l-.07),OR,ÉTOFFE)
        m.bloc((x,y+.036,z+s*(l*.5-.068)),(w-.11,.008,.044),OR,ÉTOFFE)
        for j in range(19):
            u=x+(j-9)*w/20
            m.poutre((u,y+.021,z+s*l*.5),(u+.018,y+.021,z+s*(l*.5+.092)),.008,IVOIRE,ÉTOFFE)
    for j in range(6):
        zz=z+(j-2.5)*l*.13
        for s in (-1,1):
            m.poutre((x,y+.039,zz+.09),(x+s*w*.25,y+.039,zz),.014,IVOIRE,ÉTOFFE)
            m.poutre((x+s*w*.25,y+.039,zz),(x,y+.039,zz-.09),.014,IVOIRE,ÉTOFFE)

def croisee_depolie(m,w,h,typ,ton,ep):
    croisee(m,w,h,"vue",ton,ep)
    # Deux bandes de verre soufflé dépoli, froides et chaudes suivant l'étage;
    # aucune vue inventée sur l'extérieur puisque la carte est indépendante.
    couleur=("b1c2b9","d5c6a5") if typ=="depoli_froid" else ("dbcba7","c7bca2")
    m.bloc((0,h*.25,-.049),(w,h*.50,.019),couleur[0],VITRE)
    m.bloc((0,-h*.25,-.049),(w,h*.50,.019),couleur[1],VITRE)

class BaieAmbre(Baie):
    def poser(self,d,origine,a,ep):
        if not self.type.startswith("depoli"):
            return super().poser(d,origine,a,ep)
        d.serie("Croisee"+self.modele,point(origine,a,self.u,self.y,0),a,croisee_depolie,
                self.w,self.h,self.type,self.couleur,ep)

def panneau_patrons(m):
    # Gabarits de coupe au-dessus du lambris de la volée, visible dès l'entrée.
    m.taille_douce((0,0,0),(1.2,.82,.055),NOYER,BOIS,coupe=.022)
    m.taille_douce((0,0,.033),(1.08,.70,.025),"aa704b",BOIS,coupe=.014)
    for k in (-1,1):
        m.disque(k*.51,.32,.052,.025,OR,LAITON,10,.013)
    # Semelle asymétrique en cuir clair, son gabarit miroir et piqûres de bord.
    outline=[(-.094,-.25),(-.138,-.17),(-.145,-.057),(-.089,.07),(-.073,.17),
             (-.038,.246),(.029,.24),(.078,.181),(.081,.082),(.113,-.035),(.138,-.13),
             (.103,-.211),(.028,-.263)]
    for k in (-1,1):
        cx=k*.26
        for i,(x,y) in enumerate(outline):
            nx,ny=outline[(i+1)%len(outline)]
            m.face([(cx,0,.065),(cx+k*x,y,.065),(cx+k*nx,ny,.065)],"dbb17a",ÉTOFFE)
            m.poutre((cx+k*x*.91,y*.92,.068),(cx+k*(x*.91+(nx-x)*.30),y*.92+(ny-y)*.30,.068),.005,NOYER,ÉTOFFE)
        m.disque(cx,.263,.077,.022,OR,LAITON,9,.025)
    m.poutre((-.44,-.325,.049),(.44,-.325,.049),.024,NOYER)

def construire():
    d=Interieur(ID,"Cordonnerie du fil d'ambre","Porte de la cordonnerie",D,ORIENTATION,ambiance="boutique",recul=1.20)
    d.plan.update(court="Cordonnerie",superpose=True,largeur_entree=.82,largeur_sortie=.82,portee=2.35,accueil=1.10,eclairage={"fond":"dac193","ambiant":"e2c7a2","energie":.235,"brume":"b49d84","densite":.002,"lueur":.31})
    for y,ht,col,lambris in ((0,H-.22,"dbbd8c",.92),(H,ETAGE-.19,"e3d2ad",.72)):
        # Vitrages fermés/opaques : ne pas inventer d'abords hors de la carte isolée.
        niveau=int(y>0)
        fy=H/4.031
        sx=1.448911/2.26
        sz=8.880552/10.24
        def baies(j,n,w,e):
            res=[]
            for i in range(n):
                u=-(i+.5-n/2)*w/n
                if j==0 and niveau==0 and i==n//2:
                    res.append(huis(0,1.448911,2.732464,ferme=True,couleur="a13d39",modele="PorteAmbre"))
                    continue
                ferme=(i+10*4+j*5+niveau*3)%11==3
                # Sans rideaux face au rayon : la saillie du tissu/cordon ne peut traverser le mobilier.
                typ=("clos" if ferme else ("depoli_froid" if j==1 else ("depoli_ambre" if niveau and j==2 else "jour")))
                res.append(BaieAmbre(u,min(1.37*e,w/n*.426),(1.548 if niveau else 1.937)*fy,
                  (1.376 if niveau else 1.481)*fy,typ,f"Ambre{niveau}{int(j%2)}"+typ.title().replace("_",""),"a13d39"))
            return res
        mur(d,0,R,2*B,ht,y=y,a=pi,baies=baies(0,5,10.668089,sx),ton=col,lambris=lambris,bois=CHENE)
        mur(d,0,F,2*B,ht,y=y,baies=baies(2,4,10.668089,sx),ton=col,lambris=lambris)
        for signe,j in ((-1,3),(1,1)):
            mur(d,signe*B,(F+R)/2,R-F,ht,y=y,a=signe*pi/2,baies=baies(j,2,8.880552,sz),ton=col,lambris=lambris)
    sol(d,-B,B,F,R,mat=GRÈS,teintes=("a58261","b18f6d","92755b","bf9a77"),module=(.81,.49),joindre=.009)
    adresse=SimpleNamespace(emprise=(B,F,R), front=SimpleNamespace(rez=H), etage=ETAGE, nom=d.plan["nom"])
    galerie(d,adresse,(-3.16,3.16,-6.69,1.46),teinte=CHENE,lames=("875637","a47145","94603b","b48050"))
    # Les cadrages automatiques sont plus près des murs que les stations de marche.
    # Reprendre les pieds des stations validées, à hauteur des yeux, mêmes cibles.
    d.plan["vues"]["montee"][0] = -3.16 - .936
    d.plan["vues"]["descente"][0] = 3.16 + .966
    # Mobilier unique de la cordonnerie; surfaces de mobilier et rangements solides.
    d.serie("EtabliCuir",(-3.38,0,-3.55),-pi/2,meuble_etabli,2.38,.98)
    d.bloc((-3.38,.44,-3.55),(.98,.88,2.38))
    d.repere("Établi de coupe",-2.15,-3.55)
    d.serie("RayonsBottes",(4.02,0,-3.22),pi/2,rayonnage)
    d.bloc((4.02,1.26,-3.22),(.58,2.52,2.72))
    d.repere("Bottes et souliers",2.84,-3.22)
    d.serie("PanneauPatrons",(1.27,1.52,-5.88),0,panneau_patrons)
    d.serie("BancEssai",(2.83,0,-1.05),0,banc)
    d.bloc((2.83,.32,-1.05),(1.42,.64,.49))
    d.repere("Essayage",2.72,-2.10)
    d.serie("CoffreTannins",(-3.63,0,-1.04),0,coffre)
    d.bloc((-3.63,.365,-1.04),(1.02,.73,.60))
    for j in range(3):
        d.serie("PeauSuspendue",(-4.59,1.23,-4.76+.74*j),-pi/2,peau)
    tapis(d.lot("TapisAtelier"),.32,0,-3.42,2.06,2.95,ROUGE)
    # Petite pièce de vie et réserve : l'étage a sa propre coupe et son propre décor.
    d.serie("LitCordonnier",(-3.55,H,-2.08),0,lit)
    d.bloc((-3.55,H+.54,-2.08),(1.47,1.08,2.16))
    d.serie("CoffreReserve",(-3.48,H,-4.32),-pi/2,coffre)
    d.bloc((-3.48,H+.365,-4.32),(.60,.73,1.02))
    d.serie("TableFinition",(3.53,H,-3.45),pi/2,meuble_finition,2.38,.98)
    d.bloc((3.53,H+.44,-3.45),(.98,.88,2.38))
    d.serie("TabletteFinition",(4.52,H+1.14,-4.145),pi/2,tablette_finition)
    d.serie("BancHaut",(2.83,H,-1.1),0,banc)
    d.bloc((2.83,H+.32,-1.1),(1.42,.64,.49))
    tapis(d.lot("TapisLogis"),-.85,H,-3.0,1.71,2.65,VERT)
    d.repere("Chambre",-2.17,-2.07,H)
    d.repere("Réserve de cuir",-2.15,-4.35,H)
    d.repere("Finition",2.12,-3.45,H)
    for y,col in ((0,"ffd4a2"),(H,"ffe9c3")):
        ceiling=H-.29 if y==0 else H+ETAGE-.2
        for x,z in ((-1.6,-2.62),(1.78,-4.40)):
            suspension(d,x,z,ceiling-.55,ceiling,taille=.40 if y==0 else .36,teinte=col,niveau=(1.68 if x<0 else 1.32) if y==0 else (1.02 if x<0 else 1.58),rayon=4.5 if y==0 else 4.1)
    # Les vues sont aux yeux d'un marcheur, jamais dans les meubles ou la trémie.
    d.vue("entree",(0,1.67,-1.24),(0.8,1.06,-4.35),66)
    d.vue("coupe",(-1.5,1.67,-3.27),(-3.35,.95,-3.55),59)
    d.vue("essayage",(1.7,1.67,-2.26),(3.8,1.45,-3.29),57)
    d.vue("atelier_haut",(.35,H+1.67,-2.97),(3.55,H+.95,-3.45),58,1)
    d.vue("chambre",(0,H+1.67,-2.9),(-3.55,H+.8,-2.08),61,1)
    d.vue("contrechamp",(0,1.67,-5.24),(-1.32,1.14,-1.62),69)
    d.plan["parcours"]=[[0,-3.25],[-2.15,-3.55],[2.65,-3.25],[0,-5.24],[-4.12,-5.24],[-4.12,-6.69],[-3.16,-6.69],[3.16,-6.69,H],[4.12,-6.69,H],[4.12,-5.18,H],[1.6,-5.20,H],[-2.15,-4.35,H],[-2.12,-2.14,H],[1.6,-5.20,H],[4.12,-5.18,H],[4.12,-6.69,H],[3.16,-6.69,H],[-3.16,-6.69],[-4.12,-6.69],[-4.12,-5.24],[0,-5.24],[0,-1.20]]
    return d

def main():
    sortie=Path(sys.argv[sys.argv.index("--")+1])
    mats=preparer()
    piece=construire()
    # La validation d'origine réserve 1000..1099. Le registre additif reçoit 100003 ;
    # garder toutes les autres vérifications même sur une ancienne base moteur.
    ident=piece.plan["id"]
    try:
        piece.plan["id"]=1099
        piece.verifier()
    finally:
        piece.plan["id"]=ident
    from tremies import verifier as degagement
    objets=[o.finir(mats) for o in piece.lots.values()]
    exemplaires(objets,piece.plan)
    print("Sondes de volée",degagement(piece.plan["volees"]),flush=True)
    SCENES[SCENE]="interieurs_001"
    livrer(SCENE,"interieurs_001",{CLE:objets},(0,4.2,3.8),8.1,masques=("Appuis",))
    verifier_surfaces(sortie/"jeu/art/interieurs_001"/(CLE+".glb"))
    fragment=sortie/"jeu/monde/interieurs_001_additions"/(CLE+".json")
    fragment.parent.mkdir(parents=True,exist_ok=True)
    fragment.write_text(json.dumps(piece.plan,ensure_ascii=False,allow_nan=False,indent=2)+"\n","utf-8",newline="\n")
    print(CLE, len(objets), "maillages", sum(len(o.faces) for o in piece.lots.values()),"faces",flush=True)

if __name__=="__main__":
    main()
