"""R0004 - Atelier des Flotteurs de l'Aube, original noncanonical scene.
Blender --background --factory-startup --threads 1 --python-exit-code 1 --python interieur_r0004.py -- RACINE [--baseline]
"""
from math import cos,sin,pi,tau,sqrt
from pathlib import Path
import json,sys,bpy
ICI=Path(__file__).resolve().parent;sys.path.insert(0,str(ICI))
from interieurs_001_blender import Interieur,cercle,cadre,exemplaires
from ensembles_blender import preparer,livrer,SCENES,exporter
from charpente_logis import sol,mur,huis,Baie,poutres,escalier,garde,lanterne
from profils import tour
from surfaces import verifier_surfaces
from maillage import BOIS,GRÈS,FER,LAITON,ÉTOFFE,PLEIN,ÉMAIL,TERRE,CUIVRE,PATE,FRUIT,melange
from mobilier_variantes import Meuble,Palette,placer
CLE='r0004';SCENE='FlotteursR0004'
L,D=20.493715595,15.020686475;H0,H=4.593324588,3.543845068
SEUIL=(2565.683038330,1827.913638611);DEHORS=(.923879688,-.382683057);DOOR_W,DOOR_H=2.783401277,3.124509060
X=L/2-.20;ZF=-.125;ZR=-D+.18;DETAIL='--baseline' not in sys.argv
PINE='a58d66';DARK='3f5048';GREEN='527d73';TEAL='41686f';IRON='41464b';IVORY='e0d9b8';OCHRE='c79250';COPPER='b77752';BARK='705b47';RED='ad6154';LIN='c6b997';SEA='7798a0';BLUE='476b89';AMBER='b29767';SAND='b5aa94'
PAV=('8c999b','a5a7a1','9aabab','b6b8ad');WOOD=('b8ad92','c3b39a','b0a387','aba185')
WORK=Palette(DARK,PINE,TEAL,COPPER,IRON,IVORY);HOME=Palette('695441','c9b997','85947e','b78f54','516f77','e4ddc6')

def plank(m,p,size,ton=PINE,grain=0):m.taille_douce(p,size,ton,BOIS,coupe=.022,k=grain)

def rod(m,mode):
    ht=(2.51,2.77,2.33)[mode%3];tone=(BARK,OCHRE,GREEN)[mode%3];body=(.019,.016,.024)[mode%3]
    tour(m,(0,0,0),[(0,.043),(.022,.048),(.24,.044),(.29,.030),(.35,body),(ht*.62,body*.72),(ht-.20,body*.42),(ht,.004)],tone,BOIS,24 if DETAIL else 12,boucher=True,nuance=.045)
    tour(m,(0,.24,0),[(0,.045),(.032,.050),(.069,.043),(.091,.027)],DARK,BOIS,20,boucher=True)
    # Guides and reel are decorative, not a simulator or operating mechanism.
    for i,y in enumerate((.66,1.10,1.60,ht-.24)):
        rad=(.046,.034,.027,.016)[i];z=.045 if i<2 else .025
        m.poutre((0,y-.045,0),(0,y,z),.009,COPPER,LAITON);cercle(m,(0,y,z),(1,0,0),(0,1,0),rad,.0055,COPPER,LAITON,n=20 if DETAIL else 12)
    m.poutre((0,.47,0),(.072,.47,.004),.015,IRON,FER)
    with m.repere(.072,.42,.004,pi/2):
        tour(m,(0,0,0),[(0,.061),(.012,.076),(.034,.058),(.091,.058),(.112,.076),(.126,.059)],IRON,FER,24,boucher=True,nuance=.03)
        if DETAIL:
            for i in range(5):cercle(m,(0,.044+i*.010,0),(1,0,0),(0,0,1),.060,.003,LIN,ÉTOFFE,n=24,pans=5)
    if DETAIL:
        for y in (.026,.089,.15,.22):cercle(m,(0,y,0),(1,0,0),(0,0,1),.046,.004,COPPER,LAITON,n=20,pans=5)
        m.courbe([(0,.49,.038),(.012,.80,.060),(.006,1.12,.051),(0,1.6,.032),(0,ht-.24,.030)],.0024,LIN,ÉTOFFE,6)

def rod_rack(m,mode):
    # Open oblique display, scalloped top beam, real rod rests.
    w=3.10;d=.86
    for e in (-1,1):
        plank(m,(e*(w/2-.10),.12,0),(.23,.24,d),DARK,2)
        plank(m,(e*(w/2-.15),1.37,-.31),(.13,2.65,.16),DARK,2)
        m.poutre((e*(w/2-.15),.19,.33),(e*(w/2-.15),2.39,-.31),.045,PINE,BOIS)
    plank(m,(0,.24,-.02),(w-.17,.13,.69),PINE,0);plank(m,(0,1.24,-.24),(w-.22,.16,.12),DARK,0);plank(m,(0,2.49,-.29),(w-.18,.16,.15),GREEN,0)
    for i in range(6):
        x=(i-2.5)*.44;col=COPPER if i%2 else IVORY
        plank(m,(x,.39,-.07),(.30,.14,.24),BARK,0)
        m.courbe([(x+.095,1.308,-.245)]+[(x+.095*cos(pi*j/20),1.308,-.08+.095*sin(pi*j/20)) for j in range(21)]+[(x-.095,1.308,-.245)],.013,COPPER,LAITON,8)
        if DETAIL:
            m.boule((x,2.49,-.214),(.023,.023,.012),col,LAITON,10,6)
    if DETAIL:
        for e in (-1,1):
            for y in (.25,1.24,2.49):m.boule((e*1.40,y,-.217),(.025,.025,.014),COPPER,LAITON,10,6)

