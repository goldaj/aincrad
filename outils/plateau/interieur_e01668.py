"""E01668 — Douceurs du Long Chemin, création originale non canonique.
Blender --background --factory-startup --threads 1 --python-exit-code 1 --python interieur_e01668.py -- RACINE
"""
from math import cos,sin,pi,tau,exp,sqrt
from pathlib import Path
import json,sys,bpy
ICI=Path(__file__).resolve().parent
sys.path.insert(0,str(ICI))
from interieurs_001_blender import Interieur, cercle, cadre, losange, exemplaires
from ensembles_blender import preparer,livrer,SCENES,exporter
from charpente_logis import sol,mur,huis,Baie,poutres,escalier,garde,lanterne
from profils import tour
from surfaces import verifier_surfaces
from maillage import BOIS,GRÈS,FER,LAITON,ÉTOFFE,PLEIN,ÉMAIL,TERRE,CUIVRE,PATE,FRUIT,FEU,melange
from mobilier_variantes import Meuble,Palette,placer
CLE='e01668'; SCENE='DouceursE01668'
L,D=16.445866494,12.005517524
H0,H=3.856608166,3.207823321;H2=H0+H
SEUIL=(1954.997192078,1680.691901245);DEHORS=(.514289868,-.857616425)
DOOR_W,DOOR_H=1.836323314,2.752951911
X=L/2-.20;ZF=-.125; ZR=-D+.18
DETAIL='--baseline' not in sys.argv
ARD='566779';BLEU='8295a1';VIN='864759';BRUN='594633';MIEL='ab8056';CREME='e7d5b9';LIN='c4ad95';CERISE='9d4f42';PRUNE='6f465b';POMME='c89954';NOIX='75523c';FER_D='3b3e40';OR='bc955d';CUIV='a96d4d';SAUGE='86917d';FARINE='d9caac';ECORCE='ae7245'
PAV=('b7bab9','acb7bd','d5d0c0','aab0ad');PLANCHES=('ab957f','bba38a','c5ad8f','a6927d');PALETTE=Palette(BRUN,MIEL,VIN,OR,ARD,CREME)
LOGIS=Palette('644e47','b68968','94788b','d7ad77','819196','e1cbbd')


def norme(u,v):
    w=(u[1]*v[2]-u[2]*v[1],u[2]*v[0]-u[0]*v[2],u[0]*v[1]-u[1]*v[0]);l=sqrt(sum(i*i for i in w))
    return tuple(i/max(l,1e-12) for i in w)


def ondulation(m,prof,ripple,teinte,mat,n=48,ondes=10,boucher=True,nuance=.04):
    """Section d'un moule/gâteau : crénelages réels et continuité des normales."""
    def p(k,j):
        y,r=prof[k];a=tau*j/n;rr=r*(1+ripple*cos(ondes*a));return(rr*sin(a),y,rr*cos(a))
    def no(k,j):
        a,b=p(k,j-1),p(k,j+1);c,d=p(max(k-1,0),j),p(min(k+1,len(prof)-1),j)
        return norme(tuple(b[i]-a[i] for i in range(3)),tuple(d[i]-c[i] for i in range(3)))
    if boucher:m.face([p(0,j) for j in reversed(range(n))],teinte,mat)
    for i in range(len(prof)-1):
        for k in range(n):
            c=melange(teinte,1+nuance*cos(tau*k/n*ondes)+.025*sin(tau*k/n*3))
            m.face([p(i,k),p(i,k+1),p(i+1,k+1),p(i+1,k)],c,mat,normales=[no(i,k),no(i,k+1),no(i+1,k+1),no(i+1,k)])
    if boucher:m.face([p(len(prof)-1,j) for j in range(n)],teinte,mat)


def douce(m,mode):
    """Four visibly different original travel sweets, with food surface not plain blocks."""
    if mode==0:
        # Tart shell with fluted vertical edge and shallow interior, fruit filling recessed into rim.
        ondulation(m,[(.008,.105),(.022,.122),(.058,.136),(.078,.132),(.081,.108),(.054,.103),(.034,.083),(.034,.008)],.105,'ba8148',PATE,48 if DETAIL else 24,12,True,.06)
        tour(m,(0,.035,0),[(0,.079),(.015,.102),(.035,.104),(.039,.091)],CERISE,FRUIT,28,boucher=True,nuance=.03)
        if DETAIL:
            for i in range(11):
                a=i*2.399963;r=.077*sqrt((i+.5)/11);m.boule((r*cos(a),.078+.003*sin(i),r*sin(a)),(.012,.008,.010),'c48156' if i%3==0 else PRUNE,FRUIT,10,6)
            for i in range(12):
                a=tau*i/12;r=.125;m.boule((r*sin(a),.075,r*cos(a)),(.008,.003,.008),'d3a56d',PATE,8,4)
    elif mode==1:
        # Honey dome with raised seam and toasted grains, round soft crown.
        tour(m,(0,0,0),[(0,.092),(.01,.119),(.04,.137),(.074,.130),(.112,.101),(.128,.067),(.135,.021)],'b57135',PATE,32,boucher=True,nuance=.06)
        if DETAIL:
            for i in range(15):
                a=2.399963*i;r=.097*sqrt((i+.5)/15);yy=.135-.027*(r/.10)**2
                m.boule((r*cos(a),yy,r*sin(a)),(.011,.005,.006),'deba77',PATE,8,4)
            for a in (0,pi/2,pi,3*pi/2):
                m.courbe([(.025*sin(a),.135,.025*cos(a)),(.061*sin(a+.05),.128,.061*cos(a+.05)),(.089*sin(a+.08),.112,.089*cos(a+.08))],.003,'8f542b',PATE,6)
    elif mode==2:
        # Star flower shortbread with a stamped center, wings and crimped profile.
        ondulation(m,[(.003,.083),(.01,.102),(.036,.104),(.041,.094),(.045,.037)],.22,'cc9b63',PATE,40 if DETAIL else 20,5,True,.07)
        tour(m,(0,.043,0),[(0,.025),(.007,.027),(.013,.015)],'a55c4a',FRUIT,16,boucher=True)
        if DETAIL:
            for i in range(5):
                a=tau*i/5;m.courbe([(.034*sin(a),.046,.034*cos(a)),(.067*sin(a),.044,.067*cos(a)),(.09*sin(a),.040,.09*cos(a))],.003,'a37749',PATE,6)
    else:
        # Layered fruit/nut bar, warm crust and visible layers at cut edge.
        for y,h,w,d,col in [(0.01,.018,.25,.13,'a56e43'),(.037,.045,.244,.124,PRUNE),(.068,.018,.25,.13,'c9995d')]:
            m.taille_douce((0,y,0),(w,h,d),col,PATE,coupe=.008,k=0)
        if DETAIL:
            for i in range(6):
                x=(i-2.5)*.032;y=.037+.012*cos(i*2.1);z=.062
                m.boule((x,y,z),(.011,.009,.006),'d5b171',FRUIT,9,5)
            for i in range(5):m.boule(((i-2)*.036,.079,.011*sin(i)),(.010,.004,.007),'bd8853',PATE,8,4)


