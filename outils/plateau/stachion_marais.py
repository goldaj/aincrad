"""Le marais du troisième secteur et les pilotis des hérons."""
import json
from math import cos,sin,pi,tau,ceil

from fabrique_blender import (
    Fabrique,ROOT,point as p,X,Y,Z,equerre,radial,cable,melange,lanterne,
    anneau,disque,pale,cintre,ÉMAIL,LAITON,GRÈS,PLEIN,BOIS,FER,
    CUIVRE,ÉTOFFE,TRONC,TERRE,TOILE,
)
from stachion_rues import socle,lumignon
from stachion_auberge import meuble,tasse,registre,relief
from karluin_rue import pot,gerbe
from relief_jeu import Relief
from stachion_marais_pilotis import Pilotis,PIN,NOIX,MIEL,BLANC,OR,VERT,LAQUE,FERRE
from stachion_marais_plan import SITES,balises
from stachion_marais_flore import fabriquer,BANQUE


DONNEES=ROOT/"docs/cartes/006-v1/donnees"


def construire(racine,nom="MaraisStachion"):
    g=Fabrique(nom,"stachion",racine)
    plan=json.loads((DONNEES/"traces.json").read_text(encoding="utf-8-sig"))
    sol=Relief(racine,"stachion")
    fabriquer(g,racine/"outils/plateau")
    for i,(ident,donnees) in enumerate(SITES.items()):
        site=Pilotis(g,sol,ident,donnees,teinte=(VERT,LAQUE,"345a6a","7c6844")[i],graine=60341+i)
        site.fabriquer()
        (herons,carrelet,nasse,vannerie)[i](site)
        site.livrer()
    haltes(g,sol,[v["trace"] for v in plan["voies"]])
    g.finir(p(-4180.,4.,1170.),69.,appuis=[BANQUE,"marais_balises"])


BLEU="34616c"
AZUR="81acaf"
LIN="f4dfad"
AMBRE="ffd384"


def lanterne_suspendue(s,q,l,echelle=1.):
    b=q-Y*l
    s.o.fut(q,b+Y*.172,.023,.021,NOIX,FER,5)
    lanterne(s.d,b,s.u,echelle,AMBRE)
    s.g.eclairer(b,AMBRE,6.042,1.431)


def tresse(o,q,r,h,col):
    """Nasse évidée, bords ourlés et anneaux reliés par douelles."""
    rangs=[]
    for j in range(5):
        e=r*(.61,.971,1.,.839,.621)[j]
        a=q+Y*h*j*.25
        anneau(o,a,X,Z,e,.027,col if j%2==0 else BLANC,BOIS,14)
        rangs.append((a,e))
    for j in range(13):
        u=radial(j*tau/13)
        o.courbe([a+u*e for a,e in rangs],.014,col,BOIS,4)
    disque(o,q+Y*.019,Y,r*.597,.039,NOIX,BOIS,10)


def banc(o,d,c,q,u,l=2.691):
    v=u.cross(Y)
    c.bloc(q+Y*.239,(l,.484,.661),NOIX,PLEIN,equerre(u))
    for t in (-1,1):
        a=q+u*(l*.423*t)
        o.bloc(a+Y*.236,(.191,.452,.557),NOIX,BOIS,equerre(u))
        d.bloc(a+Y*.193,(.226,.099,.612),OR,CUIVRE,equerre(u))
    for j in range(3):
        relief(o,q+Y*.443+v*((j-1)*.212),(l,.086,.2),MIEL,BOIS,u)
        for t in (-1,1):
            disque(d,q+Y*.488+v*((j-1)*.212)+u*(l*.423*t),Y,.026,.021,FERRE,FER,6)


def poteau(o,d,c,q,h,col,ep=.163):
    o.fut(q-Y*.086,q+Y*h,ep*1.116,ep*.824,NOIX,BOIS,9,nuance=.109)
    c.fut(q-Y*.072,q+Y*h,ep*1.1,ep*.853,NOIX,PLEIN,7)
    for y,m,e,couleur in ((.178,1.41,.349,col),(.412,1.272,.119,OR),(h-.527,1.216,.256,col),
                            (h-.417,1.226,.066,BLANC),(h-.722,1.239,.084,OR)):
        disque(d,q+Y*y,Y,ep*m,e,couleur,CUIVRE,9)