def float_shape(m,mode):
    # Distinct hollow pear, slim spindle, barrel cork silhouettes.
    rr=(.100,.067,.116)[mode%3];h=(.30,.45,.22)[mode%3];tone=(RED,BLUE,AMBER)[mode%3]
    tour(m,(0,0,0),[(0,.017),(.03,.022),(.065,rr*.58),(h*.46,rr),(h*.69,rr*.84),(h*.84,rr*.49),(h,.015)],tone,BOIS,32 if DETAIL else 14,boucher=True,nuance=.06)
    tour(m,(0,h*.46,0),[(0,rr+.001),(.028,rr*.988),(.031,rr*.984)],IVORY,BOIS,30,boucher=True,nuance=.035)
    tour(m,(0,h-.006,0),[(0,.013),(.060,.013),(.068,.008)],COPPER,LAITON,18,boucher=True)
    if DETAIL:cercle(m,(0,h+.075,0),(1,0,0),(0,1,0),.021,.005,IRON,FER,n=16)

def tackle_tray(m,mode):
    w,d=(.86,.52) if mode==0 else (1.14,.55)
    plank(m,(0,.024,0),(w,.048,d),BARK)
    for e in (-1,1):plank(m,(e*(w/2-.019),.073,0),(.038,.088,d),PINE,2);plank(m,(0,.073,e*(d/2-.018)),(w-.04,.088,.036),PINE)
    plank(m,(0,.066,0),(.032,.085,d-.05),PINE,2)
    if DETAIL:
        for e in (-1,1):m.boule((e*(w/2-.02),.115,-d/2+.065),(.012,.007,.012),COPPER,LAITON,8,4)

def counter(m,mode):
    w=3.50;d=1.28
    for e in (-1,1):
        for z in (-.49,.49):plank(m,(e*1.59,.48,z),(.20,.96,.20),DARK,2)
    plank(m,(0,.92,0),(w,.14,d),PINE);plank(m,(0,.27,-.12),(w-.20,.095,d-.28),BARK)
    # Recessed front panels, side bevels and metal handles.
    for i in range(3):
        x=(i-1)*1.03;plank(m,(x,.57,.53),(.99,.50,.10),GREEN,2);plank(m,(x,.57,.597),(.80,.34,.032),DARK)
        m.courbe([(x-.11,.61,.618),(x-.092,.65,.665),(x+.09,.65,.665),(x+.11,.61,.618)],.014,COPPER,LAITON,8)
        if DETAIL:
            for e in (-1,1):m.boule((x+e*.39,.42,.611),(.012,.012,.007),OCHRE,LAITON,8,4)
    with m.repere(0,.984,.43):m.taille_douce((0,.027,0),(.65,.04,.22),IVORY,ÉTOFFE,coupe=.012,k=0)

def net_frame(m,mode):
    w=3.42;h=2.38
    for e in (-1,1):
        plank(m,(e*(w/2-.10),.1,0),(.25,.20,1.16),DARK,2);plank(m,(e*(w/2-.12),1.23,-.14),(.16,2.30,.18),BARK,2)
        m.poutre((e*(w/2-.12),.20,.42),(e*(w/2-.12),1.35,-.14),.046,PINE,BOIS)
    plank(m,(0,2.34,-.14),(w,.16,.18),GREEN);plank(m,(0,.58,-.14),(w-.12,.13,.17),DARK)
    # The cloth hangs with drape and visibly woven diamonds; sparse knots in detailed version.
    cols=12 if DETAIL else 8;rows=8 if DETAIL else 6
    def pt(i,j):
        u=i/cols;v=j/rows;return(-1.43+2.86*u+.045*sin(pi*v)*sin(tau*u),.69+1.54*v-.19*sin(pi*u)*sin(pi*v),-.04+.37*sin(pi*u)*sin(pi*v)+.040*cos(tau*u+pi*v))
    for j in range(rows):
        for i in range(cols):
            for a,b in [(pt(i,j),pt(i+1,j+1)),(pt(i+1,j),pt(i,j+1))]:m.courbe([a,tuple((x+y)*.5 for x,y in zip(a,b)),b],.010,'a39b7b' if (i+j)%3 else '9b8e73',ÉTOFFE,6)
    if DETAIL:
        for j in range(1,rows):
            for i in range(1,cols):m.boule(pt(i,j),(.015,.016,.017),AMBER,ÉTOFFE,8,4)
    # Edge lines support the textile, with tied loops around the rails, not a floating lattice.
    for j in (0,rows):m.courbe([pt(i,j) for i in range(cols+1)],.014,LIN,ÉTOFFE,7)
    for i in (0,cols):m.courbe([pt(i,j) for j in range(rows+1)],.014,LIN,ÉTOFFE,7)
    for i in range(0,cols+1,2):
        x,y,z=pt(i,rows);cercle(m,(x,2.34,-.14),(0,1,0),(0,0,1),.126,.013,LIN,ÉTOFFE,n=24,pans=7);m.poutre((x,y,z),(x,2.214,-.14),.012,LIN,ÉTOFFE)
        x,y,z=pt(i,0);cercle(m,(x,.58,-.14),(0,1,0),(0,0,1),.126,.012,LIN,ÉTOFFE,n=24,pans=7);m.poutre((x,y,z),(x,.706,-.14),.012,LIN,ÉTOFFE)
    for x in (-1.17,-.55,.55,1.17):m.courbe([(x,2.170,.43),(x+.014,2.22,.13),(x,2.33,-.14)],.009,LIN,ÉTOFFE,7)
    for e in (-1,1):
        for y in (.59,2.34):m.boule((e*1.59,y,-.035),(.028,.028,.013),COPPER,LAITON,12,6)

