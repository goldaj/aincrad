"""Des greniers au bord du lac aux pignons d'ardoise de Dessell.

Les 122 maisons partagent vingt maillages. Les tailles, les emplacements et
les angles viennent du registre de la carte. La copie de chaque objet est
liée au modèle dans Blender et le jeu relit les mêmes transformations.
"""
from pathlib import Path
import sys
import bpy
from math import cos,sin,pi,tau,atan2,ceil
from random import Random

sys.path.insert(0,str(Path(__file__).resolve().parent))
from bois_003 import (plan,preparer,livrer,point,Decor,anneau,radial,
    X,Y,Z,V,BOIS,TRONC,LAMPE,LAITON,BLOC,FER,CUIVRE,GRÈS,MOUSSE,LIMBE,PETALE,
    melange,buisson,limbe,houppier,lanterne,branche,GRAVURE,VITRE,ÉTOFFE,ÉMAIL,
    TERRE,FRUIT,appui,disque,arche,panier,couronne,paroi,bande,BOIS_OMBRE,
    BOIS_MIEL,RIVE,VERT,OR,BLEU,oeil,rocher,ROC,FEU,vasque,liane,borne)
from maillage import Lot,CHAUX,CHAUME,ARDOISE,bvec
from zumfut_blender import enseigne,chapiteau,jardin,balcon,etal

RIVES=point(-2580,19.5,1160)
DESSELL=point(-1420,17.7,-3020)


def croisee(o,q,v,col,verre,auvent,r):
    u=Y.cross(v)
    axe=(u,Y,v)
    o.bloc(q+v*.046,(1.554,1.763,.184),BOIS_OMBRE,BOIS,axe)
    o.bloc(q+v*.159,(1.294,1.483,.052),verre,LAMPE if verre.startswith("f") else VITRE,axe)
    for k in (-1,1):
        a=q+u*.88*k+v*.145
        o.bloc(a,(.371,1.599,.138),col,BOIS,axe)
        for h in (-.68,.68):
            o.bloc(a+Y*h+v*.07,(.38,.096,.073),RIVE,BOIS,axe)
    for x,y in [(1.394,.087),(.084,1.492)]:
        o.bloc(q+v*.208,(x,y,.089),"875330",BOIS,axe)
    o.bloc(q-Y*.877+v*.179,(1.87,.151,.428),"947048",BOIS,axe)
    if auvent:
        o.bloc(q+Y*.977+v*.219,(2.326,.141,.624),col,BOIS,axe)
        if r.random()<.54:
            o.bloc(q-Y*.81+v*.431,(1.462,.239,.261),"955334",TERRE,axe)
            for k in range(6):
                a=q-Y*.71+v*.446+u*(k-2.5)*.216
                buisson(o,a,.317,r,"6b914c",5,k%3==1)


def vantail(o,q,v,col,detail,r):
    u=Y.cross(v)
    axe=(u,Y,v)
    for j in range(9):
        a=q+u*((j-4)*.193)+v*.189
        o.bloc(a+Y*1.22,(.186,2.482,.071),melange(col,r.uniform(.81,1.21)),BOIS,axe)
    for h in (.28,1.87,2.381):
        o.bloc(q+Y*h+v*.266,(1.79,.184,.072),BOIS_OMBRE,BOIS,axe)
        for s in (-1,1):
            o.fut(q+Y*h+v*.31+u*.639*s,q+Y*h+v*.35+u*.639*s,.049,.043,OR,LAITON,7)
    for s in (-1,1):
        o.bloc(q+u*s*.924+Y*1.28+v*.192,(.194,2.66,.25),RIVE,BOIS,axe)
        o.bloc(q+u*s*.924+Y*.239+v*.192,(.322,.521,.367),"91826a",GRÈS,axe)
    o.bloc(q+Y*2.589+v*.164,(2.364,.217,.472),RIVE,BOIS,axe)
    o.bloc(q+Y*.063+v*.384,(2.442,.12,1.221),"a2987b",GRÈS,axe)
    anneau(o,q+Y*1.204+u*.624+v*.351,u,Y,.111,.023,OR,LAITON,12)
    disque(o,q+Y*1.307+u*.624+v*.283,v,.084,.144,OR,LAITON,8)
    if detail:
        chapiteau(o,q+Y*2.84+v*.642,v,3.722,1.817,col)
        o.poutre(q-u*1.364+Y*2.21,q-u*1.364+v*.683+Y*2.21,.096,RIVE,BOIS)
        lanterne(o,q-u*1.364+v*.566+Y*1.524,1.013)
    else:
        o.bloc(q+v*.533+Y*2.78,(3.26,.21,1.611),col,BOIS,axe)
        for s in (-1,1):
            a=q+u*1.453*s
            o.poutre(a+Y*2.012,a+v*1.169+Y*2.67,.135,RIVE,BOIS)


