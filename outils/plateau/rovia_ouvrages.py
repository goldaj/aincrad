"""Objets des trois salles de la place, conçus à hauteur d'œil.

Les pièces conservent leurs propres axes depuis le plan. Les ustensiles
déjà présents dans l'atelier des logis sont fabriqués une fois puis posés
sur le niveau utile, dans la même passe que les autres modèles du village.
"""
from rovia_voiles import *
from rovia_souffleurs import meuble
from rovia_bureau import plume,livre_ouvert
from rovia_place import banc
from voilure_blender import toile_tendue
from bati_formes import Facade
from fournil import pain_rond,tresse
from vaisselle import tasse,verseuse,gobelet
from mobilier_interieur import bouquet

PROVISIONS="service_des_pilotes"
ROUILLE="a2482d"
CENDRE="564945"
LIE="8c3533"
SUC="e5ae60"
FROIDE="52899a"
OCEAN="235868"
SUIE="39262c"
TOILETTE=("ac3732","be462e","a43733","bf5339","b83c35","ae3d2c")


def natte(o,q,u,w,l,ton):
    """Natte double à points liés, bordage en corde et brins de trame apparents."""
    v=u.cross(Y)
    axes=equerre(u)
    t=q+Y*.006
    o.bloc(t,(w,.012,l),ton,ÉTOFFE,axes)
    for s in (-1,1):
        for j in range(3):
            a=t+Y*.017+v*s*(l*.5-.061-j*.044)
            disque(o,a,u,.018,w,CREME if j%2 else MELEZE,BOIS,6)
            a=t+Y*.017+u*s*(w*.5-.038-j*.043)
            disque(o,a,v,.019,l,CORDAGE if j!=1 else SEL,BOIS,6)
        n=max(1,int(w/.11))
        for i in range(n):
            a=q+Y*.019+u*((i+.5)*w/n-w*.5)+v*(l*.5-.026)*s
            for k in (-1,1):
                o.courbe([a+u*.026*k,a+v*.056*s+Y*.015,a+u*.033*k+v*.131*s],
                         [.011,.014,.006],SEL if i%2 else CORDAGE,BOIS,5)
    # Motif entrelacé à double passage. D'une alternance à l'autre,
    # les brins se croisent avec un écart supérieur à leur section.
    for j in (-1,1):
        for s in (-1,1):
            points=[]
            for i in range(137):
                a=tau*i/136.
                p=t+u*(w*.43)*cos(a)+v*(l*.37)*sin(a)
                normale=(u*cos(a)+v*sin(a)).normalized()
                points.append(p+normale*(j*.018+s*.074*sin(8*a))+Y*(.046+s*.019*cos(8*a)))
            o.courbe(points,.017,CREME if s==1 else SUC,BOIS,6,lisser=True)
    for i in range(8):
        a=u*cos(i*tau/8)+v*sin(i*tau/8)
        m=t+Y*.013
        for s in (-1,1):
            o.face([m,m+a*(.571 if i%2 else .884),m+a*.164+a.cross(Y)*s*.152],
                   SEL if s>0 else SUC,ÉTOFFE)


def reserves(g):
    g.banques.add(PROVISIONS)
    for k in range(8):
        m=Facade("Vivres%d_0"%k,"Office")
        if k<3:
            pain_rond(m,(.168,.181,.143)[k],k,("bc652d","cb762d","9c5126")[k])
        elif k==3:tresse(m,.612,"c9732e")
        elif k==4:tasse(m,.0,.0,.0,True)
        elif k==5:verseuse(m)
        elif k==6:gobelet(m,.0,.0)
        elif k==7:
            bouquet(m,.0,.0,.0,.468,petales=("ffe2a5","de7844","fff2c8"))
            for k0 in range(7):
                a=radial(k0*2.4)
                m.courbe([Y*.36,Y*.547+a*.037,Y*(.751+k0%4*.071)+a*.157],.009,"4b652f",BOIS,5)
        g.ajouter(PROVISIONS,m)


def servir(g,q,a,k,e=1.):
    g.pose(PROVISIONS,"Vivres%d_0"%k,q,a,e,72)