def plateau(m,mode):
    # Shallow serving tray with raised edges and real rounded dovetails; pastry series rest on top.
    w,d=((.86,.50),(.72,.51),(.78,.43))[mode%3]
    m.taille_douce((0,.026,0),(w,.050,d),'9f7652',BOIS,coupe=.025,k=0)
    for e in (-1,1):
        m.taille_douce((e*(w/2-.025),.067,0),(.055,.078,d-.035),BRUN,BOIS,coupe=.018,k=1)
        m.taille_douce((0,.067,e*(d/2-.024)),(w-.04,.078,.050),MIEL,BOIS,coupe=.018,k=0)
        if DETAIL:
            for x in (-w/2+.080,w/2-.080):m.boule((x,.110,e*(d/2-.024)),(.011,.006,.011),OR,LAITON,8,4)
    if DETAIL:
        m.courbe([(-w/2+.07,.056,-d/2+.07),(w/2-.07,.056,-d/2+.07),(w/2-.07,.056,d/2-.07)],.004,NOIX,BOIS,6)


def boite_gateau(m,mode):
    # Rounded long/short pastry box, lid joint and paper tied with a soft band.
    w,d,h=(.36,.24,.14) if mode==0 else (.27,.21,.18)
    co=(MIEL,ARD)[mode%2]
    m.taille_douce((0,h*.45,0),(w,h*.90,d),co,BOIS,coupe=.025,k=0)
    m.taille_douce((0,h*.94,0),(w+.015,.035,d+.012),CREME,BOIS,coupe=.014,k=0)
    for e in (-1,1):m.poutre((e*w*.30,h*.98,-d*.50),(e*w*.30,h*.98,d*.50),.013,VIN,ÉTOFFE)
    if DETAIL:
        m.courbe([(0,h+.006,-.03),(.05,h+.034,0),(.02,h+.014,.04),(0,h+.006,0),(-.05,h+.032,0),(-.025,h+.012,-.04),(0,h+.006,-.03)],.006,VIN,ÉTOFFE,7)
        m.taille_douce((0,h+.006,.04),(.10,.012,.07),LIN,ÉTOFFE,coupe=.007)
        for i in range(3):m.boule(((i-1)*.025,h+.013,.04),(.006,.003,.007),PRUNE,ÉTOFFE,8,4)


def boite_ouverte(m,mode):
    m.taille_douce((0,.027,0),(.44,.053,.34),MIEL,BOIS,coupe=.018,k=0)
    for e in (-1,1):
        m.taille_douce((e*.204,.093,0),(.033,.13,.34),BRUN,BOIS,coupe=.010,k=1)
        m.taille_douce((0,.093,e*.153),(.41,.13,.033),ARD,BOIS,coupe=.009,k=0)
    m.taille_douce((0,.056,0),(.37,.008,.28),LIN,ÉTOFFE,coupe=.008,k=0)
    # Hinged lid rises back at an angle; closed thickness and hinges. No floating panel.
    a,b,c,d=(-.21,.154,-.168),(.21,.154,-.168),(.21,.404,-.300),(-.21,.404,-.300)
    m.face([d,c,b,a],CREME,BOIS);q=[(x,y+.016,z+.010) for x,y,z in (a,b,c,d)];m.face(q,MIEL,BOIS)
    for i in range(4):m.face([(a,b,c,d)[i],(a,b,c,d)[(i+1)%4],q[(i+1)%4],q[i]],BRUN,BOIS)
    for x in (-.14,.14):m.fut((x-.031,.155,-.169),(x+.031,.155,-.169),.012,.012,OR,LAITON,10)
    with m.repere(-.04,.060,.013):douce(m,2)


def moule(m,mode):
    # Open metal shape, rolled lip and negative cavities physically modeled; no detached rim cap.
    n=48 if DETAIL else 24
    r=.14 if mode==0 else .12;waves=10 if mode==0 else 6
    ondulation(m,[(0,r*.78),(.014,r*.90),(.067,r),(.074,r*.99),(.074,r*.91),(.057,r*.88),(.020,r*.71),(.020,.008)],.10,CUIV if mode==0 else '78848a',CUIVRE if mode==0 else FER,n,waves,True,.045)
    if DETAIL:
        a=0;m.taille_douce((0,.048,r+.035),(.11,.032,.075),BRUN,BOIS,coupe=.014,k=0)
        m.courbe([(-.04,.045,r*.91),(-.04,.061,r+.04),(.04,.061,r+.04),(.04,.045,r*.91)],.006,OR,LAITON,7)


def moule_debout(m,mode):
    # Displayed specimen has a real wooden slot-foot and a vertical negative shape, unlike flat working moulds.
    m.taille_douce((0,.026,0),(.27,.052,.23),BRUN,BOIS,coupe=.019,k=0)
    for z in (-.06,.06):m.taille_douce((0,.05,z),(.23,.045,.045),MIEL,BOIS,coupe=.012,k=0)
    n=48 if DETAIL else 30;waves=12 if mode==0 else 6;r=.147 if mode==0 else .132;yc=.181;col=CUIV if mode==0 else '78848a';mat=CUIVRE if mode==0 else FER
    prof=[(-.034,r*.81),(-.019,r*.96),(.020,r),(.031,r*.98),(.031,r*.86),(.014,r*.81),(-.010,r*.62),(-.012,.013)]
    def pt(k,j):
        z,rr=prof[k];a=tau*j/n;rad=rr*(1+.07*cos(waves*a));return(-rad*sin(a),yc+rad*cos(a),z)
    def no(k,j):
        a,b=pt(k,j-1),pt(k,j+1);c,d=pt(max(k-1,0),j),pt(min(k+1,len(prof)-1),j)
        return norme(tuple(b[i]-a[i] for i in range(3)),tuple(d[i]-c[i] for i in range(3)))
    m.face([pt(0,j) for j in reversed(range(n))],col,mat)
    for k in range(len(prof)-1):
        for j in range(n):m.face([pt(k,j),pt(k,j+1),pt(k+1,j+1),pt(k+1,j)],melange(col,1+.04*cos(j*tau/n*waves)),mat,normales=[no(k,j),no(k,j+1),no(k+1,j+1),no(k+1,j)])
    m.face([pt(len(prof)-1,j) for j in range(n)],melange(col,.82),mat)
    if DETAIL:
        for j in (3,15,27,39):
            a=tau*j/48;rr=r*.94;m.boule((-rr*sin(a),yc+rr*cos(a),.030),(.007,.007,.004),melange(col,1.12),mat,8,4)


def pot_cuivre(m,mode):
    # Volumetric open mixing bowl, flattened base, coherent rolled rim, smooth anchored handles.
    r=.27 if mode==0 else .19;h=.23 if mode==0 else .18;col=CUIV if mode==0 else '8b8b83';mat=CUIVRE if mode==0 else FER
    tour(m,(0,0,0),[(0,r*.61),(.019,r*.72),(h*.40,r*.88),(h*.86,r),(h,r*.99),(h,r*.91),(h*.82,r*.88),(h*.32,r*.70),(.029,r*.45),(.026,.015)],col,mat,36,boucher=True,nuance=.055)
    for e in (-1,1):
        m.courbe([(e*(r-.012+.060*sin(pi*k/12)),h*.74+.05*cos(pi*k/12),0.032*sin(tau*k/12)) for k in range(13)],.012,OR,LAITON,8)
    if DETAIL:
        for e in (-1,1):m.boule((e*(r*.95),h*.81,0),(.013,.018,.021),'c0a57b',LAITON,12,6)


