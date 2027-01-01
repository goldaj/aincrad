"""Goskai, quartiers des verriers. Les modèles se placent dans leur parcelle locale.

+Z regarde la place. Les façades principales sont sous les baies, les trois
maisons publiques ont aussi une sortie opposée. Géométrie originale d'atelier.
"""
from math import sin,cos,tau,pi
from random import Random

from fabrique_blender import (
    point as p,X,Y,Z,radial,equerre,melange,disque,anneau,pale,cintre,
    lanterne,cable,feuille,GRÈS,PLEIN,ROC,ÉMAIL,BLOC,LAMPE,LAITON,FER,CUIVRE,
    SILEX,VITRE,ÉTOFFE,BOIS,CHAUX,TERRE,FRUIT,
)
from stachion_rues import modele,socle,cadre,lumignon,enseigne,damier
from stachion_auberge import meuble,siege,tasse,registre,bouquet,relief
from karluin_rue import pot,gerbe,banne
from gradins_blender import gradins,balustrade
from stachion_goskai_voute import prisme


BASE="goskai_ateliers"
FIN="goskai_metiers"
OR,NACRE,SEL,BRUME="da9e50","a0f4e3","ffe6b1","334456"
NOIX,MIEL,COQUILLE,CIEL="593836","b27b51","f0c99d","5ea4a9"
AMBRE,ETAIN,FOUR="ffb456","637788","cf6544"
PISÉ=("9a6251","b77552","bc9b7e","937569","cf9864","d09d80",
      "a65848","8b7778","c3a680","aa7c69","d6b694","946963")
GRÉSÉ=("247c7f","a14749","546492","bc5f3b","46646f","944961",
       "359587","534c71","497977","345d79","bd4536","5b627e")


class Atelier:
    def __init__(self,g,nom):
        self.g,self.nom=g,nom
        self.o=modele(g,BASE,nom,"Goskai · logis des verriers")
        self.d=modele(g,FIN,nom+"Fin","Goskai · ateliers et instruments")
        self.c=g.contact(BASE,nom)

    def __iter__(self):
        return iter((self.o,self.d,self.c))

    def finir(self):
        self.g.ajouter(BASE,self.o,self.c)
        self.g.ajouter(FIN,self.d)
        return self

    def poser(self,q,a,e=1.,detail=86):
        self.g.pose(BASE,self.nom,q,a,e)
        self.g.pose(FIN,self.nom+"Fin",q,a,e,detail)


def hublot(o,d,q,u,r,col,mat=LAMPE):
    v=u.cross(Y)
    disque(o,q+v*.046,v,r+.086,.113,BRUME,GRÈS,10)
    disque(o,q+v*.111,v,r,.029,col,mat,10)
    anneau(d,q+v*.13,u,Y,r,.039,OR,LAITON,12)
    d.poutre(q+v*.154-u*r,q+v*.154+u*r,.064,NOIX)
    d.poutre(q+v*.162-Y*r,q+v*.162+Y*r,.062,NOIX)


def baie(o,d,q,u,l,h,col,k):
    v=u.cross(Y)
    claire=k%5 not in (0,3)
    pale(o,q+v*.017,u,Y,l+.176,h+.214,BRUME,GRÈS)
    pale(o,q+v*.039,u,Y,l,h,col if claire else CIEL,LAMPE if claire else VITRE)
    pale(o,q+v*.061,u,Y,.085,h+.092,NOIX,BOIS)
    pale(o,q+v*.067+Y*h*.164,u,Y,l,.076,NOIX,BOIS)
    o.bloc(q+v*.081-Y*(h*.5+.096),(l+.43,.167,.336),COQUILLE,GRÈS,equerre(u))
    cadre(d,q+v*.092,u,l+.117,h+.131,NOIX,BOIS,.087,.138)
    for s in (-1,1):
        a=q+v*.118+u*(l*.264*s)
        pale(d,a,u,Y,.037,h-.046,OR,LAITON)
        if k%4==0:
            b=q+v*.126+u*(l*.722*s)
            d.bloc(b,(l*.327,h+.078,.095),GRÉSÉ[k%12],BOIS,equerre(u))
            for t in (-1,1):
                d.bloc(b+Y*h*.335*t+v*.056,(l*.338,.063,.038),NOIX,BOIS,equerre(u))
    if k%3==1:
        cintre(d,q+v*.083+Y*(h*.5+.116),u,v,l*.621,.41,.122,.237,COQUILLE,GRÈS,7)