def fuseau(o,p,n,t,r,ton):
    """Bobine ferrée dont les fils s'enroulent jusqu'au col."""
    u=(Y if abs(n.y)<.94 else X).cross(n).normalized()
    v=n.cross(u)
    for s in (-1,1):
        a=p+n*s*t*.5
        disque(o,a,n,r*1.163,.031,MELEZE,BOIS,14)
        disque(o,a+n*s*.019,n,r*.371,.038,OR,LAITON,10)
        disque(o,a+n*s*.042,n,r*.186,.014,NOIX,BOIS,9)
    disque(o,p,n,r,t-.008,ton,ÉTOFFE,16)
    for j in range(4):
        a=p+n*(.25*j-.377)*t
        anneau(o,a,u,v,r*.998,.006,melange(ton,1.161),BOIS,14)


def treuil(o,p,u,e):
    v=u.cross(Y)
    for s in (-1,1):
        a=p+v*s*.112*e
        o.boule(a,(.153*e,.248*e,.071*e),BRUN,BOIS,10,6)
        disque(o,p+v*s*.174*e,v,.054*e,.064*e,OR,LAITON,9)
    disque(o,p,v,.153*e,.168*e,FER_NOIR,FER,15)
    anneau(o,p+Y*.279*e,u,Y,.071*e,.026*e,FER_NOIR,FER,12)


def patron(o,p,u,v):
    """Un triangle en cours de montage avec ses laizes, revers et œils d'écoute."""
    def toile(x,t):return p+u*x+v*(-2.949+t*(.011+(x+5.)*.521))+Y*.011
    for i in range(13):
        x=-5.+.792*i
        a,b=toile(x,0.),toile(x+.792,0.)
        d,c=toile(x,1.),toile(x+.792,1.)
        ton=TOILETTE[i%6] if i<9 else "eee2c2"
        if i not in (0,12):
            o.face([a,d,c,b],ton,ÉTOFFE,uv=[(0,0),(0,1),(1,1),(1,0)])
            o.poutre(a,d,.024,melange(ton,.739),ÉTOFFE,.007)
            if i>=6:
                pas=ceil((d-a).length/.078)
                for j in range(pas):
                    q=a.lerp(d,j/pas)+Y*.011+u*.026
                    o.poutre(q,q+v*.046+u*.011,.009,CREME,BOIS)
        for t in (0.,1.):
            e=toile(x,t)+Y*.007
            o.poutre(e,toile(x+.79,t)+Y*.007,.017,CREME,BOIS,.008)
    for i in range(14):
        a=toile(-5.+i*.792,.0)+Y*.001
        o.poutre(a,a-v*(.166 if i%2 else .348),.021,CREME,BOIS,.009)
    for t in (.0,1.):
        q=toile(4.361,t)+Y*.022+v*(.356 if t==.0 else -.438)
        disque(o,q,Y,.237,.013,ROUILLE,ÉTOFFE,22)
        anneau(o,q+Y*.014,u,v,.151,.018,CREME,BOIS,15)
        disque(o,q+Y*.018,Y,.094,.018,NOIX,BOIS,14)
        anneau(o,q+Y*.032,u,v,.079,.023,OR,LAITON,16)
    # Deux extrémités non cousues, en attente de la dernière ralingue.
    for i in (0,12):
        t=toile(-5.+i*.792,.0)
        a=t+Y*.018
        b=toile(-5.+i*.792,1.)
        if i:
            mid=a.lerp(b,.504)
            disque(o,mid+Y*.112,v,.132,(a-b).length*.96,SEL,ÉTOFFE,18)
            for s in (-1.,1.):
                q=mid+v*(a-b).length*.473*s+Y*.112
                disque(o,q,v,.059,.118,NOIX,BOIS,12)
        else:
            for j in range(3):
                q=t+u*(.21*j+.113)+v*.321
                disque(o,q+Y*.012,v,.031,.218,CREME,GRÈS,7)


