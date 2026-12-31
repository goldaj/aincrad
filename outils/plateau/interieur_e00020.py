"""E00020 : maison de broderie inventée, aucune source canonique.
Blender --background --factory-startup --threads 1 --python-exit-code 1 --python interieur_e00020.py -- RACINE
"""
from math import cos,sin,pi,tau
from pathlib import Path
import json,sys,bpy
ICI=Path(__file__).resolve().parent
sys.path.insert(0,str(ICI))
from interieurs_001_blender import Interieur, cercle, cadre, losange, exemplaires
from ensembles_blender import preparer,livrer,SCENES,exporter
from charpente_logis import sol,mur,huis,Baie,poutres,escalier,garde,suspension,place
from profils import tour
from surfaces import verifier_surfaces
from maillage import BOIS,GRÈS,FER,LAITON,ÉTOFFE,PLEIN,ÉMAIL,melange
from mobilier_variantes import Meuble,Palette,placer,signature_structure,structure
CLE="e00020"; SCENE="BroderieE00020"
L,D=12.248888595,12.376275876
H0,H=3.716962704,3.219090507; H2=H0+H
SEUIL=(2744.800236359,1192.481504517)
DEHORS=(.269928291,-.962880428); DOOR_W,DOOR_H=1.663611071,2.838182048
X=L/2-.18; ZF=-.125; ZR=-D+.18
PRUNE="793f55"; ROUGE="a95360"; INDIGO="4e526c"; LIN="e4ceaa"; OR="cca466"; PAILLE="b89263"; BOIS_D="694b37"; OLIVE="82896b"
TEINTES=("a14d65","ba8461","d1b782","566975","76875e","684862")
PUSH=Palette("956f53","bd966d","593e43","bc985d","9c636e","e3d3b0")
PRIVE=Palette("574c48","b39c87","493840","b39870","746b8a","d3bdab")
PAV=("b6a08b","b3a090","a99580","cab69d")
LAME=("bc9b71","bb9e7d","b39067","c5a783")

def profil(m,coupe,ton,mat=ÉTOFFE,n=24):
    tour(m,(0,0,0),coupe,ton,mat,n,boucher=True,nuance=.045)

def broder(m,x,y,z,ray,mode=0):
    """Rosace florale par brins de fil originaux, relief de couture."""
    cercle(m,(x,y,z),(1,0,0),(0,1,0),ray,.009,OR,ÉTOFFE,36)
    n=5+mode%4
    for i in range(n):
        a=tau*i/n
        pts=[]
        for j in range(13):
            t=tau*j/12
            rr=ray*(.38+.28*(1-cos(t)))
            aa=a+.23*sin(t)
            pts.append((x+rr*cos(aa),y+rr*sin(aa),z+.009))
        m.courbe(pts,.0075,TEINTES[(i+mode)%6],ÉTOFFE,6)
    m.boule((x,y,z+.016),(.04,.04,.018),OR,LAITON,10,5)

def cadre_brode(m,mode):
    """Métier à broder rectangulaire sur pieds à angle, étoffe tendue et fil."""
    for x in (-.81,.81):
        m.taille_douce((x,.065,0),(.30,.13,.86),BOIS_D,BOIS,coupe=.035)
        m.poutre((x,.12,-.26),(x,1.14,.18),.13,PAILLE,BOIS)
        m.poutre((x,.12,.25),(x,.91,-.21),.09,BOIS_D,BOIS)
    m.fut((-.91,.54,0),(.91,.54,0),.056,.056,BOIS_D,BOIS,10)
    with m.repere(0,1.19,0):
        m.taille_douce((0,.03,0),(1.85,.10,.91),PAILLE,BOIS,coupe=.05)
        m.taille_douce((0,.091,0),(1.59,.055,.70),LIN,ÉTOFFE,coupe=.023)
        # Motifs à plat orientés dans le plan horizontal, en léger relief.
        # Chaque losange cousu comporte un petit point distinct.
        for j in range(3):
            for i in range(5):
                x=(i-2)*.265;z=(j-1)*.205
                a=.080+.006*((i+j)%3);b=.057
                m.courbe([(x-a,.125,z),(x,.125,z+b),(x+a,.125,z),(x,.125,z-b),(x-a,.125,z)],.009,TEINTES[(i+2*j+mode)%6],ÉTOFFE,6)
                m.boule((x,.131,z),(.028,.011,.028),OR,ÉTOFFE,8,4)
        for x in (-.91,.91):
            m.fut((x,.045,-.48),(x,.045,.48),.032,.032,BOIS_D,BOIS,10)

