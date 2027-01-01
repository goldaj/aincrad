"""Une exploitation noyée, visible derrière les deux berlines de Mananarena.

Le chemin haut en bois et la rive accessible font une seule boucle. Les
angles partagent les mêmes coupes entre le test d'appui, la lisse et les
planches. Les cristaux massifs sont taillés individuellement.
"""
from karluin_mine import poste,U,VUE,passerelle
from karluin_mecanique import *
from karluin_fosse import JOINTS,EAU,QUAI,GALERIE,BELVEDERE
from karluin_caveaux import rocaille

BANC=("2a3446","615162","526276","353847","745e6b","504e60","3b4454")
AGATE=("56baae","46b5ac","52d2b8","5183ac","76d9cb","40b2a1","4595a5")
MAUVE_BLEU=("8f70a5","6d76b0","68afe5","ac7bc8","a995d6")
MIEL=("e28763","daaf41","ac7b2c","ffe492")
EAUX="93fdde"
ORIGINE=102.
RAYON=28.2
ÉCART=3.12
BORD=74.


def p(x,y,d):
    return poste(x,y,-d)


def talus(s):
    return GALERIE+min(1.,max(.0,(s-31.)/38.))*(QUAI-GALERIE)


def gemme(o,t,axe,w,teinte,r,cotes=6):
    v=axe.normalized()
    u=v.cross(Z if abs(v.z)<.87 else X).normalized()
    n=v.cross(u)
    pos=t+axe*(.741+r.random()*.171)
    pointe=t+axe
    angle=r.random()*tau
    a,b=[],[]
    for i in range(cotes):
        h=angle+i*tau/cotes
        e=(u*cos(h)+n*sin(h))*w*r.uniform(.83,1.121)
        a.append(t+e)
        b.append(pos+e*.91+axe*r.uniform(-.041,.039))
    for k in range(cotes):
        lumiere=r.uniform(.714,1.23)
        t1=melange(teinte,lumiere)
        t2=melange(teinte,lumiere*1.126)
        sombre=melange(teinte,.279*lumiere)
        o.face([a[k-1],a[k],b[k],b[k-1]],t1,ÉMAIL,vent=[.08,.04,.793,.822],
               tons=[sombre,melange(teinte,.374*lumiere),t1,t2])
        o.face([b[k-1],b[k],pointe],t2,ÉMAIL,vent=[.786,.811,1.],
               tons=[t2,t1,melange(teinte,1.422)])
        if k%2!=1: continue
        j=r.uniform(.016,.143)
        a0=a[k].lerp(a[k-1],j)
        b0=b[k].lerp(b[k-1],j)
        e=((a[k-1]-t)+(a[k]-t)).normalized()*.006
        o.face([a0.lerp(b0,.152)+e,a0.lerp(b0,.91)+e,b[k].lerp(a[k],.17)+e],
               melange(teinte,1.31),ÉMAIL,vent=[.017,.65,.36])


def gerbe_minérale(m,t,r,tons=AGATE,e=1.,nb=15,direction=Y):
    u=direction.cross(Z if abs(direction.z)<.841 else X).normalized()
    v=direction.cross(u)
    for k in range(nb):
        a,b=r.uniform(-1.,1.),r.uniform(-1.,1.)
        w=(u*a+v*b)
        longueur=r.uniform(.331,1.467)*(1.36-.403*w.length)
        gemme(m,t+w*e*.646,(direction*longueur+w*.621)*e,
              e*r.uniform(.098,.297),r.choice(tons),r)