def combles(o,h,rise,ton,nord,r,variante):
    """Égouts débordants et pignons. Les rangs de lauzes se recouvrent."""
    faitage=Y*(h+rise)
    for s in (-1,1):
        p=X*6.351*s
        o.face([p+Y*h-Z*4.782,p+faitage,p+Y*h+Z*4.782],"c7ab82",CHAUX)
        for t in (-1,1):
            o.poutre(p+X*s*.049+Y*h+Z*4.822*t,p+X*s*.049+faitage,.211,BOIS_OMBRE,BOIS)
            o.poutre(p+X*s*.07+Y*h+Z*2.93*t,p+X*s*.07+Y*(h+rise*.672),.131,RIVE,BOIS)
        o.poutre(p+X*s*.069+Y*h,p+X*s*.069+faitage,.211,BOIS_OMBRE,BOIS)
        if variante%3==0: oeil(o,p+Y*(h+rise*.348)+X*s*.255,X*s,.583,"fee0a1",False)
    for s in (-1,1):
        v=Z*s
        u=Y.cross(v)
        q=v*5.535+Y*(h-.423)
        pente=faitage-q
        n=pente.normalized().cross(u)
        if n.y<0:n=-n
        o.face([q-u*7,q+u*7,faitage+u*7,faitage-u*7],BOIS_OMBRE,BOIS)
        o.bloc(q,(14.14,.278,.408),RIVE,BOIS)
        if nord:
            for j in range(10):
                a=q+pente*(j/10)+n*.116
                b=q+pente*((j+1)/10)+n*.061
                for i in range(18):
                    x=-7.+14.*i/18
                    t=x+14./18
                    col=melange(ton,r.uniform(.84,1.155))
                    o.face([a+u*x,a+u*t,b+u*t,b+u*x],col,ARDOISE)
                    o.face([a+u*t,a+u*x,a+u*x-n*.081,a+u*t-n*.081],melange(col,.69),ARDOISE)
        else:
            for j in range(32):
                a=q+u*(j*.44-7.03)
                haut=faitage+u*(j*.44-7.03)
                col=melange(ton,r.uniform(.774,1.06))
                o.face([a+n*.32,a+n*.32+u*.447,haut+u*.447+n*.381,haut+n*.381],col,CHAUME)
                o.face([a,a+n*.32,a+n*.32+u*.447,a+u*.447],melange(col,.698),CHAUME)
                for k in range(4):
                    b=a+u*(k*.11)+n*r.uniform(.09,.309)
                    o.face([b,b+u*.107,b+v*.134-Y*r.uniform(.177,.39)],col,CHAUME)
            for j in (1,3):
                c=q+pente*(j*.233)+n*.379
                o.poutre(c-X*7.,c+X*7.,.108,BOIS_MIEL,BOIS)
        for t in (-1,1):
            d=u*6.979*t
            o.poutre(q+d+Y*.186,faitage+d+Y*.21,.378 if nord else .531,RIVE,BOIS)
        if s==1 and variante%3!=1:
            # Lucarne, sous sa propre petite ferme.
            a=Y*(h+.68)+v*4.297
            o.bloc(a,(2.46,1.79,1.39),BOIS_MIEL,BOIS)
            croisee(o,a+v*.746,v,"60523d","ffe79c",False,r)
            for t in (-1,1):
                c=a+u*1.487*t+Y*.861
                b=a+Y*1.923
                o.face([a+v*.701+Y*.8,c+v*.701,b+v*.701],"caa67b",CHAUX)
                o.face([c+v*1.05,c-v*1.552,b-v*2.452,b+v*1.05],ton,ARDOISE if nord else CHAUME)
                o.poutre(c+v*1.041,b+v*1.041,.174,RIVE,BOIS)
    o.bloc(faitage+Y*(.106 if nord else .364),(14.396,.456,.591),BOIS_OMBRE,BOIS)
    for s in (-1,1):
        a=faitage+X*6.68*s
        o.fut(a,a+Y*1.163,.169,.074,"884d31",BOIS,8)
        o.boule(a+Y*1.12,(.18,.233,.18),OR,LAITON,8,4)
    if nord or variante%2==0:
        q=Y*(h+rise*.76)-X*3.771-Z*1.544
        o.bloc(q,(1.427,4.954,1.248),"968772",BLOC)
        o.bloc(q+Y*2.38,(1.667,.38,1.492),"625648",BLOC)
        for s in (-1,1):
            a=q+Y*2.493+X*s*.321
            o.fut(a,a+Y*.696,.266,.197,"a25c3d",TERRE,9)


