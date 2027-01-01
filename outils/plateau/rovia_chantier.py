"""Le chantier de Rovia, sa cale basse, ses palans et sa maison de pierre."""
from fabrique_blender import *
from rovia_palais import *
from rovia_ponts import paves, duc, PAVES
from rovia_quais import digue

SOL=point(963.,1.48,-2683.)
AST="d5c7ac"


def chanter(o,c,p,w,h,d,ton,mat=BOIS,u=X):
    o.bloc(p,(w,h,d),ton,mat,equerre(u))
    c.bloc(p,(w,h,d),ton,PLEIN,equerre(u))


def etablis(o,c,p,u,r):
    v=u.cross(Y)
    axe=u,Y,v
    brun=r.choice(["a87142","875438","a56d43"])
    o.taille_douce(p+Y*.941,(3.714,.127,1.076),brun,BOIS,axe,coupe=.019)
    c.bloc(p+Y*.504,(3.717,1.,1.076),brun,PLEIN,axe)
    for s in (-1,1):
        a=p+u*1.567*s
        o.bloc(p+v*.407*s+Y*.747,(3.462,.221,.112),FONCE,BOIS,axe)
        for t in (-1,1):
            o.bloc(a+Y*.466+v*t*.376,(.143,.881,.149),FONCE,BOIS,axe)
            disque(o,a+Y*.746+v*t*.464,v,.028,.022,OR,LAITON,7)
        o.bloc(a+Y*.274,(.146,.181,.944),brun,BOIS,axe)
    o.bloc(p+Y*.312,(3.209,.09,.516),brun,BOIS,axe)
    # Rabot, maillet, équerre et feuilles de tracé.
    a=p+Y*1.019
    o.bloc(a-u*.449,(1.163,.015,.809),LIN,ÉTOFFE,axe)
    for j in range(5):
        courbe=[a+u*(k*.074-.887)+v*(.047*j+.114*sin(pi*k/12))+Y*.011 for k in range(13)]
        o.courbe(courbe,.003,"5e5651",GRAVURE,4)
    h=a+u*.588+v*.164
    o.taille_douce(h+Y*.067,(.317,.133,.122),FONCE,BOIS,axe,coupe=.016)
    o.fut(h+Y*.124+u*.016,h+Y*.227-u*.016,.026,.022,FONTE,FER,6)
    o.courbe([h-u*.153,h-u*.29+Y*.143,h-u*.249+Y*.197,h-u*.102+Y*.094],.021,CHENE,BOIS,6)
    h=a+u*1.119-v*.206
    o.fut(h,h+u*.485+Y*.022,.029,.022,CHENE,BOIS,7)
    o.taille_douce(h+Y*.027,(.123,.116,.212),FONTE,FER,axe)
    for i in range(7):
        a=p+Y*.44+u*r.uniform(-1.051,1.013)+v*r.uniform(-.11,.12)
        disque(o,a,Y,.087,.164,r.choice([FONTE,"9b412b",JADE]),TERRE,9)