def boisage(g,o,d,c,m,r):
    """La voûte s'abaisse au milieu de la pente puis s'ouvre sur le lac."""
    passage=[30.,31.]+[31.+38.*j/27 for j in range(1,28)]+[70.5,72.,73.,BORD]
    precedent=None
    for i,s in enumerate(passage):
        t=p(.0,talus(s),s)
        w=ÉCART+(4.56-ÉCART)*max(0.,(44.-s)/14.)
        h=.84+3.68+.54*cos(s*.249)+(.9 if s<=31. else .0)
        if s==30.: h=5.68
        if s==BORD: h=5.21
        enveloppe=[]
        for j in range(13):
            a=pi*j/12.
            x=cos(a)*(w-.114*abs(sin(a)))
            z=(2.064+(h-2.064)*sin(a))*(1.+.037*sin(2.35*j+i*2.7))
            enveloppe.append(t+U*x+Y*z)
        enveloppe=[t+U*w-Y*.031,*enveloppe,t-U*w-Y*.031]
        if not i or s==BORD:
            # Couvrir les écoinçons derrière le dernier cadre du boisage.
            for j in range(1,len(enveloppe)-2):
                a,b=enveloppe[j:j+2]
                z=a+Y*(6.16+GALERIE-a.y if not i else QUAI+5.57-a.y)
                e=b+Y*(z.y-b.y)
                o.face([a,b,e,z],BANC[2],ROC)
        if precedent:
            q,demi,points=precedent
            face=[q+U*demi,t+U*w,t-U*w,q-U*demi]
            for objet in (o,c): objet.face(face,"80635b",ROC)
            for k in range(1,len(points)):
                a,b,e,f=points[k-1],points[k],enveloppe[k],enveloppe[k-1]
                for objet in (o,c):
                    objet.face([a,b,e,f],BANC[(i+k)%len(BANC)],ROC)
            for sign in (-1,1):
                a,b=[t+U*sign*(w-.018)+Y*y for y in (.16,2.121)]
                for k,pos in enumerate((a,b)):
                    o.boule(pos,(r.uniform(.46,.79),r.uniform(.79,1.32),.866),r.choice(BANC),ROC,6,3,.165)
                    if k==1:
                        for j in range(3):
                            x=pos+Y*(.95+.572*j)-U*sign*j*.45
                            d.boule(x,(1.02,.66,.934),r.choice(BANC),ROC,5,3,.181)
                if i%7==3:
                    gerbe_minérale(m,a-U*sign*.516,r,AGATE if sign>0 else MIEL,.793,10)
                    g.eclairer(a-U*sign*1.061+Y*.88,EAUX if sign>0 else "ffac62",4.87,1.593,.012)
                if i%4==0:
                    rocaille(d,r,a-U*sign*.441,1.049)
        precedent=t,w,enveloppe
    # Une banquette de 1,23 m de chaque côté de la voie.
    for sign in (-1,1):
        a=p(sign*3.48,GALERIE,27.1)
        b=p(sign*3.48,GALERIE,30.)
        rails(o,d,a,b)
        q=p(sign*1.22,talus(37.),37.)
        rails(o,d,b,q)
        rails(o,d,q,p(.0,talus(42.),42.))
    for a,b in [(42.,69.),(69.,74.)]:
        rails(o,d,p(0,talus(a),a),p(0,talus(b),b))
    for j in range(9):
        s=31.64+j*5.106
        t=p(0.,talus(s),s)
        w=ÉCART+1.44*max(.0,(44.-s)/14.)
        v=VUE
        h=3.466+cos(s*.414)*.298
        q=t+Y*h
        for sign in [-1,1]:
            x=t+U*sign*(w-.371)
            axe_bois(o,d,x,U,h,.299,CHOCOLAT)
            c.bloc(x+Y*h*.5,(.381,h,.401),PIERRE,PLEIN,equerre(U))
            o.poutre(x+Y*(h-1.153),x-U*sign*1.172+Y*h,.199,PEAU,BOIS)
            if j:
                a=x+Y*(h-.392)
                b=avant+U*sign*(largeur-.371)-Y*.392
                o.poutre(a,b,.161,PEAU,BOIS)
                cable(d,a-U*sign*.139,b-U*sign*.139,.261,.033,FER_NOIR,8)
            if j%2==int(sign>0):
                baladeuse(g,o,d,x-U*(sign*.395)+Y*2.376,U,1.14,"ffb65e" if j%3!=1 else "83ddcf",
                          h-2.376,7.36,2.573)
        o.poutre(q-U*w,q+U*w,.272,PEAU,BOIS,.343)
        avant,largeur=q,w