def modele(nord,k):
    r=Random(31147+971*k+(91 if nord else 0))
    nom=("Bourg" if nord else "Lac")+str(k)
    o=Lot(nom,groupe="Modeles")
    etages=(2+(k%4==0)) if nord else (1+(k%3==1))
    h=etages*3.24+.44
    rise=r.uniform(3.43,5.05) if nord else r.uniform(3.65,4.57)
    toit=r.choice(["405262","545568","315158","445369","5c6066"] if nord else ["c59a4c","ac7935","b39549","ce9b4a"])
    col=r.choice(["325f63","734339","9b6332","6b7445","49616f","41746b","6a4046"])
    mur=r.choice(["e3cb96","c89e76","ecc694","b2b192","d6b990"])
    o.bloc(Y*.31,(12.967,1.42,9.832),"766451" if nord else "968166",BLOC)
    o.bloc(Y*(h*.5+.186),(12.748,h-.322,9.638),mur,CHAUX)
    for y in (.751,h,*[3.24*j+.189 for j in range(1,etages)]):
        o.bloc(Y*y,(13.023,.278,9.911),RIVE,BOIS)
    for j,v in enumerate([Z,X,-Z,-X]):
        u=Y.cross(v)
        axe=(u,Y,v)
        w=12.78 if j%2==0 else 9.649
        q=v*(4.824 if j%2==0 else 6.389)
        for s in (-1,1):
            o.bloc(q+u*s*(w*.5-.087)+Y*h*.5+v*.047,(.28,h,.19),BOIS_OMBRE,BOIS,axe)
        for n in range(etages):
            base=q+Y*n*3.24
            if j==0 and n==0:
                vantail(o,base,v,col,k%2==0,r)
                if k%3==0:
                    enseigne(o,base+u*2.3+Y*2.576+v*.511,v,col)
                    o.poutre(base+u*2.3+Y*3.123,base+u*2.3+Y*3.123+v*.639,.105,RIVE,BOIS)
            elif j%2==0 and n>0:
                croisee(o,base+Y*1.796,v,col,"ffe18b",False,r)
                if n==1 and k%3==0: balcon(o,base+Y*.258+v*.197,v,col,3.942)
            for s in (-1,1):
                x=w*(.322 if j%2==0 else .236)
                a=base+u*s*x+Y*1.826
                croisee(o,a,v,col,r.choice(["ffe3a2","f6c580","83a19f","88beb2"]),j==0 and n==0,r)
                if j%2==0:
                    o.bloc(base+u*s*2.17+Y*1.68+v*.052,(.174,3.447,.134),RIVE,BOIS,axe)
                if n>0:
                    o.poutre(base+u*s*(w*.5-.113)+v*.092+Y*.222,
                             base+u*s*(w*.5-1.153)+v*.092+Y*3.286,.151,BOIS_OMBRE,BOIS)
    combles(o,h,rise,toit,nord,r,k)
    return o,h,rise


