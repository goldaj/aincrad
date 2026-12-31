"""Les trois vannes. Donjon de la terrasse des Elfes de la forêt.

Les neuf travées carrées reprennent un même cintre dans quatre directions.
Deux niveaux relient la cour au balcon au-dessus du grand bassin.
"""
from rovia_sylvain import *
from rovia_ponts import paves
from rovia_squares import marqueterie,massif
from rovia_fort import creneau
from gradins_blender import gradins,balustrade
from granit_blender import gemme

COQUE="524b47"
BLEU="266476"
BRUME="8cb7ad"
ARDOISE_VERTE="376f67"
CUIVRE_ROUGE="ac6740"
VAGUE="6ee4e3"
SEUIL=1.216
ETAGE=6.832
TEINTES=("5bffe9","ffe294","88caff")


def salle(x,z,h=.0):
    return ici(x,33.6+z,SEUIL+h)


def prisme(o,p,u,v,r,h,ton):
    """Prisme de verre armé tenu entre deux bagues de bronze."""
    for s in (-1,1):
        disque(o,p+Y*s*h*.491,Y,r*.672,.115,BRONZE,LAITON,10)
    haut=o.uv2
    i=len(haut)
    gemme(o,p,Y,r,h*1.133,ton,8)
    for k in range(i,len(haut)):
        haut[k]=(LAMPE,-13.)
    for j in range(4):
        t=p+(u*cos(j*pi*.5)+v*sin(j*pi*.5))*r*.984
        o.courbe([p+Y*h*.491,t+Y*h*.184,t-Y*h*.173,p-Y*h*.493],.014,DORURE,LAITON,6)


def voute(o,p,r,part=4.8):
    """Intersection des deux berceaux. Dans chaque fuseau, le rang
    d'une assise va de l'arête diagonale au doubleau entre les travées.
    """
    base=p+Y*8.81
    def niveau(a,u,v,s):
        x=cos(a)
        return base+u*part*x+v*part*(abs(x)+s*(1.-abs(x)))+Y*4.391*sin(a)
    for j in range(4):
        u=radial(j*.5*pi)
        v=u.cross(Y)
        for k in range(28):
            a,b=k*pi/28.,(k+1)*pi/28.
            n=max(1,ceil((1.-abs(cos(a)))*4.7))
            for i in range(n):
                e,f=i/n,(i+1)/n
                points=[niveau(a,u,v,e),niveau(a,u,v,f),niveau(b,u,v,f),niveau(b,u,v,e)]
                if k==0: del points[1]
                if k==27: del points[-1]
                o.face(points,r.choice(["957a58","8d7152","988060","8a745d"]),BLOC)
        arete=[niveau(k*pi/28.,u,v,.0)-Y*.191 for k in range(15)]
        if j==0 or j==1:
            cintre(o,base+v*part,u,v,part-.29,4.027,.511,.521,PIERRE,GRÈS,26,claveaux=True,cle=.046)
            cintre(o,base+v*part,u,v,part-.33,3.988,.083,.526,BRONZE,LAITON,26)
        o.courbe(arete,.184,CLAIR,GRÈS,8)
        o.courbe([a-Y*.158 for a in arete],.059,BRONZE,LAITON,7)
        for k in [3,6,9,12]:
            b=arete[k]-Y*.18
            o.boule(b,(.129,.149,.129),JAUNE,LAITON,7,5)
    sommet=base+Y*4.17
    disque(o,sommet,Y,.681,.438,BRONZE,LAITON,12)
    disque(o,sommet-Y*.21,Y,.531,.283,BLEU,ÉMAIL,16)
    rosace(o,sommet-Y*.392,X,Z,.456,DORURE,LAITON,10)