def lac(g,o,d,c,m,nappe,r):
    """Une seule ouverture de 6,24 m, en face du pilier de quartz."""
    t=p(0.,EAU,ORIGINE)
    h0=BORD-ORIGINE
    # Le premier et le dernier point sont les jambages de la bouche de roulage.
    a=atan2(ÉCART,-h0)
    rayon=hypot(ÉCART,h0)
    boucle=[]
    N=64
    for i in range(N+1):
        k=a+(tau-2*a)*(i/N)
        axe=U*sin(k)+VUE*cos(k)
        ar=rayon+(.73*cos(k*8.)+.597*sin(k*21.))*(1 if i not in (0,N) else 0)
        q=t+axe*ar
        fond=q-Y*3.72
        bord=q+Y*r.uniform(1.47,2.61)
        haut=t+axe*(ar+1.76)+Y*r.uniform(5.2,8.35)
        courbe=t+axe*(ar*.858)+Y*r.uniform(10.98,13.735)
        cle=t+axe*(ar*.496)+Y*r.uniform(15.82,17.989)
        if axe.dot(VUE)<-.374 and axe.dot(U)>-.773:
            # L'ancienne carrière a été entaillée pour recevoir les tables.
            courbe+=axe*2.965
            courbe.y=max(4.96,courbe.y)
            cle.y=max(6.32,cle.y)
        if i in (0,N):
            bord=q+Y*(QUAI-EAU)
            haut=q+Y*(QUAI-EAU+5.23)
        couronne=[fond,bord,haut,courbe,cle]
        if i:
            precedent=boucle[-1]
            for j in range(4):
                z,x=precedent[j:j+2]
                y,w=couronne[j+1],couronne[j]
                col=r.choice(BANC)
                for objet in (o,c):
                    objet.face([z,x,y],col,ROC)
                    objet.face([z,y,w],col,ROC)
            # La couronne supérieure recevra une voûte continue.
        if 1<i<N-1:
            for j in range(3):
                base=couronne[j].lerp(couronne[j+1],r.uniform(.33,.86))-axe*r.uniform(.269,1.741)
                if 15.6<(base-t).dot(U) and -(base-t).dot(VUE)>2.:
                    base+=axe*3.86
                if -(base-t).dot(VUE)>10.4 and abs((base-t).dot(U))<16.:
                    base-=VUE*max(.0,26.61+(base-t).dot(VUE))
                o.boule(base,(r.uniform(1.74,3.988),r.uniform(2.715,5.318),r.uniform(2.771,3.635)),
                         r.choice(BANC),ROC,6,4,.189)
            if i%3==1:
                b=q-axe*1.521-Y*.61
                o.boule(b-Y*.794,(2.928,1.197,2.806),BANC[3],ROC,7,3)
                gerbe_minérale(m,b,r,r.choice((AGATE,AGATE,MAUVE_BLEU)),r.uniform(1.58,3.516),20)
                if i%2==0:
                    g.eclairer(b-axe*1.535+Y*1.971,r.choice([EAUX,"87b5f2","ae92f6"]),8.31,4.713,.036)
            for j in range(3):
                p0=courbe.lerp(cle,r.random())
                h,w,col=r.uniform(1.532,7.41),r.uniform(.597,1.927),r.choice(BANC)
                if -(p0-t).dot(VUE)>9.7 and (p0-t).dot(U)>-12.6:
                    h=min(h,p0.y-5.03)
                if h>.232: o.fut(p0,p0-Y*h,w,.042,col,ROC,7)
        boucle.append(couronne)
    # La lèvre inférieure reste sous les lames. Fermer au-dessus du cintre.
    a,b=boucle[0],boucle[-1]
    for j in (0,2,3):
        q=[a[j],a[j+1],b[j+1],b[j]]
        for objet in (o,c): objet.face(q,r.choice(BANC),ROC)
    # Des blocs brisés masquent les piédroits et l'extrados du trou de mine.
    for sign in (-1,1):
        for j in range(6):
            q=p((3.984+r.uniform(.0,.549))*sign,QUAI+1.206*j,74.18)
            o.boule(q,(1.416,1.187,1.239),r.choice(BANC),ROC,5,3,.239)
    for i in range(9):
        o.boule(p(i-4,QUAI+5.604,74.53),(1.556,1.324,.943),r.choice(BANC),ROC,6,4,.117)
    plafond(o,d,t,[q[4] for q in boucle])
    # Fond un peu au-dessus de la fin des contreforts.
    disque(o,t-Y*3.51,Y,32.535,.615,"396060",ROC,48)
    disque(c,t-Y*3.51,Y,32.535,.615,PIERRE,PLEIN,48)
    pale(nappe,t,X,-Z,60.9,60.9,"a2e3bf",PLEIN)
    # Le lac prend la lumière réfléchie des quartz en contrebas.
    for j in range(190):
        angle=tau*j/190
        q=t+radial(angle)*r.uniform(2.,27.)
        q.y=EAU-r.uniform(1.47,3.55)
        o.boule(q,(r.uniform(.681,2.413),r.uniform(.66,2.215),r.uniform(1.124,2.216)),
                r.choice(["35635a","405873","525e60","408e86"]),ROC,5,3,.164)


