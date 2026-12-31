"""Place et loges de Rovia. Le portail de transfert est un repère de décor."""
from fabrique_blender import *
from rovia_palais import *
from rovia_ponts import paves, duc, cale, PAVES, BAS, OXYDE, IVOIRE_PONT, CENTRE, PLACE
from rovia_quais import digue, rebord

AZUL="316378"
MEA="5a9c92"


def ovale(o,p,u,v,a,b,rayon,ton,mat=GRÈS,n=61):
    o.courbe([p+u*a*cos(tau*j/n)+v*b*sin(tau*j/n) for j in range(n+1)],rayon,ton,mat,7,lisser=True)


def emmarchement(o,c,p):
    # Le quillon extérieur marque la première marche sur les pavés radiaux.
    for i in range(5):
        h=.144*i
        r=5.781-.398*i
        disque(o,p+Y*(h+.074),Y,r,.146,["b8b39e","eae0ca","d5cbb4","e2d5be","eae0cf"][i],GRÈS,64)
        anneau(o,p+Y*(h+.119),X,Z,r-.04,.041,IVOIRE,GRÈS,80)
        anneau(o,p+Y*(h+.138),X,Z,r-.113,.022,AZUL,ÉMAIL,80)
        for k in range(32):
            u=radial(k*pi/16)
            o.poutre(p+u*(r-.41)+Y*(h+.146),p+u*r+Y*(h+.146),.016,PLINTHE,GRÈS)
    c.fut(p-Y*.071,p+Y*.721,6.1,4.237,PLINTHE,PLEIN,60)
    for r,w,ton in [(3.996,.054,OR),(3.876,.073,AZUL),(3.56,.078,MEA),(2.14,.056,AZUL)]:
        anneau(o,p+Y*.724,X,Z,r,w*.51,ton,ÉMAIL,96)
    for m in range(32):
        a=tau*m/32
        u=radial(a)
        v=u.cross(Y)
        q=p+u*3.077+Y*.734
        o.face([q-u*.742,q-v*.263,q+u*.396,q+v*.263],JADE if m%2 else BLEU_PORTE,ÉMAIL)
        o.face([q-u*.333+Y*.002,q-v*.104+Y*.002,q+u*.239+Y*.002,q+v*.104+Y*.002],OR,LAITON)
        if m%4==0:
            rosace(o,p+u*7.713+Y*.013,v,u,1.14,JADE,ÉMAIL,8)


BLEU_PORTE="417198"


def cristal(g,o,c,p):
    r=g.r
    emmarchement(o,c,p)
    fond=g.lot("piazza","EclatPortail")
    centre=p+Y*3.739
    for s in (-1.,1.):
        q=p+X*3.224*s+Y*.72
        colonne(o,q,4.94,.398,LIN)
        for y,w,e,t in [(4.967,1.336,.146,LIN),(5.132,1.09,.212,PLINTHE),
                        (5.288,.78,.146,LIN),(5.412,.62,.148,JADE)]:
            o.taille_douce(q+Y*y,(w,e,w),t,GRÈS,coupe=.054)
        lanterne(o,q+Y*6.176,X,2.073,"93f4fa",OXYDE)
        g.eclairer(q+Y*6.111+Z*.313,"88edff",5.2,1.182)
        for z in (-1.,1.):
            a=p+X*2.311*s+Z*1.909*z+Y*.737
            for y,r0,r1,h in [(0.,.464,.439,.336),(.34,.31,.217,.872),(1.2,.288,.34,.147)]:
                o.fut(a+Y*y,a+Y*(y+h),r0,r1,IVOIRE,GRÈS,8)
            disque(o,a+Y*1.371,Y,.372,.062,OR,LAITON,10)
            o.boule(a+Y*1.58,(.244,.297,.244),MEA,ÉMAIL,12,6)
            c.fut(a,a+Y*1.73,.314,.232,IVOIRE,PLEIN,8)
        c.fut(q,q+Y*5.61,.456,.407,LIN,PLEIN,10)
    r0,h0=2.094,2.982
    c.bloc(centre,(3.914,5.79,.356),IVOIRE)
    ovale(o,centre,X,Y,r0+.29,h0+.31,.229,LIN)
    for s in (-1,1):
        for dr,h,r0p,col,mat,z in [(.0,.0,.08,OR,LAITON,.176),(.12,.12,.064,JADE,ÉMAIL,.202),
                                     (.284,.292,.039,OR,LAITON,.237),(.54,.42,.056,LIN,GRÈS,.098)]:
            ovale(o,centre+Z*z*s,X,Y,r0+dr,h0+h,r0p,col,mat)
        for k in range(24):
            a=tau*k/24
            q=centre+X*(r0+.298)*cos(a)+Y*(h0+.306)*sin(a)+Z*.251*s
            u=-X*sin(a)+Y*cos(a)
            v=X*cos(a)+Y*sin(a)
            o.face([q-v*.153,q+u*.092,q+v*.209,q-u*.092],OR,LAITON)
            disque(o,q+Z*.036*s,Z,.046,.09,AZUL,ÉMAIL,7)
    for i in range(80):
        a=i*tau/80
        b=(i+1)*tau/80
        def arc(t):
            return centre+X*r0*cos(t)+Y*h0*sin(t),(.5+.5*cos(t),.5+.5*sin(t))
        x,u=arc(a)
        z,v=arc(b)
        fond.face([centre,x,z],"73cfe7",PLEIN,[(.5,.5),u,v])
    for s in (-1.,1.):
        a=centre+X*s*3.251+Y*2.157
        b=centre+X*s*1.91+Y*2.716
        o.courbe([a,a-X*s*.317+Y*.442,b,centre+Y*3.64],[.322,.243,.253,.207],LIN,GRÈS,10)
        cable(o,p+X*s*3.227+Y*6.722,centre+Y*3.64,.78,.04,OR,25)
        ovale(o,p+Y*6.4+X*s*2.442,X,Y,.37,.45,.048,OR,LAITON,21)
    for z in (-1.,1.):
        q=centre+Y*3.581+Z*.251*z
        rosace(o,q,X*z,Y,.623,OR,LAITON,8,bouton=LIN)
        disque(o,q+Z*.069*z,Z,.219,.114,JADE,ÉMAIL,12)
        g.eclairer(centre+Z*1.363*z-Y*.666,"67ddff",7.6,2.61,.72)
    g.ajouter("piazza",fond)


