"""Le marché oriental de Karluin, de la grande rose au chemin du château.

Les quatre portiques sont réemployés par les marchands. Les toiles en
suspension et les tentes de cuir laissent libres les traversées de la V1.
Le tissage et le contenu des comptoirs viennent des ateliers de la place.
"""
from karluin_fete import *

PILES=(740.381,752.137,763.784,771.021,782.936,795.186,807.922)
FACADES=(3734.036,3746.846)
MÉTIERS=((7,3,8,2,6,9),(0,5,4,8,1,7))
TEINTES_HALLE=("665d6b","60617a","534e55","6f606a","4d4a54")
CALCITE="a39683"


def pile(g,o,d,c,p,u,h,j,s,r):
    v=u.cross(Y)
    col=TEINTES_HALLE[(j+s)%5]
    bloc(o,c,p+Y*(.5*h),(3.069,h,3.126),col,BLOC,X,.09)
    for y,a,e,ton in [(.246,4.189,.529,NUIT),(.613,3.933,.314,CALCITE),
            (.872,3.561,.227,col),(3.147,3.447,.263,CALCITE),(3.411,3.639,.189,NUIT),
            (h-1.493,3.651,.787,TEINTES_HALLE[j%5]),(h-.872,3.867,.337,CALCITE),
            (h-.45,4.237,.547,NUIT),(h-.064,4.446,.334,col)]:
        bloc(o,c,p+Y*y,(a,e,a),ton,GRÈS,X,.067)
    for w in [u,v,-u,-v]:
        t=Y.cross(w)
        a=p+w*1.541
        for n in range(3):
            b=a+t*(n-1)*1.018
            moellon(d,b+Y*1.969,1.016,1.93,.285,t,melange(col,.941+n*.087),.061,j+n)
            disque(d,b+w*.17+Y*1.863,w,.221,.103,BRONZE,LAITON,8)
        f=h-5.323
        for k in (-1,1):
            o.fut(a+t*k*1.187+Y*3.489,a+t*k*1.187+Y*(h-1.711),.312,.273,
                  CALCITE,GRÈS,9)
        t0=a+Y*3.742
        fenetre(o,t0,t,1.879,f-.369,CALCITE,SOIERIES[(j*2+s)%10],ÉMAIL,.106,9)
        for k in (-1,0,1):
            z=t0+w*.17+t*k*.41
            d.poutre(z,z+Y*(f-1.321),.049,BRONZE,LAITON)
        frise(d,a+Y*(h-.917)+w*.417,t,w,3.434,.277,BRONZE,NUIT)
    q=p+v*1.964
    if j%2==0:
        lierre(d,p+v*2.179+u*.881+Y*h,u,v,r,3.991,2.569,brins=5)
    b=q+Y*4.426
    d.poutre(b-v*.587,b+v*.913,.111,BRONZE,LAITON)
    d.poutre(b-v*.27-Y*.611,b+v*.543,.079,BRONZE,LAITON)
    dangler(g,d,b+v*.763-Y*.496,u,7.412,2.061,1.537,AMBRE[(s+j)%5])
    if (j+s)%4==0:
        garnir(g,q+v*.647,u,7+j%4,.856)
    else:
        for i in (-1,1):
            garnir(g,q+v*.691+u*i*1.429,u,11+(i+j+s)%4,.817)