def platelage(g,o,d,c,r):
    # La jetée reçoit la voie par l'arrière et deux bras latéraux.
    a,b=p(0,QUAI,74.),p(0,QUAI,88.5)
    passerelle(o,d,c,a,b,4.,regle=.356)
    rails(o,d,a,b)
    t=p(0.,QUAI,93.)
    bloc(o,c,t-Y*.158,(9.,.316,9.),CHOCOLAT,BOIS,U,0)
    for i in range(26):
        o.bloc(t-VUE*((i-12.5)*9./26.)-Y*.023,(9.,.107,.338),melange(PEAU,r.uniform(.81,1.27)),BOIS,equerre(U))
    rails(o,d,b,p(0,QUAI,95.26))
    for k in (-1,1):
        for x in (-1,1):
            q=t+U*4.25*k+VUE*4.254*x
            axe_bois(o,d,q-Y*6.23,U,7.228,.364,PEAU)
            frettage(o,q+Y*.88,U,.36,.176)
            d.fut(q+Y*.985,q+Y*1.194,.266,.21,FERRURE,FER,8)
            lanterne(d,q+Y*1.584,U,1.21,"ffcb81",FER_BRUNI)
            g.eclairer(q+Y*1.38,"ffb459",5.67,1.62)
            rambarde(d,c,q,t+U*4.254*k+VUE*1.498*x,1.31)
        q=t+U*4.254*k+VUE*4.254
        rambarde(d,c,q,t+U*1.929*k+VUE*4.254)
        for s in (76.46,81.79,86.55):
            q=p(k*1.871,QUAI,s)
            axe_bois(o,d,q-Y*6.031,U,6.43,.321,CHOCOLAT)
            if s!=81.79: continue
            o.poutre(q,q+Y*2.868,.186,PEAU,BOIS)
            o.poutre(q+Y*2.774,q+Y*2.774+U*.497*k,.118,CHOCOLAT,BOIS)
            baladeuse(g,o,d,q+Y*2.158+U*.353*k,U,1.31,"ffd283",.615,5.336,1.86)
    q=t-VUE*4.254
    rambarde(d,c,q-U*4.254,q+U*4.254,1.261)
    q=t-VUE*2.253
    bloc(o,c,q+Y*.267,(1.994,.557,.438),PEAU,BOIS,U,.042)
    for s in (-1.,1.):
        a,b=q-U*s*.716+Y*.669,q-U*s*.716+VUE*.437
        o.poutre(a,b,.173,FER_NOIR,FER)
        disque(d,a,VUE,.143,.186,BRONZE,LAITON,10)
    # Coupes aux bissectrices. Les deux pièces qui se rejoignent ont
    # exactement les mêmes extrémités, y compris au pied de la descente.
    centres=[p(*v) for v in JOINTS]
    axes=[(Y.cross(b-a)).normalized() for a,b in zip(centres,centres[1:])]
    directions=[axes[0]]+axes+[axes[-1]]
    demi=1.461
    cles=[(x+y)*demi/(1.+x.dot(y)) for x,y in zip(directions,directions[1:])]
    for i,(t,s) in enumerate(zip(centres,centres[1:])):
        ar,br=cles[i:i+2]
        n=ceil((s-t).length/.354)
        for k in range(n):
            haut=[]
            for j in (k,k+1):
                e=j/n
                x=t.lerp(s,e)
                w=ar.lerp(br,e)
                haut.extend([x-w,x+w] if j==k else [x+w,x-w])
            teinte=r.choice([PEAU,CHENE,"8b6857","774945","846555"])
            o.face(haut[::-1],teinte,BOIS)
            o.face([q-Y*.26 for q in haut],CHOCOLAT,BOIS)
            o.face([haut[0],haut[1],haut[1]-Y*.251,haut[0]-Y*.251],CHOCOLAT,BOIS)
            d.poutre(haut[0],haut[1],.017,CHOCOLAT,BOIS)
            for x in (0,1): clou(d,haut[x].lerp(haut[1-x],.091),Y,.034)
        c.face([t-ar,s-br,s+br,t+ar],PIERRE,PLEIN)
        for k in (-1,1):
            a,b=t+ar*k,s+br*k
            o.poutre(a-Y*.167,b-Y*.167,.236,CHOCOLAT,BOIS)
            o.poutre(a-Y*.554,b-Y*.554,.139,ACIER,FER)
            if i==3 and k==-1:
                # La sortie sur la passerelle du verrier regarde l'extérieur.
                rambarde(d,c,p(18.171,-6.76,108.18),b,1.36,BRONZE,.894)
            elif 8<=i<=10:
                # Aux endroits bas, un cordage suffit à garder l'eau visible.
                n=ceil((b-a).length/2.278)
                for j in range(n):
                    q=a.lerp(b,j/n)
                    z=a.lerp(b,(j+1)/n)
                    o.fut(q-Y*.461,q+Y*.779,.069,.061,PEAU,BOIS,8)
                    cable(d,q+Y*.637,z+Y*.637,.139,.034,CHANT,8)
                    c.face([q-Y*.06,q+Y*.73,z+Y*.73,z-Y*.06],PIERRE)
            else:
                rambarde(d,c,a,b,2.1,BRONZE,.894)
            for e in (.0,.516):
                q=a.lerp(b,e)
                w=q.y-(EAU-3.399)
                axe_bois(o,d,q-Y*w,U,w+.491,.231,CHOCOLAT)
                a1=q-Y*.147
                b1=a.lerp(b,e+.41)-Y*min(w*.76,2.004)
                o.poutre(a1,b1,.16,PEAU,BOIS)
            if i%2==int(k>0):
                lanterne(d,a+Y*1.347,U,1.223,"ffc573" if i%3 else EAUX)
                o.poutre(a+Y*.41,a+Y*1.036,.091,PEAU,BOIS)
                g.eclairer(a+Y*1.32,"ffbf78" if i%3 else EAUX,5.69,1.313)
        if i not in (2,4,8): continue
        v=axes[i]
        u=v.cross(Y)
        for k in (-1,1):
            q=t+ar*k
            o.poutre(q,q+Y*3.721,.211,PEAU,BOIS)
            o.poutre(q+Y*2.38,q+Y*3.481-v*k*.882,.149,CHOCOLAT,BOIS)
        o.poutre(t+Y*3.533+ar*1.3,t+Y*3.533-ar*1.3,.296,PEAU,BOIS)
        baladeuse(g,o,d,t+Y*2.955,v,1.214,"ffba67",.531,6.01,2.37)