def banc_de_couture(o,c,q,u):
    v=u.cross(Y)
    axes=(u,Y,v)
    plateau=meuble(o,c,q,u,2.284,.571,.493,MELEZE,tablette=False)
    t=plateau-u*.738+v*.178
    o.bloc(t+Y*.074,(.751,.149,.174),NOIX,BOIS,axes)
    for j in range(5):
        a=t+u*(j-2)*.139+Y*.149
        disque(o,a,Y,.048,.009,SUIE,BOIS,9)
        if j==3:continue
        n=Y+u*.109*(j-2)
        o.fut(a,a+n*.312,.027,.013,ETAIN,FER,7)
        o.fut(a+n*.214,a+n*(.37+(j%3)*.035),.055,.046,BRUN,BOIS,9)
        disque(o,a+n*.222,Y,.046,.026,OR,LAITON,10)
    a=plateau+u*.759
    for s in (-1.,1.):
        anneau(o,a+u*.174+v*.086*s+Y*.019,u,v,.069,.014,OR,LAITON,16)
        o.poutre(a+u*.113+v*.068*s+Y*.021,a-u*.258-v*.058*s+Y*.018,.027,ETAIN,FER,.011)
    disque(o,a+Y*.032,Y,.022,.021,OR,LAITON,9)
    # Poche de cuir à la face arrière, courroie et grosses aiguilles.
    a=plateau-v*.348-u*.631-Y*.121
    o.taille_douce(a,(.586,.327,.224),BRUN,BOIS,axes,coupe=.053)
    o.bloc(a+Y*.071,(.602,.128,.267),ROUILLE,BOIS,axes)
    for j in (-1.,1.):disque(o,a+u*.201*j+Y*.065-v*.141,v,.026,.016,OR,LAITON,8)
    fuseau(o,plateau+u*.339+Y*.138,Y,.209,.098,CARMIN)

def voilerie(g,o,c,p,u,v,w,l,r):
    patron(o,p,u,v)
    axes=(u,Y,v)
    banc_de_couture(o,c,p+u*1.151+v*2.557,-u)
    banc_de_couture(o,c,p+u*6.865+v*.152,v)
    for s in (-1,1):
        # Longues tables sous les fenêtres, l'une avec des bobines, l'autre
        # avec les moules en bois qui donnent le rond de la chute.
        a=p+u*s*5.351-v*4.711
        top=meuble(o,c,a,u,5.726,.977,.874,BRUN)
        if s<0:
            livre_ouvert(o,top+u*1.221,u,r,.934)
            plume(o,top+u*1.907,u,.832)
            for i in range(7):
                fuseau(o,top+u*(i-4.1)*.477+Y*.213,Y,.365,.171,TENTURES[i])
        else:
            for i in range(4):
                o.courbe([top+u*(j-4)*.459+v*(.116+.141*sin(j*pi/8.))+
                          Y*(.048+i*.091) for j in range(9)],.048,MELEZE,BOIS,8)
            for j in (-1,1):
                a=top+u*j*2.241
                disque(o,a+Y*.041,Y,.39,.069,CREME,BOIS,24)
                for k in range(6):anneau(o,a+Y*(.109+.052*k),u,v,.296+k*.007,.03,CORDAGE,BOIS,21)
        # Barres des étoffes à la verticale des tables. Les anneaux ont
        # leur émerillon, les palans s'arrêtent à chaque extrémité.
        q=p+u*4.147*s-v*3.342+Y*3.537
        o.fut(q-u*3.04,q+u*3.04,.066,.066,BRUN,BOIS,11)
        for k in (-1,1):
            t=q+u*k*2.821
            o.poutre(t+Y*.178,t+Y*.963-v*.311,.061,NOIX,BOIS)
            treuil(o,t+Y*.16,u,.683)
            anneau(o,t,v,Y,.135,.041,OR,LAITON,13)
        for j in range(2):
            a=q+u*((j-.5)*2.381-1.11)-Y*.136
            b=a+u*2.227
            h=.932+(j+1)*(.273 if s<0 else .397)
            toile_tendue(o,a,b,b-Y*h+v*.212,a-Y*(h+.164)+v*.254,
                          CARMIN if (j==0)==(s>0) else OCEAN,SEL,v*.341,.043,5,9,.012,1+j)
            for k in range(5):anneau(o,q+u*((j-.5)*2.381+(k-2)*.526),Y,v,.127,.019,OR,LAITON,12)
    # Piquets du magasin de toile, rouleaux debout sur la face ouest.
    for i in range(3):
        q=p-u*(w*.5-.963)+v*(i-1)*3.208
        for lot in o,c:lot.bloc(q+Y*.136,(1.039,.266,2.964),NOIX,BOIS,axes)
        c.bloc(q+Y*1.283,(.835,2.377,2.683),NOIX,PLEIN,axes)
        for j in range(5):
            t=q+v*(j-2)*.55+Y*.27
            h=r.uniform(1.547,2.593)
            o.fut(t,t+Y*h,.227,.221,TENTURES[(j+i*3)%8],ÉTOFFE,17)
            disque(o,t+Y*h,Y,.166,.021,CREME,ÉTOFFE)
            disque(o,t+Y*h,Y,.084,.144,MELEZE,BOIS)
            disque(o,t+Y*(h+.074),Y,.051,.011,SUIE,BOIS)
            for n in (1,3):anneau(o,t+Y*h*n*.25,u,v,.226,.018,CORDAGE,BOIS,18)
    a=p+u*(w*.5-.849)
    for j in range(5):
        q=a+v*(j-2)*1.871
        organe(o,c,q,-v,r,j)
    # Trois fanaux bas au-dessus de l'aire de coupe d'une seule portée.
    for j in (-1,0,1):
        q=p+Y*3.554+u*j*3.516-v*.62
        o.fut(q,q+Y*.914,.032,.032,NOIX,FER,7)
        fanal(o,q,u,CARMIN)