def ailes(s):
    """Deux pans déployés sur la longue faîtière du premier abri."""
    o,d,c,q,u,v=s.o,s.d,s.c,s.q,s.u,s.v
    def noeud(x,z):
        a=abs(x)
        h=6.273+2.416*(1.-a)**2+15.79*max(0.,a-.558)**2+.477*z*z
        return q(x*9.671,h,z*(6.892-2.157*a*a))
    for i in range(-18,18):
        x,y=i/18,(i+1)/18
        for j in range(-12,12):
            z,w=j/12,(j+1)/12
            teinte=melange(("496977","357378","477981","486f76")[((i+j)%3)+int(i>0)],
                           .952+.093*cos(j*2.293+i*.441))
            pts=[noeud(x,z),noeud(x,w),noeud(y,w),noeud(y,z)]
            o.face(pts,teinte,ÉMAIL)
            if not (i%2 or j%2):
                c.face([noeud(x,z),noeud(x,z+1/6),noeud(x+1/9,z+1/6),noeud(x+1/9,z)],teinte)
            if j%3==0:
                o.poutre(pts[0]-Y*.112,pts[3]-Y*.112,.152,NOIX)
            if j in (-12,11):
                a,b=(pts[0],pts[3]) if j==-12 else (pts[1],pts[2])
                o.poutre(a,b,.203,MIEL)
                d.poutre(a-Y*.099,b-Y*.099,.086,OR,LAITON)
        if i%2==0 or abs(i)>11:
            w=[noeud(x,j/12) for j in range(-12,13)]
            o.courbe(w,.093 if i%2==0 else .051,OR if i%4==0 else PIN,CUIVRE,6)
    for a in (-1,1):
        o.courbe([noeud(a,j/12) for j in range(-12,13)],.192,OR,CUIVRE,9)
        for j in range(-4,5):
            n=noeud(a,j*.235)
            l=.747+1.803*(1.-abs(j*.161))
            b=n+u*(a*l)+Y*(l*.552)
            o.fut(n,b,.153,.017,OR,LAITON,6)
            d.face([n,n+v*.364,b,n-v*.367],LIN,TOILE)
            d.poutre(n,b,.053,PIN)
        for z in (-4.89,0.,4.89):
            b=q(a*4.631,2.1,z)
            h=noeud(.479,z/6.36).y-2.073
            poteau(o,d,c,b,h,VERT,.204)
            o.poutre(b+Y*(h-.962),b+Y*h-u*1.31*a,.182,MIEL)
            o.poutre(b+Y*(h-1.144),b+Y*(h+.263)+u*2.322*a,.157,MIEL)
        o.poutre(q(a*4.631,6.82,-6.331),q(a*4.631,6.82,6.331),.231,NOIX)
        for z in (-4.977,4.977):
            o.poutre(q(0.,8.093,z),q(a*4.632,6.714,z),.283,PIN)
    # Frise de neuf lames de cuivre sur le pignon, traversée libre en dessous.
    for z in (-5.891,5.891):
        cable(o,q(-4.597,6.874,z),q(4.597,6.874,z),.736,.047,NOIX,n=21)
        for j in range(-4,5):
            t=j/4.597
            a=q(j,6.874-.736*(1.-t*t),z)
            h=.581+.131*(4-abs(j))
            o.fut(a,a-Y*h,.073,.064,OR,CUIVRE,8)
            disque(d,a-Y*h,Y,.117,.069,BLANC,GRÈS,7)
    for z in (-3.287,3.287):
        lanterne_suspendue(s,q(0.,8.431,z),2.581,1.452)


def lunette(s,q,u):
    """Objectif monté en fourche sur trois jambes avec bagues de mise au point."""
    o,d,c=s.o,s.d,s.c
    v=u.cross(Y)
    t=q+Y*1.431
    n=(v-Y*.108).normalized()
    c.fut(q,t,.523,.171,NOIX,PLEIN,6)
    for i in range(3):
        a=q+radial(i*tau/3)*.645
        o.fut(a,t-Y*.174,.073,.058,NOIX,BOIS,6)
        o.fut(a,a+Y*.087,.099,.076,OR,CUIVRE,7)
    for sgn in (-1,1):
        a=t+u*sgn*.194
        d.fut(a,a-Y*.287,.059,.067,OR,CUIVRE,7)
        disque(d,a,u,.071,.106,FERRE,FER,9)
    disque(o,t-Y*.264,Y,.305,.114,OR,LAITON,12)
    o.fut(t-n*.631,t+n*.942,.073,.201,MIEL,CUIVRE,16)
    for x,r in ((-.62,.107),(-.439,.137),(-.215,.153),(.176,.169),(.758,.214),(.942,.237)):
        disque(d,t+n*x,n,r,.078,OR,LAITON,18)
    disque(d,t+n*.987,n,.191,.026,"42908f",ÉMAIL,17)
    disque(d,t-n*.668,n,.093,.027,FERRE,ÉMAIL,9)


