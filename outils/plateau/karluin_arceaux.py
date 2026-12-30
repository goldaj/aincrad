"""Travées ruinées, cours d'artisans et servitudes des îlots de Karluin."""
from collections import Counter
from karluin_rue import *
from karluin_parcelles import plan_ville,Emprise
from karluin_ilots import motif,ZERO

GROS="portiques"
PRES="passements"
LIEGE="494960"
TERRE_CUITE="8e5c4c"
CALADES=("888289","88777a","666d82","838290","776977","8b7770")
LIMONS=("47724a","618453","a7a04b","789752","4a784f")


def corbeaux(o,p,u,ton,w=1.):
    v=u.cross(Y)
    for i in (-1,1):
        a=p+u*.318*w*i
        o.bloc(a+Y*.293*w,(.196*w,.649*w,.336*w),ton,GRÈS,equerre(u))
        o.bloc(a+Y*.503*w+v*.144*w,(.214*w,.27*w,.46*w),PÂLE,GRÈS,equerre(u))


def pilier(o,d,c,p,h,w,e,ton,r,masque=False):
    """Noyau continu sous les joints visibles. Plinthe et imposte saillantes."""
    bloc(o,c,p+Y*(h*.5-.116),(w,h+.232,e),ton,BLOC,coupe=.0)
    for j in range(5):
        d.bloc(p+Y*(j+.5)*.49,(w+.051,.474,e+.044),melange(ton,r.uniform(.79,1.31)),GRÈS)
    for y,k,ep,a in [(.197,1.32,.56,LIEGE),(.527,1.237,.137,PONCE),
                      (h-.445,1.06,.185,PONCE),(h-.207,1.312,.293,PIERRE)]:
        o.bloc(p+Y*y,(w*k,ep,e*k),a,GRÈS)
    if masque:
        a=p+Z*(e*.5+.043)+Y*3.037
        assise(d,a,(w*.765,w*.77,.139),LIEGE,GRÈS)
        disque(d,a+Z*.077,Z,w*.318,.087,BRONZE,GRAVURE,12)
        rosace(d,a+Z*.128,X,Y,w*.264,r.choice(TISSUS),ÉMAIL,8)