def bobine(m,mode,ton):
    r=.12 if mode%2==0 else .094
    h=.23 if mode%3 else .31
    profil(m,[(0,r*1.25),(.045,r*1.25),(.050,r*.60),(h-.045,r*.60),(h-.04,r*1.25),(h,r*1.25)],PAILLE,BOIS,16)
    profil(m,[(.052,r),(.07,r*1.02),(h-.066,r*1.02),(h-.05,r)],ton,ÉTOFFE,18)
    for j in range(7):
        m.couronne(0,.067+j*(h-.142)/7,0,r*1.025,.008,melange(ton,1.10),ÉTOFFE,18)

def presentoir_fil(m):
    m.taille_douce((0,1.24,-.27),(2.65,2.48,.13),PAILLE,BOIS,coupe=.055)
    for x in (-1.25,1.25):
        m.taille_douce((x,1.24,0),(.18,2.48,.65),BOIS_D,BOIS,coupe=.035)
    for j,y in enumerate((.18,.74,1.30,1.86,2.39)):
        m.taille_douce((0,y,0),(2.52,.083,.69),PAILLE,BOIS,coupe=.024)
        if j==4:continue
        for i in range(7):
            with m.repere((i-3)*.33,y+.045,.03):
                bobine(m,i+j,TEINTES[(i+2*j)%6])
    m.taille_douce((0,2.48,.02),(2.74,.11,.73),BOIS_D,BOIS,coupe=.028)

def manche(m,x,ton):
    """Mannequin demi-torse, vêtement de création non canonique."""
    # Mannequin porteur de drapé, silhouette de robe ou mantelet différente.
    m.poutre((x,0,0),(x,1.70,0),.11,BOIS_D,BOIS)
    for a in range(3):
        q=a*tau/3
        m.poutre((x,.09,0),(x+.32*cos(q),.09,.32*sin(q)),.10,BOIS_D,BOIS)
    with m.repere(x,0,0):
        profil(m,[(.24,.43),(.35,.47),(.74,.37),(1.15,.22),(1.45,.31),(1.65,.29),(1.74,.12)],ton,ÉTOFFE,24)
        profil(m,[(1.74,.12),(1.86,.11),(1.91,.07)],PAILLE,BOIS,16)
        m.couronne(0,.90,0,.29,.032,OR,ÉTOFFE,24)
        for i in range(8):
            a=tau*i/8
            m.courbe([(.43*cos(a),.30,.43*sin(a)),(.35*cos(a),.74,.35*sin(a)),(.245*cos(a),1.08,.245*sin(a))],.012,melange(ton,.72),ÉTOFFE,6)
        for y in (.31,.40):
            m.couronne(0,y,0,.452,.012,OR,ÉTOFFE,24)
        for s in (-1,1):
            m.poutre((s*.25,1.57,0),(s*.39,1.34,.04),.19,ton,ÉTOFFE)

def échantillons(m,mode=0):
    m.taille_douce((0,0,-.045),(2.10,1.28,.13),BOIS_D,BOIS,coupe=.043)
    for j in range(2):
        for i in range(3):
            x=(i-1)*.64;y=(j-.5)*.57
            m.taille_douce((x,y,.04),(.56,.49,.075),TEINTES[(j*3+i+mode)%6],ÉTOFFE,coupe=.014)
            broder(m,x,y,.088,.185,(i+2*j+mode)%6)

def bolt(m,mode,ton):
    """Rouleau textile avec âme apparente, lisière et extrémité spiralée."""
    w=1.15+(mode%3)*.14; r=.17+.037*(mode%3)
    m.fut((-w*.5,0,0),(w*.5,0,0),r,r,ton,ÉTOFFE,24)
    m.fut((w*.49,0,0),(w*.53,0,0),r*.48,r*.48,PAILLE,BOIS,16)
    for s in (-1,1):
        m.courbe([(s*w*.49,r*cos(tau*j/28),r*sin(tau*j/28)) for j in range(29)],.011,OR,ÉTOFFE,6)
    pts=[]
    for j in range(65):
        a=tau*j/32; rr=r*(.19+.78*j/64)
        pts.append((w*.505,rr*cos(a),rr*sin(a)))
    m.courbe(pts,.0085,melange(ton,.76),ÉTOFFE,6)