def fût(o,c,p):
    c.fut(p-Y*.349,p+Y*9.564,.848,.692,PIERRE,PLEIN,10)
    for h,k,r,f,t,m in [(-.416,.216,.917,1.08,BAS,BLOC),(.212,.46,1.039,1.043,CLAIR,GRÈS),
                         (.447,.68,.982,.747,BRONZE,LAITON),(.631,1.716,.749,.719,COQUE,GRÈS),
                         (1.703,1.878,.836,.819,BRONZE,LAITON),(1.85,7.552,.667,.546,BAS,BLOC),
                         (7.521,7.942,.714,.751,BRONZE,LAITON),(7.94,8.514,.716,.956,PIERRE,GRÈS),
                         (8.5,8.882,.976,.946,CLAIR,GRÈS)]:
        o.fut(p+Y*h,p+Y*k,r,f,t,m,12)
    for j in range(8):
        v=radial(j*pi*.25)
        o.fut(p+v*.691+Y*1.858,p+v*.607+Y*7.651,.132,.093,CLAIR,GRÈS,8)
        t=p+v*.816+Y*8.02
        feuille_dor(o,t,Y.cross(v),Y,.457,.216,VERT,CUIVRE)


def volant(g):
    cle="rouets"
    p=point(.0,.0,.0)
    for k in range(3):
        t=TEINTES[k]
        o=g.lot(cle,"RouetVanne%d"%k,"Mecanismes",True)
        n=8+2*k
        for s in (-1,1):
            t0=p+Z*.33*s
            for r,e,m in [(3.27,.138,CHATAIGNE),(2.864,.116,CHATAIGNE),(2.718,.054,DORURE),
                          (1.691,.069,DIAPRE),(.872,.11,BRONZE),(.579,.036,DORURE)]:
                anneau(o,t0,X,Y,r,e,m,BOIS if m==CHATAIGNE else LAITON,56)
            for i in range(n):
                a=tau*i/n
                u,v=X*cos(a)+Y*sin(a),Y*cos(a)-X*sin(a)
                o.poutre(t0+u*.44,t0+u*3.296,.163,CHATAIGNE,BOIS,.14)
                o.courbe([t0+u*.835,t0+u*.995+v*.483,t0+u*1.447+v*.462,t0+u*1.772],
                         .069,BRONZE,LAITON,7)
                o.poutre(t0+u*1.716+Z*s*.107,t0+u*2.7+Z*s*.107,.048,DORURE,LAITON)
                for r in (.887,1.711,2.868,3.257):
                    disque(o,t0+u*r+Z*s*.113,Z,.132,.109,BRONZE,LAITON,8)
                if i%2!=1:
                    b=t0+u*2.24+Z*s*.155
                    disque(o,b,Z,.172,.158,VERT,CUIVRE,9)
                    o.boule(b+Z*s*.086,(.126,.133,.066),t,LAMPE,7,4)
        for i in range(3*n):
            a=tau*i/(3*n)
            u=X*cos(a)+Y*sin(a)
            v=Y*cos(a)-X*sin(a)
            q=p+u*3.271
            o.bloc(q,(.417,.152,.991),BRONZE,BOIS,(u,v,Z))
            o.bloc(q+u*.226,(.048,.193,1.108),DIAPRE,CUIVRE,(u,v,Z))
        for s in (-1,1):
            disque(o,p+Z*s*.726,Z,.372,.191,BRONZE,LAITON,12)
            disque(o,p+Z*s*.326,Z,.667,.137,VERT,CUIVRE,20)
        disque(o,p,Z,.519,1.397,CHATAIGNE,BOIS,12)
        g.ajouter(cle,o)