def demi_coque(o,c,p,u):
    """La forme de la coque en construction est lisible en coupe sur l'établi."""
    from charpente_navale import Barque
    v=u.cross(Y)
    axes=equerre(u)
    t=p+v*.271
    for s in (-1,1):
        for d in (-1,1):
            q=t+u*1.791*s+v*.472*d
            o.bloc(q+Y*.479,(.148,.957,.148),CHENE,BOIS,axes)
            o.bloc(q+Y*.111,(.184,.221,.184),FONTE,FER,axes)
        o.poutre(t+u*1.79*s+v*.512+Y*.291,t+u*1.79*s-v*.512+Y*.291,.111,CHENE,BOIS)
        for k in range(3):
            q=t+u*(1.894*s)+Y*1.168+v*(.356*k-.363)
            disque(o,q,Y,.136,.344,"a55e34" if k%2 else JADE,TERRE,12)
            disque(o,q+Y*.183,Y,.091,.043,OR,LAITON,10)
    o.bloc(t+Y*.311,(3.671,.096,1.08),"a86738",BOIS,axes)
    o.taille_douce(t+Y*.943,(4.181,.123,1.279),FONCE,BOIS,axes,coupe=.019)
    c.bloc(t+Y*.526,(4.181,1.052,1.279),FONCE,PLEIN,axes)
    c.bloc(t+Y*1.489,(3.877,.872,.654),FONCE,PLEIN,axes)
    gabarit=Barque(3.462,.851,.369,.232,17,7)
    def au(s,h):
        x,y,z=gabarit.point(s,h,1)
        return t+u*x+v*(z-.157)+Y*(1.259+y)
    for j in range(4):
        a=t+u*(j-1.5)*.844
        for k in range(3):
            anneau(o,a+Y*(.403+k*.067),u,v,.319,.039,CORDAGE,BOIS,17)
    for s in (-1,1):
        b=au(.527*s,.0)
        o.bloc(b-Y*.162,(.181,.344,.674),CHENE,BOIS,axes)
        o.poutre(b-v*.221,b+v*.207+Y*.068,.058,OR,LAITON)
    points=gabarit.lignes(1)
    for k in range(7):
        a,b=k/7.,(k+1)/7.
        for j,l in zip(points,points[1:]):
            if k in (3,4,5) and l<-.111:continue
            o.face([au(j,a),au(l,a),au(l,b),au(j,b)],
                   ("763322","984a2e","b86737",LIN,LIN,"d6bc8e",JADE)[k],BOIS)
    for s in gabarit.sections():
        o.courbe([au(s,j/6.)-v*.008 for j in range(7)],.014,"b88951",BOIS,5)
    o.courbe([au(j,1.) for j in points],.033,OR,LAITON,7)
    o.courbe([au(j,0.) for j in points],.037,FONCE,BOIS,7)
    for j in range(-2,3):
        q=au(j*.293,1.)
        o.poutre(q,q-v*.359,.057,CHENE,BOIS,.122)
    # Plans de travail roulés et tiges de traçage, au premier plan.
    for j in range(2):
        a=t+v*(.507-.124*j)+Y*1.06-u*1.796
        o.fut(a,a+u*(.957-.179*j),.051,.051,LIN,GRÈS,9)
        disque(o,a+u*.36,u,.058,.071,FONTE,FER)


def courbes(o,c,p,u,r):
    """Séchage des pièces courbes avec deux traverses et des cales en fer."""
    v=u.cross(Y)
    for s in (-1,1):
        a=p+u*1.421*s
        o.bloc(a+Y*1.133,(.144,2.266,.193),FONCE,BOIS,equerre(u))
        o.poutre(a+v*.639+Y*.042,a+Y*1.129,.149,CHENE,BOIS)
    for k in range(4):
        q=p+Y*(.226+.456*k)+v*.181
        o.poutre(q-u*1.751,q+u*1.751,.141,FONCE,BOIS)
        for s in (-1,1):
            a=q+u*1.192*s
            o.poutre(a,a+v*.699,.092,FONTE,FER)
            o.poutre(a+v*.692,a+v*.692+Y*.153,.056,OR,LAITON)
        for m in range(3):
            a=q+v*(.196+m*.178)+Y*.113
            l=r.uniform(1.622,2.083)
            o.courbe([a+u*(l*j*.2)+Y*(.239*(j*.2)**2) for j in range(-5,6)],
                     .079,r.choice(("ba7645","ce915c","84512d")),BOIS,6)
    c.bloc(p+Y*1.122+v*.381,(3.943,2.244,.948),CHENE,PLEIN,equerre(u))


