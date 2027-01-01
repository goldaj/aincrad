"""Des pentes du chenal jusqu'au jardin du fanal."""
from rovia_rivages import *
from voilure_blender import toile_tendue
from assise_vegetale import assise
from rovia_ripisylve import sol, saule
from rovia_fanalier import VERT_BLEU, LAPIS, CRAIE, COQUILLE, CHAMPAGNE, BRONZE

TEAL="246f7a"
BLEUS=["354a85","296682","166983","339792","79abad","407491"]
SCHISTE=["707877","908c80","7d8580","938973","848986"]
PIERRES=["cac4a5","a7a29a","caba9c","ddd3ba","968e83","938e85"]


def volet(o,p,u,v,e,ton):
    """Deux plis cousus, avec une résille de lattes le long du petit côté."""
    n=21
    def pan(i,j):
        a,b=i/n,j/6.
        h=sin(pi*a)
        q=p+e*(Y*a*3.786+u*(.96*a*a+h*b*1.873)+v*(h*.927*b*(1.-b)+.31*a*a))
        return q,.238*h*b
    for i in range(n):
        for j in range(6):
            pts=[pan(x,y) for x,y in [(i,j),(i+1,j),(i+1,j+1),(i,j+1)]]
            t=CHAMPAGNE if j in (0,5) else ton
            if (i+j*3)%11==0 and 1<=j<5: t=melange(ton,.912)
            # Les deux bords convergent en une pointe à chaque extrémité.
            if i==0: pts=pts[:3]
            elif i+1==n: pts=pts[:2]+pts[3:]
            o.face([q for q,w in pts],t,ÉTOFFE,vent=[w for q,w in pts])
        a,_=pan(i,0)
        b,_=pan(i+1,0)
        o.poutre(a,b,.055*e,BRONZE,LAITON)
        if i%7==3:
            disque(o,a,v,.086*e,.102*e,OR,LAITON,10)


def girouette(g,o,c,p,u,v,e,r,k):
    """Tubes de bronze de trois diamètres, palettes courbes et billes de verre."""
    h=e*5.237
    for a,b,w,W,ton,mat in [(-1.,.317,1.311,1.118,CRAIE,GRÈS),
        (.217,.58,1.157,1.147,VERT_BLEU,ÉMAIL),(.573,1.116,1.076,.64,COQUILLE,GRÈS),
        (1.114,1.162,.642,.661,OR,LAITON),(1.159,1.711,.61,.387,TEAL,CUIVRE),
        (1.618,5.816,.323,.127,BRONZE,LAITON)]:
        o.fut(p+Y*e*a,p+Y*e*b,e*w,e*W,ton,mat,12)
        c.fut(p+Y*e*a,p+Y*e*b,e*w,e*W,ton,PLEIN,12)
    a=p+Y*h
    for j in (0,1,2):
        t=a-Y*e*(j*.159)
        disque(o,t,Y,.388*e,.148*e,BLEUS[j+1],ÉMAIL,16)
    o.boule(a+Y*.601*e,(.31*e,.417*e,.31*e),LAPIS,ÉMAIL,15,9)
    b=a+Y*.858*e
    o.boule(b,(.143*e,.161*e,.143*e),OR,LAITON,11,8)
    volet(o,b,u,v,e,COQUILLE if k%2 else BLEUS[4])
    for s in (-1,1):
        m=a+u*(s*1.921*e)-Y*.336*e
        o.courbe([a-Y*e*.584,a+u*s*.771*e-Y*.136*e,m],
                 [.114*e,.097*e,.083*e],TEAL,CUIVRE,9,lisser=True)
        for i in range(4):
            q=m-u*s*e*(i*.38+.092)
            longueur=e*(1.013+.283*i+.114*s)
            o.poutre(q,q-Y*.52*e,.018,CORDAGE,BOIS)
            w=e*(.069+.016*i)
            f=q-Y*.472*e
            t=f-Y*longueur
            o.fut(f,t,w,w,BRONZE if i%2 else CHAMPAGNE,LAITON,12)
            disque(o,t,Y,w*1.083,.062*e,OR,LAITON,11)
            disque(o,t-Y*.034*e,Y,w*.821,.016*e,FER_NOIR,FER,11)
            co=t-Y*(.127+.047*i)*e
            o.poutre(t,co,.012,OR,LAITON)
            o.boule(co,(w,w*1.269,w),BLEUS[(k+i)%6],ÉMAIL,10,7)
        o.courbe([m,m-u*s*e*.457-Y*.153*e,a-Y*1.782*e],
                 [.056*e,.063*e,.088*e],TEAL,CUIVRE,8)
        m1=p+u*s*e*1.598
        for j in range(6):
            couleur(g,m1+v*(j-2.5)*.8,r.random()*tau,r,r.uniform(.79,1.381),r.choice([2,4,5]))
        poterie(g,c,m1+v*2.868,r.random()*tau,r,1.447,k%5)