def établi(d,x,z,y,graine):
    s=Meuble("table","etabli",2.50,.95,.94,graine,PUSH)
    placer(d,s,x,z,y)
    a=d.lot("OutilsBroderie","Métier")
    with a.repere(x,y+.94,z):
        for i in range(3):
            with a.repere(-.78+i*.37,.02,-.20):
                bobine(a,i,TEINTES[(i+graine)%6])
        with a.repere(.58,.185+.037*(graine%3),-.04,.18):
            bolt(a,graine,TEINTES[graine%6])
        # Petit coussin à aiguilles stylisées, matière textile.
        a.boule((-.32,.084,.25),(.115,.080,.105),PRUNE,ÉTOFFE,14,7)
        for i in range(4):
            q=-.37+i*.03
            a.fut((q,.12,.25),(q+.025,.22,.26),.005,.005,"8a8580",FER,6)
    return s

def construit():
    d=Interieur(100020,"Maison de la rosace de fil","Porte de la broderie",SEUIL,DEHORS,ambiance="boutique",recul=2.40)
    d.plan.update(court="Broderie",superpose=True,largeur_entree=.82,largeur_sortie=.82,portee=3.5,accueil=1.71,regard=-.02,
        eclairage={"fond":"baa4ab","ambiant":"e6d8d0","energie":.31,"brume":"b3a0a9","densite":.0024,"lueur":.35},
        axe=[[0,0],[0,-1.71],[0,-4.2],[-4.8,-5.65],[-4.8,-8.2]],
        parcours=[[0,-3.3,0],[-4.80,-5.65,0],[-4.80,-8.2,0],[-3.90,-8.2,0],[2.80,-8.2,H0],
          [3.70,-8.2,H0],[4.70,-6.20,H0],[3.70,-5.63,H0],[0,-5.63,H0],[-3.30,-5.63,H0],[0,-5.63,H0],[4.70,-5.63,H0],[4.70,-3.70,H0],[3.80,-3.70,H0],[-2.60,-3.70,H2],[-3.52,-3.70,H2],
          [-4.25,-5.50,H2],[-3.80,-8.1,H2],[1.60,-8.1,H2],[1.6,-5.45,H2],[-4.25,-5.5,H2],[-3.52,-3.7,H2],[-2.60,-3.70,H2],[3.8,-3.7,H0],[4.70,-3.70,H0],[4.7,-6.2,H0],[3.70,-8.2,H0],[2.8,-8.2,H0],[-3.9,-8.2,0],[-4.8,-8.2,0],[-4.8,-5.65,0],[0,-3.3,0],[0,-1.42,0]])
    # Slabs extend behind the interior side wall face (25 mm overlap).
    # Original facade, openings, furniture and circulation remain unchanged.
    f=X-.095;r=ZR+.12;mid=(ZR+ZF)/2;dep=ZF-ZR
    sol(d,-f,f,r,.025,teintes=PAV,mat=GRÈS,module=(.63,.69),joindre=.008)
    for niveau,y,h in [(0,0,H0-.16),(1,H0,H-.15),(2,H2,H-.12)]:
        baies=[Baie(-3.45,1.48,1.5,1.56,"jour","BrodeF"+str(niveau)+"A",PRUNE),Baie(3.45,1.48,1.50,1.56,"jour","BrodeF"+str(niveau)+"B",PRUNE)]
        if not niveau:baies.insert(1,huis(0,DOOR_W,DOOR_H,ferme=True,couleur=PRUNE))
        else:baies.insert(1,Baie(0,1.40,1.46,1.52,"jour","BrodeF"+str(niveau)+"C",PRUNE))
        mur(d,0,ZF,2*X,h,y=y,a=pi,ep=.24,baies=baies,ton=("e4d3bb","e1cebb","dfd2c7")[niveau],bois=PRUNE,lambris=.86)
        mur(d,0,ZR,2*X,h,y=y,ep=.24,ton=("d5c6b5","d9cbb8","d0c3c4")[niveau],bois=BOIS_D,lambris=.72)
        for s in (-1,1):
            mur(d,s*X,mid,dep,h,y=y,a=s*pi/2,ep=.24,ton=("ddcaba","e0d0bc","ddd1d2")[niveau],bois=PRUNE,lambris=.79)
    hx0,hx1,hz0,hz1=-4.55,2.8,-9.45,-6.95
    for x0,x1,z0,z1 in [(-f,f,r,hz0),(-f,f,hz1,.025),(-f,hx0,hz0,hz1),(hx1,f,hz0,hz1)]:
        sol(d,x0,x1,z0,z1,y=H0,teintes=LAME,mat=BOIS,module=(1.87,.18),joindre=.004)
        poutres(d,x0,x1,z0,z1,H0-.26,ton=BOIS_D,portee=1.64,aisseliers=False)
    escalier(d,-3.90,hx1,-8.2,1.63,H0,n=22,ouvert=False,retour=None,couleur=PRUNE)
    g=d.lot("GardeRosaceFil","Charpente")
    for z in (hz0+.09,hz1-.09):
        with g.repere((hx0+hx1)/2,H0,z):garde(g,hx1-hx0,barre=PAILLE)
        d.bloc(((hx0+hx1)/2,H0+.53,z),(hx1-hx0,1.06,.12),plan=False)
    with g.repere(hx0,H0,(hz0+hz1)/2,pi/2):garde(g,hz1-hz0,barre=PAILLE)
    d.bloc((hx0,H0+.53,(hz0+hz1)/2),(.12,1.06,hz1-hz0),plan=False)
    fx0,fx1,fz0,fz1=-2.6,4.38,-4.93,-2.47
    for x0,x1,z0,z1 in [(-f,f,r,fz0),(-f,f,fz1,.025),(-f,fx0,fz0,fz1),(fx1,f,fz0,fz1)]:
        sol(d,x0,x1,z0,z1,y=H2,teintes=("bda797","ad927c","c2ad99","b69c91"),mat=BOIS,module=(2.18,.165),joindre=.004)
        poutres(d,x0,x1,z0,z1,H2-.26,ton=BOIS_D,portee=1.64,aisseliers=False)
    escalier(d,3.8,fx0,-3.70,1.65,H2,bas=H0,n=19,ouvert=False,retour=None,couleur=PRUNE)
    for z in (fz0+.09,fz1-.09):
        with g.repere((fx0+fx1)/2,H2,z):garde(g,fx1-fx0,barre=PRUNE)
        d.bloc(((fx0+fx1)/2,H2+.53,z),(fx1-fx0,1.06,.12),plan=False)
    with g.repere(fx1,H2,(fz0+fz1)/2,pi/2):garde(g,fz1-fz0,barre=PRUNE)
    d.bloc((fx1,H2+.53,(fz0+fz1)/2),(.12,1.06,fz1-fz0),plan=False)
    poutres(d,-f,f,r,ZF-.13,H2+H-.19,ton=BOIS_D,portee=1.71,aisseliers=True)

    # Boutique au rez : mannequins et cadres à broder originaux.
    a=d.lot("MannequinsDeRosace","Vente")
    for x,z,ton in [(-3.30,-2.15,PRUNE),(-4.65,-2.40,OLIVE),(3.10,-2.30,INDIGO),(4.55,-2.13,ROUGE)]:
        with place(d,a,x,z,0,1.05,1.05,1.93):manche(a,0,ton)
    b=d.lot("FilsEtEchantillons","Vente")
    with place(d,b,5.25,-5.25,0,2.76,.75,2.55,pi/2):presentoir_fil(b)
    with place(d,b,4.05,-10.78,0,2.76,.75,2.55,0):presentoir_fil(b)
    with place(d,b,-2.75,-10.75,0,2.75,1.02,1.38):cadre_brode(b,1)
    # Variantes issues de l'outil commun, volumes de série et appuis natifs.
    placs=[]
    def meuble(s,x,z,y,angle=0.):
        placs.append(signature_structure(s));return placer(d,s,x,z,y,angle)
    meuble(Meuble("rangement","commode",2.35,.72,1.18,20020,PUSH),-5.22,-9.80,0,-pi/2)
    meuble(Meuble("banc","coffre_siege",2.10,.59,.56,20021,PUSH),3.12,-6.57,0)
    meuble(Meuble("table","pied_central",1.55,1.24,.88,20022,PUSH),2.72,-4.13,0)
    with b.repere(2.72,.88,-4.13):
        for i in range(2):
            with b.repere(0,.185+.037*(i%3),(-.5+i)*.47):bolt(b,i,TEINTES[i])

    # Atelier haut : métiers, bobines et petites pièces originales.
    c=d.lot("CadresABroder","Métier")
    with place(d,c,-3.40,-1.38,H0,1.95,1.0,1.38):cadre_brode(c,2)
    with place(d,c,-4.80,-5.32,H0,1.95,1.0,1.38,-pi/2):cadre_brode(c,3)
    établi(d,.82,-1.28,H0,20023)
    établi(d,3.25,-10.66,H0,20024)
    with place(d,c,-4.12,-10.69,H0,2.76,.75,2.55):presentoir_fil(c)
    étagere_spec=Meuble("rangement","etagere",2.27,.64,2.45,20025,PUSH)
    meuble(étagere_spec,5.24,-10.56,H0,pi/2)
    q=structure(étagere_spec)
    ep=max(.026,min(.105,min(étagere_spec.largeur,étagere_spec.profondeur)*q["section"]))
    # Chaque bobine repose sur une tablette réelle du modèle paramétrique,
    # par deux groupes latéraux écartés du séparateur et des montants.
    with c.repere(5.24,H0,-10.56,pi/2):
        for i in range(min(3,q["n"]-1)):
            y=.10+(étagere_spec.hauteur-.10-ep)*i/(q["n"]-1)+ep+.003
            for side in (-1,1):
                with c.repere(side*.81,y,.05):bobine(c,i,TEINTES[(i+2+side)%6])
    meuble(Meuble("banc","dossier",1.70,.57,1.07,20026,PUSH),-4.91,-8.29,H0,-pi/2)
    # étage privé, lit et coffre indépendants de la décoration métier.
    meuble(Meuble("lit","alcove",1.5,2.10,1.45,20027,PRIVE),-3.85,-1.40,H2,pi/2)
    meuble(Meuble("rangement","coffre",1.55,.80,.72,20028,PRIVE),-4.83,-7.75,H2,-pi/2)
    meuble(Meuble("table","treteaux",1.75,.95,.89,20029,PRIVE),3.50,-6.55,H2)
    meuble(Meuble("banc","treteaux_banc",1.45,.52,.48,20030,PRIVE),3.50,-5.63,H2)
    meuble(Meuble("lit","montants",1.42,2.08,1.35,20031,PRIVE),4.45,-10.28,H2)
    meuble(Meuble("rangement","commode",1.75,.67,1.19,20032,PRIVE),-.96,-11.33,H2)
    # Grand panneau mural et tapis en tesselles textiles, sans image externe.
    t=d.lot("RosacesEtTissus","Ornements")
    for y,x,z,ang,mode in [(0,0,-11.92,0,0),(H0,X-.12-.11,-6.10,pi/2,2),(H0,0,-11.92,0,4),(H2,2.52,-11.92,0,3)]:
        with t.repere(x,y+1.73,z,ang):échantillons(t,mode)
    for j in range(16):
        for s in (-1,1):
            with t.repere(s*.70,.013,-1.3-j*.17,s*pi/4):
                t.bloc((0,0,0),(.12,.020,.20),PRUNE if j%2 else ROUGE,GRÈS)
    for y,h,locs in [(0,H0,[(-3.9,-2.3),(3.8,-2.3),(-4.0,-5.6),(3.7,-5.6),(-3.1,-10.2),(3.6,-10.5)]),
       (H0,H,[(-3.5,-1.4),(1.5,-1.4),(-4.4,-5.5),(2.5,-5.5),(-2.10,-10.5),(3.4,-10.5)]),
       (H2,H,[(-3.4,-1.5),(3.9,-1.5),(-4.2,-6.2),(3.5,-6.2),(-2.2,-10.5),(3.8,-10.5)])]:
        for x,z in locs:
            cap=y+h-.24
            # Four exposed upper caps need 54 mm extension to engage roof by 5 mm.
            # Both caps already mounted to beams remain at their original height.
            if y==H2 and (x,z) in ((-3.4,-1.5),(3.9,-1.5),(-2.2,-10.5),(3.8,-10.5)):
                cap=y+h-.186
            suspension(d,x,z,y+h-.70,cap,taille=.36,teinte="fbe4c6" if y<H2 else "efcfd8",niveau=2.43,rayon=5.5,mouvement=.17)
    for y in (0,H0,H2):
        for x in (-3.45,3.45):d.lumiere((x,y+2.10,-.62),"e9dbca",4.0,.90)
    stations=[("Seuil",0,-1.71,0),("Mannequins",-3.30,-3.28,0),("Fils",4.1,-5.25,0),("Point de vente",2.10,-3.05,0),
       ("Volée basse",-4.80,-8.2,0),("Palier bas",3.70,-8.2,H0),("Cadres",-3.30,-5.63,H0),
       ("Etabli",.82,-2.22,H0),("Reserve",3.20,-9.60,H0),("Volée haute",4.70,-3.70,H0),
       ("Palier haut",-3.52,-3.70,H2),("Lit",-3.85,-2.66,H2),("Coffre",-3.8,-8.1,H2),("Table",2.11,-6.55,H2),("Second lit",3.05,-10.28,H2)]
    for nom,x,z,y in stations:d.repere(nom,x,z,y)
    d.plan["orientation_accueil"]=-1.30
    for n,p,q,fov in [
        ("arrivee",(0,1.67,-1.71),(3.8542,1.25,-2.7800),66),
        ("mannequins",(-3.30,1.67,-3.28),(-3.7,1.3,-2.15),64),
        ("fils",(4.10,1.67,-5.25),(5.25,1.35,-5.25),62),
        ("point_vente",(2.10,1.67,-3.05),(2.72,1.12,-4.13),64),
        ("escalier1",(-4.80,1.67,-8.2),(-.5,2.1,-8.2),62),
        ("palier1",(3.70,H0+1.67,-8.2),(3.25,H0+1.12,-10.66),65),
        ("cadres",(-3.30,H0+1.67,-5.63),(-4.8,H0+1.2,-5.32),59),
        ("etabli",(.82,H0+1.67,-2.22),(.82,H0+1.10,-1.28),59),
        ("reserve",(3.20,H0+1.67,-9.60),(3.25,H0+1.1,-10.66),63),
        ("escalier2",(4.70,H0+1.67,-3.70),(-.8,H0+2.1,-3.70),60),
        ("palier2",(-3.52,H2+1.67,-3.70),(-3.85,H2+.95,-1.40),65),
        ("lit",(-3.85,H2+1.67,-2.66),(-3.85,H2+.85,-1.40),62),
        ("coffre",(-3.8,H2+1.67,-8.1),(-4.83,H2+.62,-7.75),59),
        ("table",(2.11,H2+1.67,-6.55),(3.50,H2+.88,-6.55),64),
        ("second_lit",(3.05,H2+1.67,-10.28),(4.45,H2+.75,-10.28),60)]:
        d.vue(n,p,q,fov)
    assert len(placs)==len(set(placs))
    print("MOBILIER_SIGNATURES",len(placs))
    return d