def portique(g,i):
    o=motif(g,GROS,"Arcade%02d"%i)
    c=g.contact(GROS,o.nom)
    d=motif(g,PRES,"Accroche%02d"%i)
    r=Random(63719+i*283)
    col=CALADES[i%len(CALADES)]
    tranche=melange(col,1.494)
    # Quatre familles, de deux retombées basses à une galerie de fenêtres.
    h=[4.27,5.63,8.225,6.732,4.994,5.72,7.53,5.472,4.61,8.2,3.911,4.71][i]
    w=1.08 if i%2 else 1.318
    e=1.336
    n=2 if i in (0,3,5,8,10) else 1
    largeur=15.4/n
    fleche=2.755 if n==2 else (4.063 if i!=6 else 5.388)
    sommet=h+fleche+1.462
    brise=i in (1,4,7,9,10,11)
    teinture=r.choice(TISSUS)
    for j in range(n+1):
        p=X*((j-n*.5)*largeur)
        hauteur=h
        if brise and ((i%3==1 and j==0) or (i%3!=1 and j==n)):
            hauteur=h*r.uniform(.313,.59)
        pilier(o,d,c,p,hauteur,w,e,col,r,i%4==0)
        if hauteur+1.<h:
            for k in range(3):
                q=p+X*(k-1)*.336+Y*hauteur
                moellon(d,q,.461,r.uniform(.157,.861),1.068,radial(k*.199),PIERRE,.093,k)
            couronne(d,p+Y*(hauteur+.042),.669,.102,MOUSSES[2],MOUSSE,9)
            gerbe(d,p+Y*(hauteur+.134),r,1.18,False,LIMONS)
            continue
        if (j+i)%2==0:
            s=r.choice([-1,1])
            q=p+Y*hauteur+Z*.868*s
            lierre(d,q,X,Z*s,r,min(4.827,h-.51),1.61,LIMONS,3)
        if i%3==2:
            flamme(d,p+Y*(h-.26)+Z*.927,X,Z,1.16,2.77,teinture,OR,.277)
        if i in (1,3,5,9) and j==1:
            lumiere_mur(d,p+Z*.703+Y*2.347,X,.943)
    for j in range(n):
        q=X*((j-(n-1)*.5)*largeur)
        cl=largeur-w
        if not brise or (n>1 and j==1):
            voute(o,None,q,X,cl,h,fleche,e,sommet,col,10,bande=.0)
            for s in (-1,1):
                t=q+Y*h+Z*.707*s
                cintre(d,t,X,Z,cl*.5-.024,fleche-.072,.431,.239,tranche,GRÈS,
                       n=13,claveaux=True,cle=.138)
            for s in (-1,1):
                o.bloc(q+X*(cl*.5+w*.25)*s+Y*((h+sommet)*.5),
                       (w*.52,sommet-h,e),col,BLOC)
            o.bloc(q+Y*sommet,(largeur,.262,1.862),tranche,GRÈS)
            if i in (0,5):
                merlons(o,None,q+Y*(sommet+.1),X,largeur,1.26,.789,col,4,r=r,pertes=.22,couvert=False)
            if i in (2,6):
                t=q+Y*(sommet+1.865)
                o.bloc(t,(largeur,3.43,e),col,BLOC)
                for k in range(5):
                    a=t+X*(k-2)*2.77
                    for s in (-1,1):
                        baie(o,a+Z*.68*s-Y*1.173,X*s,1.174,2.34,PONCE,r.choice(CHAUDS),LAMPE)
                o.bloc(t+Y*1.754,(largeur,.414,1.884),PIERRE,GRÈS)
                for a in range(5):
                    corbeaux(d,t+X*(a-2)*2.75+Z*.756-Y*2.501,X,PIERRE,1.233)
                merlons(o,None,t+Y*1.977,X,largeur,1.71,.989,col,7,r=r,pertes=.32,couvert=False)
            if i in (3,8):
                t=q+Y*h
                cable(d,t-X*cl*.5,t+X*cl*.5,.663,.031,BRONZE)
                lanterne(d,t-Y*.961,X,1.233,CHAUDS[i%5])
            if i in (3,6):
                frise(d,q+Y*(sommet-.47)+Z*.698,X,Z,largeur,.451,PONCE,teinture)
        else:
            debut,fin=(0.,r.uniform(.41,1.315)) if i%3==1 else (pi-r.uniform(.61,1.43),pi)
            cintre(o,q+Y*h,X,Z,cl*.5,fleche,.927,e,col,GRÈS,7,debut,fin,True)
            cintre(d,q+Y*h,X,Z,cl*.5+.377,fleche+.344,.236,e+.174,tranche,GRÈS,5,debut,fin)
            if i in (4,7,11):
                a=q+X*(1 if i%3==1 else -1)*(cl*.5+.48)+Y*h
                o.bloc(a+Y*1.152,(1.477,2.303,1.362),col,BLOC)
                o.bloc(a+Y*2.3,(1.816,.285,1.527),PIERRE,GRÈS)
                gerbe(d,a+Y*2.473,r,1.414,False)
    g.ajouter(GROS,o,c)
    g.ajouter(PRES,d)