def globes(o,d,q,r,h,col):
    """Petit dôme à nervures, posé sur un tambour à jour."""
    disque(o,q+Y*.347,Y,r,.719,col,ÉMAIL,12)
    disque(o,q+Y*.712,Y,r*1.082,.141,OR,CUIVRE,12)
    bandes=[]
    for i,(l,y) in enumerate(((1.,0.),(.937,.293),(.68,.613),(.34,.851),(.12,1.))):
        bandes.append([q+Y*(.773+h*y)+radial(tau*j/12)*(r*l) for j in range(12)])
    for i,(a,b) in enumerate(zip(bandes,bandes[1:])):
        for j in range(12):
            o.face([a[j-1],a[j],b[j],b[j-1]],melange(col,.875+.118*(j%3)),ÉMAIL)
    for j in range(0,12,2):
        v=radial(tau*j/12)
        pale(o,q+Y*.343+v*(r*.989),Y.cross(v),Y,r*.317,.327,"ffd981",LAMPE)
        d.courbe([ring[j] for ring in bandes],.062,OR,LAITON,5)
    disque(o,q+Y*(h+.795),Y,.167*r,.179,OR,LAITON,8)
    prisme(o,q+Y*(h+.792),q+Y*(h+1.57),.168,SEL,LAMPE,6)


def dormant(o,d,q,u,l,ton,ferme=True):
    """Chambranle clavé, imposte, parements et seuil sans ressaut."""
    v=u.cross(Y)
    for s in (-1,1):
        a=q+u*(s*(l*.5+.152))
        o.bloc(a+Y*1.153,(.297,2.351,.337),COQUILLE,GRÈS,equerre(u))
        d.bloc(a+Y*.167,(.394,.371,.442),BRUME,BLOC,equerre(u))
        d.bloc(a+Y*2.293,(.445,.166,.427),OR,CUIVRE,equerre(u))
    cintre(o,q+Y*2.313,u,v,l*.5,.769,.304,.341,COQUILLE,GRÈS,9,claveaux=True,cle=.066)
    if not ferme:
        return
    o.bloc(q+Y*1.145,(l,2.314,.116),NOIX,BOIS,equerre(u))
    for j in range(7):
        a=q+u*(l*(j-3)/7)+Y*1.141+v*.078
        d.bloc(a,(l/7-.014,2.213,.072),melange(ton,1.+.103*sin(j*4.29)),BOIS,equerre(u))
    for y in (.364,1.708,2.211):
        d.bloc(q+Y*y+v*.133,(l+.13,.103,.071),NOIX,BOIS,equerre(u))
        for s in (-1,1):
            disque(d,q+Y*y+u*(l*.421*s)+v*.174,v,.045,.043,OR,LAITON,6)
    anneau(d,q+Y*1.004+u*(l*.302)+v*.182,u,Y,.106,.023,OR,LAITON,12)
    hublot(o,d,q+Y*2.675,u,.256,SEL)


