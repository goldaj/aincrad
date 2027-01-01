"""Des racines du chenal étroit au moulin suspendu, en amont de la ville."""
from rovia_rivages import *
from rovia_corniches import eclat
from rovia_pilotis import pieu, passerelle
from rovia_balcon import fleurette


def feuille_retombante(o,p,u,v,couleur):
    """Deux lobes et un pli le long de la nervure médiane."""
    q=p+u*.181
    l=u.length
    o.poutre(p,q,.009,melange(couleur,.847),TRONC)
    n=u.cross(v).normalized()
    for s in (-1,1):
        precedent=None
        for a,b,h in [(.056,.196,.03),(-.012,.633,.096),(.124,.937,.173),
                       (.323,.983,.216),(.527,.862,.19),(.791,.412,.106),(1.,.026,.007)]:
            axe=q+u*.819*max(.001,a)+n*l*(.061*sin(pi*a))
            bord=q+u*.819*a+v*(b*s)+n*l*h+Y*max(.0,.42-a)*.029
            if precedent:
                pt,z,t=precedent
                o.face([pt,axe,bord,z],couleur,LIMBE,[(.5,t),(.5,a),(.5+.5*s,a),(.5+.5*s,t)],vent=15.,
                       tons=[melange(couleur,.891),melange(couleur,.917+max(.0,a)*.372),
                             melange(couleur,1.176),couleur])
            precedent=axe,bord,a


def tresse(o,a,v,r,h,e=1.,fleur=False):
    """Liane en port retombant qui porte une série alterne de pétioles."""
    u=Y.cross(v)
    n=ceil(h/.184)+1
    phase=r.uniform(.0,tau)
    def fil(f):
        return a-Y*f*h+v*(.135*sin(f*1.17*pi)+.067*sin(phase+f*7.7))*e+u*(.057*sin(f*9.423+phase)*e)
    o.courbe([fil(j/n) for j in range(n+1)],[e*(.017-.011*j/n) for j in range(n+1)],
             "56803a",TRONC,5)
    for k in range(n):
        b=fil((k+.49)/n)
        c=u*(-1.)**k+v*r.uniform(-.347,.567)
        f=(1.-.49*k/n)*e
        arrondi=r.uniform(.11,.237)
        feuille_retombante(o,b,c*arrondi*f-Y*.124*f,v*r.uniform(.053,.102)*f,r.choice(FEUILLES))
        if fleur and k%3==2:
            t=b+c*arrondi*.417*f-Y*.081*f
            corolle(o,t,u,Y-v*.397,.077*f,"deedff",nb=5)