def poignee(g,p,r,h=1.):
    for j in range(4):
        q=p+radial(r.random()*tau)*r.uniform(.13,.497)*h
        g.pose("prairies","Panicaut%d"%r.randrange(4),q,r.random()*tau,
               h*r.uniform(.713,1.216),61)
    if r.random()<.54:
        couleur(g,p-Y*.086,r.random()*tau,r,h*.831,r.choice((1,2,4,5)))


def rocaille(g,o,c,t,a,b,r,virage,pal=PIERRES,haut=.83):
    """Mur monté à sec, joint reculé, dalles de couronnement et poches fleuries."""
    v=b-a
    v.y=.0
    longueur=v.length
    v.normalize()
    u=Y.cross(v)
    n=max(4,round(longueur/1.351))
    pas=longueur/n
    def axe(d):
        return sol(t,a+v*d+u*(virage*sin(pi*d/longueur)))
    for i in range(n):
        p,q=axe(pas*i),axe(pas*(i+1))
        v0=q-p
        v0.y=.0
        w=v0.length
        v0.normalize()
        u0=Y.cross(v0)
        m=(p+q)*.5
        h=haut+sin(i*.241)*.119
        if abs(p.y-q.y)>2.264: continue
        c.bloc(m+Y*(h*.5-.361),(w+.021,h+.722,.759),CRAIE,PLEIN,equerre(v0))
        for j in range(3):
            dep=h*(j/3.)-.063
            t0=m+Y*dep
            if j==0:
                t0-=Y*.44
            o.bloc(t0,(w+r.uniform(.001,.117),(h/3.+.249)+(j==0)*.91,r.uniform(.516,.749)),
                   r.choice(pal),ROC,equerre(v0))
        o.bloc(m+Y*(h-.066),(w+.013,.167,.831),r.choice(pal),GRÈS,equerre(v0))
        if i%3==0:
            s=r.choice((-1.,1.))
            q=m+u0*.913*s
            f=sol(t,q)
            if f.y>1.3 and abs(f.y-m.y)<.631: poignee(g,f,r,r.uniform(.76,1.28))
        if i%4==0:
            for j in range(2):
                q=m+v0*(j-.5)*.636+Y*(h-.047)
                g.pose("prairies","Oxalis%d"%r.randrange(4),q,angle(u0),.946,69)
        if i%5==1:
            ramee(g,m+Y*(h-.113),angle(v0),r,r.choice([1,4,6,7]),.681,.58,136)

def saule_du_chemin(g,o,c,t,p,a,h,k):
    # Le modèle de 8,14 m a dix départs de racine. Leur coude extérieur
    # atteint 71,6 % de 2,833 m. Les extrémités descendent de 56 cm.
    cote=assise(t.hauteur,p.x,p.z,((1.41,.039),(2.034,.036),(2.43,-.113),(2.836,-.534)),h/8.14)
    if p.y-cote>.26*h:
        # Sur la cassure d'un versant, ne pas enterrer toute la fourche.
        # Faire sortir un tronc latéral dans la vraie direction de la pente.
        dh=t.hauteur
        aval=point(dh(p.x-1.,p.z)-dh(p.x+1.,p.z),.0,
                   dh(p.x,p.z-1.)-dh(p.x,p.z+1.))
        if aval.length<.05:aval=radial(a)
        pousse(g,o,p,aval.normalized(),Random(round(p.x*11.+p.z*61.)),h*.246,c)
        return
    q=point(p.x,min(cote,p.y-.403),p.z)
    saule(g,c,q,a,h,k)