def herons(s):
    o,d,c,q,u,v=s.o,s.d,s.c,s.q,s.u,s.v
    ailes(s)
    plumage(s)
    for signe in (-1,1):
        for z in (-3.361,3.387):
            banc(o,d,c,q(signe*8.373,2.1,z),v*signe)
        a=q(4.631*signe,2.1,-.068)
        lumignon(d,a+Y*1.997-u*signe*.219,v*signe,AMBRE)
        b=q(signe*8.57,2.1,.071)
        tresse(d,b,.448,.768,MIEL)
        pot(d,b+v*.783,.298,.524,VERT,True,9)
    # Table de lecture sous la première aile. Le centre mène aux deux escaliers.
    a=meuble(o,c,q(-6.224,2.1,2.723),v,2.071,.868,1.013)
    registre(d,a,v)
    tasse(d,a+v*.647,BLANC)
    for j in (0,1,2):
        t=a-v*.779+u*(j-1)*.263
        d.fut(t+Y*.069-v*.213,t+Y*.069+v*.213,.067,.067,LIN,TOILE,8)
        disque(d,t+Y*.069,v,.071,.053,LAQUE,ÉTOFFE,8)
    # Le poste haut regarde le bassin au sud-ouest.
    lunette(s,q(4.129,6.32,31.651),u)
    lunette(s,q(8.531,6.32,30.937),-v)
    banc(o,d,c,q(6.501,6.32,32.637),u)
    for signe in (-1,1):
        t=q(6.5+signe*3.518,6.32,26.351)
        poteau(o,d,c,t,3.136,VERT)
        d.poutre(t+Y*3.07-v*.491,t+Y*3.07+v*.814,.091,NOIX)
        lanterne_suspendue(s,t+Y*3.114+v*.621,.709)
    abri(s,-8.,1.24,31.,4.419,3.131,2.871,VERT)
    for t in (-1,1):
        banc(o,d,c,q(-8.+t*3.404,1.24,31.),v*t)
    for i in range(-8,9):
        x=-8.+i*.584
        h=1.133+.619*abs(i*.12)+.351*cos(i*2.774)
        o.fut(q(x,1.24,34.623),q(x,1.24+h,34.623),.103,.074,PIN,BOIS,6)
        for y in (.491,.824):
            disque(d,q(x,1.24+y,34.623),Y,.123,.062,OR,CUIVRE,7)


def abri(s,x,y,z,l,e,h,col):
    """Toit de roseaux à deux versants. Bottes, chevrons et liens restent distincts."""
    o,d,c,q,u,v=s.o,s.d,s.c,s.q,s.u,s.v
    for a0 in (-1,1):
        for b in (-1,1):
            t=q(x+a0*(l-.367),y,z+b*(e-.337))
            poteau(o,d,c,t,h+.116,col)
            o.poutre(t+Y*(h-.704),t+Y*h-u*1.126*a0,.14,PIN)
            o.poutre(t+Y*(h-.719),t+Y*h-v*.929*b,.12,NOIX)
        a=q(x+a0*l,y+h,z)
        o.poutre(a-v*(e+.279),a+v*(e+.279),.291,PIN)
    nb=ceil(e/.149)
    def toit(sens,j,t):
        b=j/nb
        return q(x+sens*(l+.463)*t,y+h+1.763*(1.-t)+.134*b*b-.158*sin(pi*t),z+(e+.436)*b)
    for sens in (-1,1):
        for j in range(-nb,nb):
            teinte=melange(("b48749","cea05f","d4b871")[(j+sens)%3],.984+.114*cos(j*2.761))
            for k in range(3):
                a,b=k/3,(k+1)/3
                r=toit(sens,j,a)
                t=toit(sens,j,b)
                o.face([r,t,toit(sens,j+1,b),toit(sens,j+1,a)],teinte,BOIS)
                if j%4==0:o.poutre(r-Y*.113,t-Y*.113,.129,NOIX)
            a=toit(sens,j,.771)
            b=toit(sens,j,1.035+.026*cos(j*8.46))
            d.fut(a,b,.085,.061,teinte,TRONC,5)
        for t in (.26,.674,.914):
            o.courbe([toit(sens,j,t)+Y*.037 for j in range(-nb,nb+1,3)],.066,col,CUIVRE,5)
        for j in (-nb,nb):
            o.poutre(toit(sens,j,0.),toit(sens,j,1.036),.261,NOIX)
        c.face([toit(sens,-nb,0.),toit(sens,-nb,1.),toit(sens,nb,1.),toit(sens,nb,0.)],NOIX)
    o.poutre(toit(1,-nb,0.)-v*.563,toit(1,nb,0.)+v*.563,.263,col)
    lanterne_suspendue(s,q(x,y+h+1.736,z),1.511,1.143)