def roues(g,r):
    volants={}
    for i in range(3):
        cle="ecluse_sylve%d"%i
        o=g.lot(cle,"EcluseInterieure%d"%i)
        c=g.contact(cle,"ChambreDuRouet%d"%i)
        e=g.lot(cle,"EauxVannes%d"%i)
        p=salle((i-1)*9.6,10.06)
        t=TEINTES[i]
        # Le canal et son retour disparaissent derrière la grille du barrage.
        o.bloc(p-Y*.954,(8.03,.333,6.148),BLEU,BLOC)
        c.bloc(p-Y*.274,(8.036,.328,6.109),BLEU,PLEIN)
        q=p-Y*.196
        e.face([q-X*3.925-Z*3.273,q+Z*3.473-X*3.925,q+Z*3.473+X*3.925,q+X*3.925-Z*3.273],BLEU)
        p0=p+Y*3.074
        a=p0+Z*3.24+Y*.341
        cintre(o,a,X,Z,3.614,3.93,.519,.855,CLAIR,GRÈS,26,claveaux=True,cle=.115)
        cintre(o,a+Z*.237,X,Z,3.29,3.611,.287,.361,BRONZE,LAITON,26)
        q=p+Z*3.064
        o.bloc(q+Y*1.717,(6.92,5.386,.397),COQUE,BLOC)
        disque(o,a,Z,3.498,.398,COQUE,GRÈS,36)
        grille(o,q-Y*.128-Z*.338,X,Z,6.76,4.161)
        for k in (-1,1):
            t0=p+X*k*2.7+Z*2.29-Y*.18
            # Ce court déversoir de la maçonnerie plonge dans la cuve.
            rideau(g,t0,-pi*.5,2.079,1.321,.94,r,False)
        g.eclairer(q-Y*.173-Z*2.68,t,6.782,3.951,.211)
        g.eclairer(p0-Z*2.291+Y*1.472,t,10.63,8.361,.216)
        o.fut(p0-Z*2.31,p0+Z*3.38,.223,.223,FER_NOIR,FER,12)
        # Chevalet du palier et coussinets de l'arbre de la roue.
        for s in (-1,1):
            q=p+X*s*2.362-Z*1.912
            o.poutre(q-Y*.587,p0-Z*1.941,.328,CHATAIGNE,BOIS)
            o.bloc(q-Y*.019,(.852,1.33,.81),JOINT,BLOC)
            disque(o,q+Y*.636,Y,.421,.189,BRONZE,LAITON,8)
            bal=p+X*s*3.873-Z*3.051
            o.fut(bal-Y*.432,bal+Y*1.06,.231,.197,CLAIR,GRÈS,8)
            disque(o,bal+Y*1.116,Y,.233,.158,BRONZE,LAITON,10)
            prisme(o,bal+Y*1.695,X,Z,.228,1.047,t)
            o.boule(bal+Y*2.317,(.087,.173,.087),BRONZE,LAITON,8,4)
        disque(o,p0-Z*1.951,Z,.471,.689,BRONZE,LAITON,12)
        disque(o,p0-Z*2.294,Z,.396,.193,BLEU,ÉMAIL,16)
        rosace(o,p0-Z*2.407,-X,Y,.325,DORURE,LAITON,6)
        g.ajouter(cle,o,c,e)
        volants[cle]=["rouets","RouetVanne%d"%i,*p0,0.,[.203,-.143,.238][i]]
    return volants


def marches(g,o,c,p,u,l,r):
    v=u.cross(Y)
    # Balustre à huit facettes, avec une main-courante continue.
    m=ceil(l/1.82)
    axes=equerre(u)
    for k in range(m+1):
        a=p+u*l*(k/m-.5)
        o.bloc(a+Y*.426,(.177,1.047,.17),VERT,CUIVRE,axes)
        for h in (.177,.812):
            o.bloc(a+Y*h,(.236,.095,.231),DORURE,LAITON,axes)
        if k<m:
            f=a+u*(l/m*.5)+Y*.493
            anneau(o,f,u,Y,.27,.031,BRONZE,LAITON,16)
            for s in (-1,1):
                o.poutre(f-v*.03+u*.284*s,f-v*.03+u*(l/m*.443*s),.053,VERT,FER)
            feuille_dor(o,f-Y*.137,u,Y,.317,.055)
    for h in (.117,.948):
        a=p+Y*h
        o.poutre(a-u*l*.5,a+u*l*.5,.129,DORURE if h>.5 else DIAPRE,CUIVRE,.147)
    c.bloc(p+Y*.511,(l+.171,1.123,.207),BAS,PLEIN,axes)