def puits(g):
    """Un caillebotis affleurant laisse passer tous les chemins du village."""
    o=g.lot("PuitsDuLac")
    p=RIVES
    disque(o,p+Y*.006,Y,1.743,.021,"343326",FER,40)
    for i in range(-8,9):
        x=i*.176
        t=(1.571**2-x*x)**.5
        o.bloc(p+X*x+Y*.031,(.079,.024,t*2),"8f6c4a",BOIS)
        o.bloc(p+Z*x+Y*.02,(t*2,.021,.055),"685040",FER)
    for d in (1.625,1.837,2.1,3.546):
        anneau(o,p+Y*.041,X,Z,d,.052,OR if d<2 else "635c41",CUIVRE,48)
    for s in (-1,1):
        a=p+X*2.381*s
        o.fut(a,a+Y*4.86,.213,.177,RIVE,BOIS,9)
        appui(g,a+Y*2.38,(.424,4.817,.424))
        disque(o,a+Y*.242,Y,.51,.513,"93856a",BLOC,10)
        for t in (-1,1):
            o.poutre(a+Y*3.314,a+Y*4.417+Z*t*1.675,.146,BOIS_MIEL,BOIS)
            lanterne(o,a+Y*1.59+Z*t*.321,.983)
    q=p+Y*3.87
    o.fut(q-X*2.944,q+X*2.944,.153,.153,RIVE,BOIS,12)
    for k in range(13):
        disque(o,q+X*(k*.071-.413),X,.348,.066,"d6b568",ÉTOFFE,16)
    a=q-X*1.91
    o.poutre(a,a-Y*1.517,.049,"9a764b",ÉTOFFE)
    o.fut(a-Y*1.971,a-Y*1.402,.282,.346,"896243",BOIS,12)
    for j in (1.589,1.903): anneau(o,a-Y*j,X,Z,.332,.034,RIVE,FER,12)
    for s in (-1,1):
        b=q+Z*2.672*s+Y*.573
        t=q+Y*2.395
        o.face([b-X*3.106,b+X*3.106,t+X*3.106,t-X*3.106],"a88041",CHAUME)
        for j in (-1,1):
            o.poutre(b+X*2.926*j,t+X*2.926*j,.216,RIVE,BOIS)
        o.poutre(b-X*3.17,b+X*3.17,.264,BOIS_MIEL,BOIS)
        for j in range(20):
            x=(j-9.5)*.303
            o.poutre(b+X*x,t+X*x,.13,"d6ad52",CHAUME)
    o.poutre(q-X*3.45+Y*2.419,q+X*3.45+Y*2.419,.331,RIVE,BOIS)


def kiosque(g,o,p,w,i):
    a=atan2((DESSELL-p).z,(DESSELL-p).x)
    r=w*.457
    for j in range(8):
        d=radial(a+(j+.5)*tau/8)
        f=radial(a+(j+1.5)*tau/8)
        b=p+d*r
        c=p+f*r
        o.fut(b,b+Y*3.713,.148,.116,RIVE,BOIS,8)
        appui(g,b+Y*1.854,(.298,3.807,.298))
        o.poutre(b+Y*3.621,c+Y*3.621,.214,RIVE,BOIS)
        if j%2==0:
            o.poutre(b+Y*3.444,b+Y*3.444-d*1.21,.097,RIVE,BOIS)
            lanterne(o,b+Y*2.657-d*1.106,1.207)
        sommet=p+Y*6.67
        t=b+Y*3.71+d*.493
        u=c+Y*3.71+f*.493
        o.face([t,u,sommet],melange(["477475","315270","a85c3c","677842"][i%4],.94+.16*sin(j)),ARDOISE)
        o.poutre(t,sommet,.103,"987349",LAITON)
        if j in (1,2,3,4,5):
            q=b.lerp(c,.5)
            v=(p-q).normalized()
            o.bloc(q+Y*.367,((c-b).length,.591,.686),BOIS_MIEL,BOIS,(Y.cross(v),Y,v))
            appui(g,q+Y*.367,((c-b).length,.591,.686),v)
    o.fut(p+Y*6.636,p+Y*7.728,.23,.031,OR,LAITON,7)