def arche_vive(g,o,bief,d,k,r,signe):
    """Arches basses de bois vif, avec les deux ancrages fichés dans le roc."""
    p,v,u=bief.au(d,signe)
    # Conserver au-dessus de la barque et à hauteur des yeux la lumière
    # de l'issue. La houle des branches se décale sur la longueur du bief.
    h=[4.783,7.196,4.271,6.113,8.096,4.582][k%6]
    largeur=3.48 if k!=0 else 5.26
    racine=r.choice(ECORCES)
    theta=r.uniform(.1,tau)
    def trajet(t):
        return p+Y*(h+.632*sin(5.4*t+theta)+t*.674)+u*(t*2.-1.)*largeur+v*(t-1.)*(2.61+1.4*cos(t*4.))
    pts=[trajet(i/27) for i in range(28)]
    o.courbe(pts,[.376+.146*cos(pi*i/28)+.037*cos(i*2.08) for i in range(28)],
             racine,TRONC,12,lisser=True)
    for i in range(6):
        def rejet(j):
            a=theta+i*tau/6.+j*.216
            w=.391+.132*cos(j*pi/28)
            return pts[j]+(v*cos(a)+Y*sin(a))*w
        o.courbe([rejet(j) for j in range(28)],[.085+.064*cos(j*pi/28) for j in range(28)],
                 r.choice(ECORCES),TRONC,6,lisser=True)
    for j in range(3,25):
        t=j/27.
        a=trajet(t)
        if j%3==1:
            touffe(g,a+Y*.341,r,r.uniform(.36,.86),angle(v),j%4==0)
            g.pose("frondes","CanopTapis%d"%r.randrange(4),a+Y*.406,angle(u),.643,167)
        if j%3==0:
            s=r.choice((-1,1))
            q=a+v*r.uniform(-.992,1.441)+Y*r.uniform(.64,1.651)+u*s*.76
            o.courbe([a,(a+q)*.5-Y*.28,q],[.152,.087,.013],r.choice(ECORCES),TRONC,6,lisser=True)
            g.pose("frondes","Canop%d"%r.randrange(5),q,r.uniform(.0,tau),(.91,.42,.811),244)
        if j%2==0:
            m=max(.36,min(3.21,a.y-3.937))
            tresse(o,a-Y*.209-v*.184,-v,r,r.uniform(.27,m),.867,j%6==0)
    # Des racines adventives vont chercher l'eau sur un seul flanc.
    l=pts[7]
    for j in range(9):
        x=r.uniform(-.851,.711)
        e=.12+r.uniform(.02,.85)
        bas=p-u*(1.407+r.uniform(-.215,.146))+v*(x*1.74-2.)
        col=bas.lerp(l,.356)+u*.142+v*.176
        o.courbe([l,l-Y*.887+v*x,col,bas+Y*.134,bas+u*.14-Y*.213],
                 [.221*e,.166*e,.089*e,.073*e,.039*e],r.choice(ECORCES),TRONC,6,lisser=True)
        for i in range(9):
            b=bas.lerp(col,i/9.)
            a=v*(-1)**i+u*.319
            feuille(o,b,a*r.uniform(.081,.287)-Y*.14,u*.069,r.choice(FEUILLES),15.)


def jardin_etroit(g,bief):
    r=Random(924505)
    debut=bief.s[4]
    o=g.lot("racines_du_defile","CrinsDeRoche")
    for j,(k,s) in enumerate([(7,1),(10,-1),(17,1),(27,-1),(30,-1),(42,1)]):
        arche_vive(g,o,bief,bief.s[k]+(2.9 if j!=0 else -.76),j,r,s)
    for i,(k,s) in enumerate([(6,-1),(9,1),(13,-1),(28,1),(36,-1),(41,1)]):
        d=bief.s[k]
        p,v,u=bief.au(d,s)
        a=angle(-u)
        for h in range(3):
            point_eau=p+v*(h*.449)+u*1.526
            h0=3.228+2.146*(1.+cos(i*.777+h*.37))
            w=max(.156,.43+.34*sin(h*1.617+i))
            banquette(g,point_eau+Y*h0+u*.317,-u,w*2.243,2.117,2.166,r,h==0)
            rideau(g,point_eau,a,h0,w,(.447+.093*h),r,h==0)
    # Ruptures de rythme, quelques pans restent nus pour donner l'échelle.
    for s in (-1,1):
        d=debut-12.
        while d<bief.longueur-19.:
            m=.5+.38*cos(.116*d-1.42*s)+.29*sin(.047*d)
            p,v,u=bief.au(d,s)
            d+=r.uniform(2.67,6.32)
            if m<.119: continue
            h=r.uniform(1.19,2.327)+1.843*m
            t=p+u*r.uniform(1.272,1.518)+Y*h
            banquette(g,t,-u,r.uniform(1.721,3.376),h+1.269,1.393,r,m>.784)
            if m>.652:
                tresse(o,t-u*.236,-u,r,h*.854,.916,m>.923)
                tresse(o,t-v*.74-u*.086,-u,r,h*.761,.664)
            if m>.83:
                q=t+Y*r.uniform(3.18,7.1)+v*.922
                banquette(g,q,-u,r.uniform(3.761,5.67),3.12,2.416,r)
                pousse(g,o,q,-u,r,r.uniform(.673,1.343))
            if m>.408:
                q=p+u*1.427-Y*.551
                eclat(o,q,v,-u,r.uniform(.817,1.966),r.uniform(.618,1.216),.46,r,r.choice(CALCAIRES))
                if h<2.66 and r.random()<.297:
                    g.pose("jardins","Nenuphar2",q+Y*.551,angle(v),.341,84)
    # Dans la partie la plus mince les blocs sont des pans rapportés
    # au mur, sans réduire la section utile de l'embarcation au centre.
    for i,(l,s) in enumerate([(4.7,1),(6.12,1),(7.13,-1),(10.,-1),
                                (12.36,1),(13.85,1),(18.1,-1),(21.3,1)]):
        p,v,u=bief.au(bief.s[5]+l,s)
        z=p+u*1.217
        y=r.uniform(.2,.48)
        eclat(o,z-Y*.35,v,-u,r.uniform(.79,1.48),y+.32,.397,r,r.choice(CALCAIRES))
        if i%2:
            g.pose("jardins","Nenuphar2",z-u*.196,angle(v),.273,58)
        t=z+Y*(y-.039)
        touffe(g,t,r,.518,angle(-u),True)
        for k in range(5):
            q=t+v*(k-2)*.14
            fleurette(o,q,-u,r,["b8dafa","bbd1ff","d3c4ff","ebfee9","91deda"][k],.417)
        if not i%3:
            a=z+Y*2.77+u*.226
            tresse(o,a,-u,r,2.08,.726,True)
            ramee(g,a,angle(-u)-pi*.5,r,k=7,largeur=.387,chute=.731)
    g.ajouter("racines_du_defile",o)