def outil(m,mode):
    # Distinct tools of finishing, laid on a work surface; no generic repeated decor.
    if mode==0:
        m.fut((-.19,.06,0),(.19,.06,0),.059,.059,MIEL,BOIS,28)
        for e in (-1,1):
            m.fut((e*.19,.06,0),(e*.31,.06,0),.026,.018,BRUN,BOIS,14)
            m.boule((e*.32,.06,0),(.02,.022,.021),MIEL,BOIS,12,6)
    elif mode==1:
        m.fut((-.22,.026,0),(.10,.026,0),.019,.011,BRUN,BOIS,12)
        with m.repere(.15,.021,0):tour(m,(0,0,0),[(0,.05),(.027,.083),(.043,.080),(.043,.066),(.013,.025)],MIEL,BOIS,22,boucher=True)
    else:
        m.taille_douce((0,.018,0),(.46,.036,.25),MIEL,BOIS,coupe=.029,k=0)
        m.courbe([(-.16,.038,-.075),(.16,.038,-.075),(.16,.038,.075)],.003,BRUN,BOIS,6)
        if DETAIL:
            for i in range(8):m.boule(((i-3.5)*.041,.039,.037*sin(i)),(.010,.006,.006),FARINE,PATE,8,4)


def banque(m,mode):
    # Three-tier sales bureau or wrapping/chamber board; turned legs and visible joinery.
    w,d,h=((3.16,1.30,1.07) if mode==0 else (2.76,1.18,1.02))
    for e in (-1,1):
        for f in (-1,1):
            with m.repere(e*(w*.5-.17),0,f*(d*.5-.15)):
                tour(m,(0,0,0),[(0,.091),(.06,.100),(.12,.073),(.18,.061),(.40,.081),(.52,.066),(.63,.096),(.74,.084),(.84,.081)],BRUN,BOIS,20,boucher=True,nuance=.035)
            if DETAIL:m.boule((e*(w*.5-.17),.79,f*(d*.5-.08)),(.021,.021,.008),OR,BOIS,10,6)
        m.taille_douce((e*(w*.5-.17),.36,0),(.075,.12,d-.32),BRUN,BOIS,coupe=.020,k=1)
    m.taille_douce((0,.36,0),(w-.39,.12,.12),MIEL,BOIS,coupe=.018,k=0)
    for f in (-1,1):m.taille_douce((0,.79,f*(d*.5-.11)),(w-.17,.18,.12),BRUN,BOIS,coupe=.021,k=0)
    m.taille_douce((0,.93,0),(w,.19,d),MIEL,BOIS,coupe=.035,k=0)
    if mode==0:
        # Drawer/apron readable to visitor, not a featureless slab.
        for i in range(3):
            x=(i-1)*.94;m.taille_douce((x,.78,d*.5-.035),(.85,.24,.060),ARD,BOIS,coupe=.019,k=0)
            cadre(m,x,.78,d*.5+.002,.78,.18,.030,OR,profondeur=.023)
            if DETAIL:
                m.courbe([(x-.09,.78,d*.5+.019),(x-.07,.75,d*.5+.054),(x+.07,.75,d*.5+.054),(x+.09,.78,d*.5+.019)],.010,OR,LAITON,8)
                for e in (-1,1):m.boule((x+e*.09,.78,d*.5+.02),(.018,.019,.009),OR,LAITON,10,5)
        # Rear-tier shelf, upright frame and two supports, pastry trays independently posed.
        for e in (-1,1):m.taille_douce((e*1.26,1.22,-.37),(.11,.42,.12),BRUN,BOIS,coupe=.020,k=1)
        m.taille_douce((0,1.39,-.35),(2.70,.115,.47),MIEL,BOIS,coupe=.023,k=0)
    else:
        if DETAIL:
            for i in range(3):m.poutre(((i-1)*.50,.93,d*.5-.02),((i-1)*.50,.93,d*.5+.006),.008,BRUN,BOIS)


def placard(m,mode):
    """Vertical rack of sealed sweets or moulds. Strong stepped trim, inset compartments."""
    w,d,h=((2.68,.78,2.24) if mode==0 else (2.84,.85,1.95))
    for e in (-1,1):
        m.taille_douce((e*(w*.5-.075),h*.5,0),(.15,h,d-.05),BRUN,BOIS,coupe=.028,k=1)
        m.taille_douce((e*(w*.5-.075),.11,.26),(.18,.19,.18),NOIX,BOIS,coupe=.022)
    m.taille_douce((0,h*.54,-d*.5+.06),(w-.17,h-.19,.095),ARD,BOIS,coupe=.018,k=0)
    for yy in (.23,.82,1.40,h-.06):m.taille_douce((0,yy,0),(w-.10,.12,d),MIEL,BOIS,coupe=.022,k=0)
    m.taille_douce((0,h-.05,0),(w+.08,.14,d+.06),BRUN,BOIS,coupe=.030,k=0)
    for x in (-w/6,w/6):m.taille_douce((x,.51,0),(.06,.44,d-.18),BRUN,BOIS,coupe=.013,k=1)
    for i in range(3):
        x=(i-1)*w/3;m.taille_douce((x,.51,d*.5-.03),(w/3-.06,.34,.06),VIN if mode==0 else BLEU,BOIS,coupe=.016,k=0)
        cadre(m,x,.51,d*.5+.002,w/3-.13,.26,.026,MIEL,profondeur=.019)
        if DETAIL:
            m.courbe([(x-.07,.51,d*.5+.03),(x,.48,d*.5+.065),(x+.07,.51,d*.5+.03)],.009,OR,LAITON,8)
            for e in (-1,1):m.boule((x+e*.075,.51,d*.5+.025),(.013,.014,.007),OR,LAITON,8,4)


def feu_confiseur(m,mode):
    # Small dedicated heating stand: stone ledge supporting copper pan, uneven dark coals with sparse glow.
    m.taille_douce((0,.08,0),(1.24,.15,1.13),"8e8d86",GRÈS,coupe=.045,k=0)
    for a in (0,tau/3,2*tau/3):
        m.poutre((.35*sin(a),.12,.35*cos(a)),(.29*sin(a),.55,.29*cos(a)),.105,FER_D,FER)
        if DETAIL:m.boule((.31*sin(a),.40,.31*cos(a)),(.034,.031,.034),'626263',FER,10,6)
    tour(m,(0,.44,0),[(0,.35),(.06,.44),(.20,.49),(.25,.48),(.25,.40),(.19,.40),(.09,.28),(.08,.02)],'595657',FER,36,boucher=True,nuance=.065)
    for i in range(14 if DETAIL else 9):
        a=i*2.399963;r=.315*sqrt((i+.5)/14);x,z=r*cos(a),r*sin(a);y=.555+.023*cos(i*2.3)
        with m.repere(x,y,z,a*.74):
            m.taille_douce((0,0,0),(.13+.05*sin(i),.085+.018*cos(i*2),.10+.04*cos(i)),('282522','3a2f2c','302c2c')[i%3],FER,coupe=.019,k=i%3)
            if DETAIL and i in (0,5,11):
                m.boule((.015,.033,0),(.019,.007,.013),('9f4f31','bd5934','8e362a')[i%3],FEU,9,5)
                m.boule((.001,.032,.011),(.009,.005,.012),'73422d',GRÈS,8,4)
    # Charred splinters lie among the uneven pieces; no glowing row/discs.
    for i in range(4):
        a=.9+i*1.35;x=.12*sin(a);z=.12*cos(a);m.poutre((x-.10*sin(a),.592,z-.10*cos(a)),(x+.11*sin(a),.575,z+.11*cos(a)),.044,'302823',FER)
    # Real metal radial support, pot local origin rests across ring; the coal chamber remains visible.
    for e in (-1,1):m.poutre((e*.15,.70,-.34),(e*.15,.70,.34),.026,FER_D,FER)
    with m.repere(0,.713,0):
        pot_cuivre(m,0)
        # Small amount of honey at the bottom, not a cap over the mouth; resting wooden ladle.
        tour(m,(0,.032,0),[(0,.116),(.013,.132),(.017,.131)],'c59242',ÉMAIL,28,boucher=True,nuance=.025)
        m.fut((-.09,.055,.01),(.294,.242,.04),.016,.012,MIEL,BOIS,14)
        m.boule((-.105,.057,.01),(.050,.018,.036),MIEL,BOIS,18,8)
        if DETAIL:m.courbe([(-.06,.051,-.04),(.01,.052,-.057),(.063,.053,-.028)],.003,'e7b958',ÉMAIL,6)