def organe(o,c,q,u,r,k):
    """Petit râtelier à bouts, les cordes retombent devant le montant."""
    v=u.cross(Y)
    axes=equerre(u)
    c.bloc(q+Y*1.147,(1.811,2.294,.714),NOIX,PLEIN,axes)
    for j in (-1,1):
        t=q+u*j*.788
        o.bloc(t+Y*1.221,(.092,2.442,.14),BRUN,BOIS,axes)
        o.bloc(t+Y*.066,(.117,.133,.73),MELEZE,BOIS,axes)
    for j in range(2):
        t=q+Y*(1.027+j*1.107)
        o.bloc(t,(1.82,.122,.106),MELEZE,BOIS,axes)
        for b in (-1,0,1):
            a=t+u*b*.527
            disque(o,a+v*.17,v,.044,.46,BRUN,BOIS,9)
            for n in range(4):
                t0=a+v*(.111+n*.047)
                ray=.151+r.random()*.031
                ton=(CORDAGE,SEL,"ab7547")[int((k+b+j)%3)]
                o.courbe([t0+u*ray*sin(i*pi/9)+Y*(.071-(1.-cos(i*pi/9))*.368)
                          for i in range(19)],.024,ton,BOIS,6,lisser=True)



def gueule(g,o,c,p,u):
    """Sole chaude et voûte dégagée. Les deux conduits montent au même boisseau."""
    v=u.cross(Y)
    axes=(u,Y,v)
    briques=("a75037","883c2b","ba6b42","954836","b26145")
    # Les deux évidements sous la sole sont les réserves de bûches.
    for i in (-1,0,1):
        a=p+u*1.371*i
        o.bloc(a+Y*.453,(.318,.943,2.638),BRUN,BLOC,axes)
        for j in range(4):
            o.bloc(a+Y*(.109+.232*j)+v*1.347,(.361,.224,.343),TUF,GRÈS,axes)
    for i in (-1,1):
        for j in range(3):
            for k in range(5-j):
                a=p+u*(i*.687+(k-2+j*.5)*.213)+Y*(.101+j*.19)+v*.869
                a+=v*.088*cos(j+i*2+k)
                disque(o,a,v,.106,1.162,CENDRE,TRONC,10)
                disque(o,a+v*.583,v,.088,.015,MELEZE,BOIS,10)
                anneau(o,a+v*.594,u,Y,.058,.004,SUC,BOIS,11)
    for lot in (o,c):lot.bloc(p+Y*.987+v*.192,(3.451,.217,3.519),SABLE,GRÈS,axes)
    c.bloc(p+Y*.469,(3.142,.938,2.782),TUF,PLEIN,axes)
    c.bloc(p+Y*1.753,(3.152,1.372,3.096),TUF,PLEIN,axes)
    # Le dôme est en retrait de la gorge. La section frontale demeure ouverte.
    q=p+Y*1.103
    o.bloc(q-Y*.045,(3.222,.123,3.057),CENDRE,BLOC,axes)
    o.bloc(q-v*.513+Y*.549,(3.167,1.118,1.931),SUIE,BLOC,axes)
    o.boule(q-v*.54+Y*.467,(1.555,1.447,1.066),CENDRE,BLOC,24,11)
    for s in (-1,1):
        for k in range(5):
            a=q+u*1.234*s+Y*(.103+k*.206)
            o.bloc(a,(.728,.198,3.107),briques[(3*k+s)%5],TUILE,axes)
    a=q+v*1.589+Y*.096
    for j in range(17):
        b=a+u*(j-8)*.101
        o.poutre(b-v*.132,b-v*.811,.094,"b3623d",BLOC,.028)
    def arc(x,y,z):
        return a+u*(x*cos(y))+Y*(x*.861*sin(y))+v*z
    for j in range(17):
        y0,y1=pi*(j+.018)/17,pi*(j+.982)/17
        ep=.345 if j!=8 else .487
        z=.188 if j!=8 else .267
        anneaux=[[arc(x,y,d) for y,d in ((y0,z),(y1,z),(y1,-.971),(y0,-.971))]
                 for x in (.891,.891+ep)]
        ton=briques[j%5] if j!=8 else CREME
        b,t=anneaux
        o.face(t[::-1],ton,TUILE)
        o.face(b,"704336",BLOC)
        for k in range(4):o.face([b[k-1],t[k-1],t[k],b[k]],ton,GRÈS)
    # Trappe de fonte noire ouverte, tirant de bronze, poignée en bois dur.
    for s in (-1,1):
        b=a+u*s*.876+v*.229
        for j in range(7):
            h=.691*sqrt(1.-((6.5-j)/7)**2)
            centre=b+u*s*(j+.5)*.124
            o.bloc(centre+Y*h*.5,(.126,h,.069),FER_NOIR,FER,axes)
            disque(o,centre+v*.047+Y*(h-.059),v,.021,.036,OR,LAITON,8)
        o.poutre(b+Y*.135,b+u*.881*s+Y*.135,.069,OR,LAITON)
        o.poutre(b+Y*.164+v*.078+u*s*.696,b+Y*.439+v*.078+u*s*.696,.084,BRUN,BOIS)
        for y in (.16,.44):disque(o,b+u*s*.696+v*.046+Y*y,v,.051,.157,OR,LAITON,9)
    # Hottes successives et chaperon. Le conduit continue dans le comble.
    for j in range(7):
        a=p+Y*(2.111+j*.207)
        o.bloc(a,(3.317-.326*j,.222,3.119-.317*j),TUF if j%3 else SEL,GRÈS,axes)
    for j in range(10):
        o.bloc(p+Y*(3.548+j*.273),(1.128,.278,.924),briques[j%5],BLOC,axes)
    c.bloc(p+Y*4.227,(1.127,3.61,.934),BRUN,PLEIN,axes)
    for j in range(9):
        a=p+v*1.612+Y*2.013+u*(j-4)*.36
        o.bloc(a,(.345,.294,.166),OCEAN,ÉMAIL,axes)
        t=a+v*.091
        for k in range(4):
            x=u*cos(k*pi*.5)+Y*sin(k*pi*.5)
            b=x.cross(v)
            o.face([t,t+x*.073+b*.033,t+x*.124,t+x*.063-b*.033],CREME,ÉMAIL)
        disque(o,t,v,.036,.023,SUC,LAITON,9)
    g.eclairer(q+v*1.237+Y*.337,"ff9445",3.893,2.461,.047)