def boutique(o,p,u,r,k,profondeur=1.846):
    v=u.cross(Y)
    axes=(u,Y,v)
    col=VOLETS[k%len(VOLETS)]
    large=3.732
    lon=profondeur
    for s in (-1,1):
        for t in (0.,-lon):
            a=p+u*s*(large*.5-.089)+v*t
            h=2.571 if t==.0 else 3.229
            o.bloc(a+Y*h*.5,(.126,h,.126),FONCE,BOIS,axes)
            disque(o,a+Y*.231,Y,.128,.139,OR,LAITON,8)
            disque(o,a+Y*(h-.107),Y,.102,.136,OR,LAITON,8)
        q=p+u*s*(large*.5-.089)
        o.poutre(q+Y*2.53,q-v*lon+Y*3.186,.142,CHENE,BOIS)
        o.poutre(q+Y*1.94,q-v*.688+Y*2.713,.081,FONCE,BOIS)
    stores(o,p-v*(lon+.06)+Y*3.291,u,large+.213,lon+.492,
           ["a94937","297274","d0a556","688347","b25c62"][k%5],r,.739)
    o.bloc(p-v*lon+Y*1.079,(large-.14,2.131,.138),col,BOIS,axes)
    for h in (.197,.98,1.611,2.154):
        o.bloc(p+Y*h-v*(lon-.19),(large-.217,.076,.483),CHENE,BOIS,axes)
    o.bloc(p+Y*.389-v*.331,(large-.227,.818,.719),CHENE,BOIS,axes)
    for h in (.063,.794):
        o.bloc(p+Y*h-v*.292,(large-.149,.083,.814),FONCE,BOIS,axes)
    for j in range(5):
        q=p+u*(j-2)*.652
        q0=q+Y*.853-v*.296
        o.bloc(q0,(.59,.131,.627),"704530",BOIS,axes)
        for s in (-1.,1.):
            o.bloc(q0+v*s*.312+Y*.068,(.633,.153,.045),"d49e65",BOIS,axes)
            o.bloc(q0+u*s*.283+Y*.068,(.057,.139,.608),"c49365",BOIS,axes)
        fruit=["9ac34d","c74339","feaa46","823c75","dbbb5f"][(j+k)%5]
        for z in range(14):
            a=q0+u*r.uniform(-.191,.191)+Y*r.uniform(.145,.259)+v*r.uniform(-.181,.181)
            e=r.uniform(.064,.102)
            o.boule(a,(e,e*.97,e),melange(fruit,r.uniform(.824,1.166)),FRUIT,6,3)
        for y in (1.016,1.644,2.193):
            a=q+Y*y-v*(lon-.194)
            e=r.uniform(.121,.191)
            ton=r.choice(["adc8bf","f8ecd1","ce875b","9cb9b0"])
            o.fut(a,a+Y*.267,e*.56,e,ton,TERRE,10)
            o.fut(a+Y*.267,a+Y*.409,e,e*.521,ton,TERRE,10)
            disque(o,a+Y*.421,Y,e*.628,.043,col,ÉMAIL,10)
    lanterne(o,p+u*1.46+Y*2.132+v*.037,u,.859)