def niches(g,i):
    o=motif(g,GROS,"Cour%02d"%i)
    c=g.contact(GROS,o.nom)
    d=motif(g,PRES,"Jardin%02d"%i)
    r=Random(149091+i*11)
    ton=r.choice(CALADES)
    col=r.choice(TISSUS)
    p=ZERO
    # Ancien entrepôt effondré, foyer réutilisé à l'ombre d'un toit bas.
    if i<4:
        l=9.91
        h=4.463 if i in (0,1) else 6.082
        bloc(o,c,p+Y*(h*.5-.3)-Z*2.087,(l,h+.6,6.037),ton,BLOC,coupe=.0)
        t=p+Z*.933
        o.bloc(t+Y*.26,(l+.381,.647,.419),LIEGE,GRÈS)
        for s in (-1,1):
            o.bloc(p+X*s*l*.5+Y*(h-.52)-Z*2.085,(.473,1.128,6.3),PIERRE,GRÈS)
            a=t+X*s*2.64+Y*1.263
            baie(o,a,X,1.86,2.218,PONCE,r.choice(CHAUDS),LAMPE)
            fermeture_basse(d,a+Z*.158,s,col)
        vantail(d,t+Z*.138,X,2.22,2.853,CHATAIGNE,OR,12,True)
        pale(o,t+Z*.052+Y*1.417,X,Y,2.393,2.946,COUPE,BOIS)
        for v in [-Z,X,-X]:
            u=Y.cross(v)
            a=p-Z*2.087+v*(3.021 if v==-Z else 4.961)
            for s in (-1,1):
                baie(o,a+Y*1.382+u*1.584*s,u,1.191,1.998,PONCE,r.choice(VERRES),VITRE)
        for y,w,e,t0 in [(h-.22,.448,.684,LIEGE),(h+.026,.19,1.092,PIERRE)]:
            o.bloc(p-Z*2.097+Y*y,(l+e,w,6.01+e),t0,GRÈS)
        if i==0:
            banne(o,t+Y*(h-.216),X,10.447,3.719,.938,col,15)
            for s in (-1,1):
                a=t+X*4.771*s+Z*3.667
                bloc(o,c,a+Y*1.686,(.212,3.543,.216),FONCE,BOIS,coupe=.0)
                for j in range(3):
                    q=a-X*s*1.391-Z*3.+X*j*.389
                    pot(d,q,.164,.361,r.choice(ARGILES))
            enseigne(d,t+Y*3.151+X*1.51,X,col,i)
        if i==1:
            for j in range(2):
                q=t+X*(2*j-1)*3.65+Z*2.18
                bloc(o,c,q+Y*.64,(2.196,1.533,2.394),FOYER,BOIS,coupe=.0)
                o.fut(q+Y*1.36,q+Y*2.878,1.785,.316,CALADES[j],ARDOISE,8)
                for k in range(3): d.bloc(q+Y*(.37+k*.32),(2.281,.073,2.434),CHENE,BOIS)
        if i==2:
            q=t+Y*h-Z*3.
            o.fut(q,q+Y*3.561,2.874,2.121,TERRE_CUITE,TUILE,10)
            couronne(o,q+Y*3.633,2.21,.377,QUARTZ_LOCAL,GRÈS,10)
            merlons(o,None,t+Y*h,X,l,1.062,.52,ton,6,r=r,pertes=.16,couvert=False)
        if i==3:
            for x in (-1.,1.):
                a=t+X*4.476*x+Z*3.38
                pilier(o,d,c,a,h,.771,.79,ton,r)
            voute(o,None,t+Z*3.38,X,8.36,h,2.,.98,h+3.095,ton,10,bande=.0)
            for j in (-1,1):
                o.poutre(t+X*j*4.47+Z*3.38+Y*h,t+X*j*4.47+Y*h,.199,CHENE,BOIS)
        lumiere_mur(d,t+X*1.42+Y*2.151,X,.894)
        lierre(d,t-X*3.86+Y*h+Z*.549,X,Z,r,3.25,2.114,LIMONS)
    elif i<8:
        # Cour brisée en L, ouverte côté rue. Des fragments de façades
        # structurent les vides sans ajouter des maisons aux quatre angles.
        h=2.21 if i==5 else 4.161
        for j in range(5):
            a=p+X*(j-2)*2.141-Z*4.34
            haut=h*[1.411,.921,1.093,.577,.41][j]
            mur(o,c,a,X,2.143,haut,1.211,ton,0,.411)
            assise(d,a+Y*haut,(2.141,.249,1.4),PONCE,GRÈS)
            if j in [0,2]:
                lierre(d,a+Y*haut+Z*.72,X,Z,r,r.uniform(.79,2.88),1.719,LIMONS,3)
            for k in range(3):
                q=a+Z*.619+X*(k-1)*.719+Y*.284
                moellon(d,q,.7,.562,.212,X,melange(ton,1.+k*.085),.036)
        for j in range(4):
            q=p-X*4.64+Z*(j-1)*2.144
            col_h=7.186 if j==0 else r.uniform(1.284,5.384)
            pilier(o,d,c,q,col_h,1.242,1.241,ton,r)
            if j in [1,2]: gerbe(d,q+Y*col_h,r,1.119)
        if i==4:
            for j in range(4):
                t=p+radial(j*1.57)*2.56
                o.fut(t,t+Y*1.127,.799,.71,ton,GRÈS,7)
                c.fut(t,t+Y*1.127,.781,.71,ton,PLEIN,7)
                pot(d,t+Y*1.146,.372,.577,ARGILES[j],True)
                gerbe(d,t+Y*1.698,r,1.214)
        if i==5:
            for j in range(8):
                t=p+radial(j*2.4)*r.uniform(.4,3.43)
                moellon(o,t+Y*.251,1.673,.741,.966,radial(j*2.431),ton,.127,j)
                c.bloc(t+Y*.251,(1.673,.741,.966),PIERRE,PLEIN,rotation(j*2.431))
        if i==6:
            q=p+X*.85
            bloc(o,c,q+Y*.493,(5.8,1.182,5.61),ton,BLOC)
            assise(o,q+Y*1.091,(6.143,.31,5.954),PIERRE)
            o.fut(q+Y*1.12,q+Y*9.161,1.883,.62,"675560",GRÈS,6)
            c.fut(q,q+Y*9.161,1.882,.62,PIERRE,PLEIN,6)
            o.fut(q+Y*9.161,q+Y*10.611,.62,.016,BRONZE,GRAVURE,6)
            for j in range(8):
                d.bloc(q+Y*.693+X*.65*(j-3.5)+Z*2.81,(.44,.449,.096),PONCE,GRÈS)
        if i==7:
            q=p+X*2.+Z*2.
            bloc(o,c,q+Y*.672,(3.18,1.445,2.346),ton,BLOC)
            o.bloc(q+Y*1.444,(3.42,.23,2.617),PONCE,GRÈS)
            for j in [-1,1]: gerbe(d,q+Y*1.58+X*.789*j,r,2.46,True,LIMONS)
    else:
        p-=Z*.639
        hauteur=8.24 if i==8 else (15.617 if i==9 else 4.37)
        for v in [Z,X,-Z,-X]:
            u=Y.cross(v)
            a=p+v*4.07
            q=a+u*4.07
            pilier(o,d,c,q,hauteur,1.38,1.38,ton,r)
            if i==9:
                for j in [4.689,9.424]:
                    voute(o,None,a,u,6.926,j-1.812,1.967,1.166,j+.973,ton,n=8,bande=.0)
            if i!=10:
                voute(o,None,a,u,6.926,hauteur-2.861,2.113,1.339,hauteur+.22,ton,n=9,bande=.0)
                o.bloc(a+Y*(hauteur+.192),(8.64,.301,1.715),PONCE,GRÈS,equerre(u))
                merlons(o,None,a+Y*(hauteur+.357),u,8.13,1.51,.762,ton,4,r=r,pertes=.189,couvert=False)
            else:
                o.poutre(q+Y*hauteur,q-u*8.14+Y*hauteur,.321,FONCE,BOIS)
                banne(d,a+Y*hauteur,u,8.099,-3.954,.441,col,9,False)
        if i==8:
            q=p+Y*hauteur
            o.bloc(q,(8.57,.356,8.57),ton,GRÈS)
            coupole(o,q,3.56,2.399,"5a8785",12,4,bois=None)
        if i==9:
            a=p+Y*5.143
            o.poutre(a-X*4.03,a+X*4.03,.22,FOYER,BOIS)
            lanterne(d,a-Y*.667,X,2.423)
        if i==10:
            for j in range(3):
                a=p+X*(j-1)*1.31
                caisse(o,a,(1.147,1.162,2.36),X,j==0)
            c.bloc(p+Y*.53,(3.738,1.168,2.363),PIERRE)
    g.ajouter(GROS,o,c)
    g.ajouter(PRES,d)