def armoire(o,c,p,u,r):
    v=u.cross(Y)
    axe=(u,Y,v)
    for s in (-1,1):
        o.bloc(p+Y*1.61+u*s*1.877,(.161,3.221,.637),FONCE,BOIS,axe)
    o.bloc(p+Y*1.53-v*.273,(3.72,3.057,.128),"573826",BOIS,axe)
    c.bloc(p+Y*1.61,(3.819,3.22,.647),FONCE,PLEIN,axe)
    for j in range(5):
        a=p+Y*(.211+.69*j)
        o.bloc(a,(3.843,.092,.668),"906342",BOIS,axe)
        for k in range(7):
            h=a+u*(k-3)*.527+Y*.052
            if r.random()<.473:
                teinte=r.choice([FONCE,"b37843","854428",VOLETS[j]])
                o.taille_douce(h+Y*.164,(.45,.311,.491),teinte,BOIS,axe,coupe=.016)
                o.bloc(h+Y*.166+v*.247,(.228,.107,.041),LIN,GRÈS,axe)
                o.poutre(h+Y*.187+v*.279-u*.066,h+Y*.187+v*.279+u*.071,.011,FONTE,FER)
            elif r.random()<.624:
                t=r.choice([JADE,"3f6b79","99724f","7a5837","85763c"])
                o.fut(h,h+Y*.232,.108,.125,t,TERRE,9)
                o.fut(h+Y*.231,h+Y*.366,.125,.043,t,TERRE,9)
                disque(o,h+Y*.38,Y,.057,.091,OR,LAITON,8)
            else:
                for i in range(5): anneau(o,h+Y*(.046+.041*i),u,v,.166,.027,CORDAGE,BOIS,13)


def suspension(o,p,u,d,r):
    v=u.cross(Y)
    # Flasques de poulie et rainure circulaire où descend le cordage.
    for q,ray in [(p,.274),(p-Y*d,.196)]:
        for delta in (-.08,.08):
            disque(o,q+v*delta,v,ray,.073,FONCE,BOIS,14)
            anneau(o,q+v*delta,v.cross(Y),Y,ray*.91,.032,OR,LAITON,16)
        disque(o,q,v,.051,.267,FONTE,FER,9)
    for k in (-1,1):
        o.courbe([p+u*k*.231,p-Y*d+u*k*.184],.026,CORDAGE,BOIS,6)
    a=p-Y*(d+.15)
    o.courbe([a,a-Y*.168,a-Y*.317+u*.093,a-Y*.459,a-Y*.391-u*.14,a-Y*.322-u*.156],.026,FONTE,FER,7)