def workbench(m,mode):
    w=3.38;d=1.32
    for e in (-1,1):
        for z in (-.48,.48):plank(m,(e*1.49,.48,z),(.20,.96,.19),DARK,2)
        m.poutre((e*1.49,.20,-.44),(e*1.49,.75,.45),.039,PINE,BOIS)
    plank(m,(0,.94,0),(w,.14,d),PINE);plank(m,(0,.28,-.04),(w-.22,.10,d-.22),BARK)
    # Flat reels, cloth and bent wire guides on worktop.
    for i in range(3):
        x=1.10+i*.22;z=.29-.11*(i%2)
        tour(m,(x,1.012,z),[(0,.081),(.02,.094),(.04,.081),(.082,.081),(.104,.094),(.124,.081)],OCHRE,BOIS,24,boucher=True)
        if DETAIL:
            for j in range(3):cercle(m,(x,1.059+j*.014,z),(1,0,0),(0,0,1),.083,.004,LIN,ÉTOFFE,n=26)
    plank(m,(-.57,1.032,.39),(.65,.04,.36),BARK)
    m.courbe([(-.84,1.06,.32),(-.58,1.071,.41),(-.29,1.062,.31)],.009,IRON,FER,8)
    if DETAIL:
        for k in range(6):m.boule((-.80+k*.082,1.065,.51),(.012,.008,.012),COPPER,LAITON,10,5)

def crate(m,mode):
    w,d,h=((.94,.71,.67),(1.10,.78,.62),(.82,.66,.48),(.96,.68,.48))[mode%4]
    plank(m,(0,.069,0),(w-.025,.137,d-.025),BARK)
    for e in (-1,1):
        for z in (-d*.5+.045,d*.5-.045):plank(m,(e*(w*.5-.045),h*.5,z),(.083,h,.083),DARK,2)
        for j in range(4):
            y=.19+j*(h-.25)/3;plank(m,(0,y,e*(d*.5-.03)),(w-.06,.085,.055),PINE);plank(m,(e*(w*.5-.03),y,0),(.055,.085,d-.06),PINE,2)
    for i in range(3):
        with m.repere((i-1)*.25,.13,-.04):
            for y in (.1,.17,.24,.31):cercle(m,(0,y,0),(1,0,0),(0,0,1),.10,.025,LIN,ÉTOFFE,n=20)
    if DETAIL:
        for x in (-.34,.34):m.boule((x,h-.04,d*.5),(.018,.018,.008),IRON,FER,10,5)

def cabinet(m,mode):
    w=3.00;d=.98
    for e in (-1,1):plank(m,(e*(w/2-.065),1.37,0),(.13,2.74,d),DARK,2)
    plank(m,(0,1.38,-.44),(w-.20,2.65,.10),GREEN,2)
    for y in (.14,.84,1.56,2.70):plank(m,(0,y,0),(w-.10,.12,d),PINE)
    if DETAIL:
        for x in (-1.37,1.37):
            for y in (.84,1.56,2.70):m.boule((x,y,.50),(.021,.021,.009),COPPER,LAITON,10,5)

def fish_panel(m,mode):
    plank(m,(0,0,-.045),(1.72,.92,.13),DARK)
    cadre(m,0,0,.026,1.64,.86,.06,PINE,profondeur=.033)
    if mode==1:
        for j in range(3):
            yy=(j-1)*.19;m.courbe([(-.63+1.26*k/28,yy+.045*sin(tau*k/14+j*.7),.070) for k in range(29)],.021,IVORY if j==1 else SEA,BOIS,8)
        for x in (-.40,.41):
            m.courbe([(x-.04,.24,.062),(x,.31,.089),(x+.045,.24,.062)],.021,OCHRE,BOIS,8)
        return
    if mode==2:
        for x,c in [(-.39,RED),(0,BLUE),(.39,OCHRE)]:
            m.boule((x,-.06,.08),(.092,.20,.034),c,BOIS,20,10);m.courbe([(x,-.245,.087),(x,.17,.090),(x,.26,.085)],.013,IVORY,BOIS,7)
        return
    # Original carved fish emblem: cutout with a sculpted central crest and tail.
    pts=[(-.65,.0),(-.45,.19),(-.13,.24),(.22,.14),(.51,.0),(.67,.19),(.70,-.19),(.51,0),(.22,-.14),(-.13,-.24),(-.45,-.19)]
    front=[(x,y,.079) for x,y in pts];back=[(x,y,.041) for x,y in pts]
    for i in range(len(pts)):
        j=(i+1)%len(pts);m.face([front[i],front[j],back[j],back[i]],BARK,BOIS)
        m.face([(0,0,.13),front[i],front[j]],melange(OCHRE,.95+.05*cos(i)),BOIS)
    m.boule((-.42,.08,.105),(.041,.041,.018),IRON,FER,12,6)
    if DETAIL:
        for j in range(5):
            x=-.22+j*.11;m.courbe([(x-.05,.095,.115),(x+.028,0,.132),(x-.05,-.095,.115)],.009,BARK,BOIS,6)