def passe_ouest(g,bief):
    """Du côté de la source, deux failles et l'entrée voilée de l'îlot."""
    r=Random(4795)
    o=g.lot("adret_des_sources","RacinesAdret")
    for s in (1,-1):
        for i in range(24):
            d=bief.longueur-27.-i*4.347
            p,v,u=bief.au(d,s)
            if (p-point(-1080.,1.,-4140.)).length < 39.: continue
            try: t,_,w=bief.bord(d,s,1.,67.)
            except ValueError: continue
            if (t-p).length>32.: continue
            e=r.uniform(.57,2.128)
            h=r.uniform(1.71,6.224)
            a=t+Y*h+w*r.uniform(.017,.541)
            banquette(g,a,w,r.uniform(2.214,6.554),h+1.743,3.154,r,i%6==0)
            if i%2==1:
                pousse(g,o,a,w,r,e)
                ramee(g,a+w*.164,angle(w)-pi*.5,r,k=6+i%2,largeur=.821,chute=1.382)
            if i%5==1:
                projetee(g,t+w*.5,angle(w),h+2.633,.69,1.06,r,False)
            if i<9:
                for j in range(3):
                    q=t+v*(j*.561)-Y*.471
                    eclat(o,q,v,w,r.uniform(.775,1.331),r.uniform(.583,1.211),.961,r,r.choice(CALCAIRES))
                    touffe(g,q+Y*.73,r,e*.616,angle(w),j==1)
    seuil_racines(g,o,r)
    g.ajouter("adret_des_sources",o)