def pied_du_talus(g,t,q,aval,r):
    """Les racines du saule doivent rencontrer la pente, même côté sentier."""
    bas=sol(t,q+aval*2.7)
    if q.y-bas.y<.34:return
    haut=q.y-bas.y
    v=Y.cross(aval)
    for k in range(3):
        a=q+aval*(2.92-abs(k-1)*.582)+v*(k-1)*1.885
        z=sol(t,a)
        pente=min(haut+1.23,max(.748,q.y-z.y))
        banquette(g,a-Y*(.231+abs(k-1)*.267),aval,2.81,pente+1.133,3.876,r,True)
        touffe(g,z,r,1.273,fleuri=k==1)


def porche_du_vent(g,o,c,b,r):
    """Ancienne porte au col. La lumière vient du virage aux saules."""
    p,v,u=b.au(185.)
    p=sol(b.t,p)
    axes=(u,Y,v)
    n=21
    largeur=4.618
    naissance=2.934
    arc=3.625
    fond=3.187
    sommet=naissance+arc+1.213
    for lot in o,c:
        cintre(lot,p+Y*naissance,u,v,largeur,arc,.631,fond,CRAIE,BLOC,n,claveaux=lot==o,cle=.21)
        for s in (-1,1):
            t=p+u*s*(largeur+4.177)
            lot.bloc(t+Y*(sommet*.5-.904),(8.344,sommet+1.808,fond-.283),SCHISTE[3],BLOC,axes)
        lot.bloc(p+Y*sommet,(25.893,.217,fond+.198),COQUILLE,GRÈS,axes)
    for s in (-1,1):
        a=p+v*s*(fond*.5-.147)
        e=u*s
        direction=v*s
        haut=a+Y*sommet
        for k in range(n):
            def bord(j):
                ang=(1.-j/n)*pi
                return a+e*(cos(ang)*(largeur+.617))+Y*(naissance+sin(ang)*(arc+.618))
            x0,x1=bord(k),bord(k+1)
            y0=x0+Y*(sommet+p.y-x0.y)
            y1=x1+Y*(sommet+p.y-x1.y)
            for lot in o,c:
                lot.face([x0,x1,y1,y0],melange(PIERRES[2],.9+.064*sin(2.4*k)),BLOC)
        o.bloc(haut+direction*.243,(22.976,.193,.318),CRAIE,GRÈS,axes)
        for j in (-1,1):
            t=a+e*j*(largeur+.413)
            o.bloc(t+Y*(naissance*.5-.32)+direction*.11,(.837,naissance+.79,.473),PIERRES[0],BLOC,axes)
            for h in (.936,naissance-.14):
                o.bloc(t+Y*h+direction*.173,(1.122,.224,.741),CRAIE,GRÈS,axes)
            q=t+e*j*2.613
            h=sol(b.t,q+direction*2.1).y
            for k in range(5):
                b0=q+Y*(sommet-1.446*k-.275)+direction*(.429+.226*k)
                if h>b0.y+.76:continue
                banquette(g,b0,direction,3.431,2.672,3.542,r,True)
            for k in range(4):
                z=haut+e*j*(4.166+k*1.467)+direction*.37
                ramee(g,z,angle(e),r,6+k%2,.721,1.121,174)
            for k in range(5):
                t=a+e*j*(largeur+.825+k*.56)+direction*r.uniform(.593,2.614)
                z=sol(b.t,t)
                poignee(g,z,r,r.uniform(.812,1.583))
        # Au fronton, un trou de corde gradué, suspendu sur la médiane.
        q=a+direction*.619+Y*(sommet-.397)
        disque(o,q,direction,.786,.229,BRONZE,LAITON,16)
        disque(o,q+direction*.146,direction,.616,.106,LAPIS,ÉMAIL,16)
        disque(o,q+direction*.206,direction,.189,.124,CHAMPAGNE,LAITON,12)
        for i in range(12):
            f=e*cos(i*tau/12.)+Y*sin(i*tau/12.)
            o.poutre(q+direction*.209+f*.328,q+direction*.209+f*.498,.052,CRAIE,GRÈS)
    a=p+Y*sommet
    for i in range(7):
        q=a+u*(i-3)*2.799
        for s in (-1,1):
            o.fut(q+v*s*1.273,q+v*s*1.273+Y*1.154,.09,.062,BRONZE,LAITON,7)
        if i%2==0:
            o.fut(q,q+Y*3.122,.079,.041,BRONZE,LAITON,8)
            volet(o,q+Y*1.745,u,v,.466,BLEUS[i%6])
    for s in (-1,1):
        q=a+v*1.273*s+Y*.973
        o.poutre(q-u*8.437,q+u*8.437,.121,BRONZE,LAITON)
        for j in range(7):
            q0=a+u*s*r.uniform(4.924,9.467)+v*r.uniform(-.951,1.224)
            touffe(g,q0,r,r.uniform(1.147,1.826),fleuri=j%2==1)
    # Lanterne en retrait dans l'intrados.
    for s in (-1,1):
        q=p+u*s*4.227+Y*2.614
        o.poutre(q,q+u*s*.733,.121,BRONZE,LAITON)
        o.fut(q-Y*.405,q,.169,.217,"ffbd7f",LAMPE,7)
        for d in (.0,.416):disque(o,q-Y*d,Y,.241,.077,BRONZE,LAITON,8)
        g.eclairer(q-Y*.236-u*s*.281,"ffc277",3.914,1.673,.164)