def linen_bed(m,mode):
    # Unique compact sea-green storage beds: broad slatted headboard or arch-pin single.
    w=1.72 if mode==0 else 1.17;d=2.20 if mode==0 else 1.96
    for e in (-1,1):
        for z in (-d/2+.11,d/2-.11):
            ht=1.30 if z<0 else .58;tour(m,(e*(w/2-.1),0,z),[(0,.065),(.06,.080),(.16,.065),(.36,.055),(ht-.09,.06),(ht,.025)],BARK,BOIS,18,boucher=True,nuance=.035)
        plank(m,(e*(w/2-.10),.30,0),(.15,.23,d-.16),DARK,2)
    for z in (-d/2+.10,d/2-.10):plank(m,(0,.30,z),(w-.18,.22,.16),DARK)
    plank(m,(0,.40,0),(w-.16,.16,d-.23),PINE)
    for x in (-.33,0,.33):
        if abs(x)<w/2-.16:plank(m,(x,.93,-d/2+.10),(.24,.59,.13),GREEN,2)
    plank(m,(0,1.24,-d/2+.10),(w-.18,.12,.17),BARK)
    # Closed mattress volume and curved cloth edge; no plane-only blanket.
    m.taille_douce((0,.55,0),(w-.14,.22,d-.20),IVORY,ÉTOFFE,coupe=.07,k=0)
    nx,nz=12,16;xa=-w*.465;xb=w*.465;za=-d*.19;zb=d*.43
    def pt(i,j):
        u=i/nx;v=j/nz;return(xa+(xb-xa)*u,.714-.10*abs(2*u-1)**24-.025*v**21+.005*cos(tau*u*2+v*5),za+(zb-za)*v)
    for i in range(nx):
        for j in range(nz):
            ps=[pt(i,j),pt(i+1,j),pt(i+1,j+1),pt(i,j+1)];co=IVORY if (j in (2,13) if mode else i in (1,10)) else (GREEN if mode==0 else BLUE)
            m.face(ps[::-1],melange(co,.98+.04*cos(i+j)),ÉTOFFE);m.face([(x,y-.012,z) for x,y,z in ps],melange(co,.88),ÉTOFFE)
    rim=[pt(i,0) for i in range(nx+1)]+[pt(nx,j) for j in range(1,nz+1)]+[pt(i,nz) for i in range(nx-1,-1,-1)]+[pt(0,j) for j in range(nz-1,-1,-1)]
    for a,b in zip(rim,rim[1:]):m.face([a,b,(b[0],b[1]-.012,b[2]),(a[0],a[1]-.012,a[2])],LIN,ÉTOFFE)
    if DETAIL:
        m.courbe(rim,.008,LIN,ÉTOFFE,7)
        for i in range(nx+1):
            a=pt(i,nz);m.poutre(a,(a[0],a[1]-.031,a[2]+.01),.006,LIN,ÉTOFFE)
    for x in ((-.36,.36) if mode==0 else (0,)):
        rx=w*.205 if mode==0 else w*.34;rz=.20;n=36
        rings=[(.666,.69),(.688,.94),(.738,1.0),(.807,.87),(.837,.46)]
        def pp(k,j):
            yy,scale=rings[k];a=tau*j/n;c,s=cos(a),sin(a);xx=(1 if c>=0 else -1)*abs(c)**.43;zz=(1 if s>=0 else -1)*abs(s)**.43
            return (x+rx*scale*xx,yy+.005*sin(3*a),-d*.33+rz*scale*zz)
        def nn(k,j):
            u0,u1=pp(k,j-1),pp(k,j+1);v0,v1=pp(max(k-1,0),j),pp(min(k+1,len(rings)-1),j);u=[u1[i]-u0[i] for i in range(3)];v=[v1[i]-v0[i] for i in range(3)];r=(v[1]*u[2]-v[2]*u[1],v[2]*u[0]-v[0]*u[2],v[0]*u[1]-v[1]*u[0]);l=max(1e-12,sqrt(sum(t*t for t in r)));return tuple(t/l for t in r)
        m.face([pp(0,j) for j in range(n)],IVORY,ÉTOFFE)
        for k in range(len(rings)-1):
            for j in range(n):m.face([pp(k,j+1),pp(k,j),pp(k+1,j),pp(k+1,j+1)],melange(IVORY,.98+.03*cos(j*1.1)),ÉTOFFE,normales=[nn(k,j+1),nn(k,j),nn(k+1,j),nn(k+1,j+1)])
        m.face([pp(len(rings)-1,j) for j in reversed(range(n))],IVORY,ÉTOFFE)
        if DETAIL:m.courbe([pp(2,j) for j in range(n+1)],.006,LIN,ÉTOFFE,8)

def meal(m,mode):
    m.taille_douce((0,.019,0),(.98,.036,.68),SEA,ÉTOFFE,coupe=.025,k=0)
    for e in (-1,1):
        with m.repere(e*.33,.037,.13):tour(m,(0,0,0),[(0,.042),(.016,.09),(.062,.13),(.082,.12),(.082,.105),(.027,.043)],IVORY,ÉMAIL,28,boucher=True,nuance=.04)
        with m.repere(e*.33,.037,-.19):tour(m,(0,0,0),[(0,.041),(.02,.061),(.14,.071),(.16,.066),(.16,.055),(.03,.036)],GREEN,ÉMAIL,24,boucher=True)
        cercle(m,(e*.33+e*.072,.158,-.19),(1,0,0),(0,1,0),.061,.014,GREEN,ÉMAIL,n=24,pans=8)
        m.boule((e*.33,.101,.13),(.082,.036,.074),OCHRE,PATE,20,10)
        if DETAIL:
            for k in range(3):m.courbe([(e*.33-.045+k*.043,.123,.09),(e*.33-.025+k*.043,.124,.16)],.004,IVORY,PATE,6)
    with m.repere(0,.039,-.14):tour(m,(0,0,0),[(0,.067),(.04,.108),(.24,.115),(.30,.065),(.35,.069),(.35,.05),(.26,.044),(.07,.058)],IVORY,ÉMAIL,30,boucher=True,nuance=.025)
    m.courbe([(.10,.12,-.14),(.21,.17,-.14),(.22,.31,-.14),(.064,.35,-.14)],.021,IVORY,ÉMAIL,10)
    if DETAIL:
        for x in (-.115,-.04,.04,.11):m.boule((x,.055,.18),(.035,.018,.025),OCHRE,PATE,12,6)
        for e in (-1,1):
            m.courbe([(e*.43,.057,-.04),(e*.47,.056,.08),(e*.47,.058,.24)],.013,BARK,BOIS,7)