def festons(o,g,r):
    # La jauge de chaque canal est lisible à côté de la bande d'émail
    # de sa couleur, dans les deux travées les plus proches du garde-corps.
    for s in (-1,1):
        for i in range(3):
            p=salle(14.267*s,(i-1)*9.6)
            v=X*s
            u=Y.cross(v)
            axes=equerre(u)
            for h,e,t,m in [(.41,.78,COQUE,GRÈS),(.866,.127,BRONZE,LAITON),
                            (1.051,.193,VERT,ÉMAIL),(1.224,.156,CLAIR,GRÈS)]:
                o.bloc(p+Y*h,(9.571,e,.288),t,m,axes)
            if s==-1 or i==2:
                for h in (7.331,8.094):
                    t=p+Y*h
                    o.bloc(t,(9.58,.266,.357),BRONZE,LAITON,axes)
                for k in range(20):
                    t=p+Y*7.719-v*.083+u*(k-9.5)*.479
                    o.bloc(t,(.469,.597,.184),BLEU if k%2 else VERT,ÉMAIL,axes)
                    o.face([t-v*.104+u*.181,t-v*.104+Y*.213,t-v*.104-u*.181,t-v*.104-Y*.213],DORURE,LAITON)
            for j in (-1,1):
                q=p+u*3.337*j-v*.269+Y*1.327
                o.bloc(q+Y*2.613,(.59,5.276,.166),VERT,ÉMAIL,axes)
                for k in range(27):
                    t=q+Y*(.196*k+.069)-v*.061
                    o.bloc(t,(.488 if k%3==0 else .312,.046,.09),DORURE,LAITON,axes)
            if i==2 and s==-1:
                t=p+Y*6.723-v*.551
                o.poutre(t-u*2.651,t+u*2.651,.132,DORURE,LAITON)
                drapeau(o,t,u,v,4.611,5.333,VIGNE)
                insigne(o,t-Y*1.971-v*.414,u,1.34)
                g.eclairer(t-v*1.84-Y*1.281,"ff9a59",6.251,3.519)
            elif i==2:
                for k in range(6):
                    a=p+Y*(1.696+.74*k)-v*.183
                    for j in (-1,1):
                        t=a+u*(2.08 if k%2 else 1.777)*j
                        o.bloc(t,(1.81,.69,.083),r.choice(CAILLOUX),BLOC,axes)
                t=p+Y*3.801-v*.38
                disque(o,t,v,1.723,.241,DIAPRE,ÉMAIL,24)
                rosace(o,t-v*.23,-u,Y,1.597,BRONZE,LAITON,11)
                anneau(o,t-v*.211,u,Y,1.743,.16,CLAIR,GRÈS,26)
    for i in (-1,1):
        p=salle(4.8*i,4.8,7.36)
        for j in (-1,1):
            t=p+X*1.793*j
            o.poutre(p,t+X*j*1.147,.139,BRONZE,LAITON)
            drapeau(o,t,X,Z,1.677,3.361,ROUGE if j==i else VERT)
            insigne(o,t-Y*1.391-Z*.271,X,.518)