def haut(g,o,d,c,j,r):
    h=(14.171,11.86,15.342,12.41,12.937,10.821,15.221)[j]
    x=PILES[j]
    a,b=[point(x,19.,z) for z in FACADES]
    for s,p in enumerate([a,b]): pile(g,o,d,c,p,X*(1-2*s),h,j,s,r)
    q=(a+b)*.5
    l=(b-a).length-3.137
    cintre(o,q+Y*(h-.211),Z,X,l*.5+.131,4.027,.861,2.38,CALCITE,GRÈS,17,claveaux=True,cle=.621)
    for s in (-1,1):
        v=X*s
        u=Y.cross(v)
        t=q+Y*(h-.211)+v*1.241
        cintre(d,t,u,v,l*.5+.371,4.239,.167,.177,BRONZE,LAITON,27)
        if j in [0,2,6]:
            t+=Y*4.183
            disque(o,t,v,1.327,.228,NUIT,BLOC,12)
            disque(d,t+v*.154,v,1.218,.174,BRONZE,LAITON,20)
            disque(d,t+v*.293,v,1.042,.174,SOIERIES[(j+3)%10],ÉMAIL,17)
            rosace(d,t+v*.401,u,Y,.823,SOIE_CLAIRE[j%5],ÉMAIL,8,OR)
    for s,p in enumerate([a,b]):
        q=p+Y*h
        e=3.271+1.79*sin(j*4.132+s)
        bloc(o,c,q+Y*e*.5,(2.865,e,3.126),r.choice(TEINTES_HALLE),BLOC,X,.149)
        assise(o,q+Y*e,(3.443,.372,3.616),CALCITE,GRÈS,X,.113)
        if (j+s)%3:
            coupole(o,q+Y*(e+.156),1.683,1.493,r.choice(SOIERIES),12,5,BRONZE,ÉMAIL)
        else:
            for k in range(4):
                t=radial(k*pi*.5)
                merlons(o,None,q+t.cross(Y)*1.472+Y*(e+.199),t,3.067,1.267,.463,CALCITE,nb=2,r=r,pertes=.3)
    if j in [0,3,6]:
        festif(g,o,d,a+Z*1.536+Y*7.318,b-Z*1.536+Y*7.318,j,r,11,1.098,1)
    if j!=3: return
    # Une grande pesée, au-dessus du croisement du plan.
    t=(a+b)*.5+Y*(h+2.617)
    for s in (-1,1):
        x=t+Z*s*3.17
        d.poutre(x-Y*.824,x+Y*.77,.283,CALCITE,GRÈS)
    o.poutre(t-Z*3.191-Y*.693,t+Z*3.191-Y*.693,.352,CALCITE,GRÈS,.883)
    chape=t-Y*2.186
    d.fut(chape,t-Y*.543,.134,.116,BRONZE,LAITON,9)
    disque(o,chape,X,.466,.542,BRONZE,LAITON,12)
    disque(d,chape-X*.279,X,.357,.095,AMBRE[1],FEU,9)
    for s in (-1,1):
        bout=chape+(Z*2.876+Y*.411)*s
        d.poutre(chape,bout,.124,BRONZE,LAITON,.152)
        d.boule(bout,(.261,.24,.221),OR,LAITON,9,5)
        q=bout-Y*2.674
        o.fut(q,q+Y*.524,.443,1.041,BRONZE,LAITON,20)
        disque(d,q+Y*.514,Y,.951,.067,"ffd996",FEU,20)
        for k in range(3): d.poutre(bout,q+radial(k*tau/3.)*1.014+Y*.52,.032,BRONZE,LAITON)
        g.eclairer(q+Y*.907,"ffc978",6.181,2.198,.013)


def velum(o,d,a,b,z0,z1,k,r):
    # Quatre anneaux permettent de désaxer le toit et de régler la flèche
    # sans changer le passage des étals, ni celui des rues perpendiculaires.
    deb=a+1.394
    fin=b-1.397
    teinte=SOIERIES[(k*7+6)%10]
    ivoire=SOIE_CLAIRE[(k*3+1)%5]
    n=2*round((fin-deb)*.684)+1
    m=16
    h1=6.77+.53*sin(3.533*k)
    h2=7.61-.37*cos(1.33*k)
    descente=1.167+.346*cos(4.693*k)
    def couleur(i):
        if i in (0,n-1): return CUIR_CLAIR
        return teinte if i%2 else ivoire
    def toile(t,v):
        h=h1*(1.-t)+h2*t-4.*v*(1.-v)*descente
        h+=sin(pi*v)*(-.318*sin(pi*t)-.066*cos(t*n*tau))
        return point(deb+t*(fin-deb),19.+h,z0+v*(z1-z0))
    for j in (0,1):
        a,b=toile(.0,j),toile(1.,j)
        d.poutre(a-X*.34,b+X*.34,.132,CHENE,BOIS)
        for t in (a,b): cordage(d,t,X,.791)
    for i in range(n):
        xx=i/n
        yy=(i+1)/n
        t=couleur(i)
        for j in range(m):
            v,w=j/m,(j+1)/m
            a,b,c,h=toile(xx,v),toile(xx,w),toile(yy,w),toile(yy,v)
            piece(o,a,b,c,h,melange(t,.912+.076*cos(i*13.39)),ÉTOFFE)
            if i in [0,n-1]:
                a,b=(a,b) if i==0 else (h,c)
                piece(o,a,b,b-Y*.291,a-Y*.291,CUIR_BRUN)
                d.poutre(a-Y*.276,b-Y*.276,.039,OR,LAITON)
        if i%3==0:
            pts=[toile((i+.5)/n,j/m)-Y*.051 for j in range(m+1)]
            d.courbe(pts,.021,SOIE_CLAIRE[k%5],BOIS,5)