def vie_rive(m,mode):
    # Folded wool, small sewing basket and lamp of the family, not merchandise clones.
    for i,(w,d,h,col) in enumerate(((.56,.37,.075,GREEN),(.52,.33,.062,IVORY),(.45,.30,.052,BLUE))):
        base=sum(x[2] for x in ((.56,.37,.075,GREEN),(.52,.33,.062,IVORY),(.45,.30,.052,BLUE))[:i]);m.taille_douce((-.37,base+h/2,.01),(w,h,d),col,ÉTOFFE,coupe=.019,k=0)
        if DETAIL:m.courbe([(-.37-w*.42,base+h-.012,.15),(-.37,base+h-.008,.17),(-.37+w*.42,base+h-.012,.15)],.005,LIN,ÉTOFFE,6)
    with m.repere(.30,0,-.05):
        tour(m,(0,0,0),[(0,.09),(.027,.13),(.13,.15),(.15,.15),(.15,.13),(.035,.083)],BARK,BOIS,28,boucher=True,nuance=.045)
        for i in range(3):m.boule((-.06+.06*i,.070,.012),(.047,.046,.048),(RED,LIN,GREEN)[i],ÉTOFFE,14,7)
        if DETAIL:
            for j in range(4):cercle(m,(0,.037+j*.031,0),(1,0,0),(0,0,1),.124+j*.008,.005,OCHRE,BOIS,n=28)
    m.taille_douce((.27,.022,.28),(.33,.041,.19),IVORY,ÉTOFFE,coupe=.010,k=0)


def chevet(m,mode):
    # Worn booklet and folded scarf, a small closed ceramic bottle for everyday use.
    m.taille_douce((-.26,.023,0),(.32,.048,.22),BARK,BOIS,coupe=.012,k=0)
    m.taille_douce((-.26,.050,0),(.30,.017,.19),IVORY,ÉTOFFE,coupe=.005,k=0)
    m.taille_douce((-.26,.068,0),(.32,.014,.22),GREEN,ÉTOFFE,coupe=.008,k=0)
    m.taille_douce((.17,.029,.03),(.39,.058,.24),BLUE if mode else LIN,ÉTOFFE,coupe=.025,k=0)
    if DETAIL:
        m.courbe([(-.42,.076,-.086),(-.42,.076,.086)],.005,COPPER,LAITON,6)
        for i in range(5):m.poutre((-.01+i*.082,.033,.15),(-.01+i*.082,.018,.17),.004,IVORY,ÉTOFFE)
    with m.repere(.47,0,-.045):tour(m,(0,0,0),[(0,.035),(.021,.058),(.093,.066),(.135,.046),(.17,.032),(.18,.032)],GREEN,ÉMAIL,26,boucher=True,nuance=.03)
    if DETAIL:tour(m,(.47,.178,-.045),[(0,.033),(.022,.035),(.039,.029)],OCHRE,BOIS,18,boucher=True)