def seuil_racines(g,o,r):
    """Les deux ressauts sont disjoints, leurs racines vont jusqu'à l'eau."""
    for k,(x,z,a) in enumerate([(-1114.66,-4118.83,.13),(-1106.67,-4109.16,-1.617)]):
        p=point(x,1.,z)
        u=radial(a)
        v=Y.cross(u)
        for j in range(12):
            q=p+v*(j*.561-3.54)+u*(.686+.683*sin(j*1.67))
            h=r.uniform(.371,1.411)
            banquette(g,q+Y*h,u,r.uniform(1.34,2.93),h+1.764,2.421,r,j%2==1,humide=True)
            if j%3==0:
                g.pose("jardins","Nenuphar%d"%r.randrange(3),q+u*1.196,a+j,.796,98)
        for j,h in enumerate([3.68,6.41,12.67,16.84]):
            b=p+Y*h+v*sin(j*4.)*2.08-u*.453
            banquette(g,b,u,5.396,h*.724+2.487,5.314,r,j%2==1,humide=True)
            pousse(g,o,b,u,r,1.016+.316*j)
            # La face inférieure de ces consoles se voit depuis la barque.
            appui=Random(8823+k*101+j)
            eclat(o,b-u*.699-Y*1.447,v,u,5.79,1.433,3.717,appui,"96af96")
            if j>1:
                for m in (-1,0,1):
                    depart=b+v*m*1.693+u*(.677+.311*m*m)
                    tresse(o,depart,u,appui,appui.uniform(1.696,3.22),
                           appui.uniform(1.258,1.68),m<0)
            for m in (-1,1):
                q=b+v*.994*m+u*.623
                ramee(g,q,a-pi*.5,r,k=6 if j>1 else (3 if k else 4),largeur=.772,chute=1.673)
        for i in range(14):
            haut=p+u*.613+v*r.uniform(-2.41,1.99)+Y*r.uniform(4.713,6.76)
            tresse(o,haut,u,r,r.uniform(2.136,4.417),r.uniform(.73,1.642),i%4==0)
        if k:
            # L'angle vu sous les feuilles depuis la barque cachait le pied
            # des lianes. La roche évasée remonte jusqu'au petit pin.
            rives=Random(73991)
            q=p+v*2.868+u*.744+Y*11.686
            eclat(o,q-Y*4.289-u*.771,v,u,3.291,4.417,3.761,rives,"9da493")
            eclat(o,q-Y*1.217+u*.051,v,u,3.118,1.488,2.964,rives,"818f66")
            for j in range(3):
                t=q+u*(1.498-.213*j)+v*(j-1)*.749
                g.pose("fougeres","VireHumide%d"%(j+1),t,a-pi*.5,(.869,.827,.994),175)
                g.pose("frondes","CanopTapis%d"%j,t-u*.653+Y*.213,j,1.022,237)
                tresse(o,t+u*.136,u,rives,1.38+1.184*j,1.382,j!=1)
            ramee(g,q+u*1.442+Y*.121,a-pi*.5,rives,k=2,largeur=.951,chute=1.565)
        else:
            rideau(g,p+u*1.12+v*.746,a,6.38,1.128,1.437,r)
            rideau(g,p+u*1.013-v*.19,a,6.41,.647,1.18,r)


def noria(g):
    """La veine pousse les palettes. L'auge reçoit l'eau des godets par le côté."""
    r=Random(31121)
    o=g.lot("godets","GrandeRoue","Charpente tournante",True)
    chene=["9c6240","78442b","a56949","86492a","955032"]
    moyeu=point(0.,0.,0.)
    n=48
    disque(o,moyeu,Z,.484,2.334,"663f2c",TRONC,16)
    for s in (-1,1):
        p=Z*s*.612
        disque(o,p,Z,.931,.479,"ac6d39",BOIS,24)
        disque(o,p+Z*s*.29,Z,.688,.131,FER_NOIR,FER,24)
        disque(o,p+Z*s*.374,Z,.447,.101,OR,CUIVRE,24)
        anneau(o,p+Z*s*.387,X,Y,.781,.049,"c68f45",LAITON,24)
        for k in range(n):
            a=tau*k/n
            b=tau*(k+1)/n
            u=X*cos(a)+Y*sin(a)
            v=X*cos(b)+Y*sin(b)
            if k%3==0:
                o.poutre(p+u*.63,p+u*5.79,.187,r.choice(chene),BOIS,.166)
                o.poutre(p+u*1.526,p+Z*s*.147+v*5.482,.107,r.choice(chene),BOIS,.134)
                o.poutre(p+u*3.071,p+u*5.772-Z*s*1.244,.113,r.choice(chene),BOIS,.104)
                disque(o,p+u*.697+Z*.398*s,Z,.038,.117,"d99a37",LAITON,8)
            for d,e in [(3.764,.129),(5.093,.218),(5.546,.251)]:
                o.poutre(p+u*d,p+v*d,.189,r.choice(chene),BOIS,e)
                if d>4.:
                    o.poutre(p+u*d+Z*.098*s,p+v*d+Z*.098*s,.041,"70574a",FER,.063)
                    disque(o,p+u*d+Z*.114*s,Z,.044,.058,"dfb562",LAITON,6)
    for i in range(n):
        a=tau*i/n
        u=X*cos(a)+Y*sin(a)
        v=Z.cross(u)
        p=u*5.435
        o.bloc(p+u*.242,(.871,.087,1.442),r.choice(chene),BOIS,(u,v,Z))
        o.bloc(p+u*.616,(.067,.096,1.481),"4d8991",CUIVRE,(u,v,Z))
        for s in (-1.,1.):
            o.bloc(p-u*.027+v*.209+Z*.407*s,(.573,.127,.148),r.choice(chene),BOIS,(u,v,Z))
            o.poutre(u*5.042+v*.341+Z*.392*s,u*5.85+Z*.392*s,.072,FER_NOIR,FER)
        # Compartiment de puisage ouvert sur l'arrière.
        o.bloc(p-u*.226+v*.308,(.091,.548,1.216),"599899",CUIVRE,(u,v,Z))
        o.bloc(p+v*.578,(.426,.073,1.217),"77513b",BOIS,(u,v,Z))
        o.bloc(p+v*.311+Z*.611,(.419,.54,.049),"609687",CUIVRE,(u,v,Z))
    g.ajouter("godets",o)


