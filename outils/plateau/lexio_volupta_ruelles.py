"""Petites échoppes en retour de palier et pavements du croisement du haut."""
# ruff: noqa: F403,F405
from lexio_volupta_ouvrage import *
from lexio_volupta_maisons import dalles,arbre


def échoppe(g,k):
    lot=Lot(g,OBJETS,"VolRetour"+str(k),True)
    o,d,r=lot.o,lot.d,lot.r
    col=TENTURES[k]
    lot.bloc(Y*1.418-Z*.731,(6.714,5.75,2.218),NACRE if k%2 else CREME)
    o.bloc(Y*3.942-Z*.762,(7.166,.265,2.756),col,ÉMAIL)
    o.bloc(Y*4.227-Z*.758,(7.321,.295,2.84),SEL,GRÈS)
    dalles(lot,Y*3.482+Z*.437,X,6.693,col)
    for s in (-1,1):
        p=X*s*3.051
        lot.fut(p+Z*1.738-Y*1.166,4.487,.161)
        o.poutre(p+Y*3.039+Z*1.936,p+Y*3.438,.152,MIEL)
        o.bloc(p+Y*1.63+Z*.487,(.393,3.988,.271),SEL,GRÈS)
        lot.lampe(p+Z*1.418+Y*2.636,X,.651)
    banne(o,Y*3.657+Z*.331,X,7.089,1.821,.596,col,11,True,SEL)
    o.bloc(Y*1.669+Z*.423,(5.611,2.746,.109),FERRE,BOIS)
    lot.bloc(Y*.134+Z*1.052,(5.292,1.606,.813),CHÂTAIGNE,BOIS)
    o.bloc(Y*.948+Z*1.071,(5.732,.143,.943),MIEL,BOIS)
    for i in range(-4,5):
        d.bloc(X*i*.547+Y*.453+Z*1.466,(.513,.647,.062),col,BOIS)
        chevron(d,X*i*.547+Y*.453+Z*1.509,X,Y,.187,.246,CREME)
    for j in range(3):
        q=Y*(.992+j*.718)+Z*(1.053 if not j else .713)
        if j:
            o.bloc(q,(5.273,.106,.614),MIEL,BOIS)
        for i in range(-3,4):
            t=q+X*.734*i+Y*.056
            if (i+j+k)%3:
                pot(o,t,.236,.496 if i%2 else .424,(LAGON,SEL,CORAIL,SAFRAN)[(i+j+k)%4],False,7)
                if j==0 and i%2:
                    gerbe(d,t+Y*.488,r,.686,True,TERRASSES,6)
            else:
                for m in range(3):
                    disque(d,t+Y*(.056+m*.113),Y,.247,.097,TENTURES[(k+m+i+j)%8],ÉMAIL,8)
    treillis(o,d,P(0.,4.426,.478),X,6.842,.713,col,10)
    if k%2:
        for i in range(-2,3):
            t=P(i*1.241,4.402,-.334)
            pot(o,t,.483,.604,TUF,False,8)
            touffe(d,t+Y*.606,r,1.267,ROSE)
    else:
        o.bloc(P(.844,4.896,-.709),(2.667,1.118,2.221),SEL,CHAUX)
        o.boule(P(.844,5.438,-.709),(1.224,1.056,1.127),col,ÉMAIL,11,6)
    lot.ajouter()