def interieur(g,r):
    cle="neuf_voutes"
    o=g.lot(cle,"NeufVoutesDeSylve")
    c=g.contact(cle,"VoutesDeSylve")
    # Les trois bajoyers se distinguent du plancher sec de la galerie.
    p=salle(0.,-3.63)
    pavage(o,c,p,28.944,21.65,JOINT,ep=1.531)
    paves(o,p+Y*.007,X,28.978,21.622,BAS,1.27)
    marches(g,o,c,salle(0.,6.551),X,27.56,r)
    for k in range(4):
        x=(k-1.5)*9.6
        pavage(o,c,salle(x,10.693),1.892,7.224,BAS,ep=1.454)
        for j in range(4):
            q=salle(x,(j-1.5)*9.6)
            fût(o,c,q)
            if k in (1,2) and 0<j<3:
                for s in (-1,1):
                    a=q+Z*1.196*s
                    t=q+Y*4.73+Z*1.33*s
                    o.poutre(q+Y*4.353,t,.144,BRONZE,CUIVRE)
                    o.poutre(q+Y*4.74,t,.186,DORURE,CUIVRE)
                    lanterne(o,t-Y*.742,X,1.702)
                    g.eclairer(t-Y*.742,"ffba57",7.119,3.585,.286)
                # Reflets d'or sur les arcs, anneaux au pied des fûts.
                anneau(o,q+Y*.98,X,Z,.751,.053,DORURE,LAITON,18)
    for x in (-9.6,0.,9.6):
        for z in (-9.6,0.,9.6):
            voute(o,salle(x,z),r)
        t=salle(x,14.866)
        for lot in o,c:
            lot.bloc(t+Y*6.817,(9.635,15.224,1.632),JOINT,BLOC)
        a=t+Y*10.331-Z*.969
        disque(o,a,Z,1.981,.251,VERT,CUIVRE,32)
        rosace(o,a-Z*.186,-X,Y,1.683,DORURE,LAITON,9)
        anneau(o,a-Z*.294,X,Y,1.799,.093,DORURE,LAITON,42)
        g.eclairer(a-Z*1.96,"ffbf70",6.493,2.38)
    # Repères de partage des lignes d'eau.
    for i in range(3):
        p=salle((i-1)*9.6,0.)
        marqueterie(o,p,2.73,.716,36,[VERT,ARDOISE_VERTE],DORURE,1)
        marqueterie(o,p,3.48,.197,39,[CLAIR],DORURE,0)
        marqueterie(o,p,2.253,.319,36,[CLAIR,BAS],DIAPRE,2)
        rosace(o,p+Y*.04,X,Z,1.57,DORURE,LAITON,7)
        for s in (-1,1):
            t=p-Z*8.852+X*s*2.833
            for j in range(7):
                t0=t+Z*((j-3)*1.44)
                o.bloc(t0+Y*.013,(.44,.023,1.412),VERT,ÉMAIL)
                o.face([t0+Y*.031+Z*.38,t0+Y*.031-X*.161,t0+Y*.031-Z*.38,
                        t0+Y*.031+X*.161],DORURE,LAITON)
        if i!=1:
            g.eclairer(p+Y*3.59-Z*9.367,"68d7e8",12.46,7.151)
    festons(o,g,r)
    # Une lampe suspendue sur trois cercles concentriques, au-dessus de
    # la ligne de vue entre le balcon et les déversoirs.
    for i in range(3):
        p=salle(0.,0.,7.416+i*1.176)
        e=1.633-i*.378
        anneau(o,p,X,Z,e,.111,BRONZE,LAITON,44)
        for j in range(12):
            u=radial(j*tau/12.)
            q=p+u*e
            if j%3==0:
                o.poutre(q,salle(0.,0.,12.769)+u*.251,.054,BRONZE,LAITON)
            if i==0:
                prisme(o,q-Y*.423,Y.cross(u),u,.176,.816,TEINTES[j%3])
            else:
                o.boule(q+Y*.129,(.102,.183,.105),TEINTES[i],LAMPE,7,5)
    g.eclairer(salle(0.,0.,6.683),"85f6e5",15.329,9.341,.143)
    g.eclairer(salle(0.,-9.6,9.333),"f6bf7d",13.77,14.366,.089)
    g.ajouter(cle,o,c)