QUARTZ_LOCAL="bab094"


def fermeture_basse(o,p,s,col):
    for t in [-1,1]:
        a=p+X*t*1.057+Y*.839
        o.bloc(a,(.474,1.72,.128),col,BOIS)
        for y in [-.552,.552]:
            o.bloc(a+Y*y+Z*.08,(.438,.087,.079),BRONZE,FER)


def repartition(plan):
    sol=plan_ville(plan)
    r=Random(55033)
    ilots=[(297.8125+i*45.625,3387.8125+j*45.625) for i in range(16) for j in range(16)]
    r.shuffle(ilots)
    # Des séquences d'arcades prolongent les murs d'un îlot. Le rythme des
    # ruptures varie selon la direction et selon la rue, y compris au retour.
    for x,z in ilots:
        accord=r.randrange(9)
        for k in range(4):
            a=k*pi*.5
            m,n=cos(a),sin(a)
            if r.random()<.235: continue
            for b in (-1,1):
                if r.random()<.19: continue
                q=x+b*8.904*m-n*18.13
                t=z+b*8.904*n+m*18.13
                y=r.uniform(.756,1.129)
                i=r.choice([accord,r.randrange(12),r.randrange(12),11])
                test=Emprise(q,t,17.38,2.079,a,"arcade")
                if not sol.prendre(test,.08): continue
                yield "Arcade",i,q,t,a,1.,y,1.
    for x,z in ilots:
        for i in (-1,1):
            for j in (-1,1):
                a=x+8.906*i
                b=z+8.906*j
                if r.random()<.069: continue
                ty=r.choice((0,0,1,1,2,2,3,3,4,5,6,7,8,8,9,10))
                theta=(0. if j>0 else pi) if r.random()<.5 else (-pi*.5 if i>0 else pi*.5)
                for k in (1.,.844,.677):
                    u=theta+r.uniform(-.091,.091)
                    largeur=r.uniform(.928,1.129)*k
                    e=r.uniform(.928,1.152)*k
                    if not sol.prendre(Emprise(a,b,11.377*largeur,10.94*e,u,"cour"),.847): continue
                    yield "Cour",ty,a,b,u,largeur,r.uniform(.907,1.128),e
                    break


def construire(racine,nom):
    g=Fabrique(nom,"karluin",racine)
    for i in range(12): portique(g,i)
    for i in range(11): niches(g,i)
    valeurs=Counter()
    for nom_cle,i,x,z,a,l,h,e in repartition(lecture(racine).plan):
        p=point(x,19.,z)
        nom=nom_cle+"%02d"%i
        decor=("Accroche" if nom_cle=="Arcade" else "Jardin")+"%02d"%i
        g.pose(GROS,nom,p,a,(l,h,e),0 if nom_cle=="Cour" or i in (0,2,3,5,6,8) else 353)
        g.pose(PRES,decor,p,a,(l,h,e),143)
        valeurs[nom_cle]+=1
    print(valeurs)
    g.finir(ZERO,24.,appuis=[GROS])