def logis(g,k):
    """Pied 14 × 10 m. Le retrait aux angles conserve les ruelles obliques."""
    item=Atelier(g,"GosLogis"+str(k))
    o,d,c=item
    enduit,ton=PISÉ[k],GRÉSÉ[k]
    etages=(2,1,3,2,2,3,1,2,3,2,2,1)[k]
    h=3.932+(etages-1)*3.109
    socle(o,c,Y*h*.496,(12.056,h*1.008,8.116),enduit,CHAUX)
    o.bloc(Y*.297,(12.29,.741,8.39),BRUME,ROC)
    for j in range(etages):
        y=3.892+j*3.109
        o.bloc(Y*y,(12.461,.273,8.532),ton,ÉMAIL)
        d.bloc(Y*(y-.173),(12.401,.092,8.465),OR,CUIVRE)
        for i,u in enumerate((X,-X,Z,-Z)):
            v=u.cross(Y)
            q=v*(4.058 if i<2 else 6.028)
            m=(4 if j else 3) if i<2 else 2
            for b in range(m):
                x=(b-(m-1)*.5)*(3.904 if m==3 else (2.813 if m==4 else 3.28))
                n=24*k+6*j+3*i+b
                centre=q+u*x+Y*(y-1.727)
                col=(NACRE,SEL,"ffb65f","ffd596")[(n+i)%4]
                if j==0 and i==0 and b==1:
                    dormant(o,d,q+v*.064,u,1.904,ton)
                    lumignon(d,q+u*1.712+Y*2.31,u,"ffd280")
                elif j==0 and i==1 and b==1 and k%3:
                    dormant(o,d,q+v*.044,u,1.47,NOIX)
                elif n%6==1 or (j and i>1 and k%3==1):
                    hublot(o,d,centre,u,.614 if i>1 else .672,col)
                else:
                    baie(o,d,centre,u,1.55 if j else 1.77,1.399 if j else 1.665,col,n)
            if j==0 and i==1:
                d.bloc(q+v*.145+Y*.762,(12.327,.146,.204),ton,ÉMAIL,equerre(u))
    for s in (-1,1):
        for t in (-1,1):
            q=X*6.002*s+Z*4.031*t
            o.fut(q-Y*.086,q+Y*h,.391,.261,"796661",BLOC,6,nuance=.17)
            for y in (.814,3.575,h-.359):
                if y==3.575 and h<4.:continue
                disque(d,q+Y*y,Y,.393 if y<1. else .338,.149,COQUILLE,GRÈS,7)
    o.bloc(Y*(h+.232),(12.613,.359,8.671),"705751",ROC)
    c.bloc(Y*(h+.198),(12.496,.385,8.529),NOIX,PLEIN)
    # Quatre lignes de faîte différentes, visibles depuis les galeries.
    f=Y*(h+.38)
    s=-1 if k%3==0 else 1
    if k%4==0:
        globes(o,d,f+X*2.591*s,2.884,2.219,ton)
        globes(o,d,f-X*3.471*s-Z*1.246,1.549,1.15,ton)
    elif k%4==1:
        for i in range(3):
            q=f+X*(i-1)*3.53
            o.fut(q,q+Y*(1.71+.535*(i==1)),1.718,1.071,ton,ROC,8,nuance=.12)
            disque(o,q+Y*(1.71+.535*(i==1)),Y,1.14,.216,OR,CUIVRE,8)
            disque(o,q+Y*(1.822+.535*(i==1)),Y,.907,.064,BRUME,SILEX,8)
    elif k%4==2:
        o.bloc(f+Y*.756+X*2.683*s,(5.335,1.894,7.387),enduit,BLOC)
        o.bloc(f+Y*1.726+X*2.683*s,(5.658,.241,7.598),ton,ÉMAIL)
        for t in (1,2,3):
            hublot(o,d,f+Y*.86+X*(2.683*s+1.462*(t-2))+Z*3.694,X,.402,SEL)
    else:
        for m in (-1,1):
            centre=f+X*2.938*m
            for j in range(8):
                a,b=[centre+X*(2.94*cos(pi*i/8))+Y*(1.683*sin(pi*i/8)) for i in (j,j+1)]
                o.face([a+Z*4.346,a-Z*4.346,b-Z*4.346,b+Z*4.346],ton,ÉMAIL)
                for z in (-4.342,4.342):
                    o.face([q+Z*z for q in (a,b,centre)],enduit,CHAUX)
            for z in (-4.346,4.346):
                cintre(d,centre+Z*z,X,Z,2.912,1.669,.11,.163,OR,CUIVRE,12)
    for t in (-1,1):
        q=Z*4.079+X*3.904*t
        if (k+(t==1))%3==0:
            banne(o,q+Y*3.461,X,3.586,1.371,.583,ton,7,dentelle=COQUILLE)
            for j in (-1,1):
                a=q+X*1.672*j
                d.poutre(a+Y*2.152,a+Y*2.86+Z*1.332,.073,NOIX)
        elif (k+t)%2:
            socle(o,c,q+Y*.428+Z*.487,(2.57,.839,.764),COQUILLE,GRÈS)
            for j in (-1,0,1):
                a=q+Y*.844+Z*.516+X*.743*j
                pot(d,a,.303,.49,ton,True,7)
                prisme(d,a+Y*.33,a+Y*(.812+.079*j)+X*.148*j,.108,NACRE,LAMPE)
        elif etages>1:
            o.bloc(q+Y*4.315+Z*.449,(3.856,.207,1.137),NOIX,BOIS)
            for j in range(-4,5):
                d.bloc(q+Y*4.849+Z*.942+X*.449*j,(.076,.923,.074),OR,LAITON)
            o.bloc(q+Y*5.306+Z*.942,(3.874,.102,.136),ton,ÉMAIL)
    if k%2==0:
        enseigne(d,p(-1.831,3.004,4.075),k%7,ton)
    return item.finir()


