"""L'oratoire collecteur, depuis la passerelle ou le sentier occidental."""
from rovia_rivages import *
from rovia_pavillon import colonne
from rovia_squares import marqueterie, frise
from rovia_amarres import TURQUOISE, ARDOISE_BLEUE, ECAILLE

LUNE="fff0c1"
GOUTTE="7397bb"
BLANC="ebe3c7"
LAIT="c5bca4"
ONYX="284961"
ZINC=["60a899","4ca198","5a948b","409489","397e7d","56a28c"]
TERRA=["baa28c","b7a795","c1ae99","c7bcaa","b9a692"]
PLACETTE=point(-3870.,18.62,70.)


def chainette(g,o,p,h,k):
    """Des godets ouverts en forme de calice composent la chaîne de pluie."""
    for j in range(13):
        b=p+Y*(.249+(h-.249)*(j/13.))
        x=X if j%2==0 else Z
        if j%3!=1:
            anneau(o,b,x,Y,.104,.015,"739992",CUIVRE,9)
            o.poutre(b-Y*.253,b-Y*.083,.023,"497478",CUIVRE)
            continue
        o.fut(b-Y*.206,b+Y*.107,.048,.207,"b1813f",CUIVRE,9,False)
        anneau(o,b+Y*.102,X,Z,.214,.018,OR,LAITON,10)
        for i in range(5):
            u=radial(tau*i/5.)
            o.poutre(b+u*.205+Y*.093,b+Y*.27,.019,OR,LAITON)
        o.poutre(b+Y*.214,b+Y*.381,.018,"45746b",CUIVRE)
    g.pose("torrents","Cascade%d"%(k%4),p-Y*.083,k,(.133,h+.223,.026),137)
    g.pose("torrents","EcumePlaque",p+Y*.009,k,(.318,1.,.317),155)


def couverture(g,o,p,r):
    n=72
    # Une seule bande de cuivre repliée de la corniche à l'œil du faîtage.
    # Les côtés du lanterneau s'interrompent pour laisser passer le soleil.
    def patin(i,f):
        a=i*tau/n
        q=.713+.287*cos(12.*a)
        y=5.333-.47*sin(pi*f)+3.747*f**2.62+q*.134
        d=7.771-6.57*f+(.39-.32*f)*q
        return p+Y*y+radial(a)*d
    for i in range(n):
        for j in range(12):
            t=j/12.
            a,b,c,d=patin(i,t),patin(i+1,t),patin(i+1,t+1./12),patin(i,t+1./12)
            o.face([a,b,c,d],melange(r.choice(ZINC),.739+sin(t*.72)*.477),CUIVRE)
            o.face([x-Y*.107 for x in (d,c,b,a)],"835639",BOIS)
            if i%2==0: o.poutre(a,b,.023,"40746c",CUIVRE)
        q=patin(i,0.)
        b=patin(i+1,.0)
        e=.337+.283*sin(pi*(i%6)/6.)
        o.face([q,b,b-Y*e,q-Y*e],ZINC[4],CUIVRE)
        for t in (0.,e):
            o.poutre(q-Y*t,b-Y*t,.074,"d2a256",LAITON)
        if i%3==0:
            pts=[patin(i,j/14.)+Y*.033 for j in range(15)]
            o.courbe(pts,.046,OR if i%6==0 else "397377",CUIVRE,6)
            o.courbe([a-Y*.273 for a in pts],.132,FONCE,BOIS,8)
        if i%6==0:
            v=radial(i*tau/n)
            u=Y.cross(v)
            b=q+v*.176-Y*.394
            rosace(o,b,u,Y,.276,LUNE,LAITON,7)
            o.boule(b+v*.097,(.137,.172,.137),TURQUOISE,ÉMAIL,9,5)
    y=p+Y*9.137
    for h,t,w,couleur in [(0.,1.476,.216,OR),(.156,1.237,.109,ONYX),
                             (1.531,1.428,.122,"356771"),(1.649,1.618,.094,OR)]:
        anneau(o,y+Y*h,X,Z,t,w,couleur,CUIVRE,36)
    for i in range(12):
        u=radial(i*pi/6.)
        q=y+u*1.272
        o.fut(q,q+Y*1.681,.094,.069,BLANC,GRÈS,9)
        t=q+Y*1.631
        s=y+Y*2.081+u*1.846
        b=t.lerp(s,.464)
        o.poutre(t,b,.121,OR,LAITON)
        o.poutre(b,s,.078,OR,LAITON)
        o.poutre(s,y+u*.392+Y*3.737,.084,OR,CUIVRE)
    anneau(o,y+Y*3.731,X,Z,.42,.056,OR,LAITON,18)
    disque(o,y+Y*3.826,Y,.349,.112,ONYX,CUIVRE,12)
    o.boule(y+Y*4.143,(.277,.396,.277),GOUTTE,ÉMAIL,12,7)
    o.fut(y+Y*4.461,y+Y*5.687,.092,.008,OR,CUIVRE,8)
    # Ajourée entre les clochetons, la sous-face reste lisible de près.
    for i in range(12):
        a=(i+.5)*tau/12
        q=p+radial(a)*4.879
        v=radial(a+pi/12)
        u=Y.cross(v)
        colonne(o,q,4.632,.243,LAIT)
        t=p+v*4.714+Y*3.019
        cintre(o,t,u,v,1.073,1.114,.378,.451,BLANC,GRÈS,17,claveaux=True)
        for s in (-1,1):
            cintre(o,t+v*s*.217,u,v,1.071,1.13,.052,.079,OR,LAITON,15)
        o.poutre(t-u*1.32+Y*1.543,t+u*1.32+Y*1.543,.272,ARDOISE_BLEUE,BOIS)
        for j in range(3):
            rosace(o,t+u*(j-1)*.774+Y*1.536+v*.146,u,Y,.118,OR,LAITON,5)
        if i%3!=2:
            ramee(g,t+v*.629+Y*1.576,angle(u),r,4 if i%2 else 6,.87,.83)
        lanterne(o,q-radial(a)*.447+Y*3.237,u,.765,"f9d078")
    for j in range(4):
        q=p+radial(pi*.25+j*pi*.5)*3.836
        g.eclairer(q+Y*3.071,"ffd38f",6.98,1.331)


