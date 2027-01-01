"""Les trois portes du village du premier méandre, visibles depuis leurs rues.

Reprendre l'implantation et le sol du logis. Le vitrage, les décors et leurs
contacts sont construits ensemble. La rue reste présente derrière les meneaux.
"""
from rovia_verre import *
from rovia_usco import festin
from rovia_negoces import tonne
from maillage import PATE

BISCUIT=("ab4831","a85539","975139","b65a3a","944432","7d3b28","ac5941","aa3f29")
VELIN="edcb92"
PLOMB="342f32"
CIEL="8bccdc"
OEUF="eeac39"
CORAIL="c34538"
BRUN="613621"
NACRE="fff8cd"


def meuble(o,c,p,u,w,d,h,bois=ORME,plaque=False,tablette=True):
    """Le haut du plateau est la cote de pose, pieds compris dans la collision."""
    v=u.cross(Y)
    axes=equerre(u)
    c.bloc(p+Y*h*.5,(w,h,d),PRUNE,PLEIN,axes)
    for i in (-1,1):
        a=p+u*i*(w*.5-.133)
        for j in (-1,1):
            t=a+v*j*(d*.5-.106)
            o.bloc(t+Y*h*.455,(.112,h*.931,.107),PRUNE,BOIS,axes)
            disco=t+Y*.133
            disque(o,disco,Y,.089,.111,ANTIQUE,CUIVRE,8)
        o.bloc(a+Y*.217,(.079,.089,d-.03),bois,BOIS,axes)
        o.bloc(p+v*i*(d*.5-.061)+Y*(h-.17),(w-.136,.184,.073),bois,BOIS,axes)
    if tablette:
        o.bloc(p+Y*.278,(w-.064,.072,d-.196),bois,BOIS,axes)
    else:
        o.bloc(p+Y*.196,(w-.13,.111,.095),PRUNE,BOIS,axes)
    if plaque:
        o.bloc(p+Y*(h-.066),(w,.132,d),CHARBON,FER,axes)
        for s in (-1,1):
            for j in range(5):
                disque(o,p+u*w*.198*(j-2)+v*d*.502*s+Y*(h-.079),v,.026,.026,OR,LAITON,8)
    else:
        n=max(2,round(d/.216))
        for i in range(n):
            ton=melange(bois,.98+.11*cos(i*4.116))
            o.bloc(p+Y*(h-.053)+v*d*((i+.5)/n-.5),(w,.106,d/n-.003),ton,BOIS,axes)
    return p+Y*h