def arbre(g,k):
    """Troncs minéraux blanchis, grands éventails d'ombres et fruits de verre."""
    lot=Atelier(g,"GosArbre"+str(k))
    o,d,c=lot
    rng=Random(317+k)
    ton=("54b6ab","847ab3","b48166")[k]
    col=(NACRE,"ebc0fd",SEL)[k]
    h=4.326+1.251*k
    disque(o,Y*.217,Y,2.218,.593,BRUME,ROC,12)
    disque(c,Y*.228,Y,2.214,.597,BRUME,PLEIN,12)
    disque(o,Y*.535,Y,1.975,.069,"614640",TERRE,12)
    anneau(o,Y*.549,X,Z,2.031,.176,COQUILLE,GRÈS,16)
    o.courbe([Y*.46,Y*(h*.31)+X*.293,Y*h*.612-Z*.426,Y*h+X*.368],
             [.637,.421,.294,.13],"bfa080",ROC,8)
    c.fut(Y*.38,Y*h,.667,.332,BRUME,PLEIN,7)
    for i in range(13):
        u=radial(i*2.39)
        a=Y*.58+u*1.656
        d.courbe([Y*1.217,Y*.722+u*.88,a],[.16,.128,.05],NOIX,ROC,6)
        prisme(d,a-Y*.168,a+Y*rng.uniform(.36,1.16)+u*.106,.168,col if i%4==0 else ton,ÉMAIL)
        z=Y*h*(.482+i*.033)-Z*.196
        b=z+u*rng.uniform(1.7,3.717)+Y*rng.uniform(1.617,2.635)
        o.courbe([z,z+u*.571+Y*.803,b-u*.611,b],[.196,.158,.08,.04],"c5ad8b",ROC,6)
        for j in range(9):
            axe=radial(i*2.39+j*.361-1.47)
            l=rng.uniform(.62,1.387)
            v=axe.cross(Y)
            q=b+axe*l+Y*(.293+sin(2.35*j)*.72)
            mi=b.lerp(q,.49)+Y*.274
            t=melange(ton,1.+.156*cos(1.457*j))
            for s in (-1,1):
                f=mi+v*.241*l*s-Y*.168
                o.face([b,mi,f],t,ÉMAIL)
                o.face([mi,q,f],t,ÉMAIL)
            d.courbe([b,mi,q],.021,OR,CUIVRE,4)
        l=rng.uniform(.436,1.277)
        d.fut(b,b-Y*l,.012,.017,OR,LAITON,4)
        prisme(o,b-Y*l,b-Y*(l+.41),.107,col,LAMPE)
    return lot.finir()


def kiosque(g,k):
    lot=Atelier(g,"GosComptoir"+str(k))
    o,d,c=lot
    ton=GRÉSÉ[k*2]
    h=3.782+k*.303
    for s in (-1,1):
        for t in (-1,1):
            q=p(s*3.189,0.,t*3.169)
            for m in (o,c):m.fut(q-Y*.13,q+Y*h,.207,.164,COQUILLE,GRÈS,7)
            for y,r in ((.286,.319),(.974,.26),(h-.149,.281)):
                disque(d,q+Y*y,Y,r,.144,OR,LAITON,7)
            for u in (-X*s,-Z*t):
                o.poutre(q+Y*(h-.979),q+Y*h+u*1.317,.107,NOIX)
        a=p(s*2.472,0.,-.71)
        meuble(o,c,a,Z,4.104,.982,1.042)
        for j in range(5):
            q=a+Z*((j-2)*.737)+Y*.989
            if (j+k)%3==0:
                pot(d,q,.306,.443+j*.063,ton,True)
            else:
                disque(d,q+Y*.041,Y,.244,.092,NOIX,BOIS,9)
                prisme(d,q+Y*.074,q+Y*(.592+.155*(j%3)),.19,NACRE if j%2 else SEL,LAMPE,7)
        if k%2:
            banne(o,p(3.19*s,h-.09,0),-Z*s,6.544,1.549,.699,ton,9)
    for u in (X,-X,Z,-Z):
        q=u.cross(Y)*3.164+Y*h
        o.bloc(q,(7.359,.248,.291),NOIX,BOIS,equerre(u))
        for i in range(-2,3):
            damier(d,q+u*i*1.17+u.cross(Y)*.172,u,.264,ton,k+i)
    disque(o,Y*(h+.164),Y,4.651,.208,ton,ÉMAIL,8)
    globes(o,d,Y*(h+.219),3.372,1.954,ton)
    lanterne(o,Y*(h-.769),X,1.318,"ffc063")
    o.fut(Y*(h-.67),Y*h,.022,.023,NOIX,FER,5)
    return lot.finir()


def portique(o,d,c,q,u):
    v=u.cross(Y)
    for s in (-1,1):
        socle(o,c,q+u*(s*4.143)+Y*3.31,(5.194,6.814,.427),COQUILLE,CHAUX,u)
        for face in (1,-1):
            baie(o,d,q+u*s*4.14+v*.214*face+Y*2.103,u*face,2.011,1.757,SEL,1)
    socle(o,c,q+Y*5.146,(3.092,3.144,.427),COQUILLE,CHAUX,u)
    dormant(o,d,q+v*.199,u,3.092,BRUME,False)
    dormant(o,d,q-v*.199,-u,3.092,BRUME,False)
    for s in (-1,1):
        lumignon(o,q+v*.264+u*s*2.247+Y*2.131,u,"ffbd7d")
    # Fermer les écoinçons de l'imposte sans masquer le passage à hauteur d'œil.
    for i in range(12):
        a,b=[pi*j/12 for j in (i,i+1)]
        def bas(t):return q+u*(1.546*cos(t))+Y*(2.313+.769*sin(t))
        for s in (-1,1):
            x,y=bas(a)+v*.213*s,bas(b)+v*.213*s
            o.face([x,y,y+Y*(3.606-y.y),x+Y*(3.606-x.y)],COQUILLE,CHAUX)
        o.face([bas(a)+v*.213,bas(b)+v*.213,bas(b)-v*.213,bas(a)-v*.213],BRUME,GRÈS)
    hublot(o,d,q+Y*4.916+v*.224,u,.846,NACRE)