def roue(o,d,q,u,r,col):
    """Treuil à neuf rayons, flasques ajourées, poignées et goupilles."""
    v=u.cross(Y)
    for t in (-1,1):
        w=q+v*t*.146
        anneau(o,w,u,Y,r,.111,NOIX,BOIS,36)
        anneau(d,w+v*.079*t,u,Y,r-.146,.044,OR,LAITON,36)
        disque(o,w,v,.297,.165,col,ÉMAIL,12)
        disque(d,w+v*t*.106,v,.189,.114,OR,CUIVRE,11)
        for j in range(9):
            a=u*cos(j*tau/9)+Y*sin(j*tau/9)
            o.poutre(w+a*.223,w+a*(r+.166),.104,MIEL)
            disque(d,w+a*r+v*t*.139,v,.064,.173,OR,LAITON,8)
    disque(o,q,v,.144,.99,PIN,BOIS,12)
    disque(o,q,v,.286,.326,MIEL,BOIS,11)


def filet(s,pivot,u,longueur,col):
    """Quatre perches portent les coins d'un filet quadrillé qui prend du creux."""
    o,d,c=s.o,s.d,s.c
    v=u.cross(Y)
    base=pivot+Y*1.818
    tete=base+v*longueur+Y*2.831
    centre=tete-Y*3.761
    c.fut(pivot,base,.229,.173,NOIX,PLEIN,7)
    o.fut(pivot,base,.236,.181,NOIX,TRONC,8)
    o.poutre(base-v*1.581-Y*.523,tete,.223,MIEL)
    disque(o,base,u,.247,.836,OR,CUIVRE,9)
    for i in (-1,1):
        t=pivot+u*i*.856
        o.poutre(t,base,.164,NOIX)
        o.fut(t,t+Y*.213,.167,.164,FERRE,FER,8)
        cable(d,base-v*1.53-Y*.487,t+Y*.249,.473,.027,BLANC)
    def maille(x,z):
        return centre+u*x*2.948+v*z*2.948+Y*(.627*(x*x+z*z)-.549)
    for a in (-1,1):
        for b in (-1,1):
            bout=maille(a,b)
            courbe=[tete,tete.lerp(bout,.42)+Y*.349,tete.lerp(bout,.731)+Y*.164,bout]
            o.courbe(courbe,[.099,.071,.061,.037],col,BOIS,7)
            o.boule(bout,(.137,.142,.138),OR,CUIVRE,8,4)
        for k in (0,1):
            pts=[maille(t/5,a) if k else maille(a,t/5) for t in range(-5,6)]
            o.courbe(pts,.043,NOIX,BOIS,6)
    for a in range(-9,10):
        for k in (0,1):
            pts=[maille(t/5,a/10.) if k else maille(a/10.,t/5) for t in range(-5,6)]
            d.courbe(pts,.012,LIN,BOIS,4,cap=False)
    anneau(o,tete,u,v,.214,.044,OR,LAITON,12)


def carrelet(s):
    o,d,c,q,u,v=s.o,s.d,s.c,s.q,s.u,s.v
    vanner_carrelet(s)
    # Pavillon de la manivelle, au départ de la volée.
    abri(s,12.784,14.,0.,4.747,5.413,4.168,LAQUE)
    for t in (-1,1):
        a=q(13.04,14.,4.386*t)
        socle(o,c,a+Y*.341,(1.937,.621,1.426),NOIX,BOIS,u)
        for x in (-.768,.768):
            b=a+u*x+v*t*.121
            o.poutre(b+Y*.471,a+Y*2.063+v*t*.349,.216,MIEL)
        roue(o,d,a+Y*2.116,u,1.493,VERT)
        c.bloc(a+Y*2.074,(2.671,3.015,.644),NOIX,PLEIN,equerre(u))
        # La chaîne descend jusqu'à la plateforme de relevage.
        cable(o,a+Y*2.282,q(66.,5.152,t*5.874),2.869,.049,NOIX,n=24)
        for j in range(8):
            b=a+Y*.847+u*.591+v*(.34+j*.035)*t
            disque(d,b,v,.177,.034,BLANC,BOIS,9)
    for t in (-1,1):
        a=q(66.,1.71,5.874*t)
        poteau(o,d,c,a,3.746,VERT,.194)
        disque(o,a+Y*3.496,v,.342,.426,OR,CUIVRE,12)
    # Le grand carrelet surplombe la rive, hors du chemin latéral.
    filet(s,q(74.78,1.71,-4.283),-u,8.936,LAQUE)
    filet(s,q(64.927,1.71,4.367),u,9.174,VERT)
    t=q(73.321,1.71,3.978)
    a=meuble(o,c,t,v,2.833,.961,1.401)
    for i in range(-2,3):
        q0=a+v*.504*i
        tresse(d,q0,.237,.381+.281*(i%2),MIEL if i%2 else PIN)
    for i in range(4):
        tresse(d,t+u*1.519+v*(i-1.5)*.823,.381,.871,LAQUE if i==0 else PIN)
    # Tout au bout, espace traversant pour s'asseoir au niveau des nénuphars.
    abri(s,107.924,1.28,34.,5.1,5.187,3.152,BLEU)
    for t in (-1,1):
        banc(o,d,c,q(107.821,1.28,34.+t*3.452),u*t,4.713)
        b=q(111.981,1.28,34.+t*2.673)
        pot(o,b,.38,.746,VERT,True,10)
        gerbe(d,b+Y*.713,s.rng,1.337)
    b=q(111.581,1.28,34.)
    lunette(s,b,-v)