def abri_des_pentes(g,o,c,b,r):
    """Mur bas, assise et carte de vent gravée sous des tuiles vernissées."""
    p,v,u=b.au(396.,1.)
    p=sol(b.t,p)
    p+=u*4.886+Y*.627
    n=-u
    axes=(v,Y,n)
    for lot in (o,c):
        lot.bloc(p-Y*.922,(9.278,1.871,4.35),PIERRES[1],BLOC,axes)
        lot.bloc(p+Y*1.631-n*1.672,(9.278,3.421,.773),PIERRES[4],BLOC,axes)
        for j in range(4):
            q=p+n*(2.228+j*.324)-Y*(j*.137+.612)
            lot.bloc(q,(7.149,1.046,.34),CRAIE,GRÈS,axes)
    for s in (-1,1):
        q=p+v*s*4.066
        for lot in (o,c):
            lot.bloc(q+n*1.556+Y*1.673,(.287,3.262,.286),BRONZE,BOIS,axes)
            lot.bloc(q+n*1.556+Y*.396,(.507,.918,.514),CRAIE,GRÈS,axes)
            lot.bloc(q-v*s*1.536-n*.827+Y*.221,(2.93,.464,.743),PIERRES[0],BLOC,axes)
        o.poutre(q+n*1.552+Y*2.617,q+n*1.557+Y*3.271-v*s*.713,.129,BRONZE,BOIS)
        for k in range(11):
            a=p+Y*3.981+v*(k-5)*.883
            w=a+n*s*2.484-Y*.911
            o.poutre(a,w,.917,melange(TEAL,r.uniform(.914,1.114)),ARDOISE,.182)
            o.bloc(w,(.893,.265,.215),BRONZE,BOIS,axes)
        a=p+Y*3.981
        w=a+n*s*2.484-Y*.911
        c.face([a-v*4.911,a+v*4.911,w+v*4.911,w-v*4.911],BRONZE,PLEIN)
        o.fut(q+Y*3.826,q+Y*4.566,.124,.071,BRONZE,LAITON,8)
        o.boule(q+Y*4.606,(.167,.203,.167),CHAMPAGNE,LAITON,8)
        for i in range(4):
            a=q+v*s*(1.131+i*1.113)
            a=sol(b.t,a)
            poignee(g,a,r,1.377+.129*i)
            touffe(g,a,r,1.169,i*.61,True)
        ramee(g,q+Y*3.196+n*2.431,angle(v),r,1 if s==1 else 4,1.137,.839,167)
    a=p-n*1.21+Y*1.682
    for k,w in enumerate((1.242,1.176,.987,.788)):
        disque(o,a+n*(.057*k),n,w,.072,(BRONZE,CHAMPAGNE,LAPIS,VERT_BLEU)[k],ÉMAIL,32)
    for i in range(16):
        t=i*tau/16.
        e=v*cos(t)+Y*sin(t)
        f=v*sin(t)-Y*cos(t)
        h=.926 if i%2==0 else .645
        q=a+n*.232
        o.face([q+e*.083,q+e*.387+f*.084,q+e*h],COQUILLE,GRÈS)
        o.face([q+e*.083,q+e*.387-f*.084,q+e*h],CHAMPAGNE,LAITON)
    disque(o,a+n*.246,n,.155,.137,BRONZE,LAITON,12)
    for i in range(14):
        poignee(g,sol(b.t,p+v*r.uniform(-5.4,5.4)-n*r.uniform(2.42,3.84)),r,r.uniform(1.141,1.54))