MOYEU=point(-793.72,6.576,-3691.216)
INCLINAISON=.996


def aqueduc(g,o,c,r):
    """Noria sur le bras latéral gauche. Un pont-canal rejoint le verger."""
    from rovia_negoces import fardage
    u,_,v=rotation(INCLINAISON)
    moyeu=MOYEU
    p=point(moyeu.x,1.,moyeu.z)
    for s in (-1.,1.):
        q=p+v*1.471*s
        o.bloc(q+Y*.183,(6.733,1.518,1.097),"a8977b",BLOC,equerre(u))
        o.bloc(q+Y*.941,(6.932,.134,1.221),IVOIRE,GRÈS,equerre(u))
        c.bloc(q+Y*.291,(6.845,1.41,1.12),IVOIRE,PLEIN,equerre(u))
        o.bloc(q+Y*3.271,(.411,4.729,.437),FONCE,BOIS,equerre(u))
        for j in (-1,1):
            o.poutre(q+Y*.965+u*2.762*j,q+Y*5.47,.339,CHENE,BOIS,.332)
            o.poutre(q+Y*1.053+u*.688*j,q+Y*5.617+u*.231*j,.287,CHENE,BOIS,.298)
            for m in range(7):
                t=q+Y*(1.133+m*.742)+u*j*(2.561-m*.398)
                disque(o,t+v*s*.136,v,.059,.128,OR,LAITON,6)
        o.bloc(q+Y*5.465,(2.142,.428,.691),"9e5e37",BOIS,equerre(u))
        o.fut(moyeu+v*.876*s,moyeu+v*1.927*s,.278,.244,"926641",FER,16)
        disque(o,moyeu+v*1.957*s,v,.272,.087,OR,CUIVRE,12)
        c.bloc(q+Y*3.371,(.977,5.162,.625),IVOIRE,PLEIN,equerre(u))
    # Les flancs interdisent de couper par le fond de la roue.
    c.bloc(moyeu,(11.909,10.837,1.462),FONCE,PLEIN,equerre(u))
    depart=moyeu-v*1.683-Y*1.241
    for s in (-1,1):
        origine=depart+u*1.674*s
        o.bloc(origine+Y*5.724,(3.536,1.031,1.464),"957456",BOIS,equerre(u))
        for j in (-1,1):
            o.bloc(origine+Y*6.353+v*j*.637,(3.536,.724,.201),"619891",CUIVRE,equerre(u))
            o.poutre(origine+v*.301*j-Y*3.96,origine+v*.301*j+Y*5.799,.251,CHENE,BOIS)
        for j in range(4):
            q=origine+Y*(2.4*j-3.972)
            o.poutre(q+v*.52,q-v*.52+Y*2.41,.167,CHENE,BOIS)
    debut=depart-u*3.368
    for i in range(5):
        h=10.964-.077*i
        q=debut-u*i*8.116
        q.y=1.
        for a,w,z,t,mat in [(1.126,2.361,3.717,"a89581",BLOC),(.277,2.56,2.916,"d7bf96",GRÈS),
                             (5.616,1.631,2.497,"d6b684",BLOC),(.352,2.13,2.92,IVOIRE,GRÈS)]:
            if a==1.126: y=-.447
            o.bloc(q+Y*(y+a*.5),(w,a,z),t,mat,equerre(u))
            y+=a
        c.bloc(q+Y*3.15,(1.98,7.44,2.82),IVOIRE,PLEIN,equerre(u))
        if i==4: continue
        r0=q-u*4.058
        cintre(o,r0+Y*6.537,u,v,3.334,2.877,.871,2.312,"b39074",BLOC,21,claveaux=True,cle=.122)
        for s in (-1,1):
            z=r0+v*1.173*s
            cintre(o,z+Y*6.537,u,v,3.31,2.873,.164,.149,IVOIRE,GRÈS,26)
            cintre(o,z+Y*6.537,u,v,4.129,3.732,.124,.129,"efd7a7",GRÈS,26)
            for j in range(16):
                a=j*pi/16
                b=(j+1)*pi/16
                def coins(m):
                    f=z+u*4.17*cos(m)
                    return f+Y*(6.55+3.701*sin(m)),f+Y*(h-.55)
                a0,a1=coins(a)
                b0,b1=coins(b)
                o.face([a0,b0,b1,a1],"cca980",CHAUX)
            for j in range(3):
                t=z+u*(j-1)*2.52+Y*(h+.571)
                ramee(g,t,angle(u) if s==1 else angle(u)+pi,r,k=(i+j)%6,largeur=.918,chute=1.286)
        o.bloc(r0+Y*(h-.667),(8.163,.849,2.726),"d4b28c",BLOC,equerre(u))
        o.bloc(r0+Y*(h-.233),(8.196,.212,3.143),"f9daaf",GRÈS,equerre(u))
        for s in (-1,1):
            o.bloc(r0+Y*(h+.046)+v*1.241*s,(8.172,.442,.316),"58a594",CUIVRE,equerre(u))
            o.bloc(r0+Y*(h+.3)+v*1.241*s,(8.172,.094,.418),"a5754b",BOIS,equerre(u))
        pale(o,r0+Y*(h+.146),u,v,8.231,2.176,"5ca9ae",ÉMAIL)
        if i in (0,2):
            goutte=r0+v*1.484
            rideau(g,goutte,angle(v),h+.276,.781,1.079,r,False)
        if i>0:
            banquette(g,q+v*1.582+Y*.556,v,3.6,2.167,1.901,r,True)
            for m in range(4):
                t=q+v*r.uniform(1.653,2.094)+u*r.uniform(-2.16,2.34)
                g.pose("jardins","Nenuphar%d"%r.randrange(3),t,angle(v)+m,.94,109)
    # Courant de la prise, mousse à l'aval de chaque aube.
    for j in range(7):
        a=p+u*r.uniform(-2.527,3.616)+v*r.uniform(-.661,.591)
        g.pose("torrents","EcumePlaque",a+Y*(.026+.009*j),j,(1.723,1.,.817),184)
    for s in (-1,1):
        g.pose("torrents","Brumisation",p+u*s*2.33+Y*.346,s,(1.426,.459,1.372),179)
    g.source(p,9.1,-8.6)

