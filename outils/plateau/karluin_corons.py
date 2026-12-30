"""Les maisons de Mananarena. Dans la pente, les fondations descendent
du côté de la fosse. Les paliers donnent sur les rues en couronne. Le grain
des madriers et l'écart des montants restent stables d'un mur à l'autre.
"""
from karluin_mecanique import *
from karluin_ilots import motif,ZERO

PAROIS="carrieres"
FERS_MINE="chassis"
GALERIES="marquises"
PIGNONS="vitres"
L=15.4
E=10.6
H=4.047
ÉTAGE=3.485
ROUILLES=("91432e","a36639","9b4e34","6c4836","ad7b4c")
CRÈMES=("d5b992","c69072","e6c690","c76f51","b6825c","bda183","dfaf80","cd8860",
        "d7c6a9","a47a67","cb9761","cb8f80","e1b992","7d9893","d2b686","cd986e")
TÔLES=("396162","91482d","4b5360","8c422f","5b4240","a55e42","47686b","6a4048",
       "667372","643e35","54727a","ab6347","754639","385a63","784a3a","6e4642")
RETRAITS=("294952","883626","9c582e","89442d","623649","306065","89493b","356475",
          "a7542d","82352a","376b61","7f383e","404e5b","844638","a15632","426768")
HOUBLON=("b6a844","76813e","90a449","668450","9cab57","60704a","57816a","a89740")
GERBES=("e3bd51","fd7138","d84624","f0bb37","d9d97a","eae0b0","f5b853","e96d4d")


def baie(o,d,p,u,w,h,t,vitrage,volets=0,jardins=False,r=None):
    v=u.cross(Y)
    # La baie reste allumée sans les croisillons dans le dernier niveau.
    pale(o,p+Y*h*.51+v*.012,u,Y,w+.159,h+.184,CHOCOLAT,GRÈS)
    pale(o,p+Y*h*.49+v*.033,u,Y,w*.952,h*.951,vitrage,LAMPE if vitrage in CHAUDS else VITRE)
    for j in (-1,1):
        a=p+Y*h*.48+u*w*.523*j+v*.069
        o.bloc(a,(.14,h+.216,.184),t,BOIS,equerre(u))
        if volets:
            q=a+u*(w*.203+.064)*j
            o.bloc(q,(w*.354,h*.93,.133),t,BOIS,equerre(u))
            for k in (-1,1):
                d.bloc(q+Y*h*.326*k+v*.083,(w*.377,.076,.056),FERRURE,FER,equerre(u))
            for k in range(5): pale(d,q+Y*h*(k-2)*.108+v*.073,u,Y,w*.312,.041,melange(t,.56),BOIS)
        for y in (.774,.332):
            clou(d,p+u*w*.527*j+Y*h*y+v*.172,v,.049)
    o.bloc(p+Y*h*.489+v*.061,(.089,h,.112),PIN,BOIS,equerre(u))
    o.bloc(p+Y*h*.667+v*.074,(w+.026,.089,.092),PIN,BOIS,equerre(u))
    for j in (-1,1):
        d.bloc(p+u*w*.242*j+Y*h*.491+v*.064,(.037,h,.059),CHOCOLAT,BOIS,equerre(u))
    pale(d,p+Y*h*.325+v*.095,u,Y,w,.044,CHOCOLAT,BOIS)
    o.bloc(p+v*.092,(w+.457,.166,.41),PÂTE,GRÈS,equerre(u))
    o.bloc(p+v*.089+Y*(h+.051),(w+.316,.137,.293),t,BOIS,equerre(u))
    d.bloc(p+v*.097+Y*(h+.15),(w+.411,.064,.378),CHANT,BOIS,equerre(u))
    if jardins: jardiniere(d,p+v*.175+Y*.018,u,r,HOUBLON)


def console(o,p,u,v,e=1.):
    o.poutre(p,p-Y*.927*e,e*.124,PEAU,BOIS,e*.156)
    o.poutre(p,p+v*1.156*e,e*.168,PEAU,BOIS,e*.142)
    o.poutre(p-Y*.769*e,p+v*.93*e,e*.132,PEAU,BOIS,e*.119)
    disque(o,p+v*.162*e-Y*.16*e,u,.111*e,.203*e,BRONZE,LAITON,8)