def barque(s,q,u,col):
    """Petit fond plat à étrave relevée, amarré le long du quai."""
    o,d=s.o,s.d
    v=u.cross(Y)
    def coque(t,sens,j):
        return q+u*(t*(3.74+.161*j))+v*(sens*(1.11+.081*j)*(1.-.91*t*t))+Y*(.434*t*t+.196*j)
    for i in range(-9,9):
        x,y=i/9,(i+1)/9
        o.face([coque(x,-1,0),coque(y,-1,0),coque(y,1,0),coque(x,1,0)],NOIX,BOIS)
        for t in (-1,1):
            for j in range(3):
                a,b=coque(x,t,j),coque(y,t,j)
                o.face([a,b,coque(y,t,j+1),coque(x,t,j+1)],col if j==2 else PIN,BOIS)
                if i%2==0:
                    d.poutre(a-v*t*.073,coque(x,t,j+1)-v*t*.073,.047,NOIX)
            d.poutre(coque(x,t,3),coque(y,t,3),.084,MIEL)
    for t in (-1,1):
        for j in range(3):
            o.face([coque(t,-1,j),coque(t,1,j),coque(t,1,j+1),coque(t,-1,j+1)],MIEL,BOIS)
        for x in (.184,.609):
            o.poutre(coque(x*t,-1,2),coque(x*t,1,2),.093,MIEL,BOIS,.426)
    o.fut(q+Y*.59-u*2.081+v*.753,q+Y*.644+u*1.973+v*.57,.045,.072,MIEL,BOIS,8)
    d.bloc(q+Y*.677+u*2.39+v*.56,(1.044,.066,.213),NOIX,BOIS,equerre(u))
    tresse(d,q+Y*.21-u*1.433-v*.346,.391,.583,BLANC)


def nasse(s):
    o,d,c,q,u,v=s.o,s.d,s.c,s.q,s.u,s.v
    abri(s,-47.34,1.81,-7.95,4.629,4.691,3.151,BLEU)
    barque(s,q(-47.06,.477,-16.03),u,LAQUE)
    for t in (-1,1):
        a=q(-47.06+3.976*t,1.81,-13.68)
        b=q(-47.06+3.74*t,1.496,-16.03)
        cable(d,a+Y*.452,b,.439,.027,BLANC,n=11)
        disque(o,a+Y*.23,Y,.161,.49,NOIX,BOIS,7)
        for j in range(3):
            anneau(d,a+Y*(.263+.067*j),X,Z,.18,.033,BLANC,BOIS,12)
        banc(o,d,c,q(-47.36,1.81,-7.94+t*3.175),u*t)
    a=meuble(o,c,q(-50.298,1.81,-7.728),v,2.619,.854,1.062)
    for i in range(4):
        tresse(d,a+v*(i-1.5)*.622,.29,.444+.187*cos(i*2.13),PIN)
    # Paires d'arceaux sur le pont de fuite, sans montant dans la chaussée.
    for z in (-22.,-10.,10.,22.):
        a,b=[q(i*3.103,3.62,z) for i in (-1,1)]
        for t in (a,b):
            poteau(o,d,c,t,3.326,BLEU)
        cintre(o,q(0.,6.794,z),u,v,3.103,1.169,.184,.302,MIEL,BOIS,14)
        lanterne_suspendue(s,q(0.,8.027,z),.98,1.117)
        for x in (-1.68,1.68):
            a=q(x,7.823,z)
            o.fut(a,a-Y*1.186,.019,.016,BLANC,BOIS,5)
            tresse(d,a-Y*1.626,.166,.514,LAQUE)