def retours(g,sol):
    for k in range(4):
        échoppe(g,k)
    reserves=list(emprises(ROOT))
    # Rectangle local, avec demi-largeur et demi-profondeur, des objets déjà implantés.
    occupe=[]
    for cle,banque in g.instances.items():
        if cle not in BANQUES:
            continue
        for classe in banque.values():
            for n,positions in classe.items():
                if n.startswith(("VolParterre","VolEnseigne")):
                    continue
                for poses in positions.values():
                    for i in range(0,len(poses),7):
                        x,_,z,a,l,_,e=poses[i:i+7]
                        dx,dz=(10.,10.) if n.startswith("VolMaison") else (2.76,2.1)
                        occupe.append((x,z,dx*l,dz*e))
    r=Random(71224)
    def poser_libre(x,z,a,k):
        if not libre(reserves,x,z,4.124):
            return False
        dx,dz=(2.28,3.721) if a else (3.721,2.28)
        if any(abs(x-i)<l+dx+.416 and abs(z-j)<e+dz+.416 for i,j,l,e in occupe):
            return False
        q=P(x,sol.hauteur(x,z),z)
        poser(g,OBJETS,"VolRetour"+str(k%4),q,a,proche=67)
        occupe.append((x,z,dx,dz))
        return True
    for x in (521.29,608.71,565.):
        for k,(a,_,b,_) in enumerate(PLACES):
            for s in (-1,1):
                q=x+s*(9.245 if x==565. else 7.61)
                if k<3 and x==565. and s>0:
                    continue
                for j in (0,1):
                    if j and x!=521.29 and r.random()<.691:
                        continue
                    v=a+(b-a)*(.247 if not j else .733)
                    if b-a<20.:
                        if j:
                            continue
                        v=a+6.172
                    for dec in (0.,-2.161,2.218):
                        if poser_libre(q,v+dec,s*pi*.5,k+2*j+(s>0)):
                            break
    for x in range(296,701,13):
        if 517<x<613:
            continue
        for z in (3446.69,3508.77):
            if r.random()<.7:
                poser_libre(float(x),z,0.,r.randrange(4))


def parvis(g,sol):
    lot=Lot(g,"volupta_parvis","VoluptaParvis")
    o,d,r=lot.o,lot.d,lot.r
    p=P(565.,17.018,3480.)
    # Un axe de calcaire dans le prolongement des rues, à fleur du dallage.
    for j in range(4):
        u=(X,Z,-X,-Z)[j]
        v=Y.cross(u)
        for i in range(28):
            q=p+u*(8.656+i*2.438)
            for k in range(-2,3):
                t=q+v*1.866*k
                pale(o,t,u,v,2.411,1.839,r.choice(("e6cfb2","ead5ba","e6d4bb","dfcab0")),GRÈS)
                if abs(k)==2:
                    s=1 if k>0 else -1
                    pale(o,t+v*s*.669+Y*.016,u,v,2.429,.278,INDIGO if i%2 else LAGON,ÉMAIL)
                    chevron(d,t+v*s*.665+Y*.024,u,v,.288,.149,NACRE)
            if i%3==0:
                chevron(o,q+Y*.024,u,v,.419,.519,LAGON)
                chevron(d,q+Y*.035,u,v,.178,.391,NACRE)
    for i in range(64):
        a,b=radial(tau*i/64),radial(tau*(i+1)/64)
        for e,f,ton in ((.687,2.386,SEL),(2.408,6.422,CREME),(6.446,6.79,LAGON),(6.814,7.357,SEL)):
            pts=[p+a*e,p+a*f,p+b*f,p+b*e]
            o.face(pts if a.cross(b).y>0 else pts[::-1],melange(ton,r.uniform(.928,1.062)),GRÈS)
        if i%4==0:
            chevron(o,p+a*4.481+Y*.017,a,Y.cross(a),1.826,.453,INDIGO if i%8 else OR)
    disque(o,p,Y,.672,.032,INDIGO,ÉMAIL,32)
    for x,z in ((538.,3471.),(551.8,3472.),(577.,3467.),(597.,3461.),
                (550.,3495.),(596.,3491.),(579.,3504.)):
        q=P(x,17.,z)
        lot.bloc(q+Y*.256,(3.643,.517,.681),TUF,GRÈS)
        for k in range(-1,2):
            o.bloc(q+Y*.561+Z*k*.241,(3.822,.089,.222),MIEL,BOIS)
        poterie(lot,q+X*2.364,1.044,LAGON)
    for j,(x,z) in enumerate(((622.,3488.),(643.,3491.),(667.,3460.),(481.,3466.),
                             (505.,3492.),(492.,3468.))):
        arbre(g,P(x,sol.hauteur(x,z),z),j%2,1.066+.215*(j%3),j*1.218)
    lot.ajouter()