def panneau(m,mode):
    # Decorative workshop sign/embossed sample, wall-hung with dovetailed frame.
    w,h=1.45,.75
    m.taille_douce((0,0,0),(w,h,.075),BRUN,BOIS,coupe=.026,k=0)
    m.taille_douce((0,0,.043),(w-.12,h-.12,.022),CREME if mode==0 else ARD,BOIS,coupe=.013,k=0)
    cadre(m,0,0,.054,w-.03,h-.03,.055,OR,profondeur=.036)
    for i in range(3):
        x=(i-1)*.40;r=.12
        points=[(x+r*sin(tau*k/36)*(1+.18*cos(tau*k/36*5)),r*cos(tau*k/36)*(1+.18*cos(tau*k/36*5)),.080) for k in range(37)]
        m.courbe(points,.013,VIN if i%2==0 else OR,ÉTOFFE,7)
        if DETAIL:
            for j in range(5):
                a=tau*j/5;m.boule((x+.065*sin(a),.065*cos(a),.081),(.013,.013,.007),BRUN,BOIS,10,6)


def coussin(m,x,y,z,w,d,h,col,seed):
    n=28 if DETAIL else 16;rings=[(-.5,.72),(-.28,.96),(0,1.00),(.32,.96),(.50,.75)]
    def p(i,k):
        yy,r=rings[i];a=tau*k/n;sa,ca=sin(a),cos(a);s=r*(1+.012*cos(4*a+seed))
        return (x+s*w*.5*(1 if sa>=0 else -1)*abs(sa)**.58,y+h*yy,z+s*d*.5*(1 if ca>=0 else -1)*abs(ca)**.58)
    def nrm(i,k):
        a,b=p(i,k-1),p(i,k+1);c,d=p(max(0,i-1),k),p(min(len(rings)-1,i+1),k)
        return norme(tuple(b[j]-a[j] for j in range(3)),tuple(d[j]-c[j] for j in range(3)))
    m.face([p(0,k) for k in reversed(range(n))],melange(col,.87),ÉTOFFE)
    for i in range(len(rings)-1):
        for k in range(n):m.face([p(i,k),p(i,k+1),p(i+1,k+1),p(i+1,k)],melange(col,.95+.05*cos(tau*k/n)),ÉTOFFE,normales=[nrm(i,k),nrm(i,k+1),nrm(i+1,k+1),nrm(i+1,k)])
    m.face([p(len(rings)-1,k) for k in range(n)],melange(col,1.04),ÉTOFFE)
    if DETAIL:m.courbe([p(2,k) for k in range(n+1)],.007,MIEL,ÉTOFFE,7)


def lit_douce(m,mode):
    # Flower-arch headboard versus low storage bed, distinct user silhouettes. Soft draped textile.
    w,d,h=(1.74,2.13,1.47) if mode==0 else (1.22,1.99,1.16)
    wood=NOIX if mode==0 else BRUN;cloth=VIN if mode==0 else BLEU
    for e in (-1,1):
        for z in (-d*.5+.09,d*.5-.09):
            ht=h-.16 if z<0 else .60
            with m.repere(e*(w*.5-.09),0,z):tour(m,(0,0,0),[(0,.075),(.08,.091),(.15,.077),(.38,.063),(ht-.16,.075),(ht-.06,.09),(ht,.035)],wood,BOIS,18,boucher=True,nuance=.025)
            if DETAIL:m.boule((e*(w*.5-.09),ht-.02,z),(.040,.034,.04),MIEL,BOIS,12,6)
        m.taille_douce((e*(w*.5-.08),.34,0),(.15,.24,d-.13),wood,BOIS,coupe=.022,k=2)
    for z in (-d*.5+.10,d*.5-.10):m.taille_douce((0,.34,z),(w-.15,.23,.15),wood,BOIS,coupe=.025,k=0)
    m.taille_douce((0,.46,0),(w-.18,.12,d-.19),MIEL,BOIS,coupe=.022,k=0)
    if mode==0:
        m.taille_douce((0,.89,-d*.5+.09),(w-.18,.70,.13),wood,BOIS,coupe=.039,k=0)
        m.courbe([((w-.24)*.5*cos(pi*k/24),1.10+.32*sin(pi*k/24),-d*.5+.09) for k in range(25)],.065,MIEL,BOIS,10)
        if DETAIL:
            for i in range(3):
                x=(i-1)*.43;m.courbe([(x+.105*sin(tau*k/24)*(1+.20*cos(5*tau*k/24)),.92+.105*cos(tau*k/24)*(1+.20*cos(5*tau*k/24)),-d*.5+.167) for k in range(25)],.014,OR,BOIS,8)
    else:
        m.taille_douce((0,.79,-d*.5+.10),(w-.15,.58,.14),wood,BOIS,coupe=.029,k=0)
        for i in range(3):
            x=(i-1)*.27;m.taille_douce((x,.79,-d*.5+.173),(.22,.40,.035),MIEL,BOIS,coupe=.027,k=1)
        m.taille_douce((0,.25,.23),(w-.21,.27,d-.54),wood,BOIS,coupe=.022,k=0)
        for e in (-1,1):m.taille_douce((e*(w*.5-.080),.25,.25),(.045,.18,d-.65),ARD,BOIS,coupe=.016,k=2)
    coussin(m,0,.60,0,w-.17,d-.22,.21,CREME,mode)
    # Seam-woven blanket, continuous stripe variants and closed thickness; no inverted face normals.
    nx,nz=14,16; xa,xb=-w*.46,w*.46; za,zb=-d*.19,d*.43
    def pl(i,j):
        u=i/nx;v=j/nz;x=xa+(xb-xa)*u;z=za+(zb-za)*v
        yy=.738-(abs(2*u-1)**7)*.15-(v**11)*.065+.013*sin(5*pi*u+2.7*v)+.008*cos(6*pi*v+u)
        return x,yy,z
    for i in range(nx):
        for j in range(nz):
            ps=[pl(i,j),pl(i+1,j),pl(i+1,j+1),pl(i,j+1)];co=CREME if (i in (2,11) and mode==0) or (j in (2,13) and mode==1) else cloth
            t=.98+.047*cos(i*1.35+j*.85);m.face(ps[::-1],melange(co,t),ÉTOFFE);m.face([(x,y-.012,z) for x,y,z in ps],melange(co,.87),ÉTOFFE)
    rim=[pl(i,0) for i in range(nx+1)]+[pl(nx,j) for j in range(1,nz+1)]+[pl(i,nz) for i in range(nx-1,-1,-1)]+[pl(0,j) for j in range(nz-1,-1,-1)]
    for a,b in zip(rim,rim[1:]):m.face([a,b,(b[0],b[1]-.012,b[2]),(a[0],a[1]-.012,a[2])],LIN,ÉTOFFE)
    if DETAIL:
        m.courbe(rim,.007,LIN,ÉTOFFE,7)
        for i in range(nx+1):
            a=pl(i,nz);m.poutre(a,(a[0],a[1]-.032,a[2]+.012),.007,LIN,ÉTOFFE)
    for x in ((-.37,.37) if mode==0 else (0,)):coussin(m,x,.78,-d*.34,w*.40 if mode==0 else w*.65,d*.25,.18,LIN,mode+1)