def belvedere(g,o,c,p,r):
    """Petit reposoir sur le bassin, ouvert sur le passage inférieur."""
    from rovia_negoces import fardage
    v=Z
    u=X
    o.bloc(p-Y*.256,(8.324,.368,6.884),"64432f",BOIS)
    c.bloc(p-Y*.127,(8.591,.254,7.24),CHENE,PLEIN)
    for i in range(34):
        o.bloc(p+X*(i-16.5)*.251-Y*.064,(.241,.129,7.236),r.choice([CHENE,"8f5e3a","b88256"]),BOIS)
    for x in [-3.948,.0,3.948]:
        for z in (-3.287,3.287):
            if x==0.: continue
            q=p+u*x+v*z
            pieu(o,q,3.445,.164,prof=2.936,lien=False)
            c.fut(q-Y*.717,q+Y*3.415,.213,.173,CHENE,PLEIN,9)
            for h in (.151,.37,2.822,3.293):
                disque(o,q+Y*h,Y,.214,.076,OR,CUIVRE,8)
            b=q+Y*3.317
            for axe in [-u*x*.293,-v*z*.292]:
                o.poutre(b-Y*.852,b+axe,.139,FONCE,BOIS)
            lanterne(o,b-Y*1.117+u*(-.092*x),u,.847,"fff3bc")
            g.eclairer(q+Y*1.995-u*.091*x,"ffc687",5.2,.683)
    for s in (-1,1):
        for j in range(5):
            n=int((j-2)*1.61)
            a=p+Y*3.197+X*n+Z*s*3.24
            if s<0: o.poutre(a,a-Z*s*6.48,.174,CHENE,BOIS)
            if j%2==1: continue
            ramee(g,a,s*pi*.5-pi*.5,r,k=5 if j==2 else 4,largeur=1.111,chute=.813)
        q=p+Y*3.274+X*s*3.942
        o.bloc(q,(.219,.231,7.54),FONCE,BOIS)
        for j in range(3):
            ramee(g,q+Z*(j-1)*2.46,pi if s<0 else 0.,r,k=4,largeur=1.211)
    for i in range(24):
        z=i*.318-3.676
        o.bloc(p+Z*z+Y*3.431,(8.837,.174,.139),"aa7345",BOIS)
        if i%2==1:
            for j in range(3):
                g.pose("frondes","Canop%d"%r.randrange(5),p+Z*z+X*(j-1)*2.845+Y*3.469,
                       j,(1.72,.592,.814),324)
    for x in (-3.291,3.291):
        g.pose("etalages","Banc004",p+X*x,pi*.5*(1. if x<0. else -1.),.973)
        c.bloc(p+X*x+Y*.341,(.62,.682,2.141),FONCE,PLEIN)
        for s in (-1,1):
            poterie(g,c,p+X*x+Z*2.311*s,r.uniform(.0,tau),r,1.244,k=2)
    fardage(g,c,p-X*1.896-Z*2.719,1.671,3,.78)
    for i in range(23):
        a=r.uniform(-1.09,4.274)
        q=p+radial(a)*r.uniform(5.761,7.182)
        q.y=1.
        g.pose("jardins","Nenuphar%d"%r.randrange(3),q,a,r.uniform(.655,1.134),154)