def rotonde(g):
    """Les six rues passent entre les piliers. La tour apparaît au-delà du bourg."""
    o=g.lot("AiguilleDeDessell")
    p=DESSELL
    for j,rad in enumerate([2.62,2.93,3.424,3.52,5.576,6.771,7.228]):
        anneau(o,p+Y*.021,X,Z,rad,.041,OR if j%2==0 else BLEU,LAITON,64)
    for i in range(16):
        d=radial(tau*i/16)
        t=Y.cross(d)
        o.face([p+d*3.58+Y*.062,p+d*4.146+t*.242+Y*.062,p+d*5.45+Y*.062,p+d*4.146-t*.242+Y*.062],
               BLEU if i%2 else "994d36",ÉMAIL)
    for j in range(4):
        a=pi*.25+tau*j/4
        v=radial(a)
        u=Y.cross(v)
        q=p+v*4.747
        appui(g,q+Y*3.716,(1.18,7.49,1.173),v)
        for h,h2,ra,rb,col,mat in [(0,.383,.894,.837,"9a927e",GRÈS),
                                   (.383,.834,.733,.569,"534f4b",BLOC),
                                   (.834,5.768,.568,.396,"bfb9a6",GRÈS),
                                   (5.768,6.174,.46,.733,OR,LAITON),
                                   (6.174,7.218,.782,.691,"68768b",BLOC)]:
            o.fut(q+Y*h,q+Y*h2,ra,rb,col,mat,8)
        for y in (1.101,1.31,5.28,5.468,6.43):
            disque(o,q+Y*y,Y,.629 if y<5.4 else .789,.116,OR,LAITON,8)
        for s in [-1,1]:
            o.courbe([q+Y*3.54,q+Y*6.114-v*.881*s,q-v*3.04*s+Y*7.34,p+Y*8.373] if s>0 else
                     [q+Y*3.54,q+Y*5.689+u*1.322-v*.58,p+Y*7.281+u*3.428-v*.182,p+Y*8.373],
                     [.17,.257,.295,.144],BLEU,BOIS,8)
            lanterne(o,q+u*s*.681+Y*1.55,1.681,"b4f7ed")
    t=p+Y*7.356
    for h in (0.,.291,.778):
        anneau(o,t+Y*h,X,Z,4.678-h*.21,.161,OR if h!=.291 else BLEU,LAITON,48)
    for j in range(12):
        d=radial(tau*j/12)
        q=t+d*4.76
        o.fut(q,q+d*.41+Y*2.42,.258,.021,BLEU,ÉMAIL,6)
        o.boule(q+d*.41+Y*2.458,(.113,.165,.113),"ffe093",LAMPE,6,3)
    o.fut(p+Y*3.61,t,.019,1.146,"4aa7be",GRAVURE,9)
    o.fut(t,t+Y*4.543,1.146,.016,"bffafa",GRAVURE,9)
    for j in range(5):
        d=radial(tau*j/5)
        anneau(o,t,d,Y,1.864,.045,OR,LAITON,25,rayon_v=3.024)
    # Des bancs dans les intervalles des rues rayonnantes.
    for j,a in enumerate((.658,2.466,3.753,5.697)):
        v=radial(a)
        jardin(g,o,p+v*13.536,-v,j)