def construit():
    d=Interieur(200004,"Atelier des Flotteurs de l'Aube","Porte des flotteurs",SEUIL,DEHORS,ambiance='boutique',recul=2.42)
    d.plan.update(court='Flotteurs',superpose=True,largeur_entree=.94,largeur_sortie=.94,portee=3.5,accueil=1.70,regard=.11,orientation_accueil=1.27,
        eclairage={'fond':'aebebd','ambiant':'c4d2cd','energie':.31,'brume':'b5c2c0','densite':.0014,'lueur':.28},
        axe=[[0,0],[0,-1.7],[-2.2,-4.4],[-2.2,-8.7],[-9.48,-10.65],[-9.48,-12.40],[-8.75,-12.40]],
        parcours=[[0,-2.62,0],[-2.2,-4.4,0],[-2.2,-8.7,0],[-6.0,-10.5,0],[-9.48,-10.65,0],[-9.48,-12.40,0],[-8.75,-12.40,0],[-.7,-12.40,H0],[.45,-12.40,H0],[.45,-8.1,H0],[-4.8,-8.1,H0],[-4.8,-5.7,H0],[-4.8,-8.1,H0],[.45,-8.1,H0],[.45,-12.40,H0],[-.7,-12.40,H0],[-8.75,-12.40,0],[-9.48,-12.40,0],[-9.48,-10.65,0],[-6,-10.5,0],[-2.2,-8.7,0],[-2.2,-4.4,0],[0,-2.62,0],[0,-1.45,0]])
    f=X-.145;r=ZR+.12;mid=(ZR+ZF)/2;dep=ZF-ZR
    # Rendered architecture has its own palette, weathered stone bands and pale limed boards above.
    sol(d,-f,-2.75,r,.025,teintes=PAV,mat=GRÈS,module=(.70,.47),joindre=.008)
    sol(d,2.75,f,r,.025,teintes=PAV,mat=GRÈS,module=(.70,.47),joindre=.008)
    sol(d,-2.75,2.75,r,.025,teintes=('c5c6b7','ccc9b8','b7c5c1','bbcecb'),mat=GRÈS,module=(.55,.55),joindre=.008)
    for i,y,h in [(0,0,H0-.15),(1,H0,H-.15)]:
        baies=[Baie(-6.48,1.98,2.02,1.80,'jour',f'RiveF{i}A',TEAL),Baie(6.48,1.98,2.02,1.80,'jour',f'RiveF{i}B',TEAL)]
        if i==0:baies.insert(1,huis(0,DOOR_W,DOOR_H,ferme=True,couleur=TEAL))
        else:baies.insert(1,Baie(0,1.30,1.84,1.43,'jour',f'RiveF{i}C',GREEN))
        mur(d,0,ZF,2*X,h,y=y,a=pi,ep=.24,baies=baies,ton=('c5d3cd','e2deca')[i],bois=TEAL,lambris=.92)
        mur(d,0,ZR,2*X,h,y=y,ep=.24,ton=('c0c8b7','d6d7c3')[i],bois=DARK,lambris=.85)
        for e in (-1,1):mur(d,e*X,mid,dep,h,y=y,a=e*pi/2,ep=.24,ton=('ced6c9','dce1ce')[i],bois=GREEN,lambris=.86)
    hx0,hx1,hz0,hz1=-9.52,-.70,-13.68,-11.12
    for x0,x1,z0,z1 in [(-f,f,r,hz0),(-f,f,hz1,.025),(-f,hx0,hz0,hz1),(hx1,f,hz0,hz1)]:
        sol(d,x0,x1,z0,z1,y=H0,teintes=WOOD,mat=BOIS,module=(1.68,.28),joindre=.006);poutres(d,x0,x1,z0,z1,H0-.26,ton=DARK,portee=1.90,aisseliers=False)
    escalier(d,-8.75,hx1,-12.40,1.76,H0,n=29,ouvert=False,retour=None,couleur=TEAL)
    g=d.lot('GardeFlotteurs','Charpente')
    for z in (hz0+.09,hz1-.09):
        with g.repere((hx0+hx1)/2,H0,z):garde(g,hx1-hx0,barre=GREEN,ornes=True)
        d.bloc(((hx0+hx1)/2,H0+.53,z),(hx1-hx0,1.06,.12),plan=False)
    with g.repere(hx0,H0,(hz0+hz1)/2,pi/2):garde(g,hz1-hz0,barre=GREEN,ornes=True)
    d.bloc((hx0,H0+.53,(hz0+hz1)/2),(.12,1.06,hz1-hz0),plan=False)
    poutres(d,-f,f,r,ZF-.13,H0+H-.19,ton=BARK,portee=1.90,aisseliers=True)
    def decal(n,fn,mode,x,y,z,a=0.):d.serie(n+str(mode),(x,y,z),a,fn,mode)
    def local(x,y,z,a,lx,ly,lz):return(x+cos(a)*lx-sin(a)*lz,y+ly,z+sin(a)*lx+cos(a)*lz)
    def tray(mode,x,y,z,a):
        decal('PlateauRive',tackle_tray,mode,x,y,z,a);w=.86 if mode==0 else 1.14
        for lx in (-w/4,w/4):
            for lz in (-.115,.115):
                fmode=(mode+int(lx>0)+int(lz>0))%3;X,Y,Z=local(x,y,z,a,lx,.049,lz);decal('FlotteurRive',float_shape,fmode,X,Y,Z,a)
    def series(n,fn,mode,x,z,y,w,dep,h,a=0.):
        # Single mesh per intentional family, unique recipe-specific shapes, assembly instances.
        decal(n,fn,mode,x,y,z,a);c,s=abs(cos(a)),abs(sin(a));d.bloc((x,y+h*.5,z),(w*c+dep*s,h,w*s+dep*c))
        if fn is rod_rack:
            for i in range(6):
                X,Y,Z=local(x,y,z,a,(i-2.5)*.44,.461,-.08);decal('CanneRive',rod,(i+mode)%3,X,Y,Z,a)
        elif fn is counter:
            for lx in (-1.02,0,1.02):tray(0,*local(x,y,z,a,lx,.991,-.08),a)
        elif fn is workbench:
            for lx in (-1.06,.30):tray(1,*local(x,y,z,a,lx,1.012,-.19),a)
        elif fn is cabinet:
            for j,ly in enumerate((.202,.902)):
                for i,lx in enumerate((-.66,.66)):
                    X,Y,Z=local(x,y,z,a,lx,ly,0);decal('CaissesRive',crate,2+(mode+i+j)%2,X,Y,Z,a)
            for lx in (-.90,0,.90):tray(0,*local(x,y,z,a,lx,1.622,0),a)
        elif fn is net_frame:
            for lx in (-1.17,-.55,.55,1.17):
                X,Y,Z=local(x,y,z,a,lx,1.85,.43);decal('FlotteurRive',float_shape,2,X,Y,Z,a)
    def mv(spec,x,z,y,a=0.):return placer(d,spec,x,z,y,a)
    # Visitor chooses tackle facing +X from left front, or compares a pair of tall rod displays on right.
    series('ComptoirRive',counter,0,-4.8,-2.98,0,3.54,1.31,1.52,-pi/2)
    series('RateliersFlotteurs',rod_rack,0,5.75,-3.18,0,3.16,1.04,3.30,pi/2)
    series('RateliersFlotteurs',rod_rack,1,7.83,-5.80,0,3.16,1.04,3.30,pi/2)
    series('CasiersRive',cabinet,0,-9.0,-3.78,0,3.08,1.03,2.80,-pi/2)
    series('CasiersRive',cabinet,1,8.90,-8.97,0,3.08,1.03,2.80,pi/2)
    series('EtablisRive',workbench,0,4.90,-7.12,0,3.42,1.36,1.48)
    series('FiletsRive',net_frame,0,5.10,-11.11,0,3.52,1.19,2.50)
    series('CaissesRive',crate,1,8.65,-11.45,0,1.12,.80,.69,pi/2)
    series('CaissesRive',crate,0,8.80,-12.63,0,.98,.74,.72,pi/2)
    series('CaissesRive',crate,1,6.70,-13.70,0,1.12,.80,.69)
    mv(Meuble('banc','coffre_siege',1.65,.53,.53,4001,WORK),-.1,-5.93,0,pi/2)
    mv(Meuble('table','treteaux',1.75,1.04,.90,4002,WORK),-6.40,-7.60,0)
    tray(0,-6.40,.902,-7.60,0)
    mv(Meuble('banc','treteaux_banc',1.63,.43,.50,4003,WORK),-6.40,-8.82,0)
    for i,(x,y,z,a) in enumerate([(-3.55,2.20,-.40,pi),(3.55,2.20,-.40,pi),(-9.78,2.28,-7.82,-pi/2),(9.78,2.32,-3.25,pi/2),(5.10,2.87,-14.53,0)]):decal('EmblemeRive',fish_panel,i%3,x,y,z,a)
    # Home: separate living, two clearly occupied beds, repaired gear kept upstairs, meal visible from landing.
    series('LitsRive',linen_bed,0,6.55,-10.48,H0,1.78,2.26,1.32)
    series('LitsRive',linen_bed,1,6.50,-5.02,H0,1.22,2.02,1.32)
    mv(Meuble('rangement','commode',1.62,.65,1.07,4004,HOME),8.80,-8.56,H0,pi/2)
    decal('AffairesRive',vie_rive,0,8.80,H0+1.072,-8.56,pi/2)
    mv(Meuble('rangement','coffre',1.48,.63,.66,4005,HOME),4.56,-10.46,H0)
    decal('ChevetRive',chevet,0,4.56,H0+.662,-10.46)
    mv(Meuble('rangement','coffre',1.20,.57,.60,4006,HOME),4.86,-5.03,H0)
    decal('ChevetRive',chevet,1,4.86,H0+.602,-5.03)
    mv(Meuble('table','pied_central',2.30,1.35,.90,4007,HOME),-6.60,-5.73,H0)
    decal('RepasRive',meal,0,-6.60,H0+.901,-5.73)
    mv(Meuble('banc','coffre_siege',2.07,.53,.52,4008,HOME),-6.60,-7.04,H0)
    mv(Meuble('banc','treteaux_banc',1.72,.47,.49,4009,HOME),-6.60,-4.38,H0)
    mv(Meuble('rangement','commode',1.75,.71,1.12,4010,HOME),-8.94,-8.90,H0,-pi/2)
    decal('AffairesRive',vie_rive,0,-8.94,H0+1.122,-8.90,-pi/2)
    mv(Meuble('table','treteaux',1.56,.90,.86,4011,HOME),-6.66,-9.69,H0)
    tray(1,-6.66,H0+.862,-9.69,0)
    series('CaissesRive',crate,0,-8.80,-3.14,H0,.98,.74,.72,pi/2)
    series('CaissesRive',crate,1,-8.94,-4.18,H0,1.12,.80,.69,pi/2)
    series('CasiersRive',cabinet,1,8.91,-2.38,H0,3.08,1.03,2.80,pi/2)
    mv(Meuble('table','treteaux',1.52,.88,.84,4012,HOME),2.85,-3.92,H0)
    tray(0,2.85,H0+.842,-3.92,0)
    for i,(x,y,z,a) in enumerate([(-3.15,H0+1.93,-.40,pi),(3.15,H0+1.93,-.40,pi),(9.78,H0+2.01,-10.48,pi/2),(-9.78,H0+1.67,-5.85,-pi/2),(6.75,H0+1.92,-14.53,0)]):decal('EmblemeRive',fish_panel,(i+1)%3,x,y,z,a)
    # Carpet islands born of the home's blue-green fabrics. Thin surface, no collider.
    tapis=d.lot('TapisFlotteurs','Mobilier')
    for cx,cz,w,dep in [(-6.58,-5.75,3.55,3.36),(6.48,-9.41,3.22,2.90),(2.65,-6.79,2.20,1.65)]:
        tapis.taille_douce((cx,H0+.008,cz),(w,.014,dep),GREEN,ÉTOFFE,coupe=.008,k=0)
        for e in (-1,1):
            tapis.taille_douce((cx,H0+.016,cz+e*(dep/2-.16)),(w-.24,.008,.075),IVORY,ÉTOFFE,coupe=.003,k=0)
            tapis.taille_douce((cx+e*(w/2-.13),H0+.016,cz),(.065,.008,dep-.25),LIN,ÉTOFFE,coupe=.003,k=0)
    # Upward mount distance is checked against exact GLB and recentered if beams intersect.
    for y,h,locs in [(0,H0,[(-4.7,-2.1),(5.94,-3.03),(-6.4,-7.25),(4.70,-6.20),(5.2,-9.95),(8.1,-12.1),(-1.3,-9.3)]),(H0,H,[(6.4,-10.5),(6.85,-5.08),(-6.8,-5.73),(-6.35,-9.80),(2.9,-4.0),(.5,-11.6)])]:
        for x,z in locs:
            decal('LanterneRive',lambda m,mode:lanterne(m,.49,.512 if mode else .396,teinte='ffe2b7',fer=IRON),int(y>0),x,y+h-.70,z)
            d.lumiere((x,y+h-.86,z),'ffe0b6' if y==0 else 'dfd9c1',5.0,1.94,.09)
    for x,y,z in [(-4.0,2.20,-2.8),(5.1,2.42,-3.2),(4.80,2.24,-7.12),(5.0,2.85,-11.12),(-6.6,H0+2,-5.4)]:d.lumiere((x,y,z),'ffe3b5',4.4,1.6,.02)
    for x,z,w,dep,y,n in [(-5.3,-4.5,9.0,8.0,0,'Etal et essayage'),(5.3,-4.8,9.0,8.7,0,'Cannes et réparation'),(5.0,-11.5,9.0,5.6,0,'Filets'),(-5.3,-10.50,9.0,3.1,0,'Passage et escalier'),(-5.0,-6.6,8.8,10.8,H0,'Séjour familial'),(5.2,-7.0,8.9,12.5,H0,'Chambres et réserve')]:d.piece(x,z,w,dep,nom=n,y=y,etiquette={'Etal et essayage':(-3.4,-4.5),'Cannes et réparation':(3.45,-4.8),'Filets':(5.1,-9.1)}.get(n),sol=False)
    views=[('Entrée','arrivee',0,-1.7,0,(-4.8,1.36,-2.98),72),('Comptoir','flotteurs',-2.95,-2.98,0,(-4.8,1.20,-2.98),62),('Détail flotteurs','flotteurs-detail',-3.54,-2.98,0,(-4.72,1.12,-2.98),54),('Cannes','cannes',3.65,-3.18,0,(5.75,1.58,-3.18),65),('Cannes gros plan','cannes-detail',4.39,-3.72,0,(5.75,1.89,-3.18),56),('Casiers','caisses',-7.20,-3.78,0,(-9.0,1.35,-3.78),64),('Réparation','etabli',4.90,-5.45,0,(4.9,1.15,-7.12),59),('Réparation côté','etabli-detail',3.90,-6.03,0,(4.30,1.12,-7.12),56),('Filet','filet',5.10,-9.1,0,(5.10,1.45,-11.11),63),('Filet côté','filet-detail',4.07,-9.54,0,(5.10,1.49,-11.11),59),('Réserve','reserve',6.95,-8.97,0,(8.90,1.30,-8.97),64),('Essayage','essayage',-6.40,-5.97,0,(-6.4,1.12,-7.6),64),('Escalier','escalier',-8.75,-10.65,0,(-5.0,2.6,-12.4),70),('Palier','palier',.45,-12.4,H0,(-3.2,H0+1.4,-7.9),70),('Maison','repas',-4.8,-5.7,H0,(-6.6,H0+1.14,-5.73),63),('Repas détail','repas-detail',-4.96,-5.72,H0,(-6.6,H0+1.05,-5.73),55),('Couple','lit1',6.55,-8.58,H0,(6.55,H0+.82,-10.48),65),('Second lit','lit2',6.50,-3.34,H0,(6.50,H0+.82,-5.02),64),('Rangement','coffre',6.10,-7.0,H0,(8.80,H0+.9,-8.56),65),('Salon arrière','bureau',-5.05,-9.70,H0,(-6.66,H0+1.1,-9.69),65),('Atelier intime','atelier-haut',2.85,-2.30,H0,(2.85,H0+1.04,-3.92),62),('Boîtes haut','reserve-haut',7.0,-2.38,H0,(8.91,H0+1.22,-2.38),63)]
    for n,key,x,z,y,target,fov in views:d.repere(n,x,z,y);d.vue(key,(x,y+1.67,z),target,fov)
    return d