def cerfs_volants(g,o,c,b,r):
    """Les rubans sont visibles à travers la clairière avant leurs dévidoirs."""
    for i,(d,s,haut,portee,e) in enumerate([(559.,-1,12.,7.,1.02),(581.,1,20.,21.,1.126),
                                          (602.,-1,17.,18.,1.376),(621.,-1,13.,8.,.816),
                                          (651.,1,17.,14.,1.192)]):
        p,v,u=b.au(d,s)
        a=sol(b.t,p+u*(4.513+.367*i))
        axes=equerre(v)
        for lot in (o,c):
            lot.bloc(a+Y*.326,(1.514,1.121,.818),PIERRES[2],BLOC,axes)
            lot.bloc(a+Y*.953,(1.731,.177,.956),CRAIE,GRÈS,axes)
            for k in (-1,1):
                q=a+v*.513*k+Y*1.336
                lot.bloc(q,(.137,.894,.133),BRONZE,BOIS,axes)
        t=a+Y*1.654
        disque(o,t,v,.128,1.698,BRONZE,BOIS,10)
        for k in (-1,1):disque(o,t+v*k*.391,v,.316,.079,LAPIS,ÉMAIL,16)
        for j in range(13):anneau(o,t+v*(j-6)*.053,Y,u,.212,.031,CHAMPAGNE,BOIS,12)
        for j in range(4):poignee(g,sol(b.t,a+v*(j-1.6)*.961+u*1.17),r,.994)
        z=t+Y*haut-X*portee+u*(.87+.306*i)
        ficelle=[t+Y*.214,t.lerp(z,.327)-Y*1.03,t.lerp(z,.627)-Y*.862,z]
        o.courbe(ficelle,.016,CHAMPAGNE,BOIS,6)
        # Quatre panneaux cousus sur le croisillon. La queue peut battre
        # librement alors que les coins de la toile restent liés aux baguettes.
        gauche=(Z+X*(.581+.326*sin(i*1.9))).normalized()
        axe=(Y-X*.461+Z*.116).normalized()
        fond=axe.cross(gauche)
        q=z-fond*.676
        nord,sud=q+axe*1.316*e,q-axe*2.087*e
        ouest,est=q-gauche*1.526*e,q+gauche*1.526*e
        for k,x in enumerate((nord,ouest,est,sud)):
            o.poutre(q,x,.039,BRONZE,BOIS)
            o.poutre(z,x,.017,CHAMPAGNE,BOIS)
        couleur_a=[LAPIS,"c44833",TEAL,"d0693c",BLEUS[3]][i]
        toile_tendue(o,nord,est,sud,ouest,couleur_a,COQUILLE,-fond*.417,.159,5,12,.017,1 if i%2 else 2)
        for s in (-1,1):
            t=sud+gauche*.184*s
            o.poutre(sud,t,.034,CHAMPAGNE,BOIS)
            for j in range(11):
                def frange(k,y):
                    f=k/11.
                    a=t-X*e*3.721*f-gauche*.443*f*s+Y*(.264*sin(7.*f)-1.177*f)
                    return a+gauche*(y-.5)*.212+Y*(.096*f*sin(13.*f+2.*y)),f*.398
                pts=[frange(k,y) for k,y in ((j,0),(j,1),(j+1,1),(j+1,0))]
                teinte=couleur_a if (j+s)%3!=0 else CHAMPAGNE
                o.face([x for x,w in pts],teinte,ÉTOFFE,vent=[w for x,w in pts])