def livre_recette(m,mode):
    # Open owner's recipe ledger, sewn spine and ruled abstract marks (no legible text).
    m.taille_douce((0,.012,0),(.43,.024,.30),'664338',BOIS,coupe=.012,k=0)
    for e in (-1,1):
        x=e*.103
        m.taille_douce((x,.035,0),(.198,.024,.27),'ddc5a0',ÉTOFFE,coupe=.010,k=0)
        for k in range(6):
            z=-.1+k*.031;length=.101+.028*cos(k*1.7+e)
            m.poutre((x-.064,.048,z),(x-.064+length,.048,z+.004),.0035,'8b674b',ÉTOFFE)
        for k in range(4):m.poutre((x-e*.093,.027,-.105+k*.070),(x-e*.093,.043,-.102+k*.070),.006,'986b46',ÉTOFFE)
    m.courbe([(0,.046,-.131),(.006,.055,-.05),(0,.047,.13)],.007,BRUN,ÉTOFFE,8)
    m.courbe([(.04,.049,.10),(.08,.048,.155),(.11,.032,.17)],.006,VIN,ÉTOFFE,8)


def bourse_logis(m,mode):
    # Soft stitched purse, gathered neck and twin tie ring, patron's savings.
    ondulation(m,[(.001,.064),(.025,.100),(.079,.111),(.136,.091),(.166,.059),(.178,.067)],.09,'805045',ÉTOFFE,28,8,True,.06)
    for a in range(0,8):
        r=.098;theta=tau*a/8
        m.courbe([(r*.65*sin(theta),.014,r*.65*cos(theta)),(r*sin(theta),.078,r*cos(theta)),(.062*sin(theta),.16,.062*cos(theta))],.0025,'b18569',ÉTOFFE,6)
    m.courbe([(.067*sin(tau*k/24),.158,.067*cos(tau*k/24)) for k in range(25)],.008,LIN,ÉTOFFE,7)
    m.courbe([(.054,.158,0),(.091,.146,.043),(.12,.078,.09)],.006,LIN,ÉTOFFE,7)
    m.courbe([(.054,.158,0),(.077,.17,-.045),(.10,.097,-.076)],.006,LIN,ÉTOFFE,7)


def carnet_apprenti(m,mode):
    # Smaller closed notebook with depressed strap and beginner's hand mark.
    m.taille_douce((0,.010,0),(.25,.020,.20),ARD,BOIS,coupe=.012,k=0)
    m.taille_douce((0,.03,0),(.229,.027,.181),CREME,ÉTOFFE,coupe=.008,k=0)
    m.taille_douce((0,.05,0),(.25,.018,.20),ARD,BOIS,coupe=.012,k=0)
    for k in range(4):m.poutre((-.115,.025,-.068+k*.043),(-.115,.046,-.068+k*.043),.006,LIN,ÉTOFFE)
    m.taille_douce((.045,.061,0),(.031,.009,.199),BRUN,ÉTOFFE,coupe=.003,k=0)
    m.boule((.045,.068,.025),(.012,.006,.012),OR,LAITON,10,5)


def tablier_plie(m,mode):
    # Folded work apron with layered hem, ties gathered above cloth, visible patched pocket.
    for k in range(3):
        m.taille_douce((0,.022+k*.036,0),(.43-.014*k,.044,.27-.012*k),melange(SAUGE,1+.06*k),ÉTOFFE,coupe=.023,k=0)
    m.taille_douce((-.027,.119,.024),(.21,.014,.124),LIN,ÉTOFFE,coupe=.013,k=0)
    m.courbe([(-.115,.129,-.034),(-.115,.13,.08),(.072,.13,.08),(.072,.129,-.034)],.0035,BRUN,ÉTOFFE,6)
    m.courbe([(-.16,.108,-.07),(-.184,.109,.035),(-.085,.129,.095),(.116,.13,.044)],.008,LIN,ÉTOFFE,7)
    m.courbe([(.15,.108,-.07),(.17,.115,.01),(.102,.13,.07),(.025,.13,.035)],.008,LIN,ÉTOFFE,7)


def pate_en_cours(m,mode):
    # Distinct half-finished cutting board at upper station; manuscript-like cook marks in flour.
    outil(m,2)
    m.taille_douce((-.066,.054,0),(.25,.020,.17),'d9b786',PATE,coupe=.015,k=0)
    for i in range(2):
        x=-.13+.117*i
        pts=[(x+.032*sin(tau*k/30)*(1+.23*cos(tau*k/30*5)),.065,.032*cos(tau*k/30)*(1+.23*cos(tau*k/30*5))) for k in range(31)]
        m.courbe(pts,.0025,'9f764c',PATE,6)
    for i in range(8):
        x=.07+.14*((i*.618)%1);z=.088*cos(i*2.7)
        m.boule((x,.046,z),(.009,.002,.006),FARINE,PATE,8,4)
    with m.repere(.124,.047,0):ondulation(m,[(0,.035),(.028,.035),(.028,.030),(0,.030)],.16,CUIV,CUIVRE,30,5,False,.03)


def nappe_repas(m,mode):
    # Occupied domestic table: cups, bowls with crumbs, small jug and folded fabric.
    m.taille_douce((0,.025,0),(.62,.035,.43),VIN,ÉTOFFE,coupe=.029,k=0)
    for e in (-1,1):
        with m.repere(e*.27,.045,0):tour(m,(0,0,0),[(0,.043),(.022,.073),(.070,.098),(.082,.096),(.082,.082),(.027,.039)],CREME,ÉMAIL,28,boucher=True,nuance=.025)
        with m.repere(e*.28,.045,-.22):tour(m,(0,0,0),[(0,.049),(.014,.059),(.142,.075),(.154,.071),(.154,.061),(.03,.046)],BLEU,ÉMAIL,22,boucher=True,nuance=.025)
    if DETAIL:
        with m.repere(0,.043,.19):
            tour(m,(0,0,0),[(0,.067),(.012,.088),(.039,.108),(.045,.109),(.045,.094),(.027,.058)],CREME,ÉMAIL,26,boucher=True,nuance=.025)
            for i,c in enumerate(('bc873f','9f5d42','a98953','a86d42','b6a95c')):
                a=tau*i/5;m.boule((.057*sin(a),.045,.057*cos(a)),(.021,.017,.024),c,FRUIT,12,7)
    with m.repere(0,.045,-.16):tour(m,(0,0,0),[(0,.075),(.03,.10),(.19,.109),(.26,.066),(.31,.065),(.32,.051),(.24,.044),(.07,.058)],CREME,ÉMAIL,26,boucher=True,nuance=.035)


def vide_personnel(m,mode):
    m.taille_douce((-.30,.024,.03),(.35,.046,.26),BRUN,BOIS,coupe=.017,k=0)
    m.taille_douce((-.30,.052,.03),(.33,.020,.24),CREME,ÉTOFFE,coupe=.008,k=0)
    m.taille_douce((-.30,.070,.03),(.35,.014,.26),VIN,BOIS,coupe=.008,k=0)
    for j in range(3):m.taille_douce((.22,.023+j*.038,.02),(.45,.038,.27),(LIN,SAUGE,CREME)[j],ÉTOFFE,coupe=.018,k=0)
    m.courbe([(-.05,.013,-.08),(.03,.022,-.13),(.12,.021,-.11)],.006,OR,ÉTOFFE,7)