def chemin_eau(g,o,c,r):
    from rovia_lieux import MEULE
    pts=[point(*p) for p in MEULE]
    for i,(a,b) in enumerate(zip(pts[:-2],pts[1:-1])):
        u=passerelle(o,c,a,b,2.833,r,liens=i not in (0,5,6,7),bordure=False,
                     piquets=i!=0,pas=3.184,profond=3.261)
        if i:
            disque(o,a-Y*.103,Y,1.465,.143,FONCE,BOIS,14)
            disque(c,a-Y*.067,Y,1.441,.127,FONCE,PLEIN,14)
        if i%3==2:
            q=a+u*1.331
            pieu(o,q,2.941,.091,lien=False)
            lanterne(o,q+Y*2.411-u*.24,u,.731)
            o.poutre(q+Y*2.782,q+Y*2.782-u*.452,.094,FONCE,BOIS)
            g.eclairer(q+Y*2.366-u*.347,"ffe6ae",6.,.801)
    belvedere(g,o,c,pts[-1],r)
    # La lèvre a une face arrière. Depuis l'intérieur on voit au travers
    # de l'eau et entre les trois filets la terrasse et le bois de la roue.
    for j in range(23):
        x=-786.24+2.01*j
        z=-3739.83+.57*cos(x*1.37)
        hauteur=8.438+1.348*sin(.72*x)
        base=point(x,.36,z-1.812)
        banquette(g,base+Y*(hauteur-.287),Z,3.818,hauteur+.761,4.354,r)
        retrait=5.1 if 5<=j<=16 else 1.21
        q=point(x,hauteur,z+retrait)
        banquette(g,q,Z,4.33,2.176+r.uniform(.27,1.086),6.82 if 5<=j<=16 else 3.324,r)
        if j%2==0:
            origine=q-Z*1.41
            e=r.uniform(.693,1.871)
            # Ouvrir la trouée entre les deux aulnes au-dessus de la
            # passerelle. Les fourches se penchent vers la chute.
            if j in (8,10):
                origine+=X*(j-9)*.587+Z*.694
                e*=.901
            pousse(g,o,origine,Z,r,e)
        if 5<=j<=16:
            ramee(g,q+Z*.13,.0,r,k=6 if j%2 else 3,largeur=.861,chute=1.113)
            a=point(x,1.,q.z+.461)
            if j not in (7,8,13):
                taille=r.uniform(.56,2.447)
                rideau(g,a,pi*.5,hauteur-1.,taille,r.uniform(1.134,2.415),r,j in (9,14))
                if j in (5,15):
                    g.pose("torrents","Brumisation",a+Y*.41+Z*1.635,.0,(3.43,1.46,3.26),201)
        else:
            if j in (0,1,18,19): continue
            banquette(g,point(x,2.996,z+1.264),Z,4.129,3.114,4.252,r)
    # Un cadre végétal sous l'auvent de pierre. La saignée du milieu
    # laisse voir l'autre rive et la roue entre deux rideaux plus denses.
    for j in range(10):
        q=point(-773.6+1.546*j,5.107+.537*sin(j*.81),-3734.84)
        if j in (2,3,4): continue
        ramee(g,q,pi,r,k=6 if j%3 else 3,largeur=.572,chute=.777)
        tresse(o,q-Z*.061,-Z,r,1.076+.827*cos(j*2.613),.916,j%2==0)
    # Trois ressauts en amont et des cordons de végétation sur les lèvres.
    for j in range(13):
        x=-786.9+3.19*j
        a=point(x,1.,-3744.667+1.847*sin(x*.156))
        h=19.16+1.431*cos(x*.617)
        banquette(g,a+Y*h,Z,6.643,h-2.,8.767,r,j%2==1)
        if j in (4,5,6,7,10):
            rideau(g,a+Z*2.187,pi*.5,h,r.uniform(2.216,6.141),1.346,r,False)
        if j%2==0: pousse(g,o,a+Y*h-Z,Z,r,2.114)