def hall(g,o,c,p):
    r=g.r
    # Fosse de 4,6 m jusqu'au pied du pont roulant. De part et d'autre une
    # réserve de dalles de pierre et les deux cheminements vers les établis.
    digue(o,c,950.,960.7,-2708.,-2674.16,1.48)
    digue(o,c,965.3,976.,-2708.,-2674.16,1.48)
    digue(o,c,960.7,965.3,-2685.,-2674.16,1.48)
    for a,b in [(947.,950.),(976.,979.)]:
        digue(o,c,a,b,-2716.,-2669.)
    for a,b in [(950.,959.44),(966.56,976.)]:
        digue(o,c,a,b,-2674.16,-2669.)
    for x1,x2 in [(950.,960.7),(965.3,976.)]:
        digue(o,c,x1,x2,-2716.,-2708.,1.48)
        # Parois du sas et dessus maçonné de la cour.
        o.bloc(point((x1+x2)*.5,2.214,-2711.961),(x2-x1,1.546,8.067),AST,BLOC)
        c.bloc(point((x1+x2)*.5,2.242,-2711.961),(x2-x1,1.516,8.067),AST)
        paves(o,point((x1+x2)*.5,3.,-2712.),X,x2-x1,8.01)
    # Cale d'accostage prolongeant le fond de la fosse, sans ressaut à la rive.
    # La lèvre plonge légèrement sous la nappe à 1 m. Même pente
    # pour les 22 madriers et l'appui dans les deux sens.
    b=p-Z*2.
    a=b-Z*3.69-Y*(b.y-.967)
    axe=(b-a).normalized()
    haut=axe.cross(X)
    ruban(c,a,b,X,4.498,LIN,PLEIN)
    for j in range(22):
        q=a.lerp(b,(j+.5)/22)
        o.bloc(q-haut*.041,(4.49,.082,(b-a).length/22-.007),r.choice([CHENE,"8f603c","9e623b"]),
               BOIS,(X,haut,axe))
    for s in (-1,1):
        x=p+X*2.355*s
        o.bloc(x+Y*.057-Z*13.518,(.208,.182,23.116),"734b34",BOIS)
        for j in range(27):
            q=x-Z*(j*.868+2.241)+Y*.154
            disque(o,q,Y,.029,.019,OR,LAITON,8)
        for k in (-18.7,-11.8,-6.73):
            duc(o,x+Z*k,X,.361)
        # Boutisses et grand mur du volume en contrebas.
        q=p+X*12.892*s-Z*8.036
        chanter(o,c,q+Y*2.928,.546,5.891,33.708,AST,BLOC)
        for y in (.378,4.361,5.372):
            o.bloc(q-X*.287*s+Y*y,(.225,.269,33.6),PLINTHE,GRÈS)
        for k in range(6):
            a=p+X*12.437*s+Z*(-21.131+4.96*k)+Y*2.126
            lucarne(o,a,Z*s,1.672,2.411,VOLETS[2],r,1,o,"a9c7d7")
    # Au sud le sol remonte jusqu'au perron de la vieille maison.
    a,b=p+Z*8.621,p+Z*13.982+Y*1.52
    ruban(c,a,b,X,7.17,LIN,PLEIN)
    for k in range(11):
        q=a.lerp(b,(k+.5)/11.)
        o.bloc(q-Y*.099,(7.168,.321,.493),r.choice(PIERRES),GRÈS)
    for s in (-1.,1.):
        q=p+X*7.526*s+Z*8.563
        chanter(o,c,q+Y*3.,10.981,6.,.482,AST,BLOC)
        a=p+X*s*2.115+Z*8.204
        # Battants rabattus, laissant l'ouverture utilisable.
        o.taille_douce(a+X*s*1.153+Y*1.948,(2.274,3.896,.251),"704935",BOIS,coupe=.049)
        for h in (.336,1.967,3.561):
            o.bloc(a+X*s*1.152+Y*h-Z*.163,(2.306,.118,.049),FONTE,FER)
            for x in (.249,.418,1.96,2.114):
                disque(o,a+X*s*x+Y*h-Z*.202,Z,.031,.037,OR,LAITON,7)
    chanter(o,c,p+Z*8.563+Y*4.952,4.134,2.112,.48,AST,BLOC)
    # Porte d'eau relevée. Le mécanisme est accolé au montant droit.
    for s in (-1,1):
        q=p+X*7.61*s-Z*24.824
        chanter(o,c,q+Y*3.01,10.433,6.019,.464,AST,BLOC)
        a=p+X*2.433*s-Z*24.591
        chanter(o,c,a+Y*2.344,.271,5.61,.381,NOIRCI)
        o.bloc(a+Z*.218+Y*2.221,(.121,5.39,.123),FONTE,FER)
    for j in range(10):
        o.bloc(p+Y*(3.681+.226*j)-Z*24.961,(4.758,.22,.151),r.choice([FONCE,"854f2c","98633c"]),BOIS)
    o.bloc(p+Y*3.546-Z*24.96,(4.813,.134,.267),FONTE,FER)
    chanter(o,c,p+Y*5.762-Z*8.06,26.043,.472,33.733,"928c80",BLOC)
    for j in range(9):
        x=p+Z*(-23.46+3.853*j)
        o.bloc(x+Y*5.332,(25.967,.391,.381),"663c29",BOIS)
        for s in (-1,1):
            a=x+X*11.894*s
            chanter(o,c,a+Y*2.655,.417,5.311,.36,FONCE)
            o.poutre(a+Y*3.692,a+Y*5.228-X*s*1.714,.228,CHENE,BOIS)