def enveloppe(g,r):
    cle="donjon_sylvain"
    o=g.lot(cle,"DonjonDesTroisVannes")
    c=g.contact(cle,"AccesTroisVannes")
    # L'escalier d'entrée est aligné sur la rosace de la cour.
    pts=[salle(0.,-23.8,-SEUIL),salle(0.,-20.9,-SEUIL),salle(0.,-16.24),salle(0.,-14.316)]
    trajet=gradins(o,c,pts,8.314,teinte=CLAIR,nez=DORURE,socle=BAS,bas=21.216)
    for s in (-1,1):
        balustrade(o,c,trajet[1:-1],s*3.921,pierre=CLAIR,metal=BRONZE,main=VERT)
        a=salle(9.541*s,-14.722)
        for lot in o,c:
            lot.bloc(a+Y*6.264,(11.4,16.3,1.688),PIERRE,BLOC)
            lot.bloc(salle(s*15.016,0.,2.676),(1.376,8.217,29.874),PIERRE,BLOC)
            if s==-1:
                lot.bloc(salle(s*15.016,0.,10.491),(1.377,7.931,29.872),PIERRE,BLOC)
            else:
                for z,d in [(-6.481,16.927),(10.577,8.703)]:
                    lot.bloc(salle(s*15.016,z,10.494),(1.377,7.93,d),PIERRE,BLOC)
                lot.bloc(salle(s*15.016,4.118,12.759),(1.375,3.911,4.239),PIERRE,BLOC)
        # Deux baies profondes éclairent les marches de l'île.
        for h in (1.767,8.929):
            for x in (-1.337,1.337):
                b=a+X*x-Z*.879+Y*h
                jour(o,b,X,1.268,3.741,h>6.)
                jour(o,b+Z*1.795,-X,1.113,3.618)
        for z in [-9.6,0.,9.6]:
            a=salle(s*15.763,z)
            for x in (-1.328,1.328):
                q=a+Z*x+Y*(1.416 if z!=-9.6 else 3.56)
                jour(o,q,-Z*s,1.306,3.712,z==0.)
                if z!=9.6:
                    jour(o,q-X*s*1.546,Z*s,1.147,3.64)
            for x in (-2.306,2.306):
                a1=a+Z*x+Y*11.543+X*s*.29
                drapeau(o,a1,-Z*s,-X*s,1.617,5.118,VERT)
        t=salle(-12.724,-10.72 if s==-1 else -2.61)
        g.eclairer(t+Y*2.15,"ff9a4f",7.31,4.112,.187)
        # Contreforts coiffés de bourgeons et deux échauguettes.
        for i in [0,1]:
            q=salle(s*(5.68+8.08*i),-15.312)
            o.bloc(q+Y*6.136,(2.456,15.863,2.138),BAS,BLOC)
            c.bloc(q+Y*6.167,(2.388,15.366,2.018),BAS,PLEIN)
            for y in (.478,4.12,8.229,12.666):
                o.bloc(q+Y*y,(2.652,.253,2.326),CLAIR,GRÈS)
                o.bloc(q+Y*(y+.17),(2.513,.091,2.432),VERT,CUIVRE)
            o.bloc(q+Y*14.216,(2.738,.576,2.449),BRONZE,GRÈS)
            prisme(o,q+Y*15.342-Z*.163,X,Z,1.011,2.572,TEINTES[i])
            dome(o,q+Y*16.286,1.977,4.033,r,8,False)
            drapeau(o,q-Z*1.23+Y*12.01,X,Z,1.331,6.311,ROUGE)
            insigne(o,q-Z*1.458+Y*10.492,X,.556)
            poterie(g,c,q-Z*1.698-Y*SEUIL,pi,r,1.593)
        chene(g,o,c,salle(-24.6 if s==-1 else 28.427,-1.882,-SEUIL),s,19.315+3.474*s,r,.833)
        massif(g,o,c,salle(9.636*s,-17.916,-SEUIL),0.,4.71,2.52,4,1.074,.527,1)
    # Le linteau ne descend pas dans l'arc. La face sous la
    # maçonnerie laisse aussi une garde au casque dans l'entrebâillement.
    b=salle(0.,-14.725,4.336)
    cintre(o,b,X,Z,3.96,2.671,.849,2.42,BAS,GRÈS,26)
    cintre(c,b,X,Z,3.96,2.671,.713,2.42,BAS,PLEIN,18)
    for lot in o,c:
        lot.bloc(b+Y*6.581,(8.03,7.448,1.563),PIERRE,BLOC)
        lot.bloc(salle(0.,0.,13.883),(32.147,1.081,32.184),BAS,BLOC)
    for s in [-1,1]:
        t=b+Z*s*1.063
        for h,r0,l,f,couleur_t,mat in [(0.,3.91,.197,.67,DIAPRE,ÉMAIL),(.196,4.129,.781,.563,CLAIR,GRÈS),
                                       (.744,4.873,.186,.866,DORURE,LAITON)]:
            cintre(o,t,X,Z,r0,2.672+h,l,f,couleur_t,mat,24,claveaux=l>.5,cle=.107)
        a=t+Y*5.61+Z*s*.141
        disque(o,a,Z,2.553,.413,COQUE,GRÈS,24)
        anneau(o,a+Z*s*.233,X,Y,2.429,.163,BRONZE,LAITON,38)
        rosace(o,a+Z*s*.291,-X*s,Y,2.161,VERT,CUIVRE,9)
        for j in range(9):
            b1=j*tau/9.
            t0=a+(X*cos(b1)+Y*sin(b1))*1.751+Z*s*.39
            gemme(o,t0,Z*s,.283,.516,TEINTES[j%3],6)
        g.eclairer(a+Z*s*1.912,"7daaff",9.564,4.916)
        q=salle(s*3.591,-16.313)
        for h in (1.14,2.89):
            anneau(o,q+Y*h,X,Z,.428,.071,DORURE,LAITON,13)
        o.fut(q-Y*1.291,q+Y*4.388,.44,.416,VERT,CUIVRE,13)
        c.fut(q-Y*1.32,q+Y*4.46,.44,.432,BAS,PLEIN,9)
        lanterne(o,q-Z*.425+Y*3.171,X,1.639)
        g.eclairer(q-Z*.694+Y*3.081,"ffc253",6.121,3.761,.073)
    # Couronne des bâtiments, avec la silhouette d'un fût dans le ciel.
    p=salle(0.,0.,14.418)
    for j in range(4):
        u=radial(j*.5*pi)
        v=u.cross(Y)
        creneau(o,c,p-v*15.729,u,31.72,r)
        o.bloc(p-v*15.789-Y*.441,(31.918,.539,.897),VERT,ÉMAIL,equerre(u))
        for k in range(9):
            q=p+u*(k-4)*3.306-v*16.243-Y*.534
            ramee(g,q,angle(u),r,6 if k%4 else 3,1.244,r.uniform(1.24,2.391),389)
        q=p+u*11.729+v*11.729
        w=2.919
        h=6.063
        o.fut(q-Y*.881,q+Y*h,w,w,PIERRE,BLOC,12)
        c.fut(q-Y*.26,q+Y*h,w,w,BAS,PLEIN,12)
        c.fut(q+Y*h,q+Y*(h+6.361),w,.21,BAS,PLEIN,12)
        for i in range(6):
            a=radial(i*pi/3.)
            jour(o,q+a*w+Y*2.886,a.cross(Y),.841,2.167)
        dome(o,q+Y*h,3.543,7.573,r,12,False)
    o.fut(p-Y*.127,p+Y*13.437,9.044,8.252,PIERRE,BLOC,16)
    c.fut(p-Y*.127,p+Y*13.437,9.044,8.252,BAS,PLEIN,16)
    c.fut(p+Y*13.416,p+Y*31.823,9.124,.421,BAS,PLEIN,16)
    for y,k in [(1.433,9.287),(3.441,9.147),(11.64,8.773),(12.861,9.135)]:
        disque(o,p+Y*y,Y,k,.397,CLAIR,GRÈS,16)
        disque(o,p+Y*(y-.363),Y,k-.126,.193,BRONZE,LAITON,16)
    for i in range(16):
        v=radial((i+.5)*tau/16)
        q=p+v*8.641
        jour(o,q+Y*5.51,v.cross(Y),1.743,4.728,i%2==1)
        if i%2==1: drapeau(o,q+v*.913+Y*4.741,v.cross(Y),-v,1.633,3.711,VIGNE)
    dome(o,p+Y*13.223,10.749,19.323,r)
    g.ajouter(cle,o,c)