def dragon(g,t,o,r):
    """Rive convexe. Trois aiguilles boisées prises dans les bras du torrent."""
    bief=Bief(t,4)
    for i,(s,b,h) in enumerate([(6.,6.61,8.314),(24.,7.416,3.117),(37.,6.,14.641),
                                (50.,8.,19.074),(56.,4.,11.25),(94.,5.42,12.76),
                                (125.,8.361,23.89),(136.,6.,9.67)]):
        p,v,w=bief.bord(s,-1)
        q=p+w*b
        for j in range(5):
            e=r.uniform(2.479,5.318)
            a=q+v*r.uniform(-3.376,3.658)+w*r.uniform(-2.861,.938)
            d=h*(1. if j==0 else r.uniform(.176,.923))
            banquette(g,a+Y*d,w,e,d+1.83,e*1.32,r,j%2==1)
            if j%2==0:
                pousse(g,o,a+Y*d-w*.816,w,r,r.uniform(.752,1.993))
            if j==3:
                ramee(g,a+Y*d,angle(w)-pi*.5,r,k=6,largeur=1.371,chute=1.846)
        if i in (0,2,5,6):
            projetee(g,q+w*.819,angle(w),h,r.uniform(1.114,2.461),2.416,r,False)
        for j in range(6):
            a=p+v*r.uniform(-7.,6.)+w*r.uniform(.67,b+4.1)
            d=r.uniform(.167,.881)
            banquette(g,a+Y*d,w,r.uniform(.921,2.15),d+.618,1.522,r,j%2==0)
            if j%2:
                g.pose("jardins","Nenuphar%d"%r.randrange(3),a+w,angle(v)+j,.91,152)


def aulnes(g,t):
    o=g.lot("seuil_des_aulnes","AqueducDesAulnes")
    c=g.contact("seuil_des_aulnes","Aulnes")
    r=Random(311434)
    noria(g)
    aqueduc(g,o,c,r)
    chemin_eau(g,o,c,r)
    dragon(g,t,o,r)
    g.ajouter("seuil_des_aulnes",o,c)


def goulets(sortie):
    g=Fabrique("Goulets004","rovia",sortie)
    t=Relief(sortie)
    jardin_etroit(g,Bief(t,1))
    passe_ouest(g,Bief(t,2))
    aulnes(g,t)
    g.finir((-1024.,2.,-4072.),36.,roues={"seuil_des_aulnes":["godets","GrandeRoue",*MOYEU,INCLINAISON,.153]})