def veine(g,o,d,c,m,r):
    t=p(.861,EAU,107.21)
    # Aiguilles jumelles. Le veiné change à la cassure, avant la pointe.
    for i in range(13):
        a=t+radial(i*.933)*r.uniform(2.27,5.41)
        o.boule(a-Y*1.142,(r.uniform(2.444,3.575),r.uniform(1.491,3.523),r.uniform(1.946,3.07)),
                 r.choice(BANC),ROC,6,4,.196)
        gerbe_minérale(m,a+Y*.495,r,AGATE if i%4 else MAUVE_BLEU,r.uniform(1.487,3.257),12)
    for i,(x,z,w,h,dx,dz) in enumerate([(2.81,1.72,1.96,15.683,1.25,2.33),(-1.,-1.11,1.658,12.41,-3.96,-.383),
                                        (1.11,-2.36,1.23,9.786,2.56,-1.61),(-1.032,2.71,1.147,10.881,-2.3,1.732),
                                        (-3.287,-.87,.88,7.23,-3.52,-2.16)]):
        a=t+U*x+VUE*z
        gemme(m,a-Y*.571,U*dx+VUE*dz+Y*h,w,AGATE[i],r,6)
        g.eclairer(a+Y*h*.43+VUE*3.576,EAUX,11.,4.581,.01)
    for j in range(11):
        u=radial(j*2.398)
        v=u.cross(Y)
        a=t+u*5.79-Y*.128
        gerbe_minérale(m,a,r,AGATE,1.371,11)
        g.eclairer(a+u*1.17+Y*.37,"65eec1",7.959,4.27,.011)
        for k in range(23):
            q=a+Y*r.uniform(.438,7.361)+u*r.uniform(-.135,1.65)+v*r.uniform(-2.44,2.31)
            w=r.uniform(.013,.031)
            d.boule(q,(w,w,w),"fff6bd" if k%4 else EAUX,LAMPE,4,2)
    # Une vis d'Archimède désaffectée et ses deux paliers sur la rive haute.
    q=p(22.84,EAU,105.759)
    b=q+Y*9.161-U*1.633
    axe=(b-q).normalized()
    u=VUE
    v=axe.cross(u)
    o.fut(q-Y*1.193,b+Y*.333,.388,.411,ACIER,FER,12)
    avant=q+u*1.085
    for j in range(1,151):
        a=tau*j/25.
        t=q.lerp(b,j/151.)
        e=u*cos(a)+v*sin(a)
        o.face([q.lerp(b,(j-1)/151.),avant,t+e*1.085,t],BRONZE,CUIVRE)
        d.poutre(avant,t+e*1.085,.057,OR,LAITON)
        avant=t+e*1.085
    for i in (-1,1):
        a=q+VUE*1.769*i
        axe_bois(o,d,a-Y*3.162,U,12.459,.348,CHOCOLAT)
        o.poutre(b,a+Y*9.084,.421,PEAU,BOIS)
        o.poutre(b,a+Y*6.731,.316,PIN,BOIS)
    roue(o,b+Y*.452,u,v,1.798,10,26)
    g.eclairer(q-U*2.2+Y*2.581,"ffac6a",9.83,3.713)
    gerbe_minérale(m,p(-18.873,EAU,105.614),r,MAUVE_BLEU,3.71,18)


def plafond(o,d,t,couronne):
    """Les dents s'organisent en bancs obliques. Aucun sommet en étoile
    au centre du volume, même depuis l'entrée dans la galerie de roulage."""
    r=Random(51351309)
    N=len(couronne)
    precedent=couronne
    for i,rayon in enumerate((12.18,10.43,8.29,6.32,4.59,2.973,1.094)):
        points=[]
        for j,q in enumerate(couronne):
            v=(q-t)-Y*(q.y-t.y)
            v.normalize()
            u=Y.cross(v)
            a=t+v*(rayon+r.uniform(-.524,.46))+u*min(.49,rayon*.049)*sin(j*3.1+i*.747)
            a+=Y*(18.31-.011*rayon**2+.288*sin(j*.47)+r.uniform(-.726,.981))
            points.append(a)
        for j,q in enumerate(points):
            ext=precedent[j]
            ton=r.choice(BANC)
            o.face([ext,precedent[j-1],q],ton,ROC)
            o.face([precedent[j-1],points[j-1],q],melange(ton,.85+r.random()*.427),ROC)
        if i in (0,1,2,4,5):
            for j in range(0,N,3+i):
                a=points[j]+Y*.31
                o.boule(a,(r.uniform(1.02,2.41),r.uniform(.88,1.74),r.uniform(1.23,1.974)),
                         r.choice(BANC),ROC,6,3,.188)
                if i>=4: continue
                for k in range(7):
                    q=a+radial(k*2.39)*r.uniform(.021,1.41)-Y*.581
                    h=r.uniform(1.179,3.985)
                    if (q-t).dot(VUE)<-8.6 and -9.61<(q-t).dot(U)<9.93:
                        h=min(h,max(.031,q.y-3.98))
                    a1=q-Y*h*.287
                    b=a1-Y*h*.71
                    w=r.uniform(.111,.453)
                    o.fut(q+Y*.074,a1,w*1.521,w,r.choice(BANC),ROC,6)
                    o.fut(a1,b,w,.021,r.choice(BANC),ROC,6)
        precedent=points
    q=t+Y*18.686
    for j in range(N): o.face([q,precedent[j],precedent[j-1]],BANC[2],ROC)
    # Les fissures, opaques à leur naissance, se terminent en gouttes très fines.
    for i in range(8):
        v=radial(.34+i*.827)
        a=t+v*(12.981+.84*sin(i*1.333))+Y*16.67
        for k in range(14):
            x=a+v.cross(Y)*r.uniform(-2.082,1.968)+v*r.uniform(-.611,1.182)-Y*r.uniform(.09,.56)
            h=r.uniform(1.131,4.133)
            degage=(x-t).dot(VUE)<-8.6 and -9.61<(x-t).dot(U)<9.93
            if degage: h=min(h,max(.031,x.y-3.98))
            o.fut(x,x-Y*h,r.uniform(.042,.269),.004,r.choice(BANC),ROC,5)
            if k%3==0:
                x-=Y*r.uniform(2.936,6.23)
                if not degage: d.boule(x,(.024,.033,.024),"70e2dc",LAMPE,5,3)