def entre_piles(g,o,d,c,r,i):
    a,b=PILES[i:i+2]
    q=(a+b)*.5
    l=b-a
    if i in (0,1,4,5): velum(o,d,a,b,FACADES[0],FACADES[1],i,r)
    for s,z in enumerate(FACADES):
        u=X*(1-2*s)
        v=u.cross(Y)
        p=point(q,19.,z)
        if i in (0,2,4,5):
            h=[8.456,7.36,8.483,8.97,7.722,7.327][i]
            cintre(o,p+Y*h,X,Z,l*.5-1.321,min(3.1,l*.21),.708,2.44,
                   CALCITE,GRÈS,14,claveaux=True,cle=.517)
            lierre(d,p+v*1.287+Y*(h+l*.21)+u*(l*.181),u,v,r,2.733,1.9,brins=4)
        if i==3: continue
        k=MÉTIERS[s][i]
        t=p+v*.621
        e=min(1.,(l-4.817)/4.21)
        if i==2:
            garnir(g,t,u,7+s,.939)
            continue
        poser_etal(g,t,u,k,e)
        support=p-v*1.291
        largeur=l-4.412
        haut=4.347+.331*sin(3.103*i+s)
        banne(o,support+Y*haut,u,largeur,3.719,.922,SOIERIES[k],9,True,SOIE_CLAIRE[(k+s)%5])
        o.poutre(support-u*largeur*.585+Y*haut,support+u*largeur*.585+Y*haut,.175,CHENE,BOIS)
        for h in (-1,1):
            t0=support+u*h*(largeur*.5-.073)
            bloc(o,c,t0+Y*(haut*.5),(.177,haut+.417,.189),CHENE,BOIS,u,.031)
            cordage(d,t0+Y*(haut-.157),u,1.08)
            if (h+i+s)%2==0:
                baril(d,t0+v*1.832-u*h*.371,.944,.355,12,True)
            else:
                garnir(g,t0+v*1.861-u*h*.348,u,11+k%4,.877)
        t1=support+u*(largeur*.5-.073)+v*.057+Y*2.661
        enseigne(d,t1,u,SOIERIES[k],k%5)
        for j in (-1,1):
            a0=support+v*1.236+u*(largeur*.34*j)+Y*3.335
            o.poutre(a0+Y*.263,a0+Y*(haut-3.393),.053,FER_NOIR,FER)
            lanterne(d,a0,u,.947,AMBRE[(i+s+j)%5])
        if i in [0,5]:
            frise(d,t+Y*.621+v*.568,u,v,3.942,.188,OR,SOIERIES[k])


def sous_les_voutes(g,o,d,c,r):
    # La rue des teinturiers ouvre au nord. L'allée des tentes de cuir
    # borde le sud. Elles communiquent de part et d'autre des piliers.
    for j in range(len(PILES)):
        haut(g,o,d,c,j,r)
    for i in range(len(PILES)-1): entre_piles(g,o,d,c,r,i)
    # Les traversées à l'horizontale sont z=3730 et z=3775,63. Les trois
    # rues en retour x=731,25, 776,88 et 822,50 écartent les groupes.
    for k,(x,z) in enumerate([(714.,3746.121),(723.751,3746.927),(746.71,3755.901),
                      (759.311,3755.736),(786.132,3756.251),(800.407,3756.391),
                      (814.36,3756.15),(696.326,3719.76),(709.127,3719.76),
                      (720.957,3719.76),(742.133,3719.76),(756.991,3719.76),
                      (768.517,3719.76),(786.174,3719.76),(799.216,3719.76),
                      (813.013,3719.76)]):
        p=point(x,19.,z)
        u=-X if k<7 else X
        installer(g,p,u,(3*k+8)%10,1.083 if k%3 else .993,(k*7+6)%10,(k+4)%10)
        if k not in (0,2,4,7,10,13):
            q=p+u*5.262
            garnir(g,q,u,(k+2)%3,.923,True)
            garnir(g,q+u.cross(Y)*2.336,u,11+k%4,.841)
    for z,sgn in [(3711.871,1.),(3762.982,-1.)]:
        for i,x in enumerate([711.58,721.69,742.471,752.584,762.697,787.124,797.237,807.350]):
            if sgn>0 and i==7: continue
            k=[2,9,7,11,1,6,10,4][i]
            loger(g,point(x,19.,z),X*sgn,(k if sgn>0 else (k+4)%12),
                  1.0113,1.149 if (i%2) else .985,.873)
    for i,(x,z) in enumerate([(699.57,3748.217),(738.317,3754.111),(768.346,3755.805),
             (795.337,3725.084),(814.922,3749.182),(702.333,3724.641),(750.179,3719.427)]):
        planter(g,i%6,point(x,19.,z),i*.627,1.033+(i%3)*.116,(i+2)%5)
    for i in range(13):
        x=738.4+i*5.722
        for s in (-1,1):
            # Les liserés du marché changent de motif devant chaque comptoir.
            q=point(x,19.012,3740.1+s*2.943)
            o.bloc(q-Y*.09,(5.714,.191,.657),NUIT,GRÈS)
            for k in (-1,1):
                d.bloc(q+Z*k*.307+Y*.008,(5.71,.023,.047),CALCITE,GRÈS)
            for k in range(10):
                a=q+X*(k-4.5)*.57+Y*.012
                d.face([a+X*.192,a+Z*.168,a-X*.192,a-Z*.168],SOIE_CLAIRE[(k+i)%5] if k%2 else SOIERIES[i%10],ÉMAIL)


def construire(racine,nom):
    g=Fabrique(nom,"karluin",racine)
    cle="portiques_toiles"
    o,c=paire(g,cle,"MarcheDesToiles")
    d=g.lot(cle,"ProcheMarcheDesToiles")
    sous_les_voutes(g,o,d,c,Random(550507))
    g.ajouter(cle,o,d,c)
    g.finir(point(770.,21.,3740.),78.,appuis=[TENTES,MARCHANDISES,MURS_CENTRE,BORDURES])