def panneau_logis(m,mode):
    m.taille_douce((0,0,-.045),(1.54,.92,.11),BRUN,BOIS,coupe=.031,k=0)
    cadre(m,0,0,.023,1.48,.86,.06,OR,profondeur=.033)
    m.taille_douce((0,0,.025),(1.31,.69,.026),VIN,ÉTOFFE,coupe=.016,k=0)
    for j in range(3):
        x=(j-1)*.39;pts=[(x+.13*sin(tau*k/36)*(1+.18*cos(tau*k/36*5)),.13*cos(tau*k/36)*(1+.18*cos(tau*k/36*5)),.044) for k in range(37)];m.courbe(pts,.012,CREME,ÉTOFFE,7)
        for k in range(5):
            a=tau*k/5;m.boule((x+.070*sin(a),.070*cos(a),.045),(.013,.012,.006),OR,ÉTOFFE,8,4)


def construit():
    d=Interieur(101668,'Douceurs du Long Chemin','Porte des douceurs',SEUIL,DEHORS,ambiance='boutique',recul=2.38)
    d.plan.update(court='Douceurs',superpose=True,largeur_entree=.72,largeur_sortie=.72,portee=3.5,accueil=1.62,regard=.11,orientation_accueil=1.29,
        eclairage={'fond':'c7c2b9','ambiant':'d5c9b8','energie':.32,'brume':'c2b8a7','densite':.0016,'lueur':.34},
        axe=[[0,0],[0,-1.62],[-1.95,-3.3],[-2.58,-5.7],[-2.58,-9.0],[6.3,-9.0],[6.3,-10.48]],
        parcours=[[0,-2.62,0],[-1.95,-3.30,0],[-2.58,-5.65,0],[-2.58,-9.0,0],[6.30,-9.0,0],[6.30,-10.48,0],[5.46,-10.48,0],[-1.4,-10.48,H0],[-2.2,-10.48,H0],[-3.25,-8.70,H0],[-3.25,-6.30,H0],[-3.25,-3.55,H0],[-3.15,-1.45,H0],[-1.89,-1.45,H0],[4.48,-1.45,H2],[5.35,-1.45,H2],[5.35,-3.72,H2],[3.4,-4.75,H2],[-3.8,-4.75,H2],[-3.8,-7.12,H2],[-3.8,-4.75,H2],[3.4,-4.75,H2],[5.35,-3.72,H2],[5.35,-1.45,H2],[4.48,-1.45,H2],[-1.89,-1.45,H0],[-3.15,-1.45,H0],[-3.25,-3.55,H0],[-3.25,-8.70,H0],[-2.2,-10.48,H0],[-1.4,-10.48,H0],[5.46,-10.48,0],[6.30,-10.48,0],[6.30,-9,0],[-2.58,-9,0],[-2.58,-5.65,0],[-1.95,-3.30,0],[0,-2.62,0],[0,-1.42,0]])
    f=X-.145;r=ZR+.12;mid=(ZR+ZF)/2;dep=ZF-ZR
    sol(d,-f,-2.15,r,.025,teintes=PAV,mat=GRÈS,module=(.58,.44),joindre=.008)
    sol(d,2.15,f,r,.025,teintes=PAV,mat=GRÈS,module=(.58,.44),joindre=.008)
    sol(d,-2.15,2.15,r,.025,teintes=('bcc7cc','d7d1c6','b3bfc1','cdd2c8'),mat=GRÈS,module=(.44,.44),joindre=.008)
    for niveau,y,h in [(0,0,H0-.15),(1,H0,H-.14),(2,H2,H-.12)]:
        baies=[Baie(-4.75,1.65,1.65,1.50,'jour','DoucesF'+str(niveau)+'A',VIN),Baie(4.75,1.65,1.65,1.50,'jour','DoucesF'+str(niveau)+'B',VIN)]
        if niveau==0:baies.insert(1,huis(0,DOOR_W,DOOR_H,ferme=True,couleur=ARD))
        else:baies.insert(1,Baie(0,1.43,1.70,1.37,'jour','DoucesF'+str(niveau)+'C',ARD))
        mur(d,0,ZF,2*X,h,y=y,a=pi,ep=.24,baies=baies,ton=('e0d9c8','d3c5b5','e0d1c4')[niveau],bois=ARD,lambris=.86 if niveau<2 else .93)
        mur(d,0,ZR,2*X,h,y=y,ep=.24,ton=('d8ccb8','d1c5ba','ded2be')[niveau],bois=BRUN,lambris=.73)
        for e in (-1,1):mur(d,e*X,mid,dep,h,y=y,a=e*pi/2,ep=.24,ton=('e0d4c3','d3c5b8','e3d6c6')[niveau],bois=ARD,lambris=.75)
    # Two distinct mirrored stair openings. Rear ascent from right to left, second from left to right.
    hx0,hx1,hz=-1.40,6.05,-9.30
    for x0,x1,z0,z1 in [(-f,f,hz,.025),(-f,hx0,r,hz),(hx1,f,r,hz)]:
        sol(d,x0,x1,z0,z1,y=H0,teintes=PLANCHES,mat=BOIS,module=(1.86,.24));poutres(d,x0,x1,z0,z1,H0-.26,ton=BRUN,portee=1.78,aisseliers=False)
    escalier(d,5.46,hx0,-10.48,1.62,H0,n=22,ouvert=False,retour=None,couleur=BRUN)
    g=d.lot('GardeDouces','Charpente')
    with g.repere((hx0+hx1)/2,H0,hz-.09):garde(g,hx1-hx0,barre=ARD,ornes=True)
    d.bloc(((hx0+hx1)/2,H0+.53,hz-.09),(hx1-hx0,1.06,.12),plan=False)
    with g.repere(hx1,H0,(r+hz)/2,pi/2):garde(g,hz-r,barre=ARD,ornes=True)
    d.bloc((hx1,H0+.53,(r+hz)/2),(.12,1.06,hz-r),plan=False)
    fx0,fx1,fz=-2.45,4.48,-2.78
    for x0,x1,z0,z1 in [(-f,f,r,fz),(-f,fx0,fz,.025),(fx1,f,fz,.025)]:
        sol(d,x0,x1,z0,z1,y=H2,teintes=('b5a090','cab09b','ac987f','bca78f'),mat=BOIS,module=(2.18,.19));poutres(d,x0,x1,z0,z1,H2-.26,ton=BRUN,portee=1.69,aisseliers=False)
    escalier(d,-1.89,fx1,-1.45,1.61,H2,bas=H0,n=18,ouvert=False,retour=None,couleur=ARD)
    with g.repere((fx0+fx1)/2,H2,fz+.09):garde(g,fx1-fx0,barre=VIN,ornes=True)
    d.bloc(((fx0+fx1)/2,H2+.53,fz+.09),(fx1-fx0,1.06,.12),plan=False)
    with g.repere(fx0,H2,(fz+.025)/2,pi/2):garde(g,.025-fz,barre=VIN,ornes=True)
    d.bloc((fx0,H2+.53,(fz+.025)/2),(.12,1.06,.025-fz),plan=False)
    poutres(d,-f,f,r,ZF-.13,H2+H-.19,ton=BRUN,portee=1.79,aisseliers=True)
    def serie(nom,fn,mode,x,z,y,w,p,h,a=0.):
        d.serie(nom,(x,y,z),a,fn,mode);c,s=abs(cos(a)),abs(sin(a));d.bloc((x,y+h*.5,z),(w*c+p*s,h,w*s+p*c))
    def poser(nom,fn,mode,x,z,y,a,lx,ly,lz,local_a=0.):
        ca,sa=cos(a),sin(a);xx=x+ca*lx-sa*lz;zz=z+sa*lx+ca*lz
        d.serie(nom+str(mode),(xx,y+ly,zz),a+local_a,fn,mode)
    def poser_plateau(mode,x,z,y,a,lx,ly,lz,groupe):
        poser('PlateauDouces',plateau,mode,x,z,y,a,lx,ly,lz)
        for i in range(2):
            k=(groupe+i)%4;support=(.044,.052,.049,.051)[k]
            poser('DouceArtisan',douce,k,x,z,y,a,lx+(i-.5)*.34,ly+support,lz,(i-.5)*.15)
    def vendre(x,z,y,a=0.):
        serie('BanqueDouces0',banque,0,x,z,y,3.20,1.36,1.46,a)
        for i in range(3):poser_plateau(i%2,x,z,y,a,(i-1)*.98,1.025,.23,i)
        for i in range(3):poser_plateau(2,x,z,y,a,(i-1)*.87,1.448,-.35,(i+2)%4)
    def preparer_table(x,z,y,a=0.,mode=0):
        serie('BanqueDouces1',banque,1,x,z,y,2.80,1.22,1.025,a)
        poser('OutilDouces',outil,0,x,z,y,a,-.69,1.025,.17)
        poser('PateEnCoursDouces',pate_en_cours,0,x,z,y,a,.30,1.025,.24) if mode==1 else poser('OutilDouces',outil,2,x,z,y,a,.30,1.025,.24)
        poser('MouleDouces',moule,mode%2,x,z,y,a,.81,1.025,-.18,.20)
        poser('MouleDouces',moule,(mode+1)%2,x,z,y,a,.31,1.025,-.22,-.12)
        poser('BolDouces',pot_cuivre,1,x,z,y,a,-.91,1.025,-.23)
    def emballer(x,z,y,a=0.):
        serie('BanqueDouces1',banque,1,x,z,y,2.80,1.22,1.025,a)
        poser('OutilDouces',outil,2,x,z,y,a,0,1.025,.12)
        for i in (0,1,3,4):poser('BoiteDouces',boite_gateau,i%2,x,z,y,a,(i-2)*.46,1.025,-.22,.025*i)
        poser('BoiteOuverteDouces',boite_ouverte,0,x,z,y,a,0,1.025,-.22)
        poser('OutilDouces',outil,1,x,z,y,a,-.78,1.019,.16)
    def remplir(x,z,y,a,mode):
        serie('PlacardDouces'+str(mode),placard,mode,x,z,y,(2.81 if mode==0 else 2.97),.95,2.32 if mode==0 else 2.03,a)
        for yy in (.88,1.46):
            for i in range(4):
                xx=(i-1.5)*.58
                if mode==0:poser('BoiteDouces',boite_gateau,i%2,x,z,y,a,xx,yy,.13)
                else:
                    if i%2==0:poser('MouleDeboutDouces',moule_debout,(i//2)%2,x,z,y,a,xx,yy,.09)
                    else:poser('MouleDouces',moule,i%2,x,z,y,a,xx,yy,.09)
    def meuble(s,x,z,y,a=0.):return placer(d,s,x,z,y,a)
    # Ground floor uses right passage to stair; seating and wrapping distinct from show counter.
    vendre(-4.40,-2.75,0,-pi/2)
    preparer_table(-4.50,-6.15,0,mode=0)
    emballer(.08,-7.25,0)
    remplir(-6.60,-5.20,0,-pi/2,0)
    remplir(-5.65,-10.65,0,0,1)
    remplir(6.70,-3.65,0,pi/2,0)
    serie('FeuConfiseur',feu_confiseur,0,3.70,-7.90,0,1.28,1.20,1.03)
    meuble(Meuble('banc','coffre_siege',1.72,.51,.51,1668001,PALETTE),4.8,-5.30,0)
    # Middle floor: practical preparation, wrapping and reserve. No sleeping in the workshop.
    remplir(-5.65,-7.30,H0,0,0)
    remplir(-5.63,-4.50,H0,0,1)
    preparer_table(3.70,-6.75,H0,mode=1)
    emballer(3.45,-3.86,H0)
    remplir(6.72,-6.55,H0,pi/2,1)
    meuble(Meuble('rangement','coffre',1.48,.65,.68,1668002,PALETTE),5.58,-8.60,H0)
    meuble(Meuble('banc','treteaux_banc',1.55,.50,.53,1668003,PALETTE),.15,-5.82,H0)
    # Upper floor: owner's double bed with arched headboard, apprentice's lower storage daybed.
    serie('LitDouces0',lit_douce,0,5.68,-8.55,H2,1.80,2.17,1.49)
    serie('LitDouces1',lit_douce,1,2.28,-9.63,H2,1.30,2.04,1.20)
    meuble(Meuble('rangement','commode',1.46,.65,1.06,1668004,LOGIS),6.70,-5.75,H2,pi/2)
    poser('LivreRecetteDouces',livre_recette,0,6.70,-5.75,H2,pi/2,-.33,1.062,.015,.07)
    poser('BoursePatronDouces',bourse_logis,0,6.70,-5.75,H2,pi/2,.27,1.061,.015,-.12)
    meuble(Meuble('rangement','coffre',1.35,.67,.68,1668005,LOGIS),3.88,-8.70,H2)
    meuble(Meuble('table','pied_central',1.83,1.23,.90,1668006,LOGIS),-.55,-6.85,H2)
    d.serie('NappeDouces',(-.55,H2+.893,-6.85),0,nappe_repas,0)
    meuble(Meuble('banc','coffre_siege',1.74,.50,.54,1668007,LOGIS),-.55,-8.03,H2)
    meuble(Meuble('rangement','commode',1.72,.67,1.14,1668008,LOGIS),-6.64,-8.55,H2,-pi/2)
    poser('TablierApprentiDouces',tablier_plie,0,-6.64,-8.55,H2,-pi/2,-.35,1.140,.015,.06)
    poser('CarnetApprentiDouces',carnet_apprenti,0,-6.64,-8.55,H2,-pi/2,.29,1.140,.02,-.11)
    meuble(Meuble('rangement','coffre',1.31,.59,.65,1668009,LOGIS),-5.50,-5.55,H2)
    meuble(Meuble('table','treteaux',1.48,.78,.79,1668010,LOGIS),-.94,-10.40,H2)
    meuble(Meuble('banc','treteaux_banc',1.30,.46,.48,1668011,LOGIS),-.94,-9.43,H2)
    d.serie('VidePersonnelDouces',(-.94,H2+.792,-10.40),0,vide_personnel,0)
    d.serie('PanneauLogisDouces',(-.94,H2+1.76,-11.60),0,panneau_logis,0)
    # Woven rugs delineate the domestic spaces. No collider / no raised walkable platform.
    t=d.lot('TapisDouces','Ornements')
    for x,z,w,p,co in [(1.26,-6.68,3.10,2.24,ARD),(5.47,-6.76,1.62,1.13,VIN)]:
        y=H2+.014;t.face([(x-w/2,y,z-p/2),(x-w/2,y,z+p/2),(x+w/2,y,z+p/2),(x+w/2,y,z-p/2)],co,ÉTOFFE)
        for e in (-1,1):
            t.poutre((x-w*.46,y+.003,z+e*p*.42),(x+w*.46,y+.003,z+e*p*.42),.023,LIN,ÉTOFFE)
            for i in range(10):
                xx=x+(i-4.5)*w/10;t.poutre((xx,y+.006,z+e*p*.49),(xx,y+.006,z+e*(p*.50+.058)),.010,CREME,ÉTOFFE)
        if DETAIL:
            for i in range(3):
                xx=x+(i-1)*w*.23;r=.16;pts=[(xx+r*sin(tau*k/20),y+.008,z+r*cos(tau*k/20)) for k in range(21)];t.courbe(pts,.010,OR,ÉTOFFE,6)

    # Original wall plaques, surface composition at both main activities; coordinates inserted as series.
    for x,z,y,a in [(-2.20,-.329,2.06,pi),(2.20,-.329,2.06,pi),(-7.80,-3.30,2.07,-pi/2),(-7.80,-7.68,2.01,-pi/2),(7.80,-6.68,2.10,pi/2),(3.48,-11.62,2.04,0),(-5.65,-11.62,2.55,0),(3.92,-11.62,H0+1.80,0),(-5.3,-11.62,H0+1.85,0),(7.80,-8.37,H2+1.70,pi/2),(-6.3,-11.62,H2+1.87,0)]:
        d.serie('PanneauDouces'+str(int(y>H0)),(x,y,z),a,panneau,int(y>H0))
    # Shared architecture light anchors and warm focus near shop, neutral sleep area.
    for y,h,locs in [(0,H0,[(-4.4,-2.1),(-4.5,-5.1),(.2,-6.8),(3.7,-7.2),(5.4,-3.8),(5.8,-8.9)]),(H0,H,[(-5.0,-4),(-4.95,-7.0),(3.4,-3.9),(3.5,-6.3),(1.2,-9.3)]),(H2,H,[(5.0,-7.2),(2.6,-9.1),(-.55,-6.5),(-5.3,-7.5)])]:
        for x,z in locs:
            d.serie('LanterneDouces'+str(int(y>=H2)),(x,y+h-.70,z),0,lambda m,mode:lanterne(m,.49,.512 if mode else .396,teinte='ffe1b3' if mode==0 else 'e9d8c6',fer=FER_D),int(y>=H2))
            d.lumiere((x,y+h-.85,z),'ffe0b0' if y<H2 else 'efdbc8',4.5,1.8,.12)
        for x in (-4.75,4.75):d.lumiere((x,y+2.05,-.56),'e2e8eb',4.0,1.05)
    d.lumiere((3.70,1.05,-7.35),'f3aa68',2.4,.75,.19)
    # Every shot is on a real tested walking station: eye exactly floor +1.67 m. Aim with pitch.
    views=[
        ('Seuil','arrivee',0,-1.62,0,(-4.4,1.40,-2.75),72),
        ('Etal','etal',-2.90,-2.75,0,(-4.28,1.24,-2.75),65),
        ('Tartes','tartes',-2.90,-1.77,0,(-4.17,1.10,-1.77),48),
        ('Gateaux','gateaux',-2.90,-3.73,0,(-4.17,1.10,-3.73),48),
        ('Etal haut','etal-haut',-2.90,-2.75,0,(-4.75,1.53,-2.75),52),
        ('Atelier','atelier',-4.50,-4.95,0,(-4.45,1.10,-6.15),64),
        ('Moules','moules',-3.58,-4.95,0,(-3.69,1.075,-6.33),48),
        ('Cuivre','cuivre',3.70,-6.64,0,(3.70,.96,-7.90),54),
        ('Contrechamp','contrechamp',3.70,-9.03,0,(3.70,.85,-7.90),56),
        ('Emballage','emballage',.08,-5.86,0,(.08,1.13,-7.25),59),
        ('Vitrine gauche','vitrine-gauche',-5.55,-4.18,0,(-6.58,1.22,-5.20),60),
        ('Vitrine droite','vitrine-droite',5.38,-3.65,0,(6.68,1.22,-3.65),60),
        ('Escalier bas','escalier1',6.30,-10.48,0,(-1.40,2.12,-10.48),62),
        ('Palier atelier','palier1',-2.20,-10.48,H0,(3.70,H0+1.16,-6.75),64),
        ('Reserve','reserve',-5.65,-5.91,H0,(-5.65,H0+1.06,-7.30),60),
        ('Moules haut','moules-haut',-5.63,-3.12,H0,(-5.63,H0+1.08,-4.50),58),
        ('Garniture','garniture',3.70,-5.35,H0,(4.0,H0+1.08,-6.51),51),
        ('Boites haut','boites-haut',3.45,-2.76,H0,(3.45,H0+1.17,-3.86),58),
        ('Escalier haut','escalier2',-3.15,-1.45,H0,(4.48,H0+1.88,-1.45),62),
        ('Palier logis','palier2',5.35,-1.45,H2,(4.0,H2+1.14,-7.8),68),
        ('Lit patron','lit1',5.68,-6.94,H2,(5.68,H2+.85,-8.55),62),
        ('Lit apprenti','lit2',2.28,-8.05,H2,(2.28,H2+.82,-9.63),61),
        ('Repas','repas',-.55,-5.23,H2,(-.55,H2+.96,-6.85),63),
        ('Commode','commode',5.20,-5.75,H2,(6.70,H2+1.13,-5.75),52),
        ('Rangement','rangement',-5.24,-8.55,H2,(-6.64,H2+1.21,-8.55),52)
    ]
    # Avoid duplicate station name/position for the same two views; distinct keys still inspect all food families.
    for n,key,x,z,y,target,fov in views:
        d.repere(n,x,z,y);d.vue(key,(x,y+1.67,z),target,fov)
    return d


def verifier(d):
    p=d.plan
    assert p['id']==101668 and len(p['volees'])==2 and len(p['vues'])==25
    assert abs(sum(v*v for v in p['dehors'])-1)<1e-4
    for nom,lot in d.lots.items():assert lot.faces and len(lot.uv2)==len(lot.sommets),nom
    assert max(x+w/2 for x,z,w,dep,y in p['pieces'])<=L/2
    assert min(z-dep/2 for x,z,w,dep,y in p['pieces'])>=-D
    assert max(y for x,z,w,dep,y in p['pieces'])==H2


def main():
    sortie=Path(sys.argv[sys.argv.index('--')+1]);SCENES[SCENE]='interieurs_001'
    if '--reexport' in sys.argv[sys.argv.index('--')+2:]:
        bpy.ops.wm.open_mainfile(filepath=str((sortie/'sources/plateau'/f'{SCENE}.blend').resolve()),load_ui=False,use_scripts=False);exporter(sortie);verifier_surfaces(sortie/'jeu/art/interieurs_001'/f'{CLE}.glb');return
    mats=preparer();d=construit();verifier(d);objets=[o.finir(mats) for o in d.lots.values()];exemplaires(objets,d.plan)
    from tremies import verifier as degagement
    print(CLE,degagement(d.plan['volees']),'sondes sur deux volées')
    livrer(SCENE,'interieurs_001',{CLE:objets},(0,D/2,H0),20,masques=('Appuis',));verifier_surfaces(sortie/'jeu/art/interieurs_001'/f'{CLE}.glb')
    fichier=sortie/'jeu/monde/interieurs_001_additions'/f'{CLE}.json';fichier.parent.mkdir(parents=True,exist_ok=True);fichier.write_text(json.dumps(d.plan,ensure_ascii=False,allow_nan=False,sort_keys=True,separators=(',',':'))+'\n',encoding='utf-8',newline='\n')
    print(CLE,len(objets),'lots',sum(len(l.faces) for l in d.lots.values()),'faces',flush=True)

if __name__=='__main__':main()