def verrier(g,o,d,c,m,r):
    """L'atelier suspendu repose au-dessus du sentier de la rive basse."""
    bas,angle,haut=BELVEDERE[0][1],BELVEDERE[3][1],BELVEDERE[6][1]
    z=115.79
    def coin(x0,x1,y,s0,s1):
        a,b=p(x0,y,s0),p(x1,y,s1)
        bloc(o,c,(a+b)*.5-Y*.162,(x1-x0,.324,s1-s0),PEAU,BOIS,U,0)
        n=ceil((s1-s0)/.29)
        for i in range(n):
            t=p(.5*(x0+x1),y-.014,s0+(i+.5)*(s1-s0)/n)
            o.bloc(t,(x1-x0,.067,(s1-s0)/n-.006),melange(CHENE,r.uniform(.79,1.26)),BOIS,equerre(U))
    def lisse(x,y,s,w,k):
        rambarde(d,c,p(x,y,s),p(w,y,k),1.77,CHANT,1.04)
    coin(18.14,20.56,bas,105.799,108.18)
    lisse(18.14,bas,105.799,20.56,105.799)
    lisse(20.56,bas,105.799,20.56,108.18)
    passerelle(o,d,c,p(*BELVEDERE[2]),p(*BELVEDERE[3]),2.34,regle=.312)
    coin(18.22,20.56,angle,114.64,116.94)
    lisse(20.56,angle,114.64,20.56,116.94)
    lisse(20.56,angle,116.94,18.22,116.94)
    passerelle(o,d,c,p(*BELVEDERE[5]),p(*BELVEDERE[6]),2.3,regle=.438)
    coin(6.361,9.38,haut,114.64,117.02)
    lisse(6.361,haut,114.64,9.37,114.64)
    lisse(6.361,haut,117.02,6.361,114.64)
    coin(-8.315,9.38,haut,117.02,122.672)
    lisse(-8.315,haut,117.02,6.361,117.02)
    lisse(-8.315,haut,122.672,-8.315,117.02)
    lisse(9.38,haut,122.672,-8.315,122.672)
    lisse(9.38,haut,116.95,9.38,122.672)
    # Trois appuis de palier et leurs jambes de force en biais.
    for x,s,h in [(20.49,105.866,bas),(20.49,116.909,angle),(6.387,114.741,haut)]:
        q=p(x,h,s)
        a=p(x,EAU-3.57,s)
        axe_bois(o,d,a,U,h-a.y+2.982,.293)
        o.poutre(q+Y*2.861,q+Y*2.861-U*.71,.131,PEAU,BOIS)
        baladeuse(g,o,d,q+Y*2.451-U*.562,U,1.13,"ffae61",.412,6.994,2.45)
    # La console du belvédère part de la roche et laisse libres les planches
    # de la boucle inférieure. Les suspentes s'ancrent dans la voûte.
    xs=(-8.173,-2.631,3.432,9.23)
    for x in xs:
        q=p(x,haut,116.991)
        b=p(x,haut,122.507)
        o.poutre(q-Y*.486,b-VUE*3.615-Y*.486,.476,CHOCOLAT,BOIS)
        o.poutre(q-Y*.627,b-VUE*3.615-Y*3.719,.374,PEAU,BOIS)
        for a in [q,b]:
            w=a+Y*5.122
            v=Y*4.454 if a!=q else Y*7.27
            axe_bois(o,d,a,U,4.961,.286,CHOCOLAT)
            o.poutre(a+Y*4.23,a+v,.123,ACIER,FER)
            disque(o,w,Y,.278,.163,ACIER,FER,10)
            cable(o,a+v,a-VUE*4.93+Y*3.272,.519,.074,FER_NOIR)
        if x<6.2:
            q+=Y*.173
            c.bloc(q+Y*2.24,(.35,4.48,.35),PIERRE,PLEIN,equerre(U))
            o.poutre(q+Y*3.11,q+Y*4.171-VUE*1.482,.231,PEAU,BOIS)
    for j,(x0,x1) in enumerate(zip(xs,xs[1:])):
        q=p((x0+x1)*.5,haut,117.021)
        w=x1-x0
        for t in (q-Y*.499,q+Y*4.561):
            o.poutre(t-U*w*.5,t+U*w*.5,.405,PEAU,BOIS)
        if j==2: continue
        cintre(d,q+Y*2.156,U,VUE,w*.485,2.166,.177,.227,PEAU,BOIS,14)
        frise(d,q+Y*4.626+VUE*.217,U,VUE,w,.369,OR,PETROLE)
        q+=Y*4.334
        for signe in (-1,1):
            t=q+U*signe*(w*.5-.266)
            o.poutre(t,t+VUE*.643,.144,BRONZE,LAITON)
            baladeuse(g,o,d,t+VUE*.548-Y*.762,U,1.354,"ffbe67",.763,5.871,1.896)
    # Tables de l'atelier des verriers et cadres translucides contre la roche.
    for i in range(7):
        a=p(-6.928+i*2.412,haut,122.361)
        bloc(o,c,a+Y*1.841,(2.43,3.842,.218),PIN,BOIS,U,0.)
        arcade_etabli(o,d,c,m,a,r,i)
    # Auvent de cuivre, effilé vers les deux bouts. Les lames restent
    # à distance de la rive pour préserver le reflet entre les piliers.
    for j in range(22):
        a=p(-7.93+j*.824,haut,116.56)
        b=a-VUE*6.817
        o.poutre(a+Y*4.737,b+Y*3.771,.174,PETROLE,CUIVRE,.844)
        d.poutre(a+Y*4.847,b+Y*3.881,.048,OR,LAITON)
    for i in range(6):
        t=p(-7.448+i*3.027,haut,119.204)
        a=t+Y*4.199
        disque(d,a,Y,.641,.059,PETROLE,CUIVRE,16)
        anneau(d,a-Y*.036,U,VUE,.601,.035,BRONZE,LAITON,20)
        for k in range(4):
            q=a+U*r.uniform(-.452,.49)-VUE*r.uniform(-.433,.443)
            d.fut(q+Y*.33,q-Y*.817,.014,.014,BRONZE,LAITON,6)
            gemme(m,q-Y*.77,-Y*r.uniform(.376,.701),.132,r.choice(MIEL if i%2 else AGATE),r)
        g.eclairer(t+Y*2.379,"ffcb81",5.967,1.096)