def vannerie(s):
    o,d,c,q,u,v=s.o,s.d,s.c,s.q,s.u,s.v
    eventail(s)
    abri(s,63.274,1.66,0.,6.246,5.336,3.643,"736044")
    a=meuble(o,c,q(61.82,1.66,-3.216),u,4.942,.917,1.244)
    for j in range(-5,6):
        x=a+u*(j*.422)
        ton=BLANC if j%2 else MIEL
        d.fut(x+Y*.061-v*.455,x+Y*.061+v*.455,.059,.059,ton,BOIS,8)
        disque(d,x+Y*.061,v,.072,.126,LAQUE,ÉTOFFE,8)
    # Métier vertical. Les brins alternent de part et d'autre des montants.
    centre=q(66.228,1.66,3.024)
    for t in (-1,1):
        b=centre+u*1.633*t
        poteau(o,d,c,b,2.794,LAQUE)
        socle(o,c,b+Y*.098,(.449,.214,1.294),PIN,BOIS,u)
    c.bloc(centre+Y*1.374,(3.396,2.716,.217),NOIX,PLEIN,equerre(u))
    for y in (.396,2.558):
        o.poutre(centre-u*1.912+Y*y,centre+u*1.912+Y*y,.166,MIEL)
    for i in range(-13,14):
        b=centre+u*i*.114
        o.fut(b+Y*.462,b+Y*2.486,.019,.022,LIN,BOIS,5)
    for j in range(24):
        pts=[centre+u*.114*i+Y*(.511+.06*j)+v*(.038*(-1 if (i+j)%2 else 1)) for i in range(-13,14)]
        for i,(a,b) in enumerate(zip(pts,pts[1:])):
            teinte=LAQUE if (abs(i-13)+j)%9 in (0,1) else VERT if i%4==0 else BLANC
            d.face([a,b,b+Y*.052,a+Y*.052],teinte,ÉTOFFE)
    banc(o,d,c,q(66.146,1.66,1.985),u)
    for i in range(4):
        a=q(58.736+.83*i,1.66,3.819)
        tresse(d,a,.387,.91,PIN)
        for j in range(9):
            b=a+radial(j*2.39)*.131
            o.fut(b+Y*.441,b+Y*(1.487+.078*j)+radial(j*2.39)*.176,.027,.02,MIEL,BOIS,5)
    # Haie courbe de cannes fendues au-delà du dernier banc.
    for i in range(-17,18):
        a=q(69.717+.413*cos(i*.137),1.66,.217*i)
        h=2.039+sin(i*.513)*.612+.116*cos(i*1.389)
        o.fut(a,a+Y*h,.079,.062,"b9a254",TRONC,8)
        disque(d,a+Y*(h+.004),Y,.049,.015,NOIX,TERRE,8)
        for y in (.422,.951):
            disque(d,a+Y*y,Y,.084,.043,LAQUE,BOIS,8)
    c.bloc(q(69.93,2.596,0.),(.419,1.912,7.694),NOIX,PLEIN,equerre(u))
    lunette(s,q(63.491,1.66,-4.237),-u)