def banc(o,p,u,ton=FONCE):
    v=u.cross(Y)
    axes=(u,Y,v)
    for s in (-1,1):
        a=p+u*s*.916
        o.bloc(a+Y*.212,(.171,.386,.468),PLINTHE,GRÈS,axes)
        o.poutre(a-v*.163+Y*.271,a-v*.349+Y*1.126,.067,FONTE,FER)
        o.poutre(a+Y*.369+v*.211,a+Y*.688+v*.194,.058,FONTE,FER)
        o.poutre(a+Y*.688+v*.231,a+Y*.696-v*.29,.064,FONTE,FER)
    for j in range(4):
        o.bloc(p+Y*.457+v*(j-1.5)*.136,(2.21,.082,.117),ton,BOIS,axes)
    for j in range(3):
        o.bloc(p+Y*(.731+j*.14)-v*(.199+j*.034),(2.21,.121,.078),ton,BOIS,axes)


def place(sortie):
    g=Fabrique("Transfert004","rovia",sortie)
    r=g.r
    cle="piazza"
    c=g.contact(cle,"Place")
    o=g.lot(cle,"FontaineDuPortail")
    digue(o,c,1020.,1060.,-2940.,-2900.)
    cristal(g,o,c,CENTRE)
    for k in range(5):
        d=g.lot("etalages","EchoppeRovia%d"%k,"Marché",True)
        boutique(d,X*0.,X,r,k)
        g.ajouter("etalages",d)
    d=g.lot("etalages","Banc004","Marché",True)
    banc(d,X*0.,X)
    g.ajouter("etalages",d)
    for j in range(4):
        angle=pi*.5*j
        u=radial(angle)
        v=u.cross(Y)
        p=CENTRE+v*PLACE
        rebord(o,p-u*20.,p+u*20.,r)
        cale(o,c,p-u*1.9,u,j%2==0)
        for t in (-1.,1.):
            a=p+u*t*10.936-v*1.329
            g.pose("arches","Lampadaire",a,angle,1.31,345)
            g.eclairer(a+Y*4.516,"ffcb81",8.,1.94,.277)
            c.fut(a,a+Y*3.223,.166,.146,LIN,PLEIN,8)
            q=p+u*t*7.62-v*4.31
            if (t==1 and j in [0,2]) or (j%2 and t==-1):
                g.pose("etalages","EchoppeRovia%d"%j,q,angle+pi,1.,241)
                c.bloc(q+v*.911+Y*1.16,(3.82,2.32,2.11),PLINTHE,PLEIN,(-u,Y,-v))
                g.eclairer(q-v*.306+Y*2.013,"ffcc83",4.9,1.06,.215)
            else:
                g.pose("etalages","Banc004",q,angle+pi,1.,167)
                c.bloc(q+Y*.476,(2.196,.913,.511),PLINTHE,PLEIN,(u,Y,v))
            q=CENTRE+u*9.382*t+v*9.883
            disque(o,q+Y*.206,Y,1.446,.412,IVOIRE,GRÈS,16)
            anneau(o,q+Y*.422,X,Z,1.386,.091,PLINTHE,GRÈS,19)
            disque(o,q+Y*.429,Y,1.283,.048,"664a39",BLOC,19)
            c.fut(q,q+Y*.461,1.349,1.349,PLINTHE,PLEIN,13)
            for m in range(10):
                a0=m*tau*.1
                q0=q+radial(a0)*.826+Y*.478
                if m%2==0:
                    g.pose("fougeres","Palmure%d"%r.randrange(3),q0,a0,.915,114)
                else:
                    g.pose("treilles","Vasque%d"%r.randrange(5),q0,a0+pi*.5,.564,113)
        for s in (1.,-1.):
            b=CENTRE+v*9.078+u*s*4.728
            o.poutre(b-v*1.734,b+v*4.536,.027,PLINTHE,GRÈS,.134)
    # Quatre embarcadères, deux gabarits de postes. Les croix d'eau sont
    # parcourues par les mêmes points que dans le plan de jeu.
    g.ajouter(cle,o,c)
    g.finir(CENTRE,44.)