def losange(d,x):
    """Quatre pans coupés à onglet, sans plier un tube à angle droit."""
    avant=VUE*.011
    coins=(U,Y,-U,-Y)
    for a,b in zip(coins,coins[1:]+coins[:1]):
        p,q=x+a*.1865,x+b*.1865
        u,v=x+a*.1555,x+b*.1555
        d.face([p+avant,q+avant,v+avant,u+avant],EAUX,ÉMAIL)
        d.face([p-avant,u-avant,v-avant,q-avant],EAUX,ÉMAIL)
        d.face([p-avant,q-avant,q+avant,p+avant],EAUX,ÉMAIL)
        d.face([u-avant,u+avant,v+avant,v-avant],EAUX,ÉMAIL)


def essais(d,m,a,q,r,i):
    origine=q+Y*.947
    if i==3:
        # Loupe de contrôle montée sur le socle, deux pinces articulées,
        # plaquette de verre en cours de taille et facettes dans un cadre.
        assise(d,origine+Y*.048,(1.39,.097,.689),SOMBRE,FER,U,.061)
        t=origine+Y*.121
        disque(d,t,Y,.36,.078,BRONZE,LAITON,14)
        disque(d,t+Y*.052,Y,.309,.047,PETROLE,ÉMAIL,16)
        gemme(m,t+Y*.066,Y*.457+U*.112,.152,"43e9c9",r,8)
        for k in (-1,1):
            b=t+U*.511*k-VUE*.179
            disque(d,b+Y*.207,Y,.049,.517,BRONZE,LAITON,8)
            e=t+U*.324*k+Y*.659+VUE*.124
            d.poutre(b+Y*.44,e,.058,BRONZE,LAITON)
            disque(d,e,U,.087,.111,OR,LAITON,10)
            d.poutre(b+Y*.319,t+U*.222*k+Y*.274,.037,ACIER,FER)
        p0=t+Y*.659+VUE*.124
        n=Y*.863+VUE*.506
        anneau(d,p0,U,n,.308,.038,OR,LAITON,32)
        anneau(d,p0,U,n,.268,.009,JADE,ÉMAIL,32)
        anneau(d,p0,U,n,.246,.017,EAUX,LAMPE,11,.162,.917)
        lanterne(d,t-U*.844+Y*.328,U,.814,"ffb453")
        for j in range(3):
            b=origine+U*.861+VUE*(j-1)*.142+Y*.028
            d.poutre(b-U*.166,b+U*.117,.026,ACIER,FER)
            d.fut(b+U*.071,b+U*.243,.036,.047,CHENE,BOIS,7)
        z=a+VUE*.145+Y*2.39
        d.bloc(z,(1.827,1.614,.101),PETROLE,ÉMAIL,equerre(U))
        for k in (-1,1):
            d.bloc(z+U*.884*k,(.084,1.734,.153),OR,LAITON,equerre(U))
            d.bloc(z+Y*.794*k,(1.911,.071,.149),OR,LAITON,equerre(U))
        for k in range(3):
            x=z+U*.567*(k-1)+VUE*.071
            anneau(d,x,U,Y,.227,.012,CHANT,LAITON,10)
            if k==0: losange(d,x)
            else: anneau(d,x,U,Y,.171,.011,EAUX,ÉMAIL,4+k)
            for s in (-1,1):
                e=x+Y*.427*s
                anneau(d,e,U,Y,.129,.014,OR,LAITON,6+k)
                disque(d,e,VUE,.068,.017,CHANT,ÉMAIL,4+k)
    elif i in (0,5):
        # Côte à côte, les compartiments séparent les éclats par teinte.
        for j in range(2):
            for k in range(4):
                t=origine+U*(k-1.5)*.49+VUE*(j-.5)*.419
                d.bloc(t+Y*.032,(.464,.071,.392),SOMBRE,FER,equerre(U))
                for s in (-1,1):
                    d.bloc(t+U*.215*s+Y*.072,(.028,.138,.371),CHENE,BOIS,equerre(U))
                    d.bloc(t+VUE*.182*s+Y*.063,(.459,.124,.032),CHENE,BOIS,equerre(U))
                gerbe_minérale(m,t+Y*.071,r,[AGATE,MIEL,MAUVE_BLEU,AGATE][(j+k+i)%4],.151,7)
    else:
        t=origine+Y*.001
        caisse(d,t,(1.303,.363,.81),U,True,PEAU)
        for k in (-1,1):
            x=origine+U*k*.814+Y*.019
            disque(d,x,Y,.197,.068,BRONZE,LAITON,12)
            gerbe_minérale(m,x+Y*.038,r,MAUVE_BLEU,.251,7)
    if i==3: return
    for j in range(4):
        t=a+U*.444*(j-1.5)+VUE*.281+Y*1.707
        d.bloc(t,(.371,.108,.381),CHOCOLAT,BOIS,equerre(U))
        gemme(m,t+Y*.061,Y*r.uniform(.321,.691)+U*r.uniform(-.041,.121),.131,
              r.choice([*AGATE,*MIEL]),r)
        t+=Y*1.18
        anneau(d,t,U,Y,.164,.018,BRONZE,LAITON,10)
        d.fut(t,t+Y*.45,.129,.079,BRONZE,GRAVURE,9)