def maison(g,k,r,modeles,scene):
    nom,x,z,w,d,a=r
    nord=z<0
    q=point(x,DESSELL.y if nord else RIVES.y,z)
    v=point(-sin(a),0,cos(a))
    u=Y.cross(v)
    indice=(k*7+3)%(12 if nord else 8)
    modele,h,rise=modeles[nord,indice]
    echelle=point(w/14.,1.,d/11.)
    obj=modele.copy()
    obj.name="Maison%03d"%k
    obj.location=bvec(q)
    obj.rotation_euler.z=-a
    obj.scale=(echelle.x,echelle.z,1.)
    scene.objects.link(obj)
    appui(g,q+Y*(h*.5-.19),(w*.914,h+.383,d*.894),v)
    for s in [-1,1]:
        t=q+v*d*.502*s+Y*(h-.416)
        p=q+Y*(h+rise+.12)
        x=u*w*.496
        g.contact.face([t-x,t+x,p+x,p-x],"777777",BLOC)
    # Les jardins, barils et bois de chauffe individualisent les abords
    # sans modifier le modèle partagé ni la largeur des trois voies centrales.
    o=g.lot("Abords%03d"%k)
    p=q+v*d*.474
    col=BLEU if nord else VERT
    if k%3==0:
        t=p+u*w*.259+v*.49
        o.bloc(t+Y*.346,(2.43,.723,.734),RIVE,BOIS,(u,Y,v))
        appui(g,t+Y*.36,(2.41,.723,.752),v)
        for j in range(6):
            buisson(o,t+u*(j-2.5)*.374+Y*.673,.53,g.r,"73934e",7,j%2==0)
    elif k%3==1:
        t=p-u*w*.251+v*.337
        for j in range(4):
            for i in range(4-j):
                y=t+v*((i-1.42+.5*j)*.239)+Y*(.128+.217*j)
                o.fut(y-u*1.173,y+u*1.173,.12,.121,BOIS_MIEL if (i+j)%3==0 else RIVE,TRONC,7)
        appui(g,t+Y*.391,(2.367,.813,.867),v)
    else:
        t=p+u*w*.273+v*.46
        o.fut(t,t+Y*1.055,.459,.418,BOIS_MIEL,BOIS,12)
        for h0 in (.146,.818,1.02): disque(o,t+Y*h0,Y,.477-.036*h0,.079,BOIS_OMBRE,FER,12)
        appui(g,t+Y*.509,(.863,1.057,.86),v)
    if k%4==0:
        liane(o,p+u*w*.428+Y*(h-.58),v,9,g.r)
    if k%5==1:
        q=p-u*w*.404+v*.617
        o.fut(q,q+Y*2.518,.14,.091,BOIS_OMBRE,BOIS,7)
        lanterne(o,q+Y*2.527,1.122,"ffcb81")
        appui(g,q+Y*1.267,(.287,2.703,.277))


def verger(g,o,p,i,nord):
    """Les branches retombent hors des rayons de marche de la place."""
    r=g.r
    tronc="584037"
    h=r.uniform(5.5,8.7)
    o.courbe([p-Y*.18,p-X*.194+Y*h*.5,p+Y*h],[.56,.357,.144],tronc,TRONC,9)
    appui(g,p+Y*h*.43,(.842,h*.92,.748))
    disque(o,p+Y*.1,Y,2.44,.267,"847254",BLOC,24)
    disque(o,p+Y*.238,Y,2.132,.068,"597433",MOUSSE,22)
    anneau(o,p+Y*.289,X,Z,2.241,.15,BOIS_MIEL,BOIS,24)
    appui(g,p+Y*.117,(3.563,.374,3.54))
    for j in range(24):
        d=radial(j*tau/24)
        q=p+d*r.uniform(.688,1.93)+Y*.234
        buisson(o,q,r.uniform(.547,1.07),r,"83963d",7,j%2==0)
    for k in range(9):
        a=k*2.39+i
        d=radial(a)
        q=branche(o,p+Y*h*(.464+.062*k),a,r.uniform(2.84,4.173),.26,tronc,r)
        ton=r.choice(["b86934","e79437","e6ae3d","a64029"] if nord else
                     ["5c892f","9ab441","81a22b","649449"])
        houppier(o,q,2.518,2.273,ton,r,1)
        for j in range(3):
            b=q+d*r.uniform(.541,1.75)+d.cross(Y)*r.uniform(-1.64,1.64)
            houppier(o,b,1.38,1.69,ton,r,0)
            if nord: continue
            for n in range(6):
                a=b+radial(n*2.39)*1.11
                t=a-Y*r.uniform(1.82,3.47)+d*.275
                o.courbe([a,a*.7+t*.3+d*.14,t],[.192,.25,.012],ton,LIMBE,4)
                for m in range(5):
                    limbe(o,a.lerp(t,.12+m*.17),d*.256-Y*.712,d.cross(Y)*.172,
                          melange(ton,1.+m*.076))