def verrerie(o,d,c):
    """Meulerie sous une tribune accessible. Neuf disques en cours de polissage."""
    # Escalier contre le mur gauche depuis la porte avant.
    a,b=p(-5.257,.003,3.271),p(-5.257,2.524,-2.913)
    passage=gradins(o,c,[a,b],1.787,teinte=MIEL,socle=NOIX,nez=OR,bas=None,bord=.089)
    for x in (-.843,.843):
        balustrade(o,c,passage,x,pierre=NOIX,metal=OR,main=MIEL,rythme=2.8,colonnes=False,bornes=False)
    socle(o,c,p(-5.232,2.396,-3.839),(2.242,.256,1.887),MIEL,BOIS)
    socle(o,c,p(-2.836,2.396,-.597),(2.550,.256,8.351),MIEL,BOIS)
    for x,z,w,e in ((-6.264,-3.841,.097,1.796),(-4.655,-4.697,3.318,.116),
                    (-2.836,3.506,2.558,.121),(-4.066,.357,.101,6.267),(-1.64,-.576,.121,8.245)):
        q=p(x,2.514,z)
        c.bloc(q+Y*.486,(w,1.019,e),NOIX,PLEIN)
        o.bloc(q+Y*.996,(w,.089,e),OR,LAITON)
        o.bloc(q+Y*.291,(w,.067,e),NOIX,BOIS)
        for i in range(int(max(w,e)/.49)+2):
            t=i/(int(max(w,e)/.49)+1)-.5
            v=q+(X*w if w>e else Z*e)*t
            d.fut(v,v+Y*.991,.032,.029,OR,LAITON,6)
    for z in (-3.567,.284,3.183):
        q=p(-2.519,0.,z)
        socle(o,c,q+Y*1.157,(.317,2.367,.344),NOIX,BOIS)
    a=meuble(o,c,p(4.708,0.,2.326),X,3.359,.857,1.423)
    registre(d,a-X*1.065,X)
    tasse(d,a+X*.167,SEL)
    for i in range(5):
        disque(d,a+X*.862+Y*(.036+i*.063),Y,.349-i*.034,.062,CIEL if i%2 else SEL,ÉMAIL,12)
    for i in range(3):
        q=p(2.942+1.233*i,0.,-2.835)
        socle(o,c,q+Y*.554,(1.041,1.131,1.117),NOIX,BOIS)
        for j in range(3):
            b=q+Y*(1.657+j*1.117)
            o.fut(b-Z*.324,b+Z*.312,.077,.081,OR,LAITON,8)
            disque(o,b,Z,.511,.147,(CIEL,NACRE,"86afa4")[(i+j)%3],ÉMAIL,19)
            anneau(d,b+Z*.084,X,Y,.481,.036,OR,LAITON,17)
            disque(d,b+Z*.11,Z,.159,.079,SEL,LAMPE,9)
            anneau(d,b+Z*.144,X,Y,.284,.017,SEL,LAITON,15)
            for s in (-1,1):
                v=b+Z*.131+X*.391*s
                d.fut(v,v+Z*.127,.033,.031,NOIX,BOIS,6)
        o.bloc(q-Z*.267+Y*2.174,(.132,4.312,.182),NOIX,BOIS)
        o.poutre(q-Z*.251+Y*4.159,q+Z*.662+Y*4.159,.117,OR,CUIVRE)
        lanterne(d,q+Z*.557+Y*3.628,X,.82,"61e1dc")
    a=meuble(o,c,p(-2.533,2.525,-3.884),X,1.492,.75,.623)
    registre(d,a,X)
    bouquet(o,d,a+X*.519,.768)