def arcade_etabli(o,d,c,m,a,r,i):
    q=a+VUE*.672
    bloc(o,c,q+Y*.853,(2.37,.151,1.114),CHENE,BOIS,U,.034)
    for k in (-1,1):
        t=q+U*k*1.021
        o.bloc(t+Y*.393,(.147,.788,.896),PEAU,BOIS,equerre(U))
        o.bloc(t+Y*2.374-VUE*.436,(.139,2.931,.132),CHOCOLAT,BOIS,equerre(U))
    c.bloc(q+Y*.452,(2.34,.903,1.068),PIERRE,PLEIN,equerre(U))
    if i in (0,2,3,5):
        essais(d,m,a,q,r,i)
        return
    for j in range(3):
        t=q+U*(j-1)*.612+Y*.953
        color=r.choice(["599d9f","84b6a7","e9a953","7a5388","9784bf"])
        if (j+i)%3:
            h=r.uniform(.226,.562)
            pot(d,t,r.uniform(.121,.219),h,color,True)
            disque(d,t+Y*h,Y,.067,.129,CHENE,BOIS,10)
        else:
            disque(d,t,Y,.261,.071,BRONZE,LAITON,12)
            gerbe_minérale(m,t+Y*.027,r,AGATE if j==1 else MAUVE_BLEU,.293,9)
    for k in range(2):
        t=q-VUE*.236+Y*(1.863+k*.694)
        o.bloc(t,(2.341,.077,.464),PEAU,BOIS,equerre(U))
        for j in range(6):
            a=t+Y*.041+U*(j-2.5)*.321
            pot(d,a,.133,r.uniform(.215,.464),r.choice(ARGILES))


def construire(racine,nom):
    g=Fabrique(nom,"karluin",racine)
    r=Random(513513)
    cle="filons"
    o,c=paire(g,cle,"PuitsDeQuartz")
    d=g.lot(cle,"ProcheReflets")
    m=g.lot(cle,"MineralFilons")
    nappe=g.lot(cle,"NappeFilons")
    boisage(g,o,d,c,m,r)
    lac(g,o,d,c,m,nappe,r)
    platelage(g,o,d,c,r)
    veine(g,o,d,c,m,r)
    verrier(g,o,d,c,m,r)
    g.ajouter(cle,o,d,m,nappe,c)
    g.finir(p(0.,GALERIE,88.),63.,enterrés=[cle])
