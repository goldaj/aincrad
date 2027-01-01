"""Toitures basses de Shiyaya, séchoirs à herbes et greniers à vent.

Les douze logis changent de versant et de lucarne. Les trois greniers
reprennent le même soubassement en pierre avec un lanterneau à claire-voie.
Le grand côté porte l'entrée. L'arc de la venelle est coté dans le plan.
"""
from karluin_verger import *
import karluin_shiyaya_plan as bourg


LONGUEUR=bourg.LONGUEUR
EPAISSEUR=10.6
CHAULAGE=("d5cf9f","ead6bc","cfd4b9","e9bb8a","b5c5b7","ceada2",
          "efdeb7","d6c3a9","d5d3c5","e1b696","c7cab7","e9c999")
BADIGEON=("447472","9d4c38","4f7558","426274","466981","955338",
          "537561","74536a","276661","a64a2f","54735c","4b7380")
PENTES=("b17339","ab4325","616c75","b78b49","bd6334","98502b",
        "5f7571","ca8c42","475565","bd6037","b98239","9b5531")
AROMATES=("649556","508a55","799959","abb948","63864b","a4b473","82b26c")
BOISERIE="603e34"
TERROIR="chaumines"
FAÇADES="porches_des_simples"
OUVRAGES="essentes"
DENTELLES="herbiers"


def toiture(o,d,p,u,longueur,epaisseur,h,ton,mat,croupe,debord=.646):
    """Quatre pans autour d'un faîtage raccourci, dévers à l'égout."""
    v=u.cross(Y)
    l,e=longueur*.5+debord*.872,epaisseur*.5+debord
    haut=p+Y*h
    bout=l-e*croupe
    assert bout>.19
    for s in (-1,1):
        a,b=p-u*l+v*(e*s),p+u*l+v*(e*s)
        c,j=haut+u*bout,haut-u*bout
        for pts in ((a,b,c,j),(b,b-v*2*e*s,c)):
            face=list(pts) if s==1 else [p-(q-p).dot(u)*u+(q-p).dot(Y)*Y+(q-p).dot(v)*v for q in pts]
            o.face(face,ton,mat)
            o.face([q-Y*.224 for q in reversed(face)],BOISERIE,BOIS)
            x,z=face[:2]
            o.poutre(x,z,.282,melange(ton,.681),mat,.159)
            o.poutre(x-Y*.177,z-Y*.177,.104,BOISERIE,BOIS,.157)
            d.poutre(x-Y*.162,z-Y*.162,.064,CHANT,BOIS,.185)
        for t in (a,b):
            q=haut+u*(bout if (t-p).dot(u)>0 else -bout)
            o.poutre(t,q,.215,melange(ton,.749),mat,.239)
            d.poutre(t+Y*.078,q+Y*.078,.081,melange(ton,1.31),mat,.116)
        if mat==CHAUME:
            # La coupe irrégulière des bottes reste lisible sous l'égout.
            n=ceil((2*l)/.282)
            for i in range(n):
                t=a.lerp(b,(i+.5)/n)
                bouture=t+Y*(.022*sin(i*1.98))-v*.115*s
                d.bloc(bouture,(2*l/n-.008,.321,.269),melange(ton,.814+.157*sin(i*2.7)),CHAUME,equerre(u))
        if h>2.8:
            for t in (-1,1):
                for i in range(3):
                    q=haut+u*(bout-1.11*i)*t
                    y=q+Y*(.39-.072*i)
                    d.poutre(q-v*s*.76-Y*.509,y+v*s*.266,.111,CHENE,BOIS)
    o.poutre(haut-u*(bout+.15),haut+u*(bout+.15),.261,melange(ton,.685),mat,.289)