def fournil(o,d,c):
    """Foyer en cul de four, sole, tresses au sel et deux tables dressées."""
    q=p(-4.814,0.,-.19)
    disque(c,q+Y*.804,Y,1.633,1.689,BRUME,PLEIN,12)
    disque(o,q+Y*.557,Y,1.664,1.232,BRUME,BLOC,12)
    disque(o,q+Y*1.103,Y,1.766,.164,COQUILLE,GRÈS,12)
    o.fut(q+Y*1.178,q+Y*2.381,1.566,.624,FOUR,BLOC,12)
    o.fut(q+Y*2.318,q+Y*6.676,.681,.477,"91554a",BLOC,10)
    for y,r in ((.809,1.68),(2.445,.75),(3.886,.686),(5.482,.599)):
        anneau(d,q+Y*y,X,Z,r,.078,OR,CUIVRE,14)
    b=q+X*1.524+Y*1.233
    pale(o,b+Y*.163,-Z,Y,1.259,.361,BRUME,SILEX)
    cintre(o,b,-Z,X,.69,.65,.245,.486,COQUILLE,GRÈS,11,claveaux=True)
    for i in range(-4,5):
        a=b-Z*.133*i+X*.039
        o.fut(a,a+Y*(.249+.083*cos(i*1.702)),.07,.031,"ff8233",LAMPE,6)
    for s in (-1,1):
        a=meuble(o,c,p(4.393,0.,s*1.906),Z,2.638,.791,1.208)
        for t in (-1,1):
            siege(o,d,c,p(4.397+t*1.015,0.,s*1.911),Z*t,GRÉSÉ[3+s+t])
            b=a+Z*.731*t
            disque(d,b+Y*.018,Y,.311,.043,COQUILLE,ÉMAIL,16)
            d.boule(b+Y*.146,(.24,.146,.155),MIEL,FRUIT,10,5)
            for i in range(-2,3):
                d.boule(b+Y*(.275-.011*i*i)+X*.074*i,(.024,.012,.079),SEL,FRUIT,6,3)
            tasse(d,b+X*.317+Z*.296*t,NACRE)
        bouquet(o,d,a,.731)
        q=p(-4.487,0.,s*3.179)
        a=meuble(o,c,q,X,2.681,.858,1.091)
        for j in range(5):
            for t in (-1,1):
                r=a+X*(j-2)*.505+Z*.24*t
                d.boule(r+Y*.116,(.207,.128,.221),"c0753d",FRUIT,10,5)
                for i in (-1,1):
                    d.boule(r+Y*.226+X*.054*i,(.031,.02,.092),SEL,FRUIT,6,3)


def serre(o,d,c):
    """Une orangerie de plantes de pierre. Étagères de germination et collecteur de rosée."""
    rng=Random(620)
    for s in (-1,1):
        q=p(5.526*s,0.,.177)
        for z in (-3.421,-.214,3.319):
            socle(o,c,q+Z*z+Y*1.794,(.186,3.638,.186),NOIX,BOIS)
        for j in range(3):
            a=q+Y*(.679+1.191*j)
            socle(o,c,a,(1.693,.152,7.372),MIEL,BOIS)
            for z in range(-4,5):
                b=a+Z*.786*z+Y*.076-X*.331*s
                pot(d,b,.283,.419,GRÉSÉ[(j+z)%12],False,7)
                for k in range(5):
                    u=radial(k*2.841)
                    prisme(d,b+Y*.339+u*.068,b+Y*rng.uniform(.518,1.097)+u*.232,
                           .074,NACRE if k==1 else GRÉSÉ[(z+12+j)%12],LAMPE if k==1 else ÉMAIL)
        r=p(2.932*s,0.,-.32)
        disque(c,r+Y*.572,Y,.907,1.187,NOIX,PLEIN,10)
        o.fut(r-Y*.061,r+Y*.927,.653,.811,ETAIN,GRÈS,10)
        disque(o,r+Y*.933,Y,.875,.192,OR,CUIVRE,12)
        disque(d,r+Y*1.037,Y,.833,.039,CIEL,ÉMAIL,16)
        o.fut(r+Y*1.14,r+Y*4.014,.13,1.128,NACRE,ÉMAIL,14)
        for y in (1.747,2.861,4.021):
            anneau(o,r+Y*y,X,Z,.129+.35*(y-1.145),.064,OR,LAITON,16)
        for j in range(7):
            u=radial(j*tau/7)
            o.poutre(r+Y*.964+u*.812,r+Y*4.024+u*1.131,.046,NOIX)
            prisme(d,r+Y*4.019+u*1.131,r+Y*3.528+u*1.173,.093,NACRE,LAMPE)
    q=p(.058,0.,-.387)
    cable(o,q-X*5.45+Y*4.902,q+X*5.45+Y*4.902,.713,.049,NOIX)
    for i in range(-4,5):
        a=q+Y*(4.19+.687*(i/5.45)**2)+X*i
        o.fut(a,a-Y*.816,.019,.019,OR,LAITON,5)
        pot(d,a-Y*1.178,.269,.496,FOUR,True,8)
        gerbe(d,a-Y*.755,rng,.621)


ADRESSES={605:"GosMeulerie",592:"GosFournil",750:"GosRoseraie"}