def outils(g,o,c,p):
    r=g.r
    # Les grandes poutres reçoivent chacune deux poulies mobiles.
    for j,z in enumerate((-16.742,-10.387,-6.12)):
        q=p+Z*z
        u=1 if j!=1 else -1
        for s in (-1,1):
            a=q+X*3.294*s
            chanter(o,c,a+Y*2.166,.383,4.336,.394,"71482c")
            o.poutre(a+Y*3.11,a+Y*4.181-X*1.387*s,.239,FONCE,BOIS)
            for y in (.22,.477,3.874):
                o.bloc(a+Y*y,(.448,.121,.437),FONTE,FER)
                disque(o,a+Y*y-Z*.222,Z,.043,.063,OR,LAITON,8)
            suspension(o,q+Y*3.973+X*s*1.137,X,1.574+.293*sin(j*4.+s),r)
            a+=Y*3.346
            o.poutre(a,a+X*s*.647,.126,CHENE,BOIS)
            lanterne(o,a+X*s*.621-Y*.415,X,1.283,"ffd294")
            g.eclairer(a+X*s*.712-Y*.423,"ffbd7e",6.17,1.96,.695)
        o.taille_douce(q+Y*4.279,(7.681,.402,.411),"856044",BOIS)
        for t in range(5):
            o.bloc(q+Y*4.277+X*1.643*(t-2),(.171,.454,.489),FONTE,FER)
        cable(o,q+Y*4.015-X*1.251,q+Y*4.015+X*1.251,.662,.028,CORDAGE,11)
    for s in (-1.,1.):
        for j in range(5):
            a=p+X*12.049*s+Z*(-20.923+j*5.594)
            if j==2: demi_coque(o,c,a,Z*s)
            elif (j==0 and s<0) or (j==4 and s>0): courbes(o,c,a,Z*s,r)
            else: armoire(o,c,a,Z*s,r)
            if j in (0,1,3):
                etablis(o,c,a-X*s*r.uniform(2.413,3.24),Z*s,r)
        for j in range(7):
            a=p+X*s*6.817+Z*(7.617-j*1.11)
            if j==0:
                armoire(o,c,a,-X,r)
                etablis(o,c,a-Z*2.912,-X,r)
                lanterne(o,a-Z*2.947+Y*3.195,X,1.57)
                g.eclairer(a-Z*2.866+Y*3.047,"ffe19a",7.31,2.284,.175)
            elif j>3:
                # Chants de plateaux empilés sur des entretoises, avec un
                # vide assez large pour distinguer chaque pièce de bois.
                a+=X*s*(j-4)*.327-Z*3.95
                for m in range(6):
                    o.bloc(a+Y*(.124+m*.162),(r.uniform(.234,.324),.144,r.uniform(3.43,5.51)),r.choice([CHENE,FONCE,"bd8545"]),BOIS)
                c.bloc(a+Y*.53,(.293,1.,4.314),FONCE)
    # Levier à roue et crémaillère.
    q=p+X*3.742-Z*24.451
    o.bloc(q+Y*1.656,(1.049,2.637,.271),CHENE,BOIS)
    a=q+Y*1.251+Z*.398
    anneau(o,a,X,Y,.459,.052,"a6673b",BOIS,24)
    disque(o,a-Z*.149,Z,.109,.416,OR,LAITON,11)
    for j in range(8):
        u=X*cos(pi*j/4)+Y*sin(pi*j/4)
        o.fut(a,a+u*.591,.034,.039,FONTE,FER,6)
        o.fut(a+u*.464,a+u*.626,.034,.049,OR,LAITON,7)
    a=q+X*.727+Y*1.296
    o.fut(a,a+Y*.53+Z*.351,.026,.031,FONTE,FER,9)
    o.boule(a+Y*.53+Z*.351,(.089,.091,.088),"a73e2c",ÉMAIL,8,4)
    for j in range(4):
        t=p-X*(5.2+.411*j)-Z*22.622
        z=t+X*.526+Y*(2.861+.17*sin(j))
        o.fut(t,z,.037,.046,CHENE,BOIS,9)
        o.taille_douce(t+Y*.751+X*.122,(.199,1.329,.082),CHENE,BOIS)
    for j in range(9):
        a=p+X*4.382+Z*2.61+Y*(.052+.062*j)
        anneau(o,a,X,Z,.547+j*.013,.042,CORDAGE,BOIS,24)
    # Le petit bateau de chantier et la rigole de passage ne se recouvrent pas.
    a=point(963.718,1.026,-2692.155)
    g.pose("gondoles","Nacre",a,pi,.963,222)
    c.bloc(a+Y*.121,(1.18,.74,4.368),CHENE)
    for s in (-1.,1.):
        q=a+Z*1.642*s+X*.421+Y*.431
        cable(o,q,point(965.361,1.863,-2692.155+2.344*s),.206,.023,CORDAGE,12)
    g.eclairer(p-Z*9.926+Y*4.369,"c4e7ff",8.417,2.92)
    g.eclairer(p-Z*20.78+Y*3.917,"fff1cc",8.417,1.834)