def chevilles(o,p,u,h,v,l):
    for k in (-1,1):
        a=p+u*(l*.5-.16)*k
        o.bloc(a+Y*(h*.5),(.251,h,.247),PEAU,BOIS,equerre(u))
        o.bloc(a+Y*(h-.171)+v*.048,(.33,.28,.295),FER_BRUNI,FER,equerre(u))
        clou(o,a+Y*(h-.171)+v*.191,v,.075)
        o.poutre(a+Y*(h-1.6)+v*.056,a-u*1.682*k+Y*(h-.098)+v*.056,.164,PIN,BOIS)
    o.bloc(p+Y*(h-.071),(l+.178,.252,.237),CHOCOLAT,BOIS,equerre(u))
    o.bloc(p+v*.038+Y*(h-.241),(l+.016,.066,.247),CHENE,BOIS,equerre(u))


def toit(o,d,p,u,l,e,h,ton,r,ardoise=False):
    """Deux pans de cuivre ou de terre, noues couvertes et triangles de bois."""
    v=u.cross(Y)
    a=l*.5+.416
    b=e*.5+.581
    for s in (-1,1):
        q=p+u*s*l*.5
        o.face([q+v*(e*.5),q+Y*h,q-v*(e*.5)] if s<0 else
               [q+v*(e*.5),q-v*(e*.5),q+Y*h],melange(ton,1.052),BOIS)
        for j in range(1,7):
            y=(j/7.)*h
            w=(1.-j/7.)*e*.5
            d.poutre(q-v*w+Y*y,q+v*w+Y*y,.033,CHOCOLAT,BOIS,.066)
        o.poutre(q,q+Y*h,.176,PEAU,BOIS)
        disque(d,q+Y*h*.428+u*.181*s,u,.34,.184,FER_BRUNI,FER,12)
        disque(d,q+Y*h*.428+u*.279*s,u,.241,.043,MER,ÉMAIL,12)
        roue(d,q+Y*h*.428+u*.307*s,v,Y,.309,6)
    mat=ARDOISE if ardoise else TUILE
    for k in (-1,1):
        q=p+v*b*k-Y*.174
        t=p+Y*(h+.068)
        pts=[q-u*a,q+u*a,t+u*a,t-u*a]
        o.face(pts if k>0 else pts[::-1],ton,mat)
        o.face([z-Y*.134 for z in reversed(pts)] if k>0 else [z-Y*.134 for z in pts],CHOCOLAT,BOIS)
        o.poutre(q-u*a,q+u*a,.227,PEAU,BOIS)
        d.poutre(q-u*a+v*.137*k,q+u*a+v*.137*k,.118,BRONZE,CUIVRE)
        for s in (-1,1):
            o.poutre(q+u*s*a,t+u*s*a,.245,CHOCOLAT,BOIS)
            x=q+u*s*(a-.091)
            d.poutre(x-v*k*.11,x+v*k*.364-Y*.14,.151,BRONZE,LAITON)
        if ardoise:
            for j in range(1,14):
                x=u*a*(1.-2*j/14.)
                d.poutre(q+x,t+x,.079,melange(ton,1.515),CUIVRE)
        else:
            for j in range(1,9):
                x=q.lerp(t,j/9.)
                d.poutre(x-u*a,x+u*a,.051,melange(ton,r.uniform(.81,1.24)),TUILE)
        for j in range(12):
            x=u*a*(1.-2*(j+.5)/12.)
            d.poutre(q+x-Y*.148,q+x-Y*.137-v*k*.672,.134,PEAU,BOIS,.101)
    disque(o,p+Y*(h+.084),u,.173,2*a+.22,melange(ton,1.121),TUILE,8)
    for s in (-1,1): disque(d,p+Y*(h+.084)+u*s*(a+.127),u,.18,.092,BRONZE,CUIVRE,8)


def cheminee(o,d,t,u,r,h=3.61,metallique=False):
    h+=1.817
    if metallique:
        for i in range(2):
            q=t+u*(i-.5)*.49
            a=q+Y*h*(1.-.218*i)
            o.fut(q,a,.234,.207,FER_NOIR,FER,9)
            o.fut(a,a+Y*.174,.207,.353,FER_BRUNI,FER,9)
            disque(d,a+Y*.178,Y,.299,.022,CHOCOLAT,FER,9)
            for x in (.46,.56,.67,.91):
                disque(d,a.lerp(q,1.-x),Y,.255,.149,BRONZE,LAITON,9)
        return
    o.bloc(t+Y*h*.5,(.917,h,.861),r.choice(("8f5947","955237","916652")),BLOC,equerre(u))
    for y,k in [(h-.518,1.023),(h-.187,1.174),(h+.051,1.021)]:
        o.bloc(t+Y*y,(k,.184,k),melange(PÂTE,.846),GRÈS,equerre(u))
    for i in (-1,1):
        p=t+u*i*.227+Y*(h+.14)
        o.fut(p,p+Y*.411,.183,.21,ROUILLES[i],TERRE,8)
        disque(d,p+Y*.432,Y,.147,.061,"34303a",FER,8)