def public(g,i):
    item=Atelier(g,ADRESSES[i])
    o,d,c=item
    ton=GRÉSÉ[{605:0,592:3,750:4}[i]]
    for s in (-1,1):
        portique(o,d,c,Z*4.824*s,X*s)
        socle(o,c,p(6.518*s,3.311,0.),(.446,6.793,9.233),PISÉ[i%12],BLOC)
        for z in range(-3,4,3):
            hublot(o,d,p(6.756*s,4.943,z),-Z*s,.749,NACRE)
            hublot(o,d,p(6.279*s,4.943,z),Z*s,.723,SEL)
            baie(o,d,p(6.749*s,1.952,z),-Z*s,1.763,1.874,SEL,i+z)
        o.bloc(p(0.,6.204,s*5.04),(13.689,.48,.281),ton,ÉMAIL)
        for x in (-5.783,-2.681,2.681,5.783):
            damier(d,p(x,4.793,5.063*s),X*s,.839,ton,int(abs(x)))
        banne(o,p(0.,3.871,s*5.114),X*s,4.334,.835,.631,ton,9)
        for x in (-1.951,1.951):
            d.poutre(p(x,2.814,5.008*s),p(x,3.214,5.931*s),.079,NOIX)
        if s==1:
            enseigne(d,p(2.983,3.661,5.086),i%7,ton)
    socle(o,c,Y*6.679,(13.948,.274,10.474),BRUME,ROC)
    for j in range(-2,3):
        q=Z*1.864*j
        o.bloc(q+Y*6.447,(12.932,.294,.206),NOIX,BOIS)
        for s in (1,-1):
            o.poutre(q+X*6.262*s+Y*4.057,q+X*4.16*s+Y*6.396,.222,MIEL)
    for s in (-1,1):
        q=p(1.05,4.212,s*2.39)
        lanterne(o,q,X,1.427,SEL)
        o.fut(q+Y*.293,q+Y*2.43,.033,.031,OR,LAITON,6)
    # Tapis et fils de cuivre au seuil.
    pale(o,Y*.019,X,-Z,2.49,9.849,ton,ÉTOFFE)
    for s in (-1,1):
        pale(d,Y*.023+X*1.114*s,X,-Z,.055,9.766,OR,LAITON)
    artisanat(o,d,c,i,ton)
    if i==605:
        globes(o,d,p(-1.372,6.811,0.),3.61,2.938,ton)
        verrerie(o,d,c)
    elif i==592:
        for x in (-4.825,4.846):
            o.fut(p(x,6.789,0),p(x,9.613,0.),.792,.612,FOUR,BLOC,12)
            disque(o,p(x,9.604,0.),Y,.753,.232,ETAIN,FER,10)
        fournil(o,d,c)
    else:
        for x in (-3.344,3.344):
            globes(o,d,p(x,6.8,0.),2.857,3.487,ton)
        serre(o,d,c)
    return item.finir()


def artisanat(o,d,c,adresse,ton):
    """Plinthes à cabochons, portes-outils et ciel de solives des ateliers."""
    for s in (-1,1):
        for j in (-1,1):
            t=p(4.108*s,.431,j*4.594)
            o.bloc(t,(5.117,.867,.137),NOIX,BOIS)
            for i in range(-2,3):
                d.bloc(t+X*i*.996,(.912,.741,.169),MIEL,BOIS)
                damier(d,t+X*i*.996-Z*j*.113,-X*j,.312,ton,i+1)
        for z in (-3.732,-1.233,1.255,3.763):
            q=p(6.221*s,.157,z)
            o.fut(q,q+Y*6.342,.169,.103,NOIX,BOIS,7)
            for y in (1.048,3.761,5.422):
                disque(d,q+Y*y,Y,.197,.09,OR,LAITON,7)
        o.bloc(p(6.192*s,3.91,0),(.153,.192,9.341),NOIX,BOIS)
        for x in (-5.191,-3.992,-2.791,2.794,3.987,5.199):
            d.bloc(p(x,6.292,1.801*s),(.099,.112,3.61),MIEL,BOIS)
        # Chevrons du tapis au seuil.
        for j in range(-6,7):
            q=p(s*.861,.028,j*.719)
            u=(X+s*Z).normalized()
            pale(d,q,u,-u.cross(Y),.194,.194,COQUILLE,ÉTOFFE)
    if adresse==605:
        # Deux chevalets, un chariot de verre brut et les cerclages à sertir.
        a=p(5.693,0.,-.533)
        socle(o,c,a+Y*.341,(.811,.673,2.134),NOIX,BOIS)
        for j in range(-3,4):
            q=a+Y*.627+Z*.252*j
            prisme(d,q,q-X*(.312+j*.028)+Y*(.844+.561*cos(j*2.091)),.173,
                   NACRE if j%2==0 else CIEL,LAMPE if j==1 else ÉMAIL,6)
        for y in (1.812,2.733):
            o.bloc(p(6.163,y,2.087),(.284,.107,2.313),MIEL,BOIS)
            for j in range(-1,2):
                q=p(6.047,y+.439,2.104+j*.716)
                anneau(d,q,Z,Y,.296,.043,OR,CUIVRE,14)
                d.fut(q+Y*.319,q+Y*.493,.027,.024,NOIX,BOIS,6)
    if adresse==592:
        for s in (-1,1):
            o.bloc(p(-4.37,2.898,4.118*s),(3.413,.094,.816),NOIX,BOIS)
            for j in range(-3,4):
                q=p(-4.379+.458*j,2.936,4.039*s)
                pot(d,q,.217,.377+.183*(j%3),GRÉSÉ[(j+3*s)%12],True,8)
            # Pelles de bois liées par des anneaux de cuivre.
            for j in range(3):
                a=p(-6.06,.146,1.398*s+j*.216*s)
                o.poutre(a,a+Y*2.319+X*.215,.082,MIEL)
                d.bloc(a+X*.043+Y*.443,(.09,.591,.176),MIEL,BOIS)
                disque(d,a+X*.196+Y*2.196,Y,.072,.077,OR,LAITON,6)
    elif adresse==750:
        for s in (-1,1):
            for j in range(-2,3):
                t=p(4.027*s+.706*j,3.426,4.361)
                d.fut(t,t+Y*2.594,.016,.018,NOIX,BOIS,5)
                for k in range(10):
                    u=radial(k*2.39)
                    a=t+Y*.242*k
                    feuille(d,a,u*.312+Y*.095,u.cross(Y)*.096,"76aaa3",vent=0.)