def recueillir(g,o,c,p,eau,r):
    base=p+Y*.437
    n=56
    for rayon in (3.615,4.98,5.576):
        marqueterie(o,base,rayon,.236,n,[GOUTTE,"67a7b3",BLANC,ONYX],OR,1)
    for i in range(4):
        h=.227+i*.174
        r0=2.06-.18*i
        disque(o,base+Y*(h-.139),Y,r0,.294,BLANC if i%2 else LAIT,GRÈS,37)
        anneau(o,base+Y*h,X,Z,r0-.03,.061,OR,CUIVRE,37)
    c.fut(base,base+Y*.82,2.081,1.606,LAIT,PLEIN,32)
    q=base+Y*.688
    disque(o,q,Y,1.631,.127,ONYX,ÉMAIL,38)
    anneau(o,q+Y*.125,X,Z,1.671,.151,TURQUOISE,CUIVRE,38)
    for k in range(48):
        u=radial(k*pi/24)
        v=radial((k+1)*pi/24)
        eau.face([q+Y*.212,q+Y*.212+v*1.541,q+Y*.212+u*1.541],ECRU,PLEIN)
    # D'un tuyau de cuivre l'eau glisse entre les pétales de pierre.
    for j in range(3):
        e=1.-.216*j
        t=q+Y*(1.189+j*.947)
        o.fut(t-Y*1.132,t,.212*e,.134*e,BLANC,GRÈS,18)
        o.fut(t-Y*.093,t+Y*.164,.133*e,.892*e,TURQUOISE,CUIVRE,18,False)
        disque(o,t+Y*.207,Y,.837*e,.059,"82cbd1",ÉMAIL,22)
        anneau(o,t+Y*.183,X,Z,.906*e,.061,OR,CUIVRE,27)
        for i in range(7):
            a=i*tau/7+j*1.231
            u=radial(a)
            v=Y.cross(u)
            x=t+u*.992*e
            # Coquille galbée. Les nervures suivent le rebord jusqu'à la goutte.
            for s in (-1.,1.):
                ligne=[]
                for l in range(10):
                    f=l/9.
                    b=t+u*e*(.23+.946*f)+Y*e*(.177+.267*f*f)
                    z=b+v*e*s*.251*sin(f*pi)**.642-Y*e*.094*sin(pi*f)
                    if ligne:
                        b0,z0=ligne[-1]
                        aile=[b0,z,b] if l==1 else [b0,z0,b] if l==9 else [b0,z0,z,b]
                        o.face(aile,BLANC,GRÈS)
                        o.poutre(z0,z,.016*e,OR,LAITON)
                    ligne.append((b,z))
                if s<0.: o.courbe([a[0] for a in ligne],.019*e,OR,CUIVRE,6)
            o.boule(ligne[-1][0],(.041,.062,.041),TURQUOISE,ÉMAIL,7,5)
            a+=pi/7.
            h=.993 if j else 1.174
            g.pose("torrents","Cascade0",t+radial(a)*(.851*e)+Y*(.216-h),a-pi*.5,
                   (.151*e,h,.261*e),183)
            if not j:
                g.pose("torrents","EcumePlaque",q+radial(a)*1.084+Y*.224,a,(.24,1.,.231),99)
    g.source(q+Y*1.184,3.713,-9.6)
    for i in range(12):
        u=radial((i+.5)*pi/6)
        c.fut(base+u*4.879,base+u*4.879+Y*4.087,.312,.264,BLANC,PLEIN,9)
        # Les eaux latérales rejoignent les petits puisards au niveau bas.
        s=p+u*7.972
        disque(o,s+Y*.434,Y,.897,.866,LAIT,BLOC,12)
        disque(c,s+Y*.457,Y,.924,.875,LAIT,PLEIN,12)
        anneau(o,s+Y*.819,X,Z,.844,.153,TURQUOISE,CUIVRE,16)
        disque(o,s+Y*.888,Y,.768,.054,"5eb4c9",ÉMAIL,17)
        chainette(g,o,s+Y*.933,4.907,i)
        a=s+Y*5.757
        o.poutre(a-u*.543,a,.073,OR,CUIVRE)
        for j in range(4):
            q=s+radial(j*1.57+i*.51)*1.181
            couleur(g,q,angle(u)+j,r,.734,k=(i+j)%3+2)