def chantier(sortie):
    g=Fabrique("Chantier004","rovia",sortie)
    o=g.lot("atelier_naval","EtablisEtPoulies")
    c=g.contact("atelier_naval","Fosse")
    hall(g,o,c,SOL)
    outils(g,o,c,SOL)
    # Maison au-dessus de la cale, le long de la ruelle. Les deux portes
    # de la façade sud ouvrent sur le perron descendant vers les palans.
    a=SOL+Y*6.014
    r=g.r
    o.bloc(a+Y*2.177,(25.484,4.461,17.119),"f3e7d3",CHAUX)
    # Quatre parements sans ajouter un plancher sous les tuiles.
    for j in range(4):
        u=radial(j*pi*.5)
        v=u.cross(Y)
        w,d=(25.484,17.119) if j%2==0 else (17.119,25.484)
        q=a+v*d*.5-Y*.061
        f,g0=q-u*w*.5,q+u*w*.5
        c.face([f,g0,g0+Y*4.511,f+Y*4.511],PLINTHE,PLEIN)
    o.bloc(a+Y*.072,(26.114,.372,17.765),PLINTHE,GRÈS)
    for j in range(4):
        u=radial(j*pi/2.)
        v=u.cross(Y)
        w,d=(25.484,17.119) if j%2==0 else (17.119,25.484)
        for k in range(7 if j%2==0 else 4):
            q=a+v*d*.5+u*((k-3 if j%2==0 else k-1.5)*3.29)
            lucarne(o,q+Y*1.122,u,1.431,2.471,"416567",r,2,o)
        if j==0:
            stores(o,a+Z*9.071-Y*.493,X,6.413,1.313,"488780",r,.631)
            for s in (-1,1):
                g.pose("treilles","Glycine1",a+X*7.113*s+Z*8.766,.0,1.39,162)
                g.pose("arches","Lampadaire",a+X*4.316*s+Z*10.767-Y*4.494,.0,.911,183)
            # Une roue à huit rais placée au-dessus de la porte sert d'enseigne.
            p=a+Z*9.141+Y*.152
            anneau(o,p,X,Y,.606,.066,FONCE,BOIS,28)
            for i in range(8):
                t=X*cos(tau*i/8)+Y*sin(tau*i/8)
                o.poutre(p,p+t*.764,.065,OR,LAITON)
    toit(o,o,a+Y*4.436,Z,17.185,25.572,4.933,r,"994838",contact=c)
    # Second versant au-dessus du bras d'eau, traversé de fenêtres hautes.
    a=SOL-Z*16.769+Y*5.93
    toit(o,o,a,Z,16.414,25.717,2.232,r,"674f45",True,"eed7b8",ARDOISE,contact=c)
    g.ajouter("atelier_naval",o,c)
    g.finir(SOL,34.)