def massif(g,k):
    """Jardin cristallin sous les arcs de la place, banquettes sillonnées."""
    item=Atelier(g,"GosSel"+str(k))
    o,d,c=item
    rng=Random(2611+k)
    ton=GRÉSÉ[(0,3,7)[k]]
    col=(NACRE,SEL,"d5c4ff")[k]
    disque(o,Y*.223,Y,1.875,.624,ETAIN,BLOC,12)
    disque(c,Y*.222,Y,1.893,.633,ETAIN,PLEIN,12)
    disque(o,Y*.513,Y,1.784,.146,BRUME,ROC,12)
    anneau(o,Y*.532,X,Z,1.812,.122,ton,ÉMAIL,16)
    for j in range(13):
        v=radial(j*2.39)
        a=v*rng.uniform(.446,1.537)+Y*.501
        t=a+v*.241+Y*rng.uniform(.67,1.55)
        prisme(o,a,t,.183,col if j%4==0 else ton,LAMPE if j%4==0 else ÉMAIL,6)
        for f in range(6):
            w=radial(f*2.399)
            b=a+Y*.064
            feuille(d,b,w*rng.uniform(.32,.54)+Y*rng.uniform(.22,.74),
                    w.cross(Y)*.172,"5a9282",vent=0.)
    h=(4.917,3.825,5.296)[k]
    for j in range(4):
        v=radial(j*pi*.5+.7)
        b=v*.569+Y*.484
        t=b+v*.433+Y*h*rng.uniform(.727,1.104)
        prisme(o,b,t,.415,ton,ÉMAIL,7)
        prisme(d,b+v*.283,t+v*.063-Y*.413,.113,col,LAMPE,5)
    disque(c,Y*1.599,Y,1.094,2.411,BRUME,PLEIN,8)
    for s in (-1,1):
        q=Z*2.33*s
        c.bloc(q+Y*.263,(3.542,.577,.726),NOIX,PLEIN)
        for j in (-1,1):
            o.bloc(q+X*1.469*j+Y*.196,(.346,.459,.62),BRUME,GRÈS)
            o.bloc(q+X*1.469*j+Y*.281,(.374,.086,.656),OR,CUIVRE)
        for j in (-1,0,1):
            relief(o,q+Y*.45+Z*.227*j,(3.614,.108,.216),MIEL,BOIS)
        for j in range(-4,5):
            disque(d,q+X*.394*j+Y*.504,Y,.037,.023,OR,LAITON,6)
    return item.finir()


def veilleuse(g,k):
    """Borne de coin ou de parvis. Seule la tête s'avance sur l'allée."""
    item=Atelier(g,"GosFeu"+str(k))
    o,d,c=item
    ton=GRÉSÉ[(0,5,9)[k]]
    col=(NACRE,SEL,AMBRE)[k]
    h=2.993+.446*k
    o.fut(-Y*.07,Y*.881,.389,.262,ETAIN,BLOC,7)
    o.fut(Y*.828,Y*h,.151,.093,ton,ÉMAIL,7)
    c.fut(-Y*.059,Y*h,.387,.124,ETAIN,PLEIN,7)
    for y,r in ((.376,.374),(.855,.272),(1.152,.207),(h-.21,.172)):
        disque(d,Y*y,Y,r,.13,OR,CUIVRE,8)
    o.poutre(Y*(h-.086)-Z*.183,Y*h+Z*.871,.117,NOIX)
    o.poutre(Y*(h-.794),Y*h+Z*.522,.079,OR,LAITON)
    prisme(o,Y*h,Y*(h+.566),.118,col,LAMPE)
    q=Y*(h-.182)+Z*.722
    o.fut(q,q+Y*.191,.023,.023,OR,LAITON,5)
    prisme(o,q,q-Y*.477,.186,col,LAMPE,7)
    anneau(d,q-Y*.162,X,Y,.227,.026,OR,LAITON,11,rayon_v=.339)
    return item.finir()