def panetiere(g,o,c,q,u,r,k):
    v=u.cross(Y)
    axes=equerre(u)
    c.bloc(q+Y*1.122,(2.634,2.247,.772),BRUN,PLEIN,axes)
    for s in (-1,1):
        for s1 in (-1,1):
            t=q+u*s*1.237+v*.318*s1
            o.bloc(t+Y*1.116,(.109,2.232,.105),BRUN,BOIS,axes)
            disque(o,t+Y*2.254,Y,.083,.086,OR,LAITON,10)
    for i in range(4):
        t=q+Y*(.331+.499*i)
        for j in range(7):
            a=t+v*(j-3)*.103
            o.bloc(a-Y*.032,(2.58,.064,.091),MELEZE,BOIS,axes)
        for s in (-1,1):o.bloc(t+v*.383*s-Y*.011,(2.696,.119,.052),NOIX,BOIS,axes)
        if (i+k)%3==0:
            for j in range(3):
                servir(g,t+u*(j-1)*.753+Y*.009,angle(u)+r.uniform(-.064,.069),3)
        else:
            for j in range(5):
                servir(g,t+u*(j-2)*.438+v*r.uniform(-.086,.092),
                       angle(u)+r.uniform(-.38,.22),(i+k+j//3)%3,r.uniform(.894,1.119))
        o.bloc(t+v*.413,(.291,.119,.019),SEL,GRÈS,axes)
        for j in range(1+i):o.poutre(t+v*.429+u*(j-i*.5)*.043-Y*.031,t+v*.429+u*((j-i*.5)*.043+.014)+Y*.031,.011,NOIX,BOIS)


def fournil(g,o,c,p,u,v,w,l,r):
    dx,dz=plan.cheminee(w,l)
    q=p+u*dx+v*dz
    gueule(g,o,c,q,u)
    # Le boulanger laisse ses pelles de frêne sur crochets le long du mur.
    for k in (-1,0,1):
        a=p-u*(w*.5-.548)+v*(.671+.594*k)+Y*.248
        b=a+Y*(2.128+.187*k)-u*.115
        o.fut(a,b,.038,.041,MELEZE,BOIS,9)
        o.taille_douce(b+Y*.351,(.057,.776,.448),MELEZE,BOIS,equerre(u),coupe=.067)
        for s in (-1,1):
            disque(o,b+u*.031+Y*(.236+.166*s),u,.021,.017,OR,LAITON,8)
        for h in (.832,1.527):
            disque(o,a+Y*h-u*.109,u,.022,.459,FER_NOIR,FER,8)
            anneau(o,a+Y*h-u*.049,u,v,.082,.011,FER_NOIR,FER,10)
    for k in range(2):
        panetiere(g,o,c,p+v*(k*3.48-2.988)+u*(w*.5-.941),v,r,k)
    t=meuble(o,c,p+u*2.811+v*1.317,v,4.527,1.416,.973,MELEZE)
    for x in range(3):
        q=t+v*(x-1)*1.334
        a=q+Y*.022
        disque(o,a,Y,.519,.036,CREME,ÉMAIL,23)
        for b in range(3):
            servir(g,a+radial(2*pi*b/3.)*.244+Y*.019,r.uniform(.0,pi),x)
    # Clayons de farine au fond et pétrin évidé en chêne côté rue.
    a=meuble(o,c,p+u*1.923-v*(l*.5-1.026),u,3.744,1.065,.817,BRUN)
    for j in range(5):
        h=.472+.077*(j%3)
        b=a+u*(j-2)*.646
        o.fut(b,b+Y*h,.227,.294,"c68d59",BOIS,15)
        for y in (.088,.941):anneau(o,b+Y*h*y,u,v,.236+y*.064,.019,NOIX,BOIS,15)
        disque(o,b+Y*h,Y,.279,.018,CREME,CHAUX,13)
        o.boule(b+Y*h,(.24,.099,.24),SEL,CHAUX,14,7)
    a=meuble(o,c,p-u*3.529+v*3.422,u,2.98,1.061,.769,NOIX)
    for j in (-1,1):
        o.bloc(a+Y*.221+v*.512*j,(2.92,.454,.072),MELEZE,BOIS,equerre(u))
        o.bloc(a+Y*.221+u*1.462*j,(.092,.469,1.091),BRUN,BOIS,equerre(u))
        for k in (-1,1):
            disque(o,a+u*1.357*j+v*k*.551+Y*.217,v,.051,.038,OR,LAITON,9)
    for j in range(6):
        o.boule(a+Y*.294+u*(j-2.5)*.455,(.347,.133,.387),"ebc885",CHAUX,10,6)
    o.fut(a-u*1.657-v*.159+Y*.476,a-u*1.111+v*.377+Y*.924,.076,.034,BRUN,BOIS,10)



def renard(o,c,p,u):
    """Rose des caps à huit coches par direction. Les fils suivent les chevilles."""
    v=u.cross(Y)
    axes=(u,Y,v)
    q=p+Y*2.174
    disque(o,q,v,1.492,.166,NOIX,BOIS,48)
    c.bloc(p+Y*1.891,(2.988,3.636,.191),NOIX,PLEIN,axes)
    for rayon,ton,d in [(1.434,OR,.028),(1.376,CREME,.024),(.511,OR,.024),(.162,SEL,.017)]:
        anneau(o,q+v*.103,u,Y,rayon,d,ton,LAITON,48)
    for j in range(32):
        a=j*pi/16
        n=Y*cos(a)+u*sin(a)
        b=n.cross(v)
        r=.476 if j%4==0 else .307 if j%2==0 else .214
        t=q+v*.098
        for s in (-1,1):
            o.face([t,t+n*r,t+n*.147+b*s*.058],CARMIN if s==1 else CREME,ÉMAIL)
        o.poutre(t+n*.527,t+n*1.311,.008,SUC,BOIS)
        for k in range(8):
            # L'ombre au fond de la matrice reste lisible autour du piton.
            disque(o,t+n*(.587+k*.096),v,.03,.021,SUIE,BOIS,8)
        if j%4==0:
            t+=n*1.337
            o.face([t+n*.213,t+b*.086,t-n*.05,t-b*.086],CARMIN if j==0 else OR,LAITON)
    disque(o,q+v*.136,v,.115,.084,OR,LAITON,17)
    for i,cap in enumerate((7,6,6,4,8,10,9,10)):
        a=cap*pi/16
        e=q+v*.248+(Y*cos(a)+u*sin(a))*(.587+i*.096)
        disque(o,e,v,.028,.329,MELEZE,BOIS,8)
        disque(o,e+v*.127,v,.048,.134,CREME if i%2 else CARMIN,ÉMAIL,9)
        t=p+Y*.676+u*(i-3.5)*.177+v*.129
        disque(o,t,v,.036,.094,OR,LAITON,9)
        o.courbe([t,t+v*.221-Y*.174,t.lerp(e,.416)-Y*.417+v*(.232+.028*i),
                  t.lerp(e,.726)-Y*.291+v*.266,e+v*.082],.009,SEL,BOIS,6)
    o.bloc(p+Y*.618,(1.981,.236,.214),MELEZE,BOIS,axes)
    for s in (-1,1):o.bloc(p+u*s*.768+Y*.419,(.123,.849,.238),NOIX,BOIS,axes)


def carte_de_route(o,t,u,d):
    """Les chenaux du plan relient le fort au village sur le bureau du relais."""
    v=u.cross(Y)
    axes=(u,Y,v)
    t=t+Y*.019
    o.bloc(t,(1.687,.036,1.931),SEL,ÉTOFFE,axes)
    for s in (-1,1):
        disque(o,t+u*.851*s+Y*.063,v,.081,2.067,CREME,BOIS,18)
        for j in (-1,1):disque(o,t+u*.851*s+Y*.063+v*1.057*j,v,.064,.086,OR,LAITON,10)
    q=t+Y*.021
    # Le repère et les coordonnées restent ceux de la table, nord au fond.
    def place(x,z):
        return q+u*x*.000166+v*z*.000166
    for i,ligne in enumerate(d["voies"]):
        ton=OCEAN if d["modes"][i] in ("barque","canal","souterrain") else BRUN
        largeur=.012 if ton==OCEAN else .006
        de=place(*ligne[0])
        for x,z in ligne[1:]:
            a=place(x,z)
            if (a-de).length<.031:continue
            o.poutre(de,a,largeur,ton,BOIS,.003)
            de=a
    anneau(o,q,u,v,.805,.007,ROUILLE,BOIS,64)
    for i in [0,5,13,16,24,27,28]:
        x,z=d["stations"][i][1:3]
        a=place(x,z)
        disque(o,a+Y*.041,Y,.007,.082,OR,LAITON,6)
        o.boule(a+Y*.084,(.022,.022,.022),CREME if i!=27 else CARMIN,ÉMAIL,8)


def relais(g,o,c,p,u,v,w,l,r,d):
    renard(o,c,p-v*(l*.5-.543),u)
    natte(o,p+v*.33,u,3.546,4.412,OCEAN)
    t=meuble(o,c,p-u*2.9-v*2.631,u,3.623,2.253,.804,NOIX)
    carte_de_route(o,t+u*.314,u,d)
    livre_ouvert(o,t-u*1.181+v*.514,-v,r,.721)
    plume(o,t-u*1.317-v*.412,-v,.86)
    for s in (-1,1):
        a=t+u*1.513+v*s*.798
        disque(o,a+Y*.037,Y,.217,.074,BRUN,BOIS,16)
        disque(o,a+Y*.081,Y,.177,.019,CREME,BOIS,16)
        for i in range(8):
            n=radial(pi*i*.25)
            o.face([a+Y*.093,a+Y*.093+n*.181,a+Y*.093+radial(pi*i*.25+.17)*.111],
                   OCEAN if i%2 else CARMIN,ÉMAIL)
        anneau(o,a+Y*.094,u,v,.181,.019,OR,LAITON,18)
    # Banquettes doubles à l'écart de la table des sondes.
    for i,(x,z) in enumerate(((4.269,-2.728),(4.641,2.493),(-4.784,2.261))):
        q=p+u*x+v*z
        u1=v if i==0 else u
        v1=u1.cross(Y)
        haut=meuble(o,c,q,u1,3.043,1.162,.774,MELEZE)
        o.bloc(haut+Y*.011,(.673,.014,1.181),OCEAN if i==0 else LIE,ÉTOFFE,equerre(u1))
        for s in (-1,1):
            a=q+v1*1.074*s
            banc(o,a,-u1*s,NOIX)
            c.bloc(a+Y*.442,(2.211,.907,.687),MELEZE,PLEIN,equerre(u1))
            for j in (-1,1):
                servir(g,haut+u1*j*.978+v1*s*.391,angle(u1)+pi*(s>0),4 if i!=1 else 6,1.162)
                servir(g,haut+u1*j*.642+v1*s*.281,angle(u1),i,.857)
        servir(g,haut+Y*.019,angle(u1)+.748,5 if i!=1 else 7,1.18)
    # Comptoir entre deux fenêtres de la rue.
    a=meuble(o,c,p+v*(l*.5-1.026)-u*4.766,u,3.422,1.071,.863,NOIX)
    for j in range(4):servir(g,a+u*(j-1.5)*.641,angle(u),3 if j==1 else j%3)
    # Sabliers et échelles de lecture sur deux murs opposés.
    for s in (-1.,1.):
        a=meuble(o,c,p-v*4.772+u*3.514*s,u,2.781,.758,.896,BRUN)
        for j in range(3):
            t=a+u*(j-1)*.846
            h=.466+.124*j
            for y in (.026,h+.026):
                disque(o,t+Y*y,Y,.197,.056,MELEZE,BOIS,15)
            for k in range(3):
                b=t+radial(k*2*pi/3)*.153
                disque(o,b+Y*h*.5,Y,.021,h,OR,LAITON,9)
            for k in (-1,1):
                b=t+Y*(.026+h*.5)
                o.fut(b,b+Y*k*(h*.5-.026),.019,.119,"7dd9e4",ÉMAIL,12)
                anneau(o,b+Y*k*(h*.5-.039),u,v,.124,.011,OR,LAITON,13)
            disque(o,b,Y,.027,.063,SUC,LAITON,9)


def ouvrages(sortie,controle=None):
    g=Fabrique("Ouvrages004","rovia",sortie)
    d=Relief(sortie).plan
    reserves(g)
    for i,nom,recette in ((plan.VOILERIE,"SalleDesPatrons",voilerie),
                           (plan.FOURNIL,"SalleDesPelles",fournil),
                           (plan.RELAIS,"SalleDesPilotes",relais)):
        cle="metier_des_voiles_%d"%i
        o=g.lot(cle,nom)
        c=g.contact(cle,nom)
        recette(g,o,c,*logis(d,i),Random(65503+i),**({"d":d} if i==plan.RELAIS else {}))
        g.ajouter(cle,o,c)
    if controle is not None:return controle(g)
    g.finir((plan.PUITS[0],plan.PLANCHER,plan.PUITS[1]),91.)
