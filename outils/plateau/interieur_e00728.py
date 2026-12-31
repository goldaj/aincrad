"""E00728 : atelier des sels et aromates, invention non canonique.
Blender --background --factory-startup --threads 1 --python-exit-code 1 --python interieur_e00728.py -- RACINE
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
from maillage import BOIS,GRÈS,FER,LAITON,ÉTOFFE,PLEIN,ÉMAIL,TERRE,CUIVRE,GRAVURE,melange
from mobilier_variantes import Meuble,Palette,placer
CLE="e00728"; SCENE="AromatesE00728"
L,D=22.648889647,9.233654933
H0,H=4.297920921,3.249035990
SEUIL=(2874.176478271,1457.636972961)
DEHORS=(-.550917787,-.834559520); DOOR_W,DOOR_H=2.528944529,2.788320597
X=L/2-.18; ZF=-.125; ZR=-D+.18
DETAIL="--baseline" not in sys.argv
BLEU="526e79"; VERT="71876b"; NOIX="504035"; CREME="e3d8b8"; BOIS_D="70543c"; MIEL="b09566"; LIN="d1b695"; OCRE="b79c62"; CUIVRE_T="a56f48"; ROUGE="a66355"; PIERRE="a09a89"
PAV=("b1a58d","c6b7a0","b6a48b","cbbba5")
LAMES=("b09f7c","c1b090","ac9a79","b4a17e")
PALETTE=Palette(BOIS_D,MIEL,ROUGE,OCRE,BLEU,CREME)
LOGIS=Palette("725b42","b39b74","818966","b29b6b","b28b75","e1cfad")
PETROLE="326b69";SAFRAN="b88a38";TERRE_C="9c523c";NOIR="39312d";OMBRE="695345";LIN_C="d9c8a2"


def grain(m,mode,r=.12,count=13):
    colors=(("ba884b","c7a263","8d5f31"),("814f42","a15c3f","b77d50"),("dad1b4","c3b38f","f0ddba"))[mode%3]
    for i in range(count):
        a=i*2.399963;rr=r*sqrt((i+.5)/count);yy=.007+.004*cos(i*2.7)
        size=(.014,.011,.018)[(i+mode)%3]
        m.boule((rr*cos(a),yy,rr*sin(a)),(size,.006+.002*(i%3),size*.55),colors[i%3],ÉTOFFE,7,4)


def etiquette_courbe(m,r,y,h,mode):
    # Paper wrapping 55 degrees around the pot, UVs in metres as in native atlas.
    a0=-.48;a1=.48;col=LIN_C if mode!=2 else OCRE
    for k in range(6):
        a=a0+(a1-a0)*k/6;b=a0+(a1-a0)*(k+1)/6
        p=[(r*sin(a),y-h/2,r*cos(a)),(r*sin(b),y-h/2,r*cos(b)),(r*sin(b),y+h/2,r*cos(b)),(r*sin(a),y+h/2,r*cos(a))]
        m.face(p,mat=ÉTOFFE,tons=[melange(col,.82),melange(col,.88),melange(col,1.06),melange(col,1.02)])
    # Hand-painted marks on tiny paper label, not a copied alphabet or trademark.
    z=r+.003
    if mode==0:
        m.courbe([(-.027,y-.022,z),(0,y+.021,z),(.027,y-.022,z)],.006,TERRE_C,ÉTOFFE,6)
        m.boule((0,y-.027,z),(.012,.009,.006),TERRE_C,ÉTOFFE,8,4)
    elif mode==1:
        for k in range(3):m.boule(((k-1)*.025,y,z),(.010,.012,.005),NOIR,ÉTOFFE,8,4)
    else:
        for e in (-1,1):m.poutre((e*.015,y-.026,z),(e*.015,y+.026,z),.009,PETROLE,ÉTOFFE)


def pot(m,mode):
    # Hero 1: three hand-thrown stone/earthenware/enameled silhouettes, cork, foot, and label.
    palettes=((PETROLE,GRÈS),(TERRE_C,TERRE),("c5b88e",ÉMAIL));col,mat=palettes[mode%3]
    profiles=(
     [(0,.106),(.015,.125),(.055,.134),(.15,.16),(.30,.154),(.36,.117),(.405,.092),(.425,.099),(.443,.099),(.455,.080)],
     [(0,.116),(.021,.136),(.060,.146),(.13,.176),(.24,.182),(.30,.153),(.335,.110),(.355,.112),(.372,.10)],
     [(0,.095),(.015,.11),(.07,.121),(.19,.132),(.32,.134),(.39,.119),(.48,.084),(.505,.091),(.521,.087)])
    prof=profiles[mode%3];top=prof[-1][0];neck=prof[-1][1]
    tour(m,(0,0,0),prof,col,mat,28,boucher=True,nuance=.035)
    # Distinct lid profile physically seated on neck.
    if mode==1:
        tour(m,(0,top-.005,0),[(0,.102),(.015,.125),(.035,.12),(.055,.10),(.065,.055),(.082,.045)],MIEL,BOIS,20,boucher=True,nuance=.04)
    else:
        tour(m,(0,top-.015,0),[(0,neck*.95),(.015,neck*.95),(.045,neck*.86),(.060,neck*.82)],BOIS_D,ÉTOFFE,20,boucher=True,nuance=.06)
    if DETAIL:
        # Narrow throwing ridges and irregular glazing edge at base; avoid a generic shiny cylinder.
        for y,rad in ((prof[1][0],prof[1][1]),(prof[-3][0],prof[-3][1])):m.couronne(0,y,0,rad,.006,melange(col,.78),mat,24)
        for k in range(7):
            a=k*2.399963;rr=prof[2][1]+.001
            # Local patina at the lower heel, placed parallel to curved wall.
            x,z=rr*sin(a),rr*cos(a);yy=prof[2][0]+.006*cos(k)
            m.boule((x,yy,z),(.009,.007,.004),melange(col,.68+.045*(k%4)),mat,7,4)
        r=(.158,.183,.135)[mode%3];y=(.23,.22,.29)[mode%3];etiquette_courbe(m,r+.003,y,.11,mode)
        m.couronne(0,top-.026,0,neck+.005,.008,LIN,ÉTOFFE,18)
        m.courbe([(neck+.010+.043*cos(2.2-4.55*k/12),top-.025+.031*sin(2.2-4.55*k/12),.025*k/12) for k in range(13)],.008,LIN,ÉTOFFE,8)


def sachet(m,mode):
    # Hero 4: cloth bag with weighted bottom, closed mouth and folded top, seam and sample tag.
    colors=("b59e74","c3b18d","a69a87");col=colors[mode%3]
    rings=[(.015,.18),(.05,.29),(.19,.32),(.39,.285),(.53,.235),(.62,.155),(.70,.12)]
    n=28 if DETAIL else 16
    if DETAIL:
        rings=[(.015,.18),(.032,.245),(.05,.29),(.105,.316),(.19,.32),(.29,.314),(.39,.285),(.47,.258),(.53,.235),(.575,.203),(.62,.155),(.665,.127),(.70,.12)]
    def ring(y,r,i):
        a=tau*i/n; rr=r*(1+.045*cos(3*a+mode*.8)+.02*cos(7*a));return (rr*sin(a),y+.008*cos(4*a),rr*cos(a)*.82)
    def norme(k,j):
        a,b=ring(*rings[k],j-1),ring(*rings[k],j+1)
        c,d=ring(*rings[max(0,k-1)],j),ring(*rings[min(len(rings)-1,k+1)],j)
        u=tuple(b[i]-a[i] for i in range(3));v=tuple(d[i]-c[i] for i in range(3))
        w=(u[1]*v[2]-u[2]*v[1],u[2]*v[0]-u[0]*v[2],u[0]*v[1]-u[1]*v[0]);l=sqrt(sum(i*i for i in w))
        return tuple(i/l for i in w)
    def teinte(k,j):
        a=tau*j/n;y,r=rings[k]
        # Smooth stress marks on crease and weighted lower bulge; persistent cloth tone across faces.
        t=.97+.045*cos(3*a+mode*.8)+.025*cos(7*a)+.035*sin(pi*min(1,y/.70))-.07*exp(-y/.08)
        return melange(col,t)
    for i in range(len(rings)-1):
        y,r=rings[i];Y,R=rings[i+1]
        for j in range(n):
            a=ring(y,r,j);b=ring(y,r,j+1);c=ring(Y,R,j+1);d=ring(Y,R,j)
            if DETAIL:
                m.face([a,b,c,d],mat=ÉTOFFE,tons=[teinte(i,j),teinte(i,j+1),teinte(i+1,j+1),teinte(i+1,j)],normales=[norme(i,j),norme(i,j+1),norme(i+1,j+1),norme(i+1,j)])
            else:
                tone=1+.09*sin(j*2.3)+(.04 if i>3 else -.06)
                m.face([a,b,c,d],mat=ÉTOFFE,tons=[melange(col,tone*.90),melange(col,tone*.94),melange(col,tone*1.04),melange(col,tone*1.02)])
    m.face([ring(*rings[0],j) for j in reversed(range(n))],col,ÉTOFFE)
    m.face([ring(*rings[-1],j) for j in range(n)],col,ÉTOFFE)
    # The tie is a true slender torus, not a solid disc; it presses the gathered folds.
    tour(m,(0,.63,0),[(.012*sin(tau*i/8),.142+.012*cos(tau*i/8)) for i in range(9)],NOIX,ÉTOFFE,24,doux=-1.0)
    if DETAIL:
        # A visible side seam and short stitch marks, tighter where mouth is gathered.
        j=round(n*3/16);points=[ring(y,r,j) for y,r in rings];m.courbe(points,.008,melange(col,.68),ÉTOFFE,7)
        for i in range(8):
            y=.13+i*.058;idx=next(k for k in range(len(rings)-1) if rings[k][0]<=y<=rings[k+1][0]); t=(y-rings[idx][0])/(rings[idx+1][0]-rings[idx][0]);a,b=ring(*rings[idx],j),ring(*rings[idx+1],j);x,yy,z=tuple((1-t)*a[k]+t*b[k] for k in range(3));
            m.poutre((x-.013,yy,z+.004),(x+.013,yy+.015,z-.004),.008,LIN_C,ÉTOFFE)
        m.courbe([(-.13,.63,0),(-.20,.67,.055),(-.24,.61,.09),(-.17,.57,.10)],.011,NOIX,ÉTOFFE,7)
        m.courbe([(.12,.63,0),(.20,.64,.04),(.22,.58,.08)],.010,LIN,ÉTOFFE,6)
        m.taille_douce((0,.365,.235),(.16,.12,.02),LIN_C,ÉTOFFE,coupe=.012)
        for k in range(3):m.boule(((k-1)*.036,.36,.25),(.011,.013,.005),(TERRE_C,SAFRAN,NOIR)[mode%3],ÉTOFFE,7,4)


def mortier(m,mode):
    # Hero 3: concave stone bowl with coherent inner wall and worn upper lip.
    col=PIERRE if mode==0 else "827d73"
    prof=[(0,.21),(.02,.24),(.08,.255),(.19,.31),(.28,.35),(.34,.362),(.365,.36),(.365,.311),(.33,.305),(.23,.25),(.14,.16),(.13,.045)]
    tour(m,(0,0,0),prof,col,GRÈS,30,boucher=True,nuance=.055)
    m.fut((0,.129,0),(0,.14,0),.09,.09,SAFRAN,ÉTOFFE,20)
    with m.repere(0,.141,0):grain(m,mode,.105,25 if DETAIL else 8)
    # Pestle head and wood haft on a diagonal outside of the bowl, rests on lip and table.
    m.fut((-.18,.19,.02),(.31,.43,.06),.068,.046,NOIX,BOIS,16)
    m.boule((-.20,.183,.02),(.078,.062,.07),PIERRE,GRÈS,14,8)
    m.boule((.32,.435,.06),(.053,.052,.045),BOIS_D,BOIS,13,7)
    if DETAIL:
        tour(m,(0,.359,0),[(.006*sin(tau*i/8),.336+.009*cos(tau*i/8)) for i in range(9)],melange(col,1.12),GRÈS,36,doux=-1.0)
        for k in range(13):
            a=tau*k/13;r=.351
            # sparse flattening marks on rim, no random detached dust
            x=r*sin(a);z=r*cos(a)
            m.boule((x,.354+.003*sin(k),z),(.015,.007,.013),melange(col,.75+.05*(k%4)),GRÈS,8,4)
        for j in range(7):
            a=tau*j/7;r=.252
            m.courbe([(r*sin(a),.081,r*cos(a)),((r+.025)*sin(a+.03),.155,(r+.025)*cos(a+.03))],.006,melange(col,.73),GRÈS,6)


def coupelle(m,mode):
    col=("c8bfa1",PETROLE,TERRE_C)[mode%3]
    tour(m,(0,0,0),[(0,.065),(.027,.10),(.075,.145),(.089,.146),(.09,.127),(.065,.11),(.035,.035)],col,ÉMAIL,22,boucher=True,nuance=.025)
    m.fut((0,.035,0),(0,.040,0),.068,.068,(SAFRAN,TERRE_C,CREME)[mode%3],ÉTOFFE,16)
    with m.repere(0,.041,0):grain(m,mode,.063,15 if DETAIL else 5)


def carte(m,mode):
    # Folded paper or small open notebook with binding, page thickness and ink-like strokes.
    m.taille_douce((0,.018,0),(.36,.035,.28),NOIX,BOIS,coupe=.015)
    for i in range(2):
        x=(i-.5)*.177;m.taille_douce((x,.047,0),(.175,.025,.256),LIN_C,ÉTOFFE,coupe=.012)
        if DETAIL:
            for k in range(5):
                y=-.086+k*.037;m.poutre((x-.058,.063,y),(x+.058-.012*(k%2),.063,y),.006,OMBRE,ÉTOFFE)
            for k in range(3):m.poutre((x-.083,.035+k*.006,.130),(x+.081,.035+k*.006,.130),.003,CREME,ÉTOFFE)
    m.courbe([(0,.069,-.12),(0,.072,0),(0,.069,.12)],.009,NOIX,ÉTOFFE,6)


def armoire(m,mode):
    # Hero 2: joined wood spice cabinet with framed shallow drawers, three shelf bands.
    width=3.10;depth=.96;h=2.40
    for x in (-1.45,1.45):
        for z in (-.37,.37):m.taille_douce((x,1.13,z),(.15,2.26,.15),NOIX,BOIS,coupe=.025,k=1)
    m.taille_douce((0,.13,0),(3.10,.17,.94),BOIS_D,BOIS,coupe=.032)
    m.taille_douce((0,1.24,-.43),(2.87,2.19,.10),PETROLE if mode==0 else OMBRE,BOIS,coupe=.025)
    for x in (-1.43,1.43):m.taille_douce((x,1.23,0),(.11,2.14,.76),BOIS_D,BOIS,coupe=.02)
    for y in (.72,1.45,2.15,2.30):m.taille_douce((0,y,0),(3.02,.105,.91),MIEL,BOIS,coupe=.025)
    for j in range(2):
        for i in range(5):
            x=(i-2)*.56;y=.33+j*.22
            m.taille_douce((x,y,.18),(.53,.205,.48),BOIS_D if (i+j+mode)%3 else OMBRE,BOIS,coupe=.016,k=0)
            if DETAIL:
                # raised bead edging, recessed face panel and real brass loop/pins
                cadre(m,x,y,.428,.49,.165,.029,MIEL,profondeur=.024)
                m.taille_douce((x,y,.427),(.39,.112,.026),melange(MIEL,.70),BOIS,coupe=.012,k=0)
            m.courbe([(x-.058,y,.46),(x-.048,y+.032,.48),(x+.048,y+.032,.48),(x+.058,y,.46)],.014,CUIVRE_T,FER,8)
            if DETAIL:
                for e in (-1,1):m.boule((x+e*.058,y,.461),(.023,.023,.009),melange(CUIVRE_T,.8),FER,10,5)
    m.taille_douce((0,2.37,0),(3.16,.14,.98),NOIX,BOIS,coupe=.033,k=0)
    if DETAIL:
        for z in (-.40,.43):m.poutre((-1.44,2.26,z),(1.44,2.26,z),.050,MIEL,BOIS)
        # Pegs with different end-grain tones, near true structural joints.
        for x in (-1.45,1.45):
            for y in (.19,.72,1.45,2.15,2.26):m.fut((x,y,.434),(x,y,.458),.023,.022,melange(MIEL,.64),BOIS,12)
        for i in range(4):
            x=(i-1.5)*.69
            m.poutre((x-.30,.775,.452),(x+.30,.775,.452),.012,melange(MIEL,1.15),BOIS)


def comptoir(m,mode):
    # low display with assembled framed front, tray wells, sample bowls and original jars.
    for x in (-1.35,1.35):
        for z in (-.42,.42):m.taille_douce((x,.49,z),(.15,.98,.15),NOIX,BOIS,coupe=.026)
    m.taille_douce((0,.15,0),(2.83,.16,1.0),BOIS_D,BOIS,coupe=.032)
    m.taille_douce((0,.58,-.40),(2.72,.79,.11),PETROLE,BOIS,coupe=.022)
    for x in (-1.32,1.32):m.taille_douce((x,.60,0),(.11,.76,.82),BOIS_D,BOIS,coupe=.02)
    if DETAIL:
        for i in range(4):
            x=(i-1.5)*.66;cadre(m,x,.57,.395,.60,.60,.045,MIEL,profondeur=.035)
            m.taille_douce((x,.57,.395),(.48,.47,.055),OMBRE,BOIS,coupe=.016)
    m.taille_douce((0,1.02,0),(2.96,.18,1.12),MIEL,BOIS,coupe=.046,k=0)
    if DETAIL:
        # Polished near edge catches the light: long bevel followed by lighter trace, not fake floating dirt.
        m.poutre((-1.43,1.075,.555),(1.43,1.075,.555),.018,melange(MIEL,1.20),BOIS)
        for i in range(5):m.boule(((i-2)*.12,1.113,.10+.02*sin(i)),(.014,.007,.012),SAFRAN,ÉTOFFE,7,4)
        for e in (-1,1):
            m.courbe([(e*1.21,1.129,.47),(e*1.29,1.139,.47),(e*1.38,1.135,.49)],.018,MIEL,BOIS,7)


def etabli(m,mode):
    # Broad mortaring and packing table, true stone slab held by four wood posts and rails.
    for x in (-1.26,1.26):
        for z in (-.43,.43):m.taille_douce((x,.49,z),(.16,.98,.16),NOIX,BOIS,coupe=.025)
        m.poutre((x,.28,-.43),(x,.28,.43),.10,BOIS_D,BOIS)
    for z in (-.43,.43):m.poutre((-1.26,.28,z),(1.26,.28,z),.105,BOIS_D,BOIS)
    m.taille_douce((0,1.005,0),(2.84,.17,1.16),MIEL,BOIS,coupe=.04,k=0)
    m.taille_douce((-.72,1.115,-.02),(1.18,.065,.98),PIERRE,GRÈS,coupe=.028,k=0)
    if DETAIL:
        with m.repere(-.92,1.154,.30):grain(m,mode,.11,18)
        with m.repere(.18,1.099,.02):grain(m,(mode+1)%3,.09,9)
        m.taille_douce((1.11,1.11,.38),(.34,.035,.23),LIN_C,ÉTOFFE,coupe=.02)
        for y in (.25,.32):
            for x in (-1.26,1.26):m.boule((x,y,.517),(.023,.023,.010),melange(MIEL,.58),BOIS,9,5)
        m.poutre((-1.36,1.047,.58),(1.36,1.047,.58),.016,melange(MIEL,1.24),BOIS)


def panneau(m,mode):
    m.taille_douce((0,0,-.045),(1.90,1.05,.12),NOIX,BOIS,coupe=.04);cadre(m,0,0,.031,1.78,.93,.045,MIEL,profondeur=.033)
    for i in range(3):
        x=(i-1)*.50;col=(LIN_C,SAFRAN,TERRE_C)[(i+mode)%3]
        m.courbe([(x,-.32,.09),(x+.02,-.05,.09),(x-.02,.22,.09)],.015,BOIS_D,BOIS,8)
        for j in range(4):
            for e in (-1,1):
                y=-.12+j*.09;m.boule((x+e*.052,y,.112),(.053,.020,.023),col,ÉTOFFE,10,6)
        if DETAIL:
            m.couronne(x,-.28,.09,.028,.009,LIN,ÉTOFFE,12)
            m.taille_douce((x,-.40,.06),(.28,.065,.025),LIN,ÉTOFFE,coupe=.008)


def repas(m,mode):
    for x in (-.27,.27):
        with m.repere(x,0,0):tour(m,(0,0,0),[(0,.095),(.03,.13),(.13,.15),(.14,.125),(.035,.06)],CREME,ÉMAIL,22,boucher=False,nuance=.025)
    m.taille_douce((0,.03,.20),(.44,.055,.23),LIN,ÉTOFFE,coupe=.028)
    if DETAIL:
        for x in (-.28,.28):
            with m.repere(x,0,-.30):tour(m,(0,0,0),[(0,.055),(.02,.065),(.16,.071),(.174,.068),(.17,.055),(.035,.045)],PETROLE,ÉMAIL,18,boucher=True,nuance=.025)
        m.courbe([(-.45,.025,.17),(-.28,.028,.17),(-.22,.025,.19)],.012,MIEL,BOIS,7)
        m.courbe([(.45,.025,.17),(.28,.028,.17),(.22,.025,.19)],.012,MIEL,BOIS,7)



def coussin_pique(m,c,w,d,h,col):
    # Rounded superellipse profile: thick sidewalls and tension-soft top, not an inset cube.
    cx,cy,cz=c;n=24;rings=[(-.50,.69),(-.32,.93),(0,1.0),(.30,.93),(.50,.70)]
    def pt(k,j):
        yy,r=rings[k];a=tau*j/n;co,si=sin(a),cos(a)
        return (cx+r*w*.5*(1 if co>=0 else -1)*abs(co)**.46,cy+h*yy,cz+r*d*.5*(1 if si>=0 else -1)*abs(si)**.46)
    def normale(k,j):
        a,b=pt(k,j-1),pt(k,j+1);c,d=pt(max(0,k-1),j),pt(min(len(rings)-1,k+1),j)
        u=tuple(b[i]-a[i] for i in range(3));v=tuple(d[i]-c[i] for i in range(3));w=(u[1]*v[2]-u[2]*v[1],u[2]*v[0]-u[0]*v[2],u[0]*v[1]-u[1]*v[0]);l=sqrt(sum(i*i for i in w))
        return tuple(i/l for i in w)
    for i in range(len(rings)-1):
        for j in range(n):
            shade=.86+.11*cos(tau*j/n)**2;shaden=.86+.11*cos(tau*(j+1)/n)**2
            m.face([pt(i,j),pt(i,j+1),pt(i+1,j+1),pt(i+1,j)],mat=ÉTOFFE,tons=[melange(col,shade),melange(col,shaden),melange(col,shaden+.12),melange(col,shade+.12)],normales=[normale(i,j),normale(i,j+1),normale(i+1,j+1),normale(i+1,j)])
    m.face([pt(0,j) for j in range(n-1,-1,-1)],melange(col,.83),ÉTOFFE)
    m.face([pt(len(rings)-1,j) for j in range(n)],melange(col,1.06),ÉTOFFE)
    # The piping follows the compressed seam around the middle contour.
    m.courbe([pt(2,j) for j in range(n+1)],.007,LIN_C if col!=LIN_C else MIEL,ÉTOFFE,6)


def lit_artisan(m,mode):
    w,d,h=(1.56,2.12,1.38) if mode==0 else (1.25,1.98,1.22)
    wood=NOIX if mode==0 else BOIS_D;cloth=PETROLE if mode==0 else TERRE_C
    # Visible joinery: four end posts, longitudinal rails, cross rails and dowel faces.
    for e in (-1,1):
        for z in (-d*.5+.09,d*.5-.09):
            ht=h if z<0 else .60
            m.taille_douce((e*(w*.5-.09),ht*.50,z),(.15,ht,.15),wood,BOIS,coupe=.026,k=1)
            m.taille_douce((e*(w*.5-.09),ht-.05,z),(.17,.075,.17),MIEL,BOIS,coupe=.022)
            m.fut((e*(w*.5-.005),.40,z),(e*(w*.5+.002),.40,z),.023,.022,melange(MIEL,.70),BOIS,12)
        m.taille_douce((e*(w*.5-.07),.33,0),(.13,.25,d-.12),wood,BOIS,coupe=.024,k=2)
    for z in (-d*.5+.095,d*.5-.095):m.taille_douce((0,.33,z),(w-.17,.25,.13),wood,BOIS,coupe=.024,k=0)
    m.taille_douce((0,.47,0),(w-.18,.14,d-.18),MIEL,BOIS,coupe=.033,k=0)
    # Headboard two identities: open shaped slats or paneled alcove with arch motif.
    m.taille_douce((0,h-.10,-d*.5+.09),(w-.16,.12,.12),NOIX,BOIS,coupe=.023,k=0)
    if mode==0:
        for i in range(5):
            x=(i-2)*(w-.31)/5
            m.taille_douce((x,(h+.45)*.5,-d*.5+.09),(.11,h-.55,.09),MIEL,BOIS,coupe=.026,k=1)
    else:
        m.taille_douce((0,(h+.46)*.5,-d*.5+.08),(w-.20,h-.52,.11),BOIS_D,BOIS,coupe=.03,k=0)
        cadre(m,0,(h+.46)*.5,-d*.5+.145,w-.33,h-.64,.042,MIEL,profondeur=.029)
        for i in range(3):
            x=(i-1)*(w-.36)/3;m.courbe([(x-.11,.63,-d*.5+.17),(x,.91,-d*.5+.17),(x+.11,.63,-d*.5+.17)],.012,MIEL,BOIS,6)
    coussin_pique(m,(0,.59,0),w-.16,d-.20,.23,LIN_C)
    # Hand-sewn wool blanket: draped side edges, slightly irregular folds, coherent hem.
    nx,nz=12,14
    x0=-w*.47;x1=w*.47;z0=-d*.20;z1=d*.44
    def pl(i,j):
        u=i/nx;v=j/nz;x=x0+(x1-x0)*u;z=z0+(z1-z0)*v
        drop=(abs(2*u-1)**8)*.13 + (v**10)*.075
        yy=.738-drop+.012*sin(6*pi*u+2.3*v)+.007*cos(6*pi*v+u)
        return (x,yy,z)
    for i in range(nx):
        for j in range(nz):
            ps=[pl(i,j),pl(i+1,j),pl(i+1,j+1),pl(i,j+1)]
            k=.92+.07*cos(i*1.1+j*.73);col=LIN_C if j in (1,12) else cloth
            m.face(ps[::-1],mat=ÉTOFFE,tons=[melange(col,k+.02),melange(col,k+.08),melange(col,k+.04),melange(col,k)])
            m.face([(x,y-.012,z) for x,y,z in ps],melange(col,.93),ÉTOFFE)
    # Close four cloth edges with thickness and top normals outward; the trim follows the draped mesh.
    perimeter=([pl(i,0) for i in range(nx+1)]+[pl(nx,j) for j in range(1,nz+1)]+[pl(i,nz) for i in range(nx-1,-1,-1)]+[pl(0,j) for j in range(nz-1,-1,-1)])
    for a,b in zip(perimeter,perimeter[1:]):m.face([a,b,(b[0],b[1]-.012,b[2]),(a[0],a[1]-.012,a[2])],LIN_C,ÉTOFFE)
    m.courbe(perimeter,.008,LIN_C,ÉTOFFE,6)
    # Gentle compression of stuffed pillows, one or two according to width.
    for x in ((-.35,.35) if mode==0 else (0,)):
        coussin_pique(m,(x,.78,-d*.34),w*.41 if mode==0 else w*.65,d*.23,.17,LIN_C)
    # Tiny tassels and visible handholds at the foot of the blanket.
    for i in range(13):
        x=x0+(x1-x0)*i/12;q=pl(i,nz);m.poutre(q,(q[0],q[1]-.038,q[2]+.012),.009,LIN_C,ÉTOFFE)


def construit():
    d=Interieur(100728,"Les trois terres d’aromates","Porte des trois terres",SEUIL,DEHORS,ambiance="boutique",recul=2.40)
    d.plan.update(court="Trois terres",superpose=True,largeur_entree=.88,largeur_sortie=.88,portee=3.5,accueil=1.71,regard=-.11,orientation_accueil=-1.52,
        eclairage={"fond":"bdaf95","ambiant":"d3c3a3","energie":.26,"brume":"d0b998","densite":.0017,"lueur":.33},
        axe=[[0,0],[0,-1.71],[0,-3.75],[-10.58,-3.75],[-10.58,-6.40]],
        parcours=[[0,-3.75,0],[-10.58,-3.75,0],[-10.58,-6.40,0],[-9.25,-6.40,0],[-1.15,-6.40,H0],[-.20,-6.40,H0],[-.20,-3.95,H0],
           [0,-3.95,H0],[-6.50,-3.95,H0],[0,-3.95,H0],[-.20,-3.95,H0],[-.20,-6.40,H0],[-1.15,-6.40,H0],[-9.25,-6.40,0],[-10.58,-6.40,0],[-10.58,-3.75,0],[0,-3.75,0],[0,-1.42,0]])
    f=X-.145;r=ZR+.12;mid=(ZR+ZF)/2;dep=ZF-ZR
    sol(d,-f,-2.2,r,.025,teintes=PAV,mat=GRÈS,module=(.72,.50),joindre=.008)
    sol(d,2.2,f,r,.025,teintes=PAV,mat=GRÈS,module=(.72,.50),joindre=.008)
    sol(d,-2.2,2.2,r,.025,teintes=("ab9270","b49b79","c0a885","bfa384"),mat=GRÈS,module=(.57,.57),joindre=.006)
    for niveau,y,h in [(0,0,H0-.16),(1,H0,H-.15)]:
        baies=[Baie(-7.3,2.25,1.55,1.58,"jour","AromatesF"+str(niveau)+"A",BLEU),Baie(7.3,2.25,1.55,1.58,"jour","AromatesF"+str(niveau)+"B",BLEU)]
        if niveau==0:baies.insert(1,huis(0,DOOR_W,DOOR_H,ferme=True,couleur=BLEU))
        else:baies.insert(1,Baie(0,1.47,1.90,1.58,"jour","AromatesF"+str(niveau)+"C",BLEU))
        mur(d,0,ZF,2*X,h,y=y,a=pi,ep=.24,baies=baies,ton=("d7c2a0","e1d3b5")[niveau],bois=BLEU,lambris=.86)
        mur(d,0,ZR,2*X,h,y=y,ep=.24,ton=("c6a889","d5c2a5")[niveau],bois=BOIS_D,lambris=.81)
        for s in (-1,1):
            mur(d,s*X,mid,dep,h,y=y,a=s*pi/2,ep=.24,ton=("d4ba9e","ddcbb1")[niveau],bois=BLEU,lambris=.80)
    hx0,hx1,hz0,hz1=-10.0,-1.15,-7.65,-5.15
    for x0,x1,z0,z1 in [(-f,f,r,hz0),(-f,f,hz1,.025),(-f,hx0,hz0,hz1),(hx1,f,hz0,hz1)]:
        sol(d,x0,x1,z0,z1,y=H0,teintes=LAMES,mat=BOIS,module=(2.45,.30),joindre=.005)
        poutres(d,x0,x1,z0,z1,H0-.26,ton=BOIS_D,portee=1.92,aisseliers=False)
    escalier(d,-9.25,hx1,-6.40,1.66,H0,n=28,ouvert=False,retour=None,couleur=BLEU)
    g=d.lot("GardeAromates","Charpente")
    for z in (hz0+.09,hz1-.09):
        with g.repere((hx0+hx1)/2,H0,z):garde(g,hx1-hx0,barre=BLEU,ornes=False)
        d.bloc(((hx0+hx1)/2,H0+.53,z),(hx1-hx0,1.06,.12),plan=False)
    with g.repere(hx0,H0,(hz0+hz1)/2,pi/2):garde(g,hz1-hz0,barre=BLEU,ornes=False)
    d.bloc((hx0,H0+.53,(hz0+hz1)/2),(.12,1.06,hz1-hz0),plan=False)
    poutres(d,-f,f,r,ZF-.13,H0+H-.19,ton=BOIS_D,portee=1.8,aisseliers=True)














    def serie(nom,fn,mode,x,z,y,w,p,h,a=0.):
        d.serie(nom,(x,y,z),a,fn,mode);c,s=abs(cos(a)),abs(sin(a));d.bloc((x,y+h*.5,z),(w*c+p*s,h,w*s+p*c))
    def meuble(s,x,z,y,a=0.):return placer(d,s,x,z,y,a)
    def poser(nom,fn,mode,x,z,y,a,lx,ly,lz,local_a=0.):
        ca,sa=cos(a),sin(a);xx=x+ca*lx-sa*lz;zz=z+sa*lx+ca*lz
        d.serie(nom+str(mode),(xx,y+ly,zz),a+local_a,fn,mode)
    def meuble_metier(nom,fn,mode,x,z,y,w,p,h,a=0.):
        serie(nom,fn,mode,x,z,y,w,p,h,a)
        if fn is armoire:
            for j,ly in enumerate((.776,1.506)):
                for i in range(6):poser("PotTerres",pot,(i+j+mode)%3,x,z,y,a,(i-2.5)*.45,ly,.06 if i%2 else -.11)
        elif fn is comptoir:
            for i in range(4):
                k=(i+mode)%3;lx=(i-1.5)*.65
                poser("PotTerres",pot,k,x,z,y,a,lx,1.115,-.25);poser("CoupeTerres",coupelle,k,x,z,y,a,lx,1.115,.26)
        elif fn is etabli:
            poser("MortierTerres",mortier,mode,x,z,y,a,-.72,1.155,-.02)
            poser("SachetTerres",sachet,(mode+1)%3,x,z,y,a,.30,1.095,-.23)
            poser("PotTerres",pot,(mode+2)%3,x,z,y,a,.92,1.096,-.14)
            poser("CarteTerres",carte,mode,x,z,y,a,.72,1.095,.27)
            poser("CoupeTerres",coupelle,mode,x,z,y,a,.06,1.10,.25)
    # The customer's line of sight meets the display front rather than its flank.
    meuble_metier("ComptoirTerres0",comptoir,0,4.70,-1.95,0,2.96,1.12,1.68,pi/2)
    meuble_metier("ComptoirTerres1",comptoir,1,-4.30,-1.80,0,2.96,1.12,1.68,-pi/2)
    meuble_metier("ArmoireTerres0",armoire,0,8.35,-1.48,0,3.16,.98,2.44,pi)
    meuble_metier("ArmoireTerres1",armoire,1,-8.25,-1.48,0,3.16,.98,2.44,pi)
    meuble_metier("EtabliMortier0",etabli,0,4.80,-4.85,0,2.84,1.16,1.84)
    meuble_metier("EtabliMortier1",etabli,1,7.88,-7.42,0,2.84,1.16,1.84)
    meuble_metier("ArmoireTerres0",armoire,0,10.06,-4.04,0,3.16,.98,2.44,pi/2)
    meuble_metier("ComptoirTerres1",comptoir,1,-6.10,-4.77,0,2.96,1.12,1.68)
    meuble(Meuble("banc","coffre_siege",1.55,.56,.52,728001,PALETTE),1.25,-3.40,0)
    meuble(Meuble("rangement","coffre",1.55,.65,.68,728002,PALETTE),-6.38,-8.36,0)
    for i,(x,z) in enumerate([(10.10,-6.60),(10.05,-7.45),(9.49,-8.24),(2.75,-8.37),(1.85,-8.37),(-4.20,-8.35),(-5.09,-8.35)]):
        serie("SachetTerres"+str(i%3),sachet,i%3,x,z,0,.68,.58,.72)
    # Private upper floor: two distinct beds, a privacy screen, shared dining and secondary work.
    if DETAIL:
        serie("LitArtisanTerres0",lit_artisan,0,-8.0,-1.68,H0,1.56,2.12,1.38,pi/2)
        serie("LitArtisanTerres1",lit_artisan,1,-4.70,-1.72,H0,1.25,1.98,1.22,pi/2)
    else:
        meuble(Meuble("lit","montants",1.56,2.12,1.38,728003,LOGIS),-8.0,-1.68,H0,pi/2)
        meuble(Meuble("lit","alcove",1.25,1.98,1.22,728004,LOGIS),-4.70,-1.72,H0,pi/2)
    meuble(Meuble("rangement","coffre",1.32,.66,.68,728005,LOGIS),-6.2,-2.70,H0)
    d.serie("CarteTerres0",(-6.20,H0+.686,-2.70),0,carte,0)
    meuble(Meuble("table","pied_central",1.76,1.16,.88,728006,LOGIS),-1.42,-1.65,H0)
    d.serie("RepasTerres",(-1.42,H0+.886,-1.65),0,repas,0)
    meuble(Meuble("banc","coffre_siege",1.64,.52,.52,728007,LOGIS),-1.42,-2.82,H0)
    meuble(Meuble("rangement","commode",1.62,.65,1.09,728008,LOGIS),2.35,-1.55,H0,pi/2)
    d.serie("PotTerres1",(2.35,H0+1.096,-1.55),pi/2,pot,1)
    d.serie("CoupeTerres2",(2.35,H0+1.096,-1.94),pi/2,coupelle,2)
    meuble_metier("ArmoireTerres1",armoire,1,9.23,-2.12,H0,3.16,.98,2.44,pi/2)
    meuble_metier("EtabliMortier1",etabli,1,5.88,-5.75,H0,2.84,1.16,1.84)
    meuble_metier("ComptoirTerres0",comptoir,0,9.20,-6.82,H0,2.96,1.12,1.68,pi/2)
    for i,(x,z) in enumerate([(9.93,-4.22),(9.93,-4.98),(8.18,-8.34),(7.53,-8.34),(-6.05,-8.35),(-5.16,-8.35)]):
        serie("SachetTerres"+str(i%3),sachet,i%3,x,z,H0,.68,.58,.72)
    meuble(Meuble("banc","coffre_siege",1.55,.52,.52,728009,LOGIS),-3.40,-8.32,H0)
    meuble(Meuble("rangement","coffre",1.48,.65,.70,728010,LOGIS),-7.75,-8.32,H0)
    # Crafted room screen beside sleeping alcoves, with clear circulation at the foot.
    t=d.lot("DecorAromates","Ornements")
    for z in (-.90,-2.15):t.taille_douce((-6.15,H0+.96,z),(.11,1.92,.11),NOIX,BOIS,coupe=.022)
    for y in (.23,1.78):t.poutre((-6.15,H0+y,-.90),(-6.15,H0+y,-2.15),.085,MIEL,BOIS)
    for k in range(6):
        z=-.97-k*.22;t.taille_douce((-6.15,H0+1.0,z),(.055,1.43,.17),OMBRE if k%2 else PETROLE,BOIS,coupe=.016,k=1)
    d.bloc((-6.15,H0+.96,-1.525),(.15,1.92,1.36),plan=True)
    # Distinct hand-finished textile band and foot-worn color near the living space.
    for j in range(9):
        for i in range(-3,4):
            x=i*.28+.90;z=-1.65-j*.16
            t.taille_douce((x,H0+.018,z),(.25,.015,.14),TERRE_C if (i+j)%3==0 else PETROLE,ÉTOFFE,coupe=.010)
            if DETAIL and (i in (-3,3) or j in (0,8)):t.poutre((x-.11,H0+.027,z),(x+.11,H0+.027,z),.009,LIN_C,ÉTOFFE)
    for y,x,z,a,k,hy in [(0,-.8,-8.828,0,0,1.70),(0,-10.90,-2.05,-pi/2,1,1.68),(0,10.90,-1.50,pi/2,2,1.70),(0,-3.05,-5.40,0,2,1.45),
              (0,-3.0,-.352,pi,1,2.16),(0,3.0,-.352,pi,2,2.16),(H0,-10.90,-1.55,-pi/2,1,1.36),(H0,-10.90,-3.75,-pi/2,2,1.36),(H0,10.90,-4.08,pi/2,1,1.36),(H0,-.3,-8.828,0,0,1.42)]:
        d.serie("PanneauTerres"+str(k),(x,y+hy,z),a,panneau,k)
    if DETAIL:
        for x,k in ((4.65,0),(7.20,1),(9.90,2)):
            d.serie("PanneauTerres"+str(k),(x,1.90,-8.828),0,panneau,k)
    # Visible point lights in differentiated zones; same setup in baseline/detail comparison.
    for y,h,centres in [(0,H0,[(-4.30,-1.8,1.8),(4.70,-1.95,3.0),(4.8,-4.85,3.1),(-6.10,-4.77,1.7),(7.88,-7.42,2.7),(10.06,-4.04,2.0),(-8.25,-1.48,1.4)]),(H0,H,[(-8.0,-1.68,1.6),(-4.70,-1.72,1.2),(-1.42,-1.65,1.8),(7.80,-2.1,2.0),(5.88,-5.75,2.2),(7.8,-6.82,1.4),(-3.4,-8.32,.9)])]:
        for k,(x,z,f) in enumerate(centres):
            h0=y+h-.66;d.serie("LanterneTerresH" if y else "LanterneTerresB",(x,h0,z),0,lanterne,.38,.45,teinte="f7d3a2");d.lumiere((x,h0-.239,z),"f7d3a2",5.1,f,.12)
    for y in (0,H0):
        for x in (-7.3,7.3):d.lumiere((x,y+2.10,-.62),"e3e5d7",4.0,1.1)
    stations=[("Seuil",0,-1.71,0),("Comptoir",3.30,-1.95,0),("Pots détail",3.48,-2.46,0),("Tiroirs",8.35,-3.05,0),("Mortier",2.76,-4.85,0),("Contrechamp",6.40,-3.65,0),("Sacs",8.30,-6.15,0),("Mélanges gauche",-6.10,-3.75,0),("Volée",-10.58,-6.40,0),
        ("Pesées",7.88,-6.14,0),("Cabinet droit",8.46,-4.04,0),("Palier",-.20,-6.40,H0),("Logis",-8.0,-3.18,H0),("Second lit",-4.70,-3.18,H0),("Repas",-1.42,-3.93,H0),("Commode",1.25,-1.55,H0),("Cabinet haut",7.68,-2.12,H0),("Mortier haut",3.85,-5.75,H0),("Sacs hauts",8.70,-4.35,H0),("Pots hauts",7.68,-6.82,H0),("Écran",-5.0,-3.48,H0),("Tiroirs bas",8.35,-2.62,0)]
    targets=[(4.70,1.44,-1.95),(4.70,1.34,-1.95),(4.70,1.38,-2.30),(8.35,1.25,-1.48),(4.08,1.39,-4.87),(4.08,1.38,-4.87),(10.10,.42,-6.60),(-5.775,1.38,-5.02),(-1.3,2.15,-6.40), (7.16,1.40,-7.44),(10.06,1.26,-4.04),(-1.42,H0+1.00,-1.65),(-8.0,H0+.82,-1.68),(-4.70,H0+.81,-1.72),(-1.42,H0+.94,-1.65),(2.35,H0+1.18,-1.55),(9.23,H0+1.25,-2.12),(5.16,H0+1.39,-5.77),(9.93,H0+.42,-4.22),(9.45,H0+1.40,-6.495),(-6.15,H0+.98,-1.525),(8.35,.55,-1.10)]
    for k,(nom,x,z,y) in enumerate(stations):
        d.repere(nom,x,z,y);d.vue(("arrivee","comptoir","pots-detail","tiroirs","mortier","contrechamp","sacs","melanges-gauche","escalier","pesees","cabinet-droit","palier","logis","lit2","repas","commode","cabinet-haut","mortier-haut","sacs-hauts","pots-hauts","ecran","tiroirs-bas")[k],(x,y+1.67,z),targets[k],72 if k==0 else (56 if k in (2,4,5,6,9,10,17,18,21) else 64))
    return d

def verifier(d):
    p=d.plan
    assert p["id"]==100728 and len(p["volees"])==1 and len(p["vues"])==22
    assert abs(sum(v*v for v in p["dehors"])-1)<1e-4
    for nom,lot in d.lots.items():assert lot.faces and len(lot.uv2)==len(lot.sommets),nom
    assert max(x+w/2 for x,z,w,dep,y in p["pieces"]) <= L/2
    assert min(z-dep/2 for x,z,w,dep,y in p["pieces"]) >= -D
    assert max(y for x,z,w,dep,y in p["pieces"])==H0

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
    fichier.write_text(json.dumps(d.plan,ensure_ascii=False,allow_nan=False,sort_keys=True,separators=(",",":"))+"\n",encoding="utf-8",newline="\n")
    print(CLE,len(objets),"lots",sum(len(l.faces) for l in d.lots.values()),"faces",flush=True)
if __name__=="__main__":main()