def pignon(g,i,nb,silhouette):
    """Le dernier chiffre distingue les filatures ouvertes et les maisons basses."""
    o=motif(g,PAROIS,"Coron%02d"%i)
    c=g.contact(PAROIS,o.nom)
    d=motif(g,FERS_MINE+str(i//4),"Ferrements%02d"%i)
    r=Random(5501+191*i)
    couleur=CRÈMES[i]
    accent=RETRAITS[i]
    bois=r.choice([PEAU,CHOCOLAT,"794739","513236","654437"])
    hauteur=H+nb*ÉTAGE
    o.bloc(Y*(-.891),(L+.091,2.911,E+.091),"675763",BLOC)
    o.bloc(Y*2.174,(L,3.737,E),melange(couleur,.884),BLOC if i%4!=3 else CHAUX)
    c.bloc(Y*((hauteur-2.22)*.5),(L+.18,hauteur+2.22,E+.18),PIERRE,PLEIN)
    # La fondation est lisible à travers les ruelles au-dessus de la carrière.
    for a,l,e in [(X,L,E),(-X,L,E),(Z,E,L),(-Z,E,L)]:
        v=a.cross(Y)
        p=v*(e*.5)
        for y,saillie,ep,col,mat in [(.51,.16,.157,"987867",GRÈS),
                                   (3.943,.216,.213,bois,BOIS),(4.113,.114,.19,PÂTE,GRÈS)]:
            o.bloc(p+Y*y,(l+.177,ep,saillie*2.),col,mat,equerre(a))
        chevilles(o,p,a,H,v,l)
        if a!=X:
            for j in range(3):
                w=1.498 if l==L else 1.362
                b=p+a*(j-1)*l*.328
                baie(o,d,b+Y*1.092,a,w,1.881,accent,r.choice([*CHAUDS,*FERS]),
                     volets=(j!=1 and i%2==0),jardins=False,r=r)
                if i%2==0:
                    d.bloc(b+Y*.758,(w+.281,.215,.228),PIERRE,GRÈS,equerre(a))
            if a in (Z,-Z) and i%5==1:
                for s in (-1,1):
                    q=p+a*s*(l*.5-1.719)+v*.16
                    d.fut(q,q+Y*hauteur,.063,.071,BRONZE,CUIVRE,7)
                    for h in (.941,3.067,hauteur-.238):
                        disque(d,q+Y*h,Y,.091,.132,FERRURE,FER,8)
    for j in range(nb):
        x=.243 if j==0 else .34
        t=Y*(H+j*ÉTAGE)
        o.bloc(t+Y*ÉTAGE*.5,(L+x,ÉTAGE,E+x),melange(couleur,1.+.064*j),
               BOIS if i%5==j else CHAUX)
        for a,l,e in [(X,L,E),(-X,L,E),(Z,E,L),(-Z,E,L)]:
            v=a.cross(Y)
            q=t+v*((e+x)*.5)
            o.bloc(q+Y*.114,(l+x+.241,.182,.306),bois,BOIS,equerre(a))
            chevilles(o,q,a,ÉTAGE,v,l+x)
            n=4 if l==L else 3
            if (i+j)%3 and l==L: n=5
            for k in range(n):
                b=q+a*(k+.5-n*.5)*(l-1.244)/n
                if k+1<n:
                    o.bloc(b+a*(l-1.244)*.5/n+Y*ÉTAGE*.5,(.138,ÉTAGE,.186),
                           bois,BOIS,equerre(a))
                if (i*37+k*13+j*3)%13==0 and a!=X: continue
                vie=a==X and j==0
                baie(o,d,b+Y*.815,a,1.478 if n<=4 else 1.244,1.824,accent,
                     r.choice(CHAUDS if vie or r.random()<.54 else FERS),
                     volets=vie and n<=4,jardins=vie and k in [0,n-1] and i%3==0,r=r)
            if a==X and j==0 and i%3!=0:
                # Une lisse basse ferme la coursive de service. Les
                # petites entretoises de fonte n'apparaissent qu'à proximité.
                o.bloc(q+v*.602,(l-1.517,.193,1.333),PIN,BOIS,equerre(a))
                for k in range(8):
                    p=q+a*(k-3.5)*(l-1.767)/7
                    console(d,p-Y*.07,a,v,.949)
                    d.bloc(p+v*1.213+Y*.568,(.127,1.161,.127),bois,BOIS,equerre(a))
                    disque(d,p+v*1.213+Y*1.168,Y,.098,.053,OR,LAITON,8)
                for h in (.317,1.034):
                    o.bloc(q+v*1.217+Y*h,(l-1.616,.091,.147),bois,BOIS,equerre(a))
                for k in range(28):
                    p=q+a*(k-13.5)*(l-1.935)/27
                    d.bloc(p+v*1.217+Y*.694,(.059,.764,.067),FER_BRUNI,FER,equerre(a))
                if i%2:
                    for colonne in (-1,1):
                        flamme(d,q+a*colonne*4.226+v*1.327+Y*1.023,a,v,1.077,1.644,accent,CHANT,.212)
    t=Y*hauteur
    if silhouette in (0,1,2):
        a,l,e=(Z,E,L) if silhouette==2 else (X,L,E)
        h=r.uniform(2.48,4.418)
        toit(o,d,t,a,l,e,h,TÔLES[i],r,silhouette==1)
        if silhouette==1:
            for k in (-1,1):
                q=t+X*k*3.48+Z*2.933+Y*h*.43
                o.bloc(q+Y*.416,(2.993,1.761,2.021),PÂTE,CHAUX)
                baie(o,d,q+Z*1.015,X,1.374,1.127,bois,r.choice(CHAUDS))
                toit(o,d,q+Y*1.279,Z,2.182,2.995,1.023,TÔLES[i],r,True)
    elif silhouette==3:
        # Deux petits pignons juxtaposés dessinent les ateliers.
        for k in (-1,1):
            toit(o,d,t+X*k*L*.25,Z,E,L*.483,r.uniform(2.4,3.822),TÔLES[i],r)
    else:
        o.bloc(t,(L+.97,.326,E+.84),bois,BOIS)
        for a,l,e in [(X,L,E),(-X,L,E),(Z,E,L),(-Z,E,L)]:
            v=a.cross(Y)
            o.bloc(t+v*e*.5+Y*.672,(l+.526,1.071,.41),melange(couleur,.81),BLOC,equerre(a))
            o.bloc(t+v*e*.5+Y*1.238,(l+.586,.157,.56),PÂTE,GRÈS,equerre(a))
            for j in range(5):
                o.bloc(t+a*l*(j-2.)*.239+v*e*.5+Y*.882,(.411,1.486,.471),PÂTE,BLOC,equerre(a))
        if silhouette==4:
            q=t-X*2.7
            o.bloc(q+Y*1.367,(5.461,2.89,6.244),couleur,CHAUX)
            for x in (-1,1): baie(o,d,q+Z*3.147+X*1.319*x+Y*1.326,X,1.42,1.156,bois,r.choice(CHAUDS))
            toit(o,d,q+Y*2.747,Z,6.419,5.49,1.869,TÔLES[i],r,True)
        else:
            q=t+X*2.45
            o.fut(q,q+Y*4.041,2.526,2.411,melange(couleur,.786),BLOC,10)
            o.fut(q+Y*4.041,q+Y*6.459,2.837,.217,TÔLES[i],CUIVRE,10)
            for k in range(4):
                disque(o,q+Y*(1.927+.663*k),Y,2.619,.115,FER_BRUNI,FER,10)
            o.fut(q+Y*6.184,q+Y*7.152,.184,.076,OR,LAITON,8)
    # Les souches et les pots de terre changent la silhouette depuis les gradins.
    if i%5!=3:
        b=t+X*(L*.337 if i%2==0 else -L*.307)-Z*2.136
        cheminee(o,d,b,X,r,2.827+r.random()*1.337,i%3==1)
    g.ajouter(PAROIS,o,c)
    g.ajouter(FERS_MINE+str(i//4),d)


def linteau(g,i):
    o=motif(g,GALERIES,"Quai%02d"%i)
    c=g.contact(GALERIES,o.nom)
    d=motif(g,PIGNONS,"Objets%02d"%i)
    r=Random(550308+i*791)
    ton=RETRAITS[(i*5)%len(RETRAITS)]
    jonc=ROUILLES[i%len(ROUILLES)]
    teinte=TISSUS[(i*7+1)%len(TISSUS)]
    entier=1.386 if i%4==0 else .0
    cote=-1 if i%3==0 else 1
    porte=ZERO-X*entier*cote+Z*.044
    # Encastrement de pierre sur les trois petits degrés entre rue et logis.
    p=porte+Z*.508
    for j in range(3):
        q=p+Z*(.338*(1-j))+Y*(.091*j-.058)
        o.bloc(q,(3.18-j*.198,.264,.378),PIERRE,GRÈS)
        d.bloc(q+Y*.114+Z*.169,(3.19-j*.198,.044,.064),PÂTE,GRÈS)
    c.face([p+X*1.611+Z*.55,p-X*1.611+Z*.55,p-X*1.611-Z*.525+Y*.278,p+X*1.611-Z*.525+Y*.278],PIERRE)
    o.bloc(porte+Y*1.663,(2.353,2.978,.284),CHOCOLAT,BOIS)
    pale(o,porte+Y*1.617+Z*.169,X,Y,1.886,2.714,ton,BOIS)
    vantail(d,porte+Y*.247+Z*.187,X,1.87,2.738,ton,CHANT,10,i%3!=1)
    for k in (-1,1):
        p=porte+X*1.083*k
        o.bloc(p+Y*1.611,(.229,3.151,.477),PEAU,BOIS)
        for h in (.331,2.766,2.991):
            d.bloc(p+Y*h,(.256,.11,.512),BRONZE,GRAVURE)
        console(d,p+Y*3.366,X,Z,.882)
    o.bloc(porte+Y*3.199,(2.916,.282,.673),CHENE,BOIS)
    o.bloc(porte+Y*3.462+Z*.32,(2.941,.123,1.117),ton,TUILE)
    accroche=porte+X*1.54*cote+Y*2.236
    lumiere_mur(d,accroche,X,1.14,CHAUDS[i%5])
    if i%2==0:
        q=porte-X*1.642*cote+Y*3.348
        enseigne(d,q,X,teinte,i//2)
    for k in (-1,1):
        # Déplacer la menuiserie avec la porte sur les façades dissymétriques.
        w=(L*.5-1.42+entier*cote*k)
        x=k*(L*.5-.5*w)
        p=X*x+Z*.09
        expose=(k==cote and i%2==0) or i in (1,5,7)
        if expose:
            a=w-.896
            o.bloc(p+Y*1.922,(a,2.384,.147),CHOCOLAT,BOIS)
            pale(o,p+Y*1.946+Z*.091,X,Y,a-.186,2.168,r.choice(CHAUDS),LAMPE)
            for x0 in (-2,-1,0,1,2):
                q=p+X*(a-.137)*.246*x0+Z*.137
                o.bloc(q+Y*1.934,(.109,2.296,.158),PEAU,BOIS)
                for j in range(3):
                    if x0>=2: continue
                    a0=q+Y*(1.275+j*.677)+X*a*.121
                    d.bloc(a0,(a*.23,.041,.134),PIN,BOIS)
                    for sign in (-1,1):
                        z=a0+X*.114*sign+Y*.349
                        d.poutre(z,z-X*.116*sign+Y*.149,.039,BRONZE,LAITON)
                        d.poutre(z,z-X*.116*sign-Y*.149,.039,BRONZE,LAITON)
            o.bloc(p+Y*.711+Z*.103,(a+.471,.246,.524),MELÈZE,BOIS)
            o.bloc(p+Y*3.222,(a+.681,.177,.539),PEAU,BOIS)
            banne(o,p+Y*3.377,X,a+.556,2.086,.679,teinte,11,True,IVOIRE)
            # Bac d'échantillons, séparé du passage par la margelle.
            o.bloc(p+Y*.463+Z*.66,(a-.211,.8,.768),jonc,BOIS)
            c.bloc(p+Y*.509+Z*.667,(a-.122,1.028,.815),PIERRE)
            o.bloc(p+Y*.916+Z*.651,(a+.044,.141,.931),PEAU,BOIS)
            for z0 in range(4):
                t=p+X*(z0-1.5)*(a-.091)*.25+Z*.665+Y*.965
                if i%4==0 and z0!=0:
                    charbon(d,d,t,X,(a-.174)*.25,.852,r,12,.127)
                elif (i+z0)%3!=0:
                    caisse(d,t,((a-.422)*.228,.256,.671),X,False,CHENE)
                    for j in range(11):
                        a1=t+Y*.264+X*r.uniform(-a*.081,a*.081)+Z*r.uniform(-.217,.226)
                        d.boule(a1,(.097,.112,.104),r.choice(GERBES if z0%2 else HOUBLON),FRUIT,6,3)
                else:
                    for m in (-1,1):
                        pot(d,t+X*m*.191,.218,r.uniform(.314,.619),r.choice(ARGILES),True)
        else:
            for j in (-1,1):
                q=p+X*j*w*.227
                baie(o,d,q+Y*1.069,X,1.327,1.931,jonc,r.choice(CHAUDS),
                     volets=1 if w>5.821 else 0,jardins=i%2==0 or j>0,r=r)
                if i%2 and j<0:
                    a=q+Z*.531
                    pot(d,a,.426,.647,r.choice(ARGILES),True)
                    gerbe(d,a+Y*.593,r,1.714,True,HOUBLON,17)
                    c.fut(a,a+Y*.726,.371,.416,PIERRE,PLEIN,7)
            if i%4==1:
                banne(o,p+Y*3.41,X,w-.17,1.272,.581,teinte,8)
    for j in (-1.,1.):
        x=j*(L*.5-.681)
        q=X*x
        if i%3==0 or i in (7,11):
            a=q+Z*1.325
            axe_bois(o,d,a,X,3.517,.181,CHOCOLAT,False)
            c.bloc(a+Y*1.719,(.189,3.626,.179),PIERRE)
            o.poutre(a+Y*3.461,q+Y*3.66,.181,CHOCOLAT,BOIS)
            o.poutre(a+Y*2.711,q+Y*3.612,.126,PEAU,BOIS)
        elif i%3==1:
            a=q+Z*.617
            baril(d,a,.959,.376,13,True)
            c.bloc(a+Y*.488,(.697,.986,.697),PIERRE)
            for k in range(7):
                t=a+radial(k*5.31)*r.uniform(.04,.223)+Y*.417
                d.fut(t,t+Y*r.uniform(.641,1.17)+X*r.uniform(-.095,.095),
                      .043,.041,r.choice(ROUILLES),BOIS,6)
    g.ajouter(GALERIES,o,c)
    g.ajouter(PIGNONS,d)


# Équerres et porte-à-faux à échelle constante entre les rangées de la mine.
TYPES=[(0,0),(1,3),(1,5),(2,2),(0,1),(1,2),(0,3),(1,4),
       (2,1),(0,2),(1,1),(2,0),(1,5),(1,3),(1,0),(0,4)]


def construire(racine,nom):
    g=Fabrique(nom,"karluin",racine)
    relief=lecture(racine)
    for i,(nb,forme) in enumerate(TYPES):
        pignon(g,i,nb,forme)
    for i in range(12):
        linteau(g,i)
    compte=0
    precedente=-1
    for i,(typ,x,z,w,e,angle) in enumerate(relief.plan["batiments"]):
        rayon=hypot(x,z)
        if rayon>=326. or typ!="toit": continue
        r=Random(513714+i*578)
        j=round((rayon-46.)/45.)
        cercle=46.+j*45.
        # Retourner les huisseries sur la rue, y compris sur le rang extérieur.
        a=angle if rayon>cercle else angle+pi
        h=9.+j*4.2
        choix=[0,4,6,9,15] if j==0 else [0,1,2,4,5,6,9,10,12,13,14] if j<3 else list(range(len(TYPES)))
        k=r.choice([v for v in choix if v!=precedente])
        precedente=k
        p=point(x,h,z)
        f=p+radial(a+pi*.5)*(.5*e)
        # Le pied des maisons est sur le replat, le mur enterré prend le reste.
        assert abs(relief.hauteur(f.x,f.z)-h)<.04,(x,z,j,h)
        ech=(w/L,r.uniform(.927,1.073),e/E)
        g.pose(PAROIS,"Coron%02d"%k,p,a,ech)
        g.pose(FERS_MINE+str(k//4),"Ferrements%02d"%k,p,a,ech,128)
        n=r.randrange(12)
        g.pose(GALERIES,"Quai%02d"%n,f,a,(ech[0],ech[1],1.),197)
        g.pose(PIGNONS,"Objets%02d"%n,f,a,(ech[0],ech[1],1.),111)
        if r.random()<.743:
            g.eclairer(f+Y*2.467+radial(a+pi*.5)*1.363,r.choice(CHAUDS),6.75,1.259)
        compte+=1
    assert compte==240
    g.finir(ZERO,28.,appuis=[PAROIS,GALERIES])