def verifier(d):
    assert d.plan['id']==200004 and len(d.plan['volees'])==1 and len(d.plan['vues'])==22
    for n,l in d.lots.items():assert l.faces and len(l.uv2)==len(l.sommets),n
    assert max(x+w/2 for x,z,w,dep,y in d.plan['pieces'])<=L/2
    assert min(z-dep/2 for x,z,w,dep,y in d.plan['pieces'])>=-D
    assert max(y for x,z,w,dep,y in d.plan['pieces'])==H0

def main():
    sortie=Path(sys.argv[sys.argv.index('--')+1]);SCENES[SCENE]='interieurs_001'
    if '--reexport' in sys.argv[sys.argv.index('--')+2:]:
        bpy.ops.wm.open_mainfile(filepath=str((sortie/'sources/plateau'/f'{SCENE}.blend').resolve()),load_ui=False,use_scripts=False);exporter(sortie);verifier_surfaces(sortie/'jeu/art/interieurs_001'/f'{CLE}.glb');return
    mats=preparer();d=construit();verifier(d);objets=[o.finir(mats) for o in d.lots.values()];exemplaires(objets,d.plan)
    from tremies import verifier as degagement
    print(CLE,degagement(d.plan['volees']),'sondes sur volée');livrer(SCENE,'interieurs_001',{CLE:objets},(0,D/2,H0),23,masques=('Appuis',));verifier_surfaces(sortie/'jeu/art/interieurs_001'/f'{CLE}.glb')
    pi=sortie/'jeu/monde/interieurs_001_additions'/f'{CLE}.json';pi.parent.mkdir(parents=True,exist_ok=True);pi.write_text(json.dumps(d.plan,ensure_ascii=False,allow_nan=False,sort_keys=True,separators=(',',':'))+'\n',encoding='utf-8',newline='\n');print(CLE,len(objets),'lots',sum(len(l.faces) for l in d.lots.values()),'faces',flush=True)
if __name__=='__main__':main()