def coteaux(g,o,c,b,debut,fin,numero):
    """Le sentier découvre les hauteurs par perches, puis par fenêtres d'arbres."""
    r=Random(527019+numero*397)
    for s,k,l,h in ([
        (1.,89.,21.,1.014),(-1.,124.,43.,.473),(1.,178.,49.,.914),
        (-1.,241.,27.,.723),(-1.,283.,31.,1.063)] if numero==0 else [
        (1.,339.,38.,.726),(-1.,411.,82.,.592),(1.,438.,53.,1.167),
        (1.,524.,43.,.761),(-1.,564.,56.,.729)] if numero==1 else [
        (-1.,639.,36.,.842),(1.,713.,41.,.928),(-1.,755.,28.,.781)]):
        p,v,u=b.au(k,s)
        a=p+u*r.uniform(4.571,6.828)
        q,t,d=b.au(k+l,s)
        rocaille(g,o,c,b.t,a,q+d*r.uniform(4.662,7.77),r,s*.552,SCHISTE if k<200 else PIERRES,h)
    # Larges masses à l'arrière. Les clairières et les vues obliques sur
    # l'anse alternent avec des arbres plus bas au bord du sentier.
    for s,d0,lc,essence in ([
        (1,127.,53.,2),(-1,152.,44.,1),(-1,255.,59.,3),(1,292.,21.,1)] if numero==0 else [
        (-1,381.,47.,3),(1,409.,53.,2),(-1,473.,27.,0),(1,542.,56.,3)] if numero==1 else [
        (1,634.,61.,1),(-1,731.,81.,1),(1,773.,22.,3)]):
        for j in range(13):
            p,v,u=b.au(d0+(j/12.-.5)*lc,s)
            t=p+u*r.uniform(8.844,42.921)+v*r.uniform(-3.13,3.8)
            q=sol(b.t,t)
            bas=sol(b.t,t-u*1.418)
            if q.y<3.73 or abs(q.y-bas.y)>2.17: continue
            pied_du_talus(g,b.t,q,-u,Random(round(t.x*37.+t.z*19.)))
            if j%3:
                saule_du_chemin(g,o,c,b.t,q,angle(v)+r.uniform(-1.214,1.836),r.uniform(8.136,19.86),essence)
            else: arbre(g,c,q-Y*.098,r.random()*tau,r.uniform(1.386,2.214),3)
            for i in range(3):
                z=sol(b.t,q+u*r.uniform(-4.213,4.114)+v*r.uniform(-5.116,5.131))
                if z.y>1.246: touffe(g,z,r,r.uniform(1.421,2.414),fleuri=i%2==1)
    for s in (-1,1):
        d=debut
        while d<fin:
            p,v,u=b.au(d,s)
            span=r.uniform(2.6,13.512)
            ecart=r.uniform(2.822,4.822)
            for j in range(round(span*1.19)):
                f=p+u*(ecart+r.uniform(-.661,.958))+v*(j*.918+r.random()*.32)
                q=sol(b.t,f)
                if q.y<1.447:continue
                if j%5==1: poignee(g,q,r,r.uniform(.81,1.285))
                else: touffe(g,q,r,r.uniform(.64,1.482),fleuri=j%2==0)
            d+=span+r.uniform(3.616,14.4)