def lucarne(o,d,p,u,w,h,t,r):
    v=u.cross(Y)
    q=p+Y*h
    o.bloc(p+Y*h*.5-v*1.68,(w,h,3.389),PÂTE,CHAUX,equerre(u))
    baie(o,d,p+Y*.171+v*.025,u,w*.61,h*.719,BOISERIE,r.choice([*CHAUDS,*FERS]))
    pente=w*.51
    a,b=q-u*w*.5,q+u*w*.5
    o.face([a,b,q+Y*pente],CALCAIRE,CHAUX)
    for k in (-1,1):
        x=q+u*(w*.5*k)
        o.poutre(x-Y*h,x,.145,BOISERIE,BOIS)
        s=x+u*.181*k-Y*.188+v*.29
        y=q+Y*pente+v*.29
        o.face([s,s-v*3.90,y-v*3.90,y][::k],t,TUILE)
        o.face([s,y,y-Y*.14,s-Y*.14],CHENE,BOIS)
        o.poutre(s,y,.139,BOISERIE,BOIS)
        d.poutre(s+v*.084,y+v*.084,.05,CHANT,BOIS)
    o.poutre(a,b,.137,BOISERIE,BOIS)
    o.poutre(q,q+Y*pente,.127,BOISERIE,BOIS)
    disque(d,q+Y*pente*.359+v*.125,v,.204,.077,t,ÉMAIL,14)
    rosace(d,q+Y*pente*.359+v*.167,u,Y,.174,CHANT,LAITON,6)


def grenier(o,d,p,k,r):
    # La cheminée d'air dépasse seule de la couverture et abrite les herbes.
    h=2.877+.671*(k%3)
    o.bloc(p+Y*.721,(3.81,2.802,3.81),PÂTE,CHAUX)
    for u in (X,-X,Z,-Z):
        v=u.cross(Y)
        t=p+v*1.92
        o.bloc(t+Y*(h+1.)*.5,(3.88,h+1.,.181),BOISERIE,BOIS,equerre(u))
        for i in range(3):
            q=t+u*(i-1)*1.167
            o.bloc(q+Y*(2.+h)*.5+v*.175,(.946,h-1.,.165),"363844",FER,equerre(u))
            for j in range(7):
                a=q+Y*(1.+(j+.5)*(h-1.)/7.)+v*.271
                d.bloc(a,(1.075,.114,.238),CHENE,BOIS,equerre(u))
        o.poutre(t-u*2.16+Y,t+u*2.16+Y,.281,BADIGEON[k%12],BOIS)
        q=t+u*1.908
        o.poutre(q,q+Y*(h+1.123),.26,PEAU,BOIS)
    q=p+Y*(1.+h)
    toiture(o,d,q,X,4.14,4.14,2.383,PENTES[k%12],ARDOISE,.812)
    t=q+Y*2.283
    o.fut(t,t+Y*2.08,.129,.072,BRONZE,LAITON)
    couronne(o,t+Y*2.046,.137,.24,OR,LAITON)
    flamme(o,t+Y*1.886,X,Z,1.927,.676,BADIGEON[(k+3)%12],OR,.59)