def verifier(d):
    p=d.plan
    assert p["id"]==100020 and len(p["volees"])==2 and len(p["vues"])==15
    assert abs(sum(v*v for v in p["dehors"])-1)<1e-4
    for nom,lot in d.lots.items():assert lot.faces and len(lot.uv2)==len(lot.sommets),nom
    assert max(x+w/2 for x,z,w,dep,y in p["pieces"]) <= L/2
    assert min(z-dep/2 for x,z,w,dep,y in p["pieces"]) >= -D
    assert max(y for x,z,w,dep,y in p["pieces"])==H2

def main():
    sortie=Path(sys.argv[sys.argv.index("--")+1])
    SCENES[SCENE]="interieurs_001"
    if "--reexport" in sys.argv[sys.argv.index("--")+2:]:
        bpy.ops.wm.open_mainfile(filepath=str((sortie/"sources/plateau"/f"{SCENE}.blend").resolve()),load_ui=False,use_scripts=False)
        exporter(sortie)
        verifier_surfaces(sortie/"jeu/art/interieurs_001"/f"{CLE}.glb")
        return
    mats=preparer();d=construit();verifier(d)
    objets=[o.finir(mats) for o in d.lots.values()]
    exemplaires(objets,d.plan)
    from tremies import verifier as degagement
    print(CLE,degagement(d.plan["volees"]),"sondes sur volée")
    livrer(SCENE,"interieurs_001",{CLE:objets},(0,D/2,4.2),20,masques=("Appuis",))
    verifier_surfaces(sortie/"jeu/art/interieurs_001"/f"{CLE}.glb")
    fichier=sortie/"jeu/monde/interieurs_001_additions"/f"{CLE}.json"
    fichier.parent.mkdir(parents=True,exist_ok=True)
    fichier.write_text(json.dumps(d.plan,ensure_ascii=False,allow_nan=False,sort_keys=True,separators=(",",":"))+"\n",encoding="utf-8")
    print(CLE,len(objets),"lots",sum(len(l.faces) for l in d.lots.values()),"faces",flush=True)
if __name__=="__main__":main()