def placette(g,p,nord):
    # Degrés depuis l'est vers le sud. Les carrefours et anneaux restent dégagés.
    arbres=([(21,32),(21,140),(22,210),(21,325),(52,270),(52,85),(52,150),(52,50),
             (72,10),(72,195),(72,235),(72,300),(97,300),(97,25),(97,165)] if nord else
            [(12,202),(13,315),(14,112),(36,5),(36,45),(36,125),(36,175),(36,300),(49,110),(49,190)])
    for i,(r,a) in enumerate(arbres):
        v=point(cos(a*pi/180),0,sin(a*pi/180))
        verger(g,g.lot("FutaieDuParvis%02d"%i),p+v*r,i,nord)
    lieux=([(27,14),(27,315),(27,156),(27,220),(72,53),(97,225)] if nord else
           [(15,0),(15,175),(15,224),(14,340),(49,260)])
    for i,(r,a) in enumerate(lieux):
        v=point(cos(a*pi/180),0,sin(a*pi/180))
        q=p+v*r
        o=g.lot("Auvent%02d"%i)
        teinte=(["205373","a43835","ce8124","417149"] if nord else
                ["cd6a22","ae3529","2b8270","738f24"])[i%4]
        etal(g,o,q,-v,teinte,i)
        for k in range(3):
            panier(o,q+Y.cross(v)*2.65+v*(k*.73-.66),.378,g,k!=1)
        appui(g,q+Y.cross(v)*2.65+Y*.18,(.753,.371,2.059),v)


def main():
    mat=preparer()
    sol=plan.sol(plan.lire(plan.DOSSIER/"traces.json"))
    scene=bpy.data.collections.new("Habitations")
    bpy.context.scene.collection.children.link(scene)
    modeles={}
    for nord in (False,True):
        for k in range(12 if nord else 8):
            o,h,rise=modele(nord,k)
            modeles[nord,k]=o.finir(mat),h,rise
    lots={"chaumes":[o for (n,i),(o,h,r) in modeles.items() if not n],
          "lauzes":[o for (n,i),(o,h,r) in modeles.items() if n]}
    villes=[Decor("Rives",sol),Decor("Dessell",sol)]
    puits(villes[0])
    rotonde(villes[1])
    donnees=plan.lire(plan.MONDE/"zumfut.json")
    for k,r in enumerate(donnees["batiments"]):
        nom,x,z,w,t,a=r
        if not (abs(z-1160)<140 or abs(z+3020)<183): continue
        nord=z<0
        g=villes[int(nord)]
        p=point(x,DESSELL.y if nord else RIVES.y,z)
        if nom=="toit":
            maison(g,k,r,modeles,scene)
        elif nom=="kiosque":
            kiosque(g,g.lot("Halle%03d"%k),p,w,k)
        elif nom=="arbre":
            o=g.lot("Orme%03d"%k)
            o.fut(p-Y*.38,p+Y*7.66,.643,.261,BOIS_OMBRE,TRONC,9)
            appui(g,p+Y*3.55,(1.09,7.48,1.11))
            for j in range(7):
                q=branche(o,p+Y*(2.942+j*.768),j*2.39+k,3.921,.277,RIVE,g.r)
                houppier(o,q,3.377,3.142,"889e54" if j%3 else "cb872f",g.r,1)
    placette(villes[0],RIVES,False)
    placette(villes[1],DESSELL,True)
    if len(scene.objects)!=122: raise ValueError("Nombre de toits")
    lots["rives"]=villes[0].finir(mat)
    lots["dessell"]=villes[1].finir(mat)
    livrer("Dessell","zumfut",lots,(-1420,3020,20.),212.,("Contacts","Modeles"))


if __name__=="__main__":
    main()