def grille(g,o,c,p,r):
    """Un cloître ouvert de cuivre et de vigne. Les cours ont trois sorties."""
    # Du chemin au seuil, quatre bandes de pavés et des carreaux bleu nuit.
    for i in range(-13,14):
        x=i*1.831
        for j in range(-8,9):
            z=j*1.872
            if (abs(x)>3.4 and abs(z)>3.4) or (abs(x)<4. and abs(z)<4.): continue
            q=p+X*x+Z*z
            o.bloc(q-Y*.086,(1.81,.218,1.851),r.choice(TERRA),GRÈS)
    for i in range(4):
        u=radial(pi*.5*i)
        v=Y.cross(u)
        for s in (-1,1):
            a=p+Y*.036+u*6.867+v*s*1.941
            b=p+Y*.036+u*(24.594 if i%2==0 else 15.732)+v*s*1.941
            frise(o,a,b,.246,TURQUOISE,BLANC)
        # Trois degrés, pente continue, mosaïque en retrait des nez de marche.
        disque(o,p+Y*(.056+i*.111),Y,7.236-.383*i,.119,BLANC if i%2 else LAIT,GRÈS,64)
        anneau(o,p+Y*(.093+i*.111),X,Z,7.23-.383*i,.024,OR,CUIVRE,72)
    c.fut(p-Y*.081,p+Y*.437,7.437,6.182,LAIT,PLEIN,64)
    for s in (-1.,1.):
        for j in (-1.,1.):
            a=p+X*s*14.31+Z*j*8.371
            # Bassin latéral, gazon et merisiers. Quelques profils bas
            # permettent de lire le ciel et les lanterneaux en passant.
            for k in range(6):
                b=a+X*(k-2.5)*2.276+Z*j*1.367*sin(1.237*k)
                arbre(g,c,b,r.uniform(-pi,pi),1.11+.683*abs(cos(k*1.41)),2+k%2)
                for n in range(8):
                    q=b+radial(n*pi*.25)*r.uniform(.876,2.44)
                    if abs(q.z-70.)<3.12: continue
                    touffe(g,q,r,r.uniform(.597,1.034),None,n%2==1)
            for k in range(8):
                t=a+X*(k-3.5)*1.891-Z*j*4.493
                couleur(g,t,r.uniform(0.,tau),r,r.uniform(.734,1.432),k=3 if k%2 else 4)
                g.pose("frondes","CanopTapis2",t,k,1.627,156)
            # Pergolas parallèles à la lisière. L'arc central est libre.
            for k in range(5):
                x=(7.378+4.507*k)*s
                b=p+X*x+Z*j*14.427
                colonne(o,b,3.737,.17,BLANC,False)
                c.fut(b,b+Y*3.759,.263,.217,LAIT,PLEIN,8)
                if k<4:
                    q=b+X*s*2.254
                    cintre(o,q+Y*2.159,X,Z,2.136,1.286,.328,.476,"d4c194",GRÈS,17,claveaux=True)
                    o.bloc(q+Y*3.832,(4.556,.174,.866),ONYX,BOIS)
                    o.bloc(q+Y*3.99,(4.571,.166,1.174),TURQUOISE,CUIVRE)
                    for m in (-1,1):
                        z=q+X*m*1.126
                        ramee(g,z+Y*4.133-Z*j*.38,0. if j<0 else pi,r,k=4 if k%2 else 5,
                               largeur=.963,chute=1.437)
                    if k%2==1:
                        g.pose("etalages","Banc004",q-Z*j*.672,pi if j>0 else 0.,1.178,196)
                        c.bloc(q+Y*.311-Z*j*.672,(2.21,.622,.723),ONYX,PLEIN)
                for h in (.33,3.516): disque(o,b+Y*h,Y,.246,.096,OR,CUIVRE,9)
            # Lanternes déposées à l'extrémité des quatre allées.
            for b in (p+X*s*2.667+Z*j*13.966,p+X*s*22.87+Z*j*2.742):
                colonne(o,b,1.264,.177,BLANC,False)
                c.fut(b,b+Y*1.498,.231,.213,LAIT,PLEIN,8)
                lanterne(o,b+Y*1.686,X,1.257)
                g.eclairer(b+Y*1.683,"ffcb73",6.,1.247)
    for k in range(12):
        # Sur l'île, la voie débouche sur la première galerie du cloître.
        q=p-X*(25.261+k*.779)
        for j in range(4):
            t=q+Z*((j-1.5)*.735)
            o.bloc(t-Y*.081,(.773,.201,.721),r.choice(TERRA),GRÈS)
    # Seuil pavé en opus irrégulier entre les deux bouquets.
    for i in range(19):
        for j in range(6):
            q=p+X*(j-2.5+.142*(i%2))*.61+Z*(16.54+i*.612)
            o.bloc(q-Y*.057,(.593,.158,.594),melange(r.choice(TERRA),.93+.094*sin(i*1.783+j)),GRÈS)
        for s in (-1.,1.):
            a=p+X*s*2.481+Z*(16.54+i*.612)
            g.pose("frondes","CanopTapis%d"%r.randrange(3),a-Y*.048,i,1.174,105)
    # Buissons du côté de l'arrivée. Les deux trouées latérales restent claires.
    for s in (-1,1):
        for j in range(7):
            a=p+X*(s*(4.17+j*2.791))+Z*(16.821+1.822*sin(j*2.395))
            arbre(g,c,a,r.uniform(-pi,pi),1.137+.457*abs(sin(j*.921)),3)
            for i in range(8):
                q=a+radial(i*.785)*r.uniform(1.147,2.414)
                if abs(q.x-p.x)<3.54: continue
                couleur(g,q,i,r,r.uniform(.81,1.324),k=(i+j)%3)
        for j in range(28):
            q=p+Z*(16.161+j*.547)+X*s*(3.74+.848*sin(j*.27))
            touffe(g,q,r,r.uniform(.78,1.327),None,j%3==0)
            if j%6==0:
                u=X*s
                arbre(g,c,q+u*(4.5-2.571*sin(j)),r.uniform(-pi,pi),1.861+1.041*sin(j*.479),2)
                pousse(g,o,q+u*1.61,-u,r,r.uniform(.76,1.637))


def oratoire(sortie):
    g=Fabrique("Oratoire004","rovia",sortie)
    cle="oratoire_des_pluies"
    o=g.lot(cle,"Impluvium")
    c=g.contact(cle,"Cloitre")
    eau=g.lot(cle,"EauxOratoire")
    p=PLACETTE
    r=Random(3114159)
    grille(g,o,c,p,r)
    couverture(g,o,p+Y*.437,r)
    recueillir(g,o,c,p,eau,r)
    g.ajouter(cle,o,c,eau)
    g.finir(p,41.)