def haltes(g,sol,voies):
    """Des amers distincts, retirés de la piste principale et des galeries."""
    banque="marais_balises"
    for k in range(3):
        nom="TravailDuJonc"+str(k)
        o=g.lot(banque,nom,"Balises",True)
        d=g.lot(banque,nom+"Fin","Balises",True)
        c=g.contact(banque,nom)
        col=(LAQUE,BLEU,VERT)[k]
        # Le pied pénètre le talus. La traverse du côté du chemin reste au-dessus des yeux.
        h=3.15+.412*k
        for lot in (c,o):lot.fut(-Y*1.149,Y*h,.186,.111,NOIX,TRONC,8)
        for y,r,t in ((.108,.321,.667),(.75,.259,.281),(1.477,.237,.199),(h-.19,.236,.241)):
            disque(o,Y*y,Y,r,t,col if y>.2 else FERRE,BOIS,8)
            disque(d,Y*(y+t*.478),Y,r*1.088,.053,OR,CUIVRE,8)
        if k==0:
            banc(o,d,c,p(0.,.047,.798),X,2.428)
            for s in (-1,1):
                o.bloc(p(s*.996,-.458,.78),(.201,1.238,.482),NOIX,BOIS)
            o.poutre(p(-1.603,3.077,0.),p(1.603,3.077,0.),.163,PIN)
            for i in range(-6,7):
                a=p(i*.227,3.054,-.558)
                b=p(i*.227,2.717,1.376)
                o.fut(a,b,.137,.101,MIEL,TRONC,6)
            for t in (-1,1):
                d.poutre(Y*2.09,Y*3.03+X*t*1.234,.09,PIN)
        elif k==1:
            o.poutre(Y*(h-.211)-X*1.53,Y*(h-.211)+X*1.53,.129,PIN)
            for t in (-1,1):
                q=Y*(h-.254)+X*t*1.168
                d.fut(q,q-Y*.719,.017,.017,NOIX,BOIS,5)
                tresse(d,q-Y*1.201,.237,.524,MIEL)
            disque(o,Y*1.791+Z*.141,Z,.433,.147,col,ÉMAIL,9)
            for j in range(9):
                a,b=cos(tau*j/9),sin(tau*j/9)
                disque(d,Y*(1.791+.316*b)+X*.316*a+Z*.229,Z,.054,.044,LIN,GRÈS,6)
        else:
            roue(o,d,Y*2.519+Z*.226,X,.74,col)
            for i in range(-3,4):
                t=Y*2.651-X*.211*i-Z*.177
                b=t+X*.171*i+Y*(2.92-abs(i)*.314)
                o.fut(t,b,.069,.024,MIEL,TRONC,6)
                d.fut(b-Y*.472,b,.086,.061,LAQUE,TRONC,6)
        o.poutre(Y*(h-.087),Y*(h-.087)+Z*.792,.091,NOIX)
        lanterne(d,Y*(h-.49)+Z*.641,X,.958,AMBRE)
        for lot in (o,d,c):lot.centre=p(5.*k-5.,0.,66.)
        g.ajouter(banque,o,d,c)
    for (x,z,a),k in balises(voies):
        q=p(x,sol.hauteur(x,z),z)
        nom="TravailDuJonc"+str(k)
        g.pose(banque,nom,q,a)
        g.pose(banque,nom+"Fin",q,a,1.,92)
        g.eclairer(q+Y*(2.659+.412*k)+radial(a).cross(Y)*.681,AMBRE,6.387,1.463)


def plumage(s):
    """Le blanc des toiles se retrouve en bout de parcours, au-dessus des fentes de guet."""
    o,d,c,q,u,v=s.o,s.d,s.c,s.q,s.u,s.v
    for i,z in enumerate((-53.,-37.,-18.)):
        # Les fils des vergues restent plus hauts que les mains courantes.
        for t in (-1,1):
            pied=q(2.386*t,2.1,z)
            poteau(o,d,c,pied,2.614,VERT,.108)
            angles=[pied+Y*2.466,q(2.107*t,5.668,z),q(.989*t,6.212,z),q(0.,6.293,z)]
            o.courbe(angles,[.093,.082,.063,.051],MIEL,BOIS,7)
            o.poutre(angles[1],angles[0]+u*1.021*t+Y*1.412,.054,OR,CUIVRE)
            for k in range(3):
                x0=2.379+.291*k
                a=q(x0*t,5.461+.084*k,z)
                b=q((x0+1.228)*t,6.18+.32*k,z)
                b1=b+v*.193-Y*.456
                o.face([a,b,b1],LIN if k!=1 else AZUR,TOILE)
                d.poutre(a,b,.031,OR,LAITON)
            a=angles[1]-u*t*.026
            for j in range(3):
                b=a+u*(.196*j*t)-Y*(.013+.097*j)
                d.fut(b,b-Y*.721,.024,.021,NOIX,BOIS,4)
                d.fut(b-Y*.684,b-Y*(1.134+.119*j),.042,.059,OR,LAITON,7)
        lanterne_suspendue(s,q(0.,6.282,z),.71,1.024)
        # Bandes d'incrustation affleurantes des trois seuils.
        for t in (-1,1):
            pale(d,q(t*1.724,2.122,z),u,-v,.229,3.126,VERT,ÉMAIL)
            for j in (-1,0,1):
                disque(d,q(t*1.724,2.129,z+j*.351),Y,.062,.015,OR,LAITON,9)
    # Trois panneaux tressés avec fentes à la hauteur des yeux, sous l'abri bas.
    for j in range(-1,2):
        a=q(-8.+j*2.912,1.24,34.648)
        c.bloc(a+Y*.671,(2.865,1.367,.215),NOIX,PLEIN,equerre(u))
        for k in range(17):
            t=a+u*(k-8)*.173
            d.fut(t,t+Y*1.311,.038,.033,PIN,BOIS,5)
        for k in range(13):
            for m in (-1,1):
                t=a+Y*(.047+k*.105)+v*(m*.049)
                col=MIEL if (j+k)%3 else VERT
                o.poutre(t-u*1.416,t+u*1.416,.079,col,BOIS,.054)
        o.poutre(a+Y*1.372-u*1.422,a+Y*1.372+u*1.422,.098,NOIX)
        o.poutre(a+Y*2.026-u*1.422,a+Y*2.026+u*1.422,.148,PIN)
        o.face([a-u*1.42+Y*2.094,a+u*1.42+Y*2.094,a+u*1.42+Y*2.818,
                a-u*1.42+Y*2.818],LIN if j else AZUR,TOILE)
    tablette=meuble(o,c,q(-10.131,1.24,33.517),-u,1.137,.903,.474)
    registre(d,tablette,-u)
    tasse(d,tablette+u*.396,VERT)