def maison(g,k):
    o=motif(g,TERROIR,"Sechoir%02d"%k)
    c=g.contact(TERROIR,o.nom)
    d=motif(g,OUVRAGES+str(k//5),"Lucarnes%02d"%k)
    r=Random(51323+1725*k)
    i=k%12
    tint,teinte,couleur=CHAULAGE[i],BADIGEON[i],PENTES[i]
    l,e=LONGUEUR,EPAISSEUR
    mat=CHAUME if i in (0,3,7,10) else ARDOISE if i in (2,6,8) else TUILE
    h=(4.016,4.52,5.142,4.359,4.221,5.412)[i%6]+(1.256 if k>=12 else 0.)
    comble=(3.276,4.057,3.713,4.367,3.894,3.371)[i%6]
    croupe=(.927,.33,.13,.672,.416,.071)[i%6]
    o.bloc(Y*.236,(l+.149,.887,e+.149),"928276",BLOC)
    o.bloc(Y*(h+.416)*.5,(l,h-.416,e),tint,CHAUX)
    c.bloc(Y*((h-.278)*.5),(l+.221,h+.278,e+.221),PIERRE,PLEIN)
    # Quatre faces soignées jusque dans les venelles entre jardins.
    for u,w,t in ((X,l,e),(-X,l,e),(Z,e,l),(-Z,e,l)):
        v=u.cross(Y)
        p=v*t*.5
        for y,sa,ep,col,m in ((.683,.138,.141,PIERRE,GRÈS),(.794,.122,.083,CALCAIRE,GRÈS),
                              (3.319,.093,.132,BOISERIE,BOIS),(h-.028,.179,.241,BOISERIE,BOIS)):
            o.bloc(p+Y*y,(w+.192,ep,2.*sa),col,m,equerre(u))
        sections=4 if w==l else 3
        for j in range(sections+1):
            x=(w-.149)*(j/sections-.5)
            if j*2!=sections or u!=X:
                o.bloc(p+u*x+Y*h*.5,(.247,h,.252),PEAU if j in (0,sections) else BOISERIE,BOIS,equerre(u))
                d.bloc(p+u*x+v*.132+Y*h*.5,(.067,h,.04),CHENE,BOIS,equerre(u))
                if h>4.33:
                    a=p+Y*3.384+u*x+v*.127
                    b=a+Y*(h-3.49)+u*(1 if j<sections else -1)*.92
                    d.poutre(a,b,.129,PEAU,BOIS,.105)
            if j>=sections or u==X: continue
            q=p+u*((w-.149)*((j+.5)/sections-.5))
            if j==1 and u==-X:
                a=q+v*.128
                o.bloc(a+Y*1.372,(1.743,2.77,.267),PEAU,BOIS,equerre(u))
                vantail(d,a+v*.152,u,1.467,2.582,teinte,CHANT,8)
                lumiere_mur(d,q+u*1.129+Y*2.35+v*.198,u,.798)
            else:
                baie(o,d,q+Y*1.211,u,1.312,1.572,teinte,r.choice([*FERS,*CHAUDS]),
                     volets=(j+k)%2,jardins=(j+k)%3==0,r=r)
        if u!=X and i%3!=1:
            a=p+u*(.5*w-1.771)+Y*(h-.107)+v*.147
            lierre(d,a,u,v,r,h*.699,2.139,AROMATES,4)
        if w==l and h>4.66:
            for x in (-5.553,0.,5.553):
                q=p+v*.097+Y*((h+3.332)*.5)+u*x
                o.bloc(q,(1.369,.651,.194),teinte,BOIS,equerre(u))
                for j in range(-2,3):
                    d.bloc(q+u*(.26*j)+v*.103,(.148,.429,.026),PÂTE,CHAUX,equerre(u))
    toiture(o,d,Y*h,X,l,e,comble,couleur,mat,croupe)
    if k>=12:
        grenier(o,d,Y*(h+comble-1.367),k,r)
    else:
        t=Y*(h-.328)+X*(4.032 if k%2 else -3.526)-Z*1.642
        cheminee(o,d,t,X,r,h=comble-.162)
    xs=((-3.71,3.71),(0.,),(-4.664,.0,4.664),(-2.893,),(3.45,),())[i%6]
    for x in xs:
        t=Y*(h+.026)+X*x+Z*(.5*e+.087)
        lucarne(o,d,t,X,2.113 if len(xs)>1 else 2.682,1.658,teinte,r)
    if not xs or i%4==0:
        lucarne(o,d,Y*(h+.026)-Z*(.5*e+.087),-X,2.039,1.341,teinte,r)
    g.ajouter(TERROIR,o,c)
    g.ajouter(OUVRAGES+str(k//5),d)


def tige(o,p,u,v,r,j):
    """Bouquets tête en bas. Le lien et le brin central suivent la traverse."""
    a=p+v*.026
    bas=a-Y*r.uniform(.427,.721)
    o.poutre(a+Y*.036,bas,.029,"977240",BOIS)
    o.poutre(a-Y*.067-u*.086,a-Y*.067+u*.086,.042,ECRU,BOIS)
    for k in range(6):
        t=a.lerp(bas,r.uniform(.22,.647))
        axe=radial(k*2.4)*r.uniform(.087,.201)-Y*r.uniform(.142,.256)
        feuille(o,t,axe,u*.052,r.choice(AROMATES),14.)
    for k in range(5):
        t=bas+radial(k*2.4)*r.uniform(.039,.098)+Y*r.uniform(.031,.158)
        o.fut(t-Y*.216,t,.037,.086,("af647e","846099","efc347","f2e7ac")[j%4],PETALE,6)


def porche(o,d,p,k,ton,fond,r):
    """Petit pignon à deux pans, rosace de cuivre et gerbes sur les joues."""
    faîte=p+Y*3.958
    pied=p+Y*3.457
    for s in (-1,1):
        a=pied+X*s*2.087
        # Cinq planches jointives, lames d'égout et tasseau en sous-face.
        t=melange(ton,.746)
        o.poutre(a+Z*.55,faîte+Z*.55,.137,t,BOIS,1.189)
        o.poutre(a+Z*1.142,faîte+Z*1.142,.11,PEAU,BOIS)
        for j in range(5):
            b=Y*.077+Z*.589
            q=a.lerp(faîte,(j+.028)/5.)
            fin=a.lerp(faîte,(j+.972)/5.)
            d.poutre(q+b,fin+b,.061,melange(ton,.81+.05*j),BOIS,1.176)
        d.poutre(a+Z*1.221,faîte+Z*1.221,.042,ÉCLAT,LAITON)
        for j in range(2):
            tige(d,a-X*s*(.183+.29*j)+Z*1.055,X,Z,r,j+k)
    o.poutre(pied-X*2.02+Z*1.018,pied+X*2.02+Z*1.018,.146,BOISERIE,BOIS)
    o.poutre(pied+Z*1.032,faîte+Z*1.032,.134,PEAU,BOIS)
    q=pied+Z*1.202+Y*.163
    disque(o,q,Z,.212,.142,fond,ÉMAIL,16)
    rosace(d,q+Z*.078,X,Y,.178,ÉCLAT,LAITON,5+k%4)


def herbier(g,k):
    o=motif(g,FAÇADES,"Simples%02d"%k)
    c=g.contact(FAÇADES,o.nom)
    d=motif(g,DENTELLES+str(k//4),"PorteSimples%02d"%k)
    r=Random(51518+1957*k)
    fond=BADIGEON[(k+5)%12]
    ton=BADIGEON[k%12]
    gauche=1 if k%2 else -1
    x=bourg.decalage(k)
    p=X*x+Z*.129
    # Appui bas et double vantail en bois teinté sous la lune de cuivre.
    o.bloc(p+Y*1.392,(2.326,2.878,.336),BOISERIE,BOIS)
    o.bloc(p+Y*1.342+Z*.182,(1.949,2.691,.133),ton,BOIS)
    vantail(d,p+Z*.256+Y*.094,X,1.884,2.643,ton,CHANT,10,k%3==0)
    for s in (-1,1):
        a=p+X*(1.093*s)
        o.bloc(a+Y*1.387,(.213,2.811,.564),PEAU,BOIS)
        for h in (.185,2.729):
            d.bloc(a+Y*h,(.31,.158,.657),PÂTE,GRÈS)
    t=p+Y*2.871
    cintre(o,t,X,Z,1.079,.454,.164,.371,PONCE,GRÈS,13,claveaux=True)
    disque(o,t+Z*.121+Y*.089,Z,.329,.185,fond,ÉMAIL,16)
    rosace(d,t+Z*.231+Y*.089,X,Y,.278,ÉCLAT,LAITON,7)
    o.bloc(p+Z*.394+Y*.016,(2.846,.104,1.073),CALCAIRE,GRÈS)
    c.bloc(p+Z*.394-Y*.024,(2.845,.146,1.072),PIERRE,PLEIN)
    for s in (-1,1):
        a=p+X*s*1.513+Y*2.23+Z*.02
        lumiere_mur(o,a,X,.891,LAIT)
        q=p+X*s*1.739+Y*3.465
        console(o,q,X,Z,.772)
    # Les pas de pierre restent au ras de la pelouse, entre le
    # perron et la limite du dégagement réservé devant la façade.
    for j in range(3):
        for i in (-1,1):
            t=X*(x+.547*i+.031*sin(k+j))+Z*(1.243+j*.214)
            o.bloc(t-Y*.029,(1.061,.079,.195),melange(CALCAIRE,.81+.056*((i+j+k)%4)),GRÈS)
    for i in (-1,1):
        d.bloc(p+Y*.072+X*i*1.289+Z*.617,(.063,.008,.592),fond,ÉMAIL)
    if k%3==1:
        porche(o,d,p,k,ton,fond,r)
    elif k%3==2:
        banne(o,p+Y*3.716,X,4.209,.982,.316,fond,9,True,ECRU,.053)
    else:
        o.poutre(p-X*2.007+Y*3.465+Z*.713,p+X*2.007+Y*3.465+Z*.713,.192,PEAU,BOIS)
        for j in range(13):
            t=p+X*(j-6)*.318+Y*3.631+Z*.426
            d.bloc(t,(.305,.131,1.163),melange(ton,1.+.118*cos(j)),BOIS)
        for j in range(-4,5): tige(d,p+X*(j*.339)+Y*3.444+Z*.727,X,Z,r,j+k)
    for s in (-1,1):
        mini,maxi=(1.74+x*s,7.387)
        nb=2 if maxi-mini>4.41 else 1
        for j in range(nb):
            a=X*(mini+((j+.5)/nb)*(maxi-mini))*s
            baie(o,d,a+Y*1.087,X,1.377,1.787,fond if s>0 else ton,r.choice([*CHAUDS,*FERS]),
                 volets=(j+k)%2,jardins=True,r=r)
            if j==0:
                t=a+Z*.347
                o.bloc(t+Y*.213,(2.272,.572,.621),PIERRE,BLOC)
                d.bloc(t+Y*.479,(2.377,.108,.697),PÂTE,GRÈS)
                c.bloc(t+Y*.197,(2.305,.664,.674),PIERRE,PLEIN)
                for n in range(6):
                    gerbe(d,t+X*(n-2.5)*.371+Y*.508,r,r.uniform(.759,1.19),True,AROMATES,9)
        t=X*s*6.919+Y*3.301+Z*.147
        lierre(d,t,X,Z,r,2.917,1.196,AROMATES,3)
    enseigne(o,p+X*gauche*2.332+Y*3.384,X,ton,k%5)
    g.ajouter(FAÇADES,o,c)
    g.ajouter(DENTELLES+str(k//4),d)


def construire(racine,nom):
    g=Fabrique(nom,"karluin",racine)
    relief=lecture(racine)
    for k in range(15): maison(g,k)
    for k in range(12): herbier(g,k)
    logis=list(bourg.maisons(relief.plan))
    for (k,x,z,a,w,e,h,fx,fz),n in zip(logis,bourg.devantures(logis),strict=True):
        q=point(fx,bourg.TERRE,fz)
        assert abs(relief.hauteur(fx,fz)-q.y)<.005
        t=point(x,bourg.TERRE,z)
        profil=(w/LONGUEUR,h,e/EPAISSEUR)
        face=(profil[0],h,1.)
        g.pose(TERROIR,"Sechoir%02d"%k,t,a,profil)
        g.pose(OUVRAGES+str(k//5),"Lucarnes%02d"%k,t,a,profil,139)
        g.pose(FAÇADES,"Simples%02d"%n,q,a,face,247)
        g.pose(DENTELLES+str(n//4),"PorteSimples%02d"%n,q,a,face,106)
        seuil=q+radial(a)*(bourg.decalage(n)*profil[0])
        g.eclairer(seuil+Y*2.232*h+radial(a+pi*.5)*.889,CHAUDS[n%len(CHAUDS)],6.42,1.51)
    g.finir(ZERO,22.,appuis=[TERROIR,FAÇADES])