def claie(o,c,p,u,r,ton,w=2.965,h=2.5):
    """Étagère à niche centrale et tiroirs de marqueterie."""
    v=u.cross(Y)
    axes=equerre(u)
    c.bloc(p+Y*(h*.5),(w,h,.496),PRUNE,PLEIN,axes)
    o.bloc(p+Y*h*.487-v*.187,(w,.96*h,.092),BRUN,BOIS,axes)
    for j in (-1,1):
        o.bloc(p+Y*h*.495+u*j*(w*.5-.063),(.088,h,.504),ORME,BOIS,axes)
        o.bloc(p+Y*.274+u*j*w*.241,(w*.463,.387,.421),ton,BOIS,axes)
        o.bloc(p+Y*.274+u*j*w*.241+v*.211,(w*.421,.29,.041),PRUNE,BOIS,axes)
        disque(o,p+Y*.276+u*j*w*.241+v*.253,v,.051,.081,VEINE,LAITON,10)
    for j in range(5):
        h0=h*(.194+j*.2)
        t=p+Y*h0
        o.bloc(t-Y*.041,(w+.028,.08,.51 if j<4 else .61),PAN,BOIS,axes)
        o.bloc(t-Y*.053+v*.261,(w,.034,.027),MIEL,LAITON,axes)
        if j==4:continue
        n=8+j%3
        for k in range(n):
            b=t+u*w*.854*((k+.5)/n-.5)+v*r.uniform(-.041,.079)
            e=min(w*.38/n,r.uniform(.066,.145))
            teinte=VERRERIE[(k if j%2==1 else j+k//3)%8]
            if j==3 and k%2==1:
                b+=Y*.011
                o.fut(b,b+Y*.239,.089,.144,teinte,ÉMAIL,12)
                anneau(o,b+Y*.237,u,v,.141,.018,OR,LAITON,14)
            elif k%4==0:
                for i in range(3+j):
                    disque(o,b+Y*(i*.043+.019),Y,.132,.034,PALE,ÉMAIL,12)
                    anneau(o,b+Y*(i*.043+.026),u,v,.132,.008,ton,ÉMAIL,14)
            else:
                flacon(o,b+Y*e*1.25,v,teinte,e)


def brasier(g,o,c,p,u,r,taverne=False):
    """Bouche en briques sur deux jambages, sole à 94 cm ou âtre bas."""
    axes=equerre(u)
    v=u.cross(Y)
    base=.244 if taverne else .937
    hauteur=1.311 if taverne else 1.314
    rayon=.819 if taverne else .654
    w=3.116 if taverne else 2.824
    def b(x,y,z):
        return p+u*x+v*z+Y*y
    c.bloc(b(.0,1.646,-.686),(w,3.291,1.563),BRUN,PLEIN,axes)
    for y,h,prof,ton in [(.04,.152,2.073,BAS),(base*.5,base,1.618,BRIQUE),(base-.052,.116,1.919,BAS)]:
        o.bloc(b(.0,y,-.643),(w+.087,h,prof),ton,BLOC,axes)
    o.bloc(b(.0,1.441,-1.318),(w,3.266,.214),BISCUIT[2],BLOC,axes)
    o.bloc(b(.0,1.169,-1.181),(w*.771,1.936,.083),PLOMB,PLEIN,axes)
    # Alternance boutisses et panneresses. L'arc porte sur les montants.
    for s in (-1,1):
        q=b((w*.25+rayon*.5)*s,(base+2.344)*.5,-.629)
        o.bloc(q,(w*.5-rayon,2.357-base,1.309),BAS,BLOC,axes)
        n=ceil((2.372-base)/.164)
        for j in range(n):
            m=(w*.5-rayon)*(.518+.139*(-1)**j)
            dx=rayon
            for largeur in (m,w*.5-rayon-m):
                t=b(s*(dx+.5*largeur),base+(2.372-base)*(j+.5)/n,.028)
                o.bloc(t,(largeur-.016,(2.372-base)/n-.017,.167),r.choice(BISCUIT),BLOC,axes)
                dx+=largeur
        q=b(s*(rayon+.146),base,-.034)
        o.bloc(q+Y*(hauteur-base)*.5,(.327,hauteur-base,.341),BAS,GRÈS,axes)
        for y in (base+.017,hauteur-.07):
            o.bloc(b(s*(rayon+.141),y,.042),(.377,.141,.333),CRAIE,GRÈS,axes)
    y0=hauteur+rayon
    o.bloc(b(.0,(y0+2.44)*.5,-.643),(w,2.484-y0,1.423),BRIQUE,BLOC,axes)
    for j in range(19):
        x1=-rayon+2.*rayon*j/19.
        x2=-rayon+2.*rayon*(j+1)/19.
        def front(x):return hauteur+sqrt(max(.0,rayon*rayon-x*x))
        for q,z in [([b(x1,front(x1),.072),b(x2,front(x2),.072),b(x2,y0+.065,.072),b(x1,y0+.065,.072)],0),
                    ([b(x1,front(x1),.07),b(x2,front(x2),.07),b(x2,front(x2),-1.236),b(x1,front(x1),-1.236)],1)]:
            o.face(q,BRIQUE if z==0 else PLOMB,BLOC)
    cintre(o,b(.0,hauteur,.102),u,v,rayon,rayon,.278,.21,"b2926d",BLOC,17,claveaux=True,cle=.107)
    for y,h,d,ton,m in [(2.452,.228,1.846,PRUNE,BOIS),(2.581,.086,1.862,VEINE,LAITON),
                          (2.999,.788,1.42,CRAIE,CHAUX)]:
        o.bloc(b(.0,y,-.637),(w+.143,h,d),ton,m,axes)
    q=b(.0,2.964,.109)
    disque(o,q,v,.303,.146,ANTIQUE,CUIVRE,22)
    anneau(o,q+v*.073,u,Y,.263,.022,VEINE,LAITON,22)
    rosace(o,q+v*.084,u,Y,.221,AMBRE,ÉMAIL,8)
    for s in (-1,1):
        o.poutre(q+u*.323*s,q+u*s*(w*.5-.09),.043,ANTIQUE,LAITON)
        q0=b(s*(w*.5-.212),2.771,.241)
        lanterne(o,q0,u,.879)
    if taverne:
        for i in range(9):
            a=r.uniform(-.286,.367)
            q=b(a,base+r.uniform(.0,.239),r.uniform(-.754,-.133))
            v0=(u+Y*r.uniform(-.239,.274)+v*r.uniform(-.194,.229))*.517
            o.fut(q-v0,q+v0,.142,.094,r.choice([PLOMB,BRUN,PRUNE]),TRONC,8)
        for i in range(19):
            q=b(r.uniform(-.664,.664),base+.103,r.uniform(-.857,-.268))
            o.fut(q,q+Y*r.uniform(.272,.86)+u*.147,.115,.008,r.choice(["fc801d","ffb22b","fd4919"]),FEU,7)
        o.poutre(b(-.798,1.462,-.371),b(.82,1.462,-.371),.057,CHARBON,FER)
        o.poutre(b(.0,1.497,-.371),b(.0,1.237,-.371),.024,PLOMB,FER)
        t=b(0.,.951,-.371)
        o.boule(t,(.317,.276,.317),PLOMB,FER,14,9)
        anneau(o,t+Y*.166,u,Y,.244,.019,PLOMB,FER,16,0,pi)
        anneau(o,t+Y*.156,u,v,.272,.048,PRUNE,FER,20)
    else:
        for j in range(4):
            q=b(.0,base+.008,-.559)
            disque(o,q+Y*(.191*j/4),Y,.544-j*.141,.06,["f64108","ff7e1a","ffbd29","ffe783"][j],FEU,22)
        for i in range(22):
            q=b(r.uniform(-.607,.604),base+.047,r.uniform(-1.082,-.876))
            o.boule(q,(.083,r.uniform(.184,.586),.114),r.choice(["e25213","f49318","e83719"]),FEU,9,5)
        for j in range(5):
            q=b(-.572,1.041,-.596+j*.098)
            o.fut(q,q+u*1.144,.019,.019,"ffcd53",FEU,7)
        a=b(.094,1.176,-.514)
        t=b(.746,1.291,1.547)
        o.poutre(a,t,.043,PLOMB,FER)
        o.poutre(t,t+(t-a)*.129,.068,ORME,BOIS)
        o.boule(a,(.126,.133,.195),"ffe36e",FEU,12,8)
        # Chevalet en Y sous la canne.
        q=a.lerp(t,.917)
        o.bloc(q-Y*.592,(.097,1.097,.081),PLOMB,FER,axes)
        for s in (-1,1):
            o.poutre(q-Y*.127,q+u*s*.096+Y*.046,.036,CHARBON,FER)
            o.poutre(q-Y*.827,q-Y*1.271+u*s*.318,.059,CHARBON,FER)
        c.bloc(b(.57,.641,.81),(.667,1.297,1.614),PLOMB,PLEIN,axes)
    g.eclairer(b(.0,base+.464,.278),"ff9d39" if taverne else "ff7621",6.91,3.892,.297)


def outillage(o,p,u,r):
    v=u.cross(Y)
    # Paires de pinces et ciseaux en acier, cuiller de poirier.
    for i in range(3):
        q=p+u*(i-1)*.243+Y*.018
        for s in (-1,1):
            o.poutre(q-v*.273+u*s*.041,q+v*.146-u*.049*s,.021,CHARBON,FER)
            if i==0:
                t=q+v*.207-u*.066*s
                anneau(o,t,u,v,.047,.012,TUYAU,LAITON,10,rayon_v=.084)
            elif i==1:
                o.poutre(q+v*.143-u*s*.051,q+v*.269-u*.027*s,.036,PRUNE,BOIS)
        disque(o,q-v*.083,Y,.022,.038,OR,LAITON,8)
    t=p+u*.536
    o.poutre(t+v*.336+Y*.047,t-v*.231+Y*.044,.036,PRUNE,BOIS)
    o.boule(t-v*.196+Y*.089,(.106,.094,.127),ORME,BOIS,10,6)
    disque(o,t-v*.197+Y*.167,Y,.077,.007,BRUN,BOIS,10)


def chevalet(g,o,c,p,u,r):
    v=u.cross(Y)
    # Le banc du verrier laisse rouler la canne sur ses deux accoudoirs.
    meuble(o,c,p,u,1.357,.612,.516,ORME,False,False)
    for s in (-1,1):
        for j in (-1,1):
            q=p+u*.568*s+v*.197*j
            o.bloc(q+Y*.693,(.072,.484,.063),PANS[1],BOIS,equerre(u))
        q=p+u*s*.566+Y*.94
        o.bloc(q+v*.262,(.113,.088,1.388),PRUNE,BOIS,equerre(u))
        o.bloc(q+Y*.044+v*.262,(.104,.013,1.388),TUYAU,FER,equerre(u))
    a=p+Y*1.011+v*.166-u*1.026
    t=a+u*2.374
    o.poutre(a,t,.035,CHARBON,FER)
    o.poutre(a,a+u*.493,.061,PAN,BOIS)
    lot=o.souffle
    lot.boule(t,(.19,.13,.13),IRIS[1],ÉMAIL,16,10)
    lot.fut(t+u*.073,t+u*.227,.079,.063,IRIS[0],ÉMAIL,12)
    disque(o,a,u,.033,.062,OR,LAITON,9)


def conduit(o,p,u,r,h,gros):
    v=u.cross(Y)
    taille=1.124 if gros else .868
    axes=equerre(u)
    q=p+Y*h
    o.bloc(p+Y*(h+2.884)*.5,(taille,h-2.821,taille),BISCUIT[1],BLOC,axes)
    for i in range(10):
        y=-i*.321
        if not i%3:
            o.bloc(q+Y*y,(taille+.168,.153,taille+.168),PIERRE,GRÈS,axes)
        else:
            for j in range(4):
                m=radial(angle(u)+j*pi*.5)
                t=q+m*.504*taille+Y*y
                for s in (-1,1):
                    o.bloc(t+m.cross(Y)*taille*.228*s,(taille*.466,.191,.047),
                           r.choice(BISCUIT),BLOC,equerre(m.cross(Y)))
    for s in (-1,1):
        t=q+u*.253*taille*s
        o.fut(t,t+Y*.785,.226,.199,BRIQUE,TERRE,14)
        disque(o,t+Y*.773,Y,.231,.182,PIERRE,GRÈS,14)
        disque(o,t+Y*.868,Y,.16,.013,CHARBON,PLEIN,14)


def souffleur(g,o,c,plan,r):
    p,u,v,w,l=logis(plan,419)
    def t(x,z,h=.0):return p+u*x+v*z+Y*h
    brasier(g,o,c,t(2.028,-3.681),u,r)
    conduit(o,t(2.018,-4.341),u,r,11.459,True)
    # Bâtir un deuxième four de recuisson, fermé sur la droite du premier.
    q=t(5.879,-3.646)
    axes=equerre(u)
    for lot in o,c:
        lot.bloc(q-v*.496+Y*1.021,(2.726,2.033,1.583),BRIQUE,BLOC,axes)
        lot.bloc(q-v*.447+Y*2.146,(2.834,.266,1.784),PIERRE,GRÈS,axes)
    for i in (-1,1):
        for j in (-1,1):
            t0=q+v*.329+u*i*.589+Y*(1.076+j*.406)
            o.bloc(t0,(1.094,.678,.104),PLOMB,FER,axes)
            for s in (-1,1):
                o.bloc(t0+Y*.288*s+v*.057,(1.133,.041,.067),TUYAU,FER,axes)
                for k in (-1,1):
                    disque(o,t0+Y*.281*s+u*k*.463+v*.091,v,.036,.047,OR,LAITON,7)
            o.bloc(t0+v*.078,(.154,.156,.09),ANTIQUE,CUIVRE,axes)
            anneau(o,t0+v*.161,u,Y,.116,.024,OR,LAITON,12)
    conduit(o,q-v*.718-Y*.719,u,r,11.127,False)
    for i in range(6):
        t0=q+Y*2.459+u*(i-2.5)*.371
        flacon(o,t0,v,VERRERIE[i],.144)
    # Marbre, outils et cannes. Chacun se lit depuis l'accès central.
    q=meuble(o,c,t(-2.741,-1.993),u,3.722,1.27,.912,plaque=True)
    outillage(o,q+u*.596+v*.121,u,r)
    for j in range(3):
        a=q-u*1.596+v*(j-1)*.234+Y*.023
        o.poutre(a,a+u*1.318,.038,CHARBON,FER)
        o.bloc(a+u*.186,(.416,.041,.061),PRUNE,BOIS,axes)
        o.boule(a+u*1.378,(.058,.056,.076),VERRERIE[j],ÉMAIL,9,6)
    chevalet(g,o,c,t(3.553,.163),u,r)
    claie(o,c,t(-2.689,-4.687),u,r,ANTIQUE,3.117)
    claie(o,c,t(-7.142,-.281),-v,r,AZUR,2.862)
    atelier=t(7.172,-.04)
    o.bloc(atelier+Y*1.269,(.402,2.496,3.14),PANS[0],BOIS,axes)
    c.bloc(atelier+Y*1.177,(.752,2.417,3.137),PRUNE,PLEIN,axes)
    for h in (.172,.924,1.382):
        o.bloc(atelier-u*.344+Y*h,(.431,.094,3.32),ORME,BOIS,axes)
    for j in range(17):
        q=atelier-u*.381+v*.181*(j-8)+Y*.22
        e=r.uniform(1.364,2.631)
        a=q+Y*e
        o.poutre(q,a,.041,CHARBON,FER)
        disque(o,a-Y*.289,Y,.046,.388,PAN,BOIS,8)
        disque(o,a-Y*.093,Y,.047,.068,OR,LAITON,8)
    for a,z in [(-6.,-3.917),(-6.026,-2.889),(5.409,2.147),(-4.077,3.307)]:
        q=t(a,z)
        tonne(o,q,r,False,.966)
        c.fut(q,q+Y*.943,.393,.388,PRUNE,PLEIN,10)
        for i in range(23):
            m=radial(i*2.373)
            a0=q+Y*.416+m*r.uniform(.036,.246)
            b=a0+Y*r.uniform(.786,1.469)+m*.113
            o.fut(a0,b,.019,.019,r.choice(IRIS),ÉMAIL,7)
    q=meuble(o,c,t(3.982,3.042),u,2.446,.897,1.02)
    for j in range(7):
        a=q+u*((j-3)*.286)+v*(.135*(-1)**j)
        flacon(o,a+Y*.168,v,IRIS[(2*j)%10],.133)
    # Tréteau de bois fendu hors des deux fenêtres.
    for x,z in [(-6.329,2.671),(-6.306,3.694),(-1.92,-3.593)]:
        q=t(x,z)
        c.bloc(q+Y*.418,(1.608,.773,.758),PRUNE,PLEIN,axes)
        for j in range(6):
            for k in range(3):
                a=q+u*(j-2.5+(k%2)*.37)*.232+Y*(k*.208+.138)
                b=a+v*r.uniform(.426,.559)
                o.fut(a-v*.346,b,.131,.126,r.choice([BRUN,PRUNE,PAN]),TRONC,8)
                disque(o,b,v,.096,.014,MIEL,BOIS,8)
    g.eclairer(t(5.176,.651,2.63),"ffcf81",8.84,3.429)
    g.eclairer(t(-4.826,-.849,2.394),"ffd9ad",9.818,3.196)


def verre_plomb(o,p,u,v,rayon,nb,k,carton=False):
    """Rose montée dans son cerclage. Sur le patron, seuls les joints restent."""
    n=u.cross(v).normalized()
    r=rayon
    t=PLOMB if not carton else "533e28"
    def a(j,rel=.0):
        b=j*tau/nb
        return p+(u*cos(b)+v*sin(b))*r*rel
    joints=set()
    def pan(q,couleur):
        if not carton:
            o.souffle.face(q,couleur,ÉMAIL)
            o.courbe([*q,q[0]],r*.011,t,FER,5)
            return
        # Sur le patron, deux pétales contigus partagent le même trait.
        for x,z in zip(q,q[1:]+q[:1]):
            cle=frozenset((tuple(x),tuple(z)))
            if cle not in joints:
                joints.add(cle)
                o.fut(x,z,r*.006,r*.006,t,BOIS,5)
    anneau(o,p,u,v,r,r*(.006 if carton else .043),t,FER,nb*4)
    if not carton:anneau(o,p,u,v,r*1.034,r*.026,VEINE,LAITON,nb*4)
    for i in range(nb):
        ton=IRIS[(i+k)%10]
        j=a(i,.228)
        q=a(i+.5,.531)
        s=a(i-.5,.531)
        b=a(i+.5,.846)
        e=a(i-.5,.846)
        h=a(i,.796)
        pan([p,a(i-.5,.133),j,a(i+.5,.133)],OEUF)
        pan([a(i+.5,.133),a(i,.228),q],CIEL)
        pan([a(i+.5,.133),q,a(i+1,.228)],IRIS[(k+3)%10])
        pan([j,q,h,s],ton)
        pan([s,h,e],IRIS[k])
        pan([q,b,h],COBALT)
        pan([h,b,a(i+.5,1.),a(i,1.),a(i-.5,1.),e],IRIS[(i*3+k)%10])
    if not carton:
        disque(o,p,n,r*.094,r*.066,OR,LAITON,13)
        o.boule(p+n*.051,(r*.06,r*.06,r*.06),CORAIL,ÉMAIL,11,7)


def vitrail(g,o,c,plan,r):
    p,u,v,w,l=logis(plan,415)
    axes=equerre(u)
    def t(x,z,h=.0):return p+u*x+v*z+Y*h
    for i,(x,z,a,rayon) in enumerate([(2.81,-2.962,.0,1.139),(5.148,-2.772,-.364,.921),
                                     (-5.783,-2.771,.48,.994)]):
        u0=u*cos(a)+v*sin(a)
        v0=u0.cross(Y)
        q=t(x,z)
        A=equerre(u0)
        c.bloc(q+Y*1.331,(rayon*1.891,2.629,.764),PRUNE,PLEIN,A)
        for s in (-1,1):
            t0=q+u0*s*.654*rayon
            o.bloc(t0+Y*.114,(.212,.207,1.228),PAN,BOIS,A)
            o.bloc(t0+Y*1.164-v0*.128,(.103,2.286,.118),ORME,BOIS,A)
            o.poutre(t0+Y*.146-v0*.513,t0-v0*.124+Y*1.338,.093,PRUNE,BOIS)
        for h in (.63,1.992):
            o.bloc(q+Y*h-v0*.118,(rayon*1.578,.116,.141),PRUNE,BOIS,A)
        verre_plomb(o,q+Y*1.644,u0,Y,rayon,(12,10,8)[i],i*2)
        g.eclairer(q-v0*.598+Y*1.663,["ffd279","84dfff","ab98fd"][i],6.1,1.479)
    q=meuble(o,c,t(2.893,-.482),u,3.126,1.636,.95,PAN)
    o.bloc(q+Y*.008,(2.21,.016,1.536),"c9a572",ÉTOFFE,axes)
    verre_plomb(o,q+Y*.022,u,-v,.688,12,0,True)
    outillage(o,q+u*1.21,-v,r)
    for i in range(24):
        a=q-u*1.327+v*r.uniform(-.661,.626)+u*r.uniform(-.172,.18)+Y*(.013+i*.0022)
        b=radial(angle(u)+i*2.39)
        m=b.cross(Y)
        e=r.uniform(.061,.154)
        o.face([a-b*e,a+m*e,a+b*e*.69,a-m*e*.519],r.choice(IRIS),ÉMAIL)
    q=meuble(o,c,t(-3.381,1.127),-v,3.499,1.608,1.04,PRUNE)
    for i in range(6):
        a=q+v*(i-2.5)*.51
        for j in range(4+i%3):
            b=a+Y*(.011+j*.021)
            o.bloc(b,(1.381,.02,.473),IRIS[(i*2+j//2)%10],ÉMAIL,axes)
    q=t(-1.073,-3.287)
    # Compas sur pied, grande lentille et deux cercles articulés.
    disque(o,q+Y*.123,Y,.512,.227,PRUNE,BOIS,14)
    c.fut(q,q+Y*2.297,.539,.387,PRUNE,PLEIN,9)
    disque(o,q+Y*.551,Y,.086,1.,OR,LAITON,10)
    q+=Y*1.691
    for i in range(3):
        m=u*cos(i*.53)+v*sin(i*.53)
        anneau(o,q,m,Y,.727+i*.091,.035,VEINE,LAITON,32)
    o.souffle.boule(q,(.669,.669,.222),CIEL,ÉMAIL,22,14)
    for j in range(36):
        a=u*cos(j*tau/36)+Y*sin(j*tau/36)
        o.poutre(q+a*(.872 if j%3 else .821),q+a*.956,.018,OR,LAITON)
    for x,z,h,k in [(7.624,.391,v,1),(-7.363,-.617,-v,2),(-3.966,3.847,-u,0),
                     (3.844,3.864,-u,3)]:
        claie(o,c,t(x,z),h,r,IRIS[k],2.922,2.646)
    for x,z,k in [(-2.884,-2.722,0),(4.946,1.742,3),(-5.814,.531,4)]:
        q=t(x,z)
        meuble(o,c,q,u,.64,.658,.551,ORME,False,False)
        disque(o,q+Y*.568,Y,.311,.069,IRIS[k],ÉTOFFE,13)
    for h,z,nb in [(2.986,.419,25),(3.043,-1.691,17)]:
        # Laisser le milieu de l'axe libre à hauteur d'œil.
        for s in (-1,1):
            a=t(s*7.19,z,h)
            b=t(s*1.69,z,h)
            carillon(o,a,b,r,.237,nb//2,True)
    g.eclairer(t(-4.128,.162,2.47),"f9da95",8.65,4.173)
    g.eclairer(t(4.827,.63,2.61),"ffe9b8",8.761,3.456)


def poire(o,p,u,r,e=.093):
    v=u.cross(Y)
    t=r.choice(["ebbc47","efb13b","e9be54","d7b240","cc9934"])
    o.boule(p+Y*e,(e,e,e),t,FRUIT,11,7)
    o.fut(p+Y*e*1.25,p+Y*e*2.479,e*.938,e*.41,t,FRUIT,12)
    o.boule(p+Y*e*2.367,(.477*e,.452*e,.479*e),t,FRUIT,10,5)
    o.poutre(p+Y*e*2.634,p+Y*e*3.351+u*e*.169,.132*e,PRUNE,BOIS)
    feuille(o,p+Y*e*2.887,u*e*1.357+Y*.23*e,v*.394*e,OLIVE,15.)


def gateau(o,p,u,r,e=.231):
    v=u.cross(Y)
    disque(o,p+Y*.027,Y,e*1.172,.049,NACRE,ÉMAIL,17)
    anneau(o,p+Y*.056,u,v,e*1.097,.022,JADE,ÉMAIL,20)
    o.boule(p+Y*.103,(e,.098,e),ORME,PATE,20,7)
    disque(o,p+Y*.172,Y,e*.911,.064,MIEL,PATE,23)
    anneau(o,p+Y*.184,u,v,e*.922,.031,OCRE,PATE,23)
    for i in range(10):
        b=radial(angle(u)+i*tau/10)
        t=p+b*e*.544+Y*.207
        o.boule(t,(.046,.029,.054),r.choice([NACRE,OEUF]),FRUIT,8,4)
        o.boule(t+b*e*.178+Y*.017,(.031,.034,.028),CORAIL,FRUIT,8,5)


def poire_dor(g,o,c,plan,r):
    p,u,v,w,l=logis(plan,412)
    axes=equerre(u)
    def t(x,z,h=.0):return p+u*x+v*z+Y*h
    brasier(g,o,c,t(-.041,-3.633),u,r,True)
    conduit(o,t(.0,-4.133),u,r,11.337,True)
    # Trois tables, un long comptoir, des gâteaux et la réserve au frais.
    for x,z,a in [(3.379,2.638,.0),(3.614,-.416,.11),(-3.167,3.012,-.08)]:
        q=t(x,z)
        u0=u*cos(a)+v*sin(a)
        festin(o,q,u0,r)
        c.bloc(q+Y*.428,(2.411,.857,1.116),PRUNE,PLEIN,equerre(u0))
        for s in (-1,1):
            c.bloc(q+Y*.243+u0.cross(Y)*s*.974,(2.26,.491,.424),PRUNE,PLEIN,equerre(u0))
        for s in (-1,1):poire(o,q+Y*.866+u0*s*.339,u0,r,.067)
    q=meuble(o,c,t(-3.981,.106),u,3.581,.863,1.113,ORME)
    o.bloc(q-Y*.631+v*.439,(3.49,.994,.066),ANTIQUE,BOIS,axes)
    for j in range(5):
        a=q+u*.661*(j-2)+v*.494-Y*.596
        o.bloc(a,(.604,.786,.071),PRUNE,BOIS,axes)
        o.bloc(a+v*.05,(.522,.672,.074),PAN,BOIS,axes)
        rosace(o,a+v*.092,u,Y,.219,OR,LAITON,6)
    for j in (-1,1):gateau(o,q+u*.954*j+v*.051,u,r,.261)
    for i in range(9):
        x,z=i%3,i//3
        poire(o,q+u*.196*(x-1)+v*.181*(z-1),u,r,.087)
    for i in (-1,1):
        a=q+u*1.54*i
        flacon(o,a+Y*.149,v,IRIS[(i+2)%10],.117)
        t0=t(-3.981+1.481*i,.106)
        o.bloc(t0+Y*1.579,(.129,3.217,.139),PRUNE,BOIS,axes)
        c.bloc(t0+Y*1.571,(.133,3.201,.146),PRUNE,PLEIN,axes)
        for h in (1.263,2.174,2.847):disque(o,t0+Y*h,Y,.117,.077,OR,LAITON,10)
    q=t(-3.981,.106,2.764)
    o.bloc(q,(3.628,.171,.762),ORME,BOIS,axes)
    for j in range(12):
        t0=q+u*.246*(j-5.5)+v*.363
        disque(o,t0-Y*.096,Y,.093,.017,OR,LAITON,12)
        disque(o,t0-Y*.151,Y,.017,.114,OR,LAITON,8)
        o.souffle.fut(t0-Y*.176,t0-Y*.337,.065,.108,IRIS[(j//3)*2],ÉMAIL,14)
        anneau(o,t0-Y*.334,u,v,.107,.012,OR,LAITON,14)
    claie(o,c,t(-5.65,-2.131),-v,r,ANTIQUE,2.942,2.911)
    claie(o,c,t(5.694,-2.194),v,r,CORAIL,2.917,2.692)
    # Réserve de l'auberge, à l'écart de la table partagée.
    for x,z,ferme in [(4.827,-4.091,True),(3.842,-4.317,False),(2.817,-4.217,True),
                     (-4.238,-4.114,True),(-3.158,-4.123,True),(-2.358,-3.392,True)]:
        a=t(x,z)
        tonne(o,a,r,ferme,1.113)
        c.fut(a,a+Y*1.114,.473,.487,PRUNE,PLEIN,9)
        if ferme and x<0.:
            gateau(o,a+Y*1.119,u,r)
        elif not ferme:
            for j in range(10):
                poire(o,a+Y*1.063+radial(j*2.43)*(.089+.246*j/10),u,r,.092)
        else:
            disque(o,a+Y*1.134,Y,.154,.04,OR,LAITON,14)
            flacon(o,a+Y*1.297,v,IRIS[1],.117)
    for x,z in [(3.61,-.381),(3.34,2.69),(-3.41,2.748)]:
        a=t(x,z,2.414)
        o.poutre(a,a+Y*.813,.038,PRUNE,FER)
        lanterne(o,a,u,1.372)
        g.eclairer(a-Y*.238,"ffc177",5.2,1.876,.197)
    # L'enseigne est visible sur ses deux faces au retour de la place.
    q=t(-3.126,l*.5+.145,3.237)
    o.poutre(q,q+v*1.856,.095,PRUNE,FER)
    o.poutre(q-Y*.629,q+v*.779,.087,PRUNE,FER)
    a=q+v*1.199-Y*.729
    disque(o,a,u,.508,.151,ANTIQUE,CUIVRE,22)
    for s in (-1,1):
        anneau(o,a+u*.086*s,v,Y,.471,.039,OR,LAITON,22)
        poire(o,a+u*.099*s-Y*.339,v,r,.231)
        o.poutre(q+v*(1.217+s*.213),a+v*s*.213,.034,CHARBON,FER)
    g.eclairer(t(-4.268,-1.693,2.114),"ffce93",7.371,3.717,.04)


def tissu(o,p,u,w,d,ton,fil,r):
    v=u.cross(Y)
    axes=equerre(u)
    t=p+Y*.018
    o.bloc(t,(w,.013,d),ton,ÉTOFFE,axes)
    for s in (-1,1):
        for i,col in enumerate((fil,NACRE,fil)):
            y=t+Y*(.009+.002*i)
            o.bloc(y+u*s*(w*.5-.048-i*.047),(.031,.002,d-.033),col,ÉTOFFE,axes)
            o.bloc(y+v*s*(d*.5-.048-i*.047),(w-.033,.002,.031),col,ÉTOFFE,axes)
        for i in range(32):
            a=t+u*w*((i+.5)/32.-.5)+v*d*.498*s
            o.poutre(a,a+v*r.uniform(.039,.109)*s+u*r.uniform(-.031,.028),.012,VELIN,ÉTOFFE)
    for i in (-1,0,1):
        for j in (-1,0,1):
            q=t+u*i*w*.291+v*j*d*.291+Y*.019
            e=min(w,d)*(.106 if i==0 or j==0 else .069)
            for k,teinte in enumerate([fil,ton,NACRE,ton]):
                m=e*(1.15-k*.224)
                y=q+Y*(k*.004)
                o.face([y+v*m,y+u*m*.923,y-v*m,y-u*m*.923],teinte,ÉTOFFE)


def suspens(o,q,u,r,k,herbe=False):
    """Un bouquet d'herbes séchées ou un faisceau de cannes et de tiges."""
    v=u.cross(Y)
    o.poutre(q,q-Y*.129,.018,PRUNE,BOIS)
    q-=Y*.109
    for i in range(9):
        a=u*cos(i*2.39)+v*sin(i*2.39)
        t=q+a*r.uniform(.04,.153)-Y*r.uniform(.22,.531)
        o.poutre(q,t,.012,OLIVE if herbe else PAN,TRONC)
        if herbe:
            for j in range(6):
                b=radial(j*2.451)
                feuille(o,t+Y*(.024*j),b*.111-Y*.074,b.cross(Y)*.033,
                        r.choice([OLIVE,"7b9042","788139","467b42"]),15.)
        for j in range(4):
            t0=t-Y*(.044*j)+radial(1.671*j)*.027
            o.boule(t0,(.046-j*.006,.048,.045-j*.005),["b64328","dda33b","8576bc","c66144"][k%4],FRUIT,6,4)
    anneau(o,q-Y*.077,u,v,.061,.022,MIEL,BOIS,10)


def finitions(g,o,c,p,u,w,l,r,k):
    axes=equerre(u)
    v=u.cross(Y)
    # Longrines, clés et sous-face du premier étage, vues depuis l'entrée.
    for j in range(3):
        q=p+Y*3.052+v*l*(j-1)*.321
        o.bloc(q,(w-.491,.252,.219),PRUNE,BOIS,axes)
        for s in (-1,1):
            a=q+u*s*(w*.5-.427)
            o.poutre(a-Y*.816,a-u*s*1.272,.154,PAN,BOIS)
            for m in (-.71,-.515,-.284):
                o.bloc(a+u*m*s,(.076,.277,.236),OR if m!=-.515 else ANTIQUE,LAITON,axes)
            o.bloc(a-Y*1.507,(.167,3.073,.179),PRUNE,BOIS,axes)
            if j!=1 and (k==2 or j==0):
                for i in range(3):
                    a0=a-u*(1.516+.473*i)*s
                    suspens(o,a0,u,r,(i+k+j)%4,k==2)
    if k==2:
        tissu(o,p+v*1.11,u,2.117,4.479,CORAIL,MIEL,r)
        tissu(o,p-v*1.62,u,3.631,.813,"244f52",OR,r)
        # Sous le manteau du comptoir, un râtelier de casseroles.
        q=p-u*3.271-v*4.776+Y*2.639
        o.poutre(q-u*1.361,q+u*1.174,.051,PLOMB,FER)
        for i in range(5):
            a=q+u*(i-2)*.487
            b=a-Y*r.uniform(.419,.777)+v*.068
            o.poutre(a,b,.052,PLOMB,FER)
            disque(o,b,v,.177,.146,["b66333","bb835b","885638"][i%3],CUIVRE,14)
            anneau(o,b+v*.083,u,Y,.138,.016,MIEL,LAITON,14)
        # Rayonnage à miches et à épices.
        q=p+u*3.663-v*4.758+Y*2.486
        o.bloc(q,(2.988,.091,.529),PAN,BOIS,axes)
        for i in range(6):
            a=q+u*.431*(i-2.5)
            if i%2==0:
                o.boule(a+Y*.169,(.196,.13,.176),MIEL,PATE,10,7)
            else:
                o.fut(a+Y*.042,a+Y*.392,.111,.166,ANTIQUE,ÉMAIL,12)
                disque(o,a+Y*.406,Y,.164,.027,OR,LAITON,12)
        for s in (-1,1):
            o.poutre(q+u*s*1.103-v*.199-Y*.376,q+u*s*1.103+v*.187,.067,PRUNE,BOIS)
        for i in (-1,0,1):
            a=p+u*(i*1.47+3.478)+Y*2.98
            suspens(o,a,u,r,i+1,True)
    if k==1:
        tissu(o,p+v*1.174,u,2.041,5.291,COBALT,MIEL,r)
        tissu(o,p-v*2.624-u*2.439,u,1.869,1.782,ANTIQUE,OEUF,r)
        # Trois châssis en cours de montage sur la table basse.
        for j in range(3):
            q=p+u*(2.162+j*.727)-v*.482+Y*.332
            anneau(o,q,u,v,.33,.041,PRUNE,BOIS,22)
            anneau(o,q+Y*.093,u,v,.332,.026,OR,LAITON,22)
            for i in range(6):o.poutre(q,q+radial(i*pi/3)*.338,.027,PLOMB,FER)
    if k==0:
        q=p-v*4.78-u*.28+Y*2.628
        o.bloc(q,(1.292,.12,.438),ORME,BOIS,axes)
        for j in range(4):
            a=q+u*(j-1.5)*.298
            o.boule(a+Y*.183,(.123,.128,.116),IRIS[j],ÉMAIL,10,6)
            a+=Y*.023
            o.poutre(a,a-Y*.644,.034,PLOMB,FER)
            for s in (-1,1):o.poutre(a-Y*.491,a-Y*.814+u*s*.093,.021,PLOMB,FER)
        q=p-u*2.744-v*1.996
        for i in range(3):
            a=q+u*(i-1)*1.061+Y*.332
            o.bloc(a,(.832,.197,.542),PAN,BOIS,axes)
            for s in (-1,1):
                o.bloc(a+v*.266+Y*.136*s,(.926,.074,.071),PRUNE,BOIS,axes)
                disque(o,a+v*.286+u*s*.336,v,.046,.069,OR,LAITON,8)
            for j in range(21):
                b=a+Y*.129+u*r.uniform(-.319,.339)+v*r.uniform(-.193,.193)
                o.bloc(b,(.097,.081,.09),IRIS[(2*i+j%2)%10],ÉMAIL,equerre(radial(j*.365)))


def souffleurs(sortie):
    g=Fabrique("Souffleurs004","rovia",sortie)
    plan=Relief(sortie).plan
    for cle,fonction in (("chambre_des_fours",souffleur),("atelier_du_vitrail",vitrail),("poire_dor",poire_dor)):
        o=g.lot(cle,fonction.__name__.capitalize()+"004")
        o.souffle=g.lot(cle,"Flacons"+fonction.__name__.capitalize())
        c=g.contact(cle,fonction.__name__.capitalize())
        fonction(g,o,c,plan,g.r)
        idx,k={souffleur:(419,0),vitrail:(415,1),poire_dor:(412,2)}[fonction]
        p,u,v,w,l=logis(plan,idx)
        finitions(g,o,c,p,u,w,l,g.r,k)
        g.ajouter(cle,o,o.souffle,c)
    g.finir(tuple(OUEST),66.)