def jardin(g,o,c,b,r):
    """La dernière courbe a un premier plan d'ombelles et trois voiles en fuite."""
    s0=b.longueur
    for i,(m,lat,e) in enumerate([(41.11,9.662,.897),(34.17,12.784,.812),
                                   (27.573,17.716,.739)]):
        q,v,u=b.au(s0-m)
        p=sol(b.t,q+u*lat)
        girouette(g,o,c,p,v,u,e,r,i)
    for s,dist,largeur,l,h,fl in [(1.,76.,7.831,57.,.736,-1.496),
                                  (1.,73.,15.842,51.,.673,-1.771),
                                  (-1.,53.,8.226,47.,.621,1.873)]:
        p,v,u=b.au(s0-dist,s)
        a=p+u*largeur
        q,t,n=b.au(s0-dist+l,s)
        z=q+n*(largeur+.519)
        rocaille(g,o,c,b.t,a,z,r,fl,PIERRES,h)
    for s in (-1.,1.):
        for k in range(9):
            p,v,u=b.au(s0-85.+k*8.112,s)
            for j in range(16):
                f=p+v*r.uniform(-3.614,3.284)+u*(3.74+1.743*cos(.681*k)+r.uniform(.13,2.73))
                q=sol(b.t,f)
                if j%7==0: poignee(g,q,r,r.uniform(.683,1.317))
                else: couleur(g,q-Y*.128,angle(u)+r.uniform(-1.22,1.247),r,r.uniform(.63,1.328),
                              r.choice([2,4,5]) if k%3 else r.choice([0,2,4]))
            for j in range(6):
                f=p+v*r.uniform(-6.,5.)+u*r.uniform(11.13,28.)
                q=sol(b.t,f)
                if q.y>3.312:
                    couleur(g,q-Y*.217,r.random()*tau,r,r.uniform(1.74,2.46),r.choice([1,4,5]))
            if k in ((1,4,6,8) if s>0 else (3,7)):
                q=sol(b.t,p+u*(17.61 if k!=6 else 31.726))
                if q.y>22.6:
                    saule(g,c,q-Y*.216,r.random()*tau,13.713 if k%2 else 17.124,3)
    # Tracer l'arrière de la haie jusqu'aux deux côtés du fût.
    for i in range(46):
        x=3730.+i*2.581
        z=743.+3.676*sin(i*.434)+4.108*cos(i*.718)
        a=sol(b.t,point(x,.0,z))
        if i%4==0:
            saule(g,c,a-Y*.621,r.random()*tau,r.uniform(6.743,11.816),1)
        elif i%3==0:
            arbre(g,c,a-Y*.137,r.random()*tau,r.uniform(1.197,2.316),3)
        for k in range(6):
            f=sol(b.t,a+Z*r.uniform(3.,16.)+X*r.uniform(-2.682,2.847))
            touffe(g,f,r,r.uniform(1.117,2.627),fleuri=k%2==0)


def eoliennes(sortie):
    g=Fabrique("Eoliennes004","rovia",sortie)
    b=Bief(Relief(sortie),17)
    for i,(a,z) in enumerate([(73.,310.),(310.,608.),(608.,b.longueur-86.)]):
        cle="coteaux_du_feu_%d"%i
        o=g.lot(cle,"DallesDesCoteaux%d"%i)
        c=g.contact(cle,"DallesDesCoteaux%d"%i)
        coteaux(g,o,c,b,a,z,i)
        (porche_du_vent,abri_des_pentes,cerfs_volants)[i](g,o,c,b,Random(41818+i))
        g.ajouter(cle,o,c)
    cle="jardin_des_vents"
    o=g.lot(cle,"LesTroisGirouettes")
    c=g.contact(cle,"Girouettes")
    jardin(g,o,c,b,Random(42851))
    g.ajouter(cle,o,c)
    g.finir((3741.,35.,772.),95.)