def observatoire(g,r):
    cle="galerie_haute"
    o=g.lot(cle,"GalerieDesVannes")
    c=g.contact(cle,"EscalierDesVannes")
    largeur=3.462
    # Départ dans la cour à droite du seuil. Le premier palier précède
    # la saillie du contrefort. En haut, la chaîne du garde-corps s'interrompt.
    pts=[salle(18.367,z,h) for z,h in [(-23.81,-SEUIL),(-16.45,1.324),(-15.114,1.324),
                                     (-7.79,3.988),(-6.421,3.988),(1.963,ETAGE)]]
    trajet=gradins(o,c,pts,largeur,teinte=CLAIR,nez=DORURE,socle=BAS,bas=21.197)
    for s in (-1,1):
        balustrade(o,c,trajet,s*1.585,pierre=BAS,metal=VERT,main=BRONZE)
    for a,b in zip(pts,pts[1:]):
        n=ceil((b.z-a.z)/1.104)
        for k in range(n):
            t=a.lerp(b,(k+.5)/n)
            h=max(.086,t.y-SOL-.187)
            p=point(t.x+1.761,SOL-.073,t.z)
            o.bloc(p+Y*h*.5,(.296,h+.162,(b.z-a.z)/n-.017),r.choice(CAILLOUX),BLOC)
    for z in [-17.379,-9.41,-1.653]:
        arbre(g,c,salle(22.173,z,-SEUIL),r.random(),1.41,3,1.112)
        poterie(g,c,salle(20.978,z-1.10,-SEUIL),pi*.5,r,1.397)
    # Retour du porche et plate-forme de l'autre côté du mur.
    p=salle(17.032,4.117,ETAGE)
    pavage(o,c,p,6.273,4.373,PIERRE,ep=.537)
    o.bloc(p-Y*4.564+X*1.091,(3.891,8.316,4.273),BAS,BLOC)
    c.bloc(p-Y*4.564+X*1.091,(3.891,8.316,4.273),BAS,PLEIN)
    marches(g,o,c,p+X*3.011,Z,4.152,r)
    marches(g,o,c,p+Z*2.114,-X,6.067,r)
    a=salle(14.55,4.107,ETAGE)
    p=salle(11.964,-3.105,ETAGE)
    pavage(o,c,p,4.982,18.614,CHATAIGNE,ep=.637)
    marches(g,o,c,p-X*2.338,Z,18.573,r)
    for s in (-1,1):
        marches(g,o,c,p+Z*s*9.161,X,4.737,r)
        lanterne(o,a-X*.971+Z*1.564*s+Y*2.039,Z,1.221)
        b=a+X*.703+Z*s*1.783
        o.bloc(b+Y*1.93,(2.472,4.061,.292),CHATAIGNE,BOIS)
        for h in (.18,1.271,3.621):
            o.bloc(b+Y*h,(2.522,.137,.431),BRONZE,LAITON)
        c.bloc(b+Y*1.989,(2.412,3.931,.294),BAS,PLEIN)
    g.eclairer(a-X*.541+Y*2.127,"ffcc72",8.749,3.689)
    for i in range(70):
        b=p+Z*((i-34.5)*.264)
        o.bloc(b+Y*.006,(4.942,.048,.259),melange(CHENE,.937+.094*sin(i*1.622)),BOIS)
    for i in range(7):
        a=p+Z*2.714*(i-3)
        o.bloc(a-Y*.46,(5.117,.543,.279),FONCE,BOIS)
        o.poutre(a+X*2.316-Y*3.087,a-X*1.933-Y*.486,.372,CHATAIGNE,BOIS)
        o.bloc(a+X*2.161-Y*3.077,(.668,.58,.459),BRONZE,LAITON)
        ramee(g,a-X*2.513-Y*.206,pi*.5,r,7,1.079,1.315)
    for z in [-10.867,-8.812]:
        a=salle(13.13,z,ETAGE+.038)
        for y in (.075,1.026):
            o.bloc(a+Y*y,(1.42,.144,1.994),CHATAIGNE,BOIS)
        for s in (-1,1):
            o.bloc(a+Y*.553+Z*.914*s,(1.227,1.026,.111),CHENE,BOIS)
        c.bloc(a+Y*.51,(1.426,1.111,1.994),BAS,PLEIN)
        # Tubes des relevés des crues, laissés dans le pupitre.
        for j in range(9):
            t=a+Y*.327+Z*(j-4)*.173-X*r.uniform(.09,.336)
            o.fut(t-X*.596,t+X*.636,.077,.077,ECRU,GRÈS,10)
            disque(o,t-X*.594,X,.064,.036,r.choice([ROUGE,VERT,BRONZE]),ÉMAIL,9)
        prisme(o,a+Y*1.421-Z*.676,X,Z,.149,.603,VAGUE)
    g.ajouter(cle,o,c)


def vannes(sortie):
    g=Fabrique("Vannes004","rovia",sortie)
    r=g.r
    volant(g)
    volants=roues(g,r)
    interieur(g,r)
    enveloppe(g,r)
    observatoire(g,r)
    g.finir(tuple(salle(0.,-13.)),49.,roues=volants)