def vanner_carrelet(s):
    """Écrans en lames sous la toiture des treuils et voyants d'angle."""
    o,d,c,q,u,v=s.o,s.d,s.c,s.q,s.u,s.v
    for t in (-1,1):
        for j in range(4):
            a=q(8.408+j*2.282,18.16,t*5.177)
            for k in range(7):
                x0=2.183*k/7
                x1=2.183*(k+1)/7
                longueur=1.148+.274*sin(k*2.013+j)
                r=a+u*x0
                b=a+u*x1
                vers=v*(t*.397)-Y*longueur
                o.face([r,b,b+vers,r+vers],LIN if k%2 else LAQUE,TOILE)
                d.poutre(r+vers,b+vers,.054,OR,LAITON)
        for j in range(5):
            a=q(76.257,1.71,t*(.7+j*.574))
            d.fut(a,a+Y*.913,.061,.041,MIEL,BOIS,5)
            d.boule(a+Y*.859,(.144,.173,.146),VERT if j%2 else LAQUE,ÉMAIL,7,4)
    for x,z in ((105.39,30.77),(110.66,37.16)):
        a=q(x,1.28,z)
        tresse(o,a,.317,.671,MIEL)
        gerbe(d,a+Y*.54,s.rng,.83)


def eventail(s):
    """Le métier à tresser se reconnaît de la chaussée à sa claie en éventail."""
    o,d,c,q,u,v=s.o,s.d,s.c,s.q,s.u,s.v
    pied=q(56.793,5.673,0.)
    o.poutre(pied-v*5.387,pied+v*5.387,.243,NOIX)
    for t in (-1,1):
        a=pied+v*t*4.974
        o.poutre(a-Y*1.643+u*.653,a,.159,PIN)
        o.poutre(a+u*.426,a-v*t*1.663+Y*1.427,.118,MIEL)
        for i in range(7):
            origine=a-v*t*(i*.231+.326)
            l=.264+.622*abs(sin(i*.636))
            x=origine-v*.093
            y=origine+v*.093
            o.face([x,y,y-Y*l,x-Y*l],VERT if i%2 else LIN,ÉTOFFE)
            d.face([x-Y*l,y-Y*l,origine-Y*(l+.24)],LAQUE,ÉTOFFE)
        for j in range(4):
            b=q(58.637+3.028*j,5.126,t*5.687)
            tresse(d,b-Y*.769,.262,.786,PIN)
            d.fut(b,b+Y*.321,.027,.02,NOIX,BOIS,4)
    def brin(j,h):
        a=pi*.5+j*.144
        return pied+v*(cos(a)*h)+Y*(sin(a)*h)
    for i in range(-9,10):
        l=3.625+.31*cos(i*.934)+.217*(i%2)
        b=brin(i,l)
        o.fut(pied,b,.071,.043,MIEL,TRONC,7)
        o.fut(brin(i,l-.549),b,.096,.041,OR,CUIVRE,7)
        if i==9:continue
        for j in range(9):
            h=.973+.262*j
            col=LAQUE if (i+j)%4==0 else BLANC if j%2==0 else VERT
            o.face([brin(i,h),brin(i+1,h),brin(i+1,h+.223),brin(i,h+.223)],col,ÉTOFFE)
    for h in (.832,1.898,3.251):
        o.courbe([brin(i,h)-u*.046 for i in range(-9,10)],.039,OR,LAITON,6)
    disque(o,pied-u*.026,u,.817,.294,LAQUE,ÉMAIL,18)
    disque(o,pied-u*.188,u,.653,.062,LIN,BOIS,18)
    anneau(o,pied-u*.248,v,Y,.492,.043,OR,CUIVRE,18)
    for i in range(9):
        r=tau*i/9
        disque(d,pied-u*.262+(v*cos(r)+Y*sin(r))*.367,u,.084,.093,VERT,ÉMAIL,7)
