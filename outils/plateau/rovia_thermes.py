"""Une galerie de bains tournée vers les arbres de la rive ouest de Yofel."""
from rovia_sylvain import *
from rovia_yofel import bleue, AZUR, IVOIRIN, NACRE, LEAD, FER_DORE, ALBATRE
from rovia_souffleurs import meuble
from rovia_squares import marqueterie

EAU="1d99a2"
NUIT="163859"
SEL="d8f6f7"
PIVOINE="e09394"
CLAIRIN="f3ddbc"
COBALT="264d81"
BRUME="8ecac9"
OUBLIE="654232"
CIEL="73bade"


def rouleau(o,p,u,e=1.,ton=IVOIRIN,bande=EAU):
    """Le pli de chaque rouleau se termine au bas de la serviette."""
    v=u.cross(Y)
    q=p+Y*.114*e
    o.fut(q-u*.263*e,q+u*.263*e,.117*e,.114*e,ton,ÉTOFFE,17)
    for s in (-1,1):
        disque(o,q+u*s*.202*e,u,.118*e,.032*e,bande,ÉTOFFE,17)
        disque(o,q+u*s*.175*e,u,.119*e,.008*e,FER_DORE,ÉTOFFE,17)
        b=q+u*s*.263*e
        def courbe(i):
            t=i/54.
            a=5.5*pi*t
            return b+(v*cos(a)+Y*sin(a))*(.009+.095*t)*e
        fil=[courbe(i) for i in range(55)]
        o.courbe(fil,.011*e,melange(ton,.621),ÉTOFFE,5,lisser=True)


def lin(o,p,u,v,w,l,ton,bande):
    """Le linge épouse le bord de pierre. L'ourlet retombe au premier plan."""
    def q(t,k):
        a,b=min(t,.392),max(.0,t-.392)
        plis=sin(k*49.7+t*.673)*.013+cos(k*21.37-t*.818)*.018
        return p+u*k*w+v*(a+(plis+.021)*min(1.,b/.144))+Y*(.037-b+plis)
    n=22
    cotes=[-.284,-.15,.077,.203,.362,.392,.43,.511,.392+l-.131,
           .392+l-.084,.392+l-.049,.392+l]
    for j in range(n):
        k,h=j/n-.5,(j+1)/n-.5
        for i,(a,b) in enumerate(zip(cotes,cotes[1:])):
            col=bande if i in (7,9) else ton
            o.face([q(a,k),q(a,h),q(b,h),q(b,k)],melange(col,.936+.063*sin(j*1.719)),ÉTOFFE)
        a=q(cotes[-1],k)
        o.poutre(a,a-Y*(.069+.018*sin(j*2.013))+v*.014,.012,ton,ÉTOFFE)


def coffret(o,c,p,u,r,ton):
    v=u.cross(Y)
    axes=equerre(u)
    meuble(o,c,p,u,1.633,.661,.794,OUBLIE)
    for j in range(2):
        a=p+Y*.793+u*.297+v*(j-.5)*.291
        rouleau(o,a,u,1.058,ton,EAU)
        rouleau(o,a-Y*.476-u*.107,u,.791,CLAIRIN,AZUR)
    rouleau(o,p+Y*1.014+u*.294,u,1.111,IVOIRIN,CIEL)
    # Trois fioles ayant des fonds, un petit carré de savon et une coupe.
    for i,(e,col) in enumerate(((.184,EAU),(.318,COBALT),(.146,"f0b5ac"))):
        a=p+Y*.797-u*.52+v*(i-1)*.172+u*r.uniform(-.041,.084)
        o.fut(a,a+Y*e*.617,.061,.079,col,ÉMAIL,11)
        o.fut(a+Y*.614*e,a+Y*e*.793,.079,.031,col,ÉMAIL,11)
        o.fut(a+Y*e*.786,a+Y*e*.986,.029,.03,col,ÉMAIL,11)
        disque(o,a+Y*e,Y,.046,.031,FER_DORE,LAITON,11)
        disque(o,a+Y*e*.131,Y,.071,.016,FER_DORE,LAITON,10)
    q=p+Y*.812-u*.211+v*.097
    disque(o,q,Y,.155,.039,NACRE,GRÈS,16)
    o.taille_douce(q+Y*.043,(.154,.078,.099),"dfa578",ÉTOFFE,axes,coupe=.019)
    o.bloc(p+Y*.51+u*.778,(.058,.479,.568),CLAIRIN,BOIS,axes)


def masque(g,o,c,p,u,v,r,k):
    """Des palmettes d'un bleu dense encadrent une conque qui déverse son eau."""
    axes=equerre(u)
    for lot in o,c:
        lot.bloc(p+Y*.33,(1.423,.74,.836),ALBATRE,GRÈS,axes)
        lot.bloc(p+Y*.701,(1.517,.147,.891),NACRE,GRÈS,axes)
        lot.fut(p+Y*.713,p+Y*1.112,.492,.366,IVOIRIN,GRÈS,13)
    for h in (.151,.586,.846):
        o.bloc(p+Y*h,(1.487,.046,.851),FER_DORE,LAITON,axes)
    q=p+Y*1.213
    for s in (-1.,1.):
        b=q+v*s*.136
        disque(o,b,v,.761,.312,NACRE,GRÈS,24)
        disque(o,b+v*s*.158,v,.622,.073,NUIT,ÉMAIL,26)
        anneau(o,b+v*s*.19,u,Y,.647,.036,FER_DORE,LAITON,32)
        rosace(o,b+v*s*.207,u*s,Y,.561,BRUME,ÉMAIL,8)
        for j in range(10):
            a=tau*j/10.
            d=Y*cos(a)+u*sin(a)
            f=d.cross(v)*s
            feuille_dor(o,b+v*s*.194+d*.692,f,d,.399,.113,IVOIRIN,GRÈS)
    a=q+v*.357
    o.fut(a,a+v*.489,.152,.113,BRONZE,CUIVRE,13)
    for i in (.171,.41,.517):
        disque(o,a+v*i,v,.159,.061,FER_DORE,LAITON,15)
    p0=a+v*.569-Y*.013
    o.bloc(p0-Y*.062,(.294,.126,.341),NACRE,GRÈS,axes)
    # Le plan d'eau est à 70,1 cm et l'origine du masque à 95,8 cm.
    rideau(g,p0-Y*1.461,angle(v),1.476,.318,.424,r,False)
    for t in (-1.,1.):
        b=p+u*.963*t
        poterie(g,None,b,angle(u),r,1.083,(2+k)%5)
    b=q+Y*1.097
    o.fut(b,b+Y*.987,.096,.073,BRONZE,LAITON,11)
    bleue(o,b+Y*1.073,u,.667)
    g.eclairer(b+Y*1.273,"87eaff",3.81,1.07)


def frise(o,p,u,v,w,n,a):
    e=w/n
    axes=equerre(u)
    o.bloc(p+Y*.019,(w,.029,.342),NUIT,GRÈS,axes)
    for s in (-1.,1.):
        for d,col in ((.188,FER_DORE),(.241,COBALT)):
            o.bloc(p+v*s*d+Y*.031,(w,.027,.039),col,ÉMAIL,axes)
    for i in range(n):
        q=p+Y*.038+u*e*((i+.5)-n*.5)
        ton=BRUME if (i+a)%2 else CLAIRIN
        a0=q-u*e*.391
        b=q+u*e*.391
        o.face([a0,q+v*.141,b,q-v*.141],ton,ÉMAIL)
        o.face([q-u*.073+Y*.006,q-v*.071+Y*.006,q+u*.073+Y*.006,q+v*.071+Y*.006],
               COBALT if ton==CLAIRIN else PIVOINE,ÉMAIL)


def pavant(o,p):
    # La ligne brisée du pavement est doublée au bord de chaque bassin.
    for j in range(8):
        q=p+X*(2.217-1.947*j)
        marqueterie(o,q+Y*.033,.563,.329,18,(EAU,NUIT,BRUME),FER_DORE,j%2+1)
        marqueterie(o,q+Y*.032,.904,.059,22,(EAU,BRUME),FER_DORE,0)
        rosace(o,q+Y*.064,X,Z,.456,COBALT,ÉMAIL,8)
    for s in (-1,1):
        frise(o,p-X*4.29+Z*s*1.443,X,Z,18.192,42,s)
        frise(o,p+X*6.367+Z*s*8.,Z,X,11.973,24,1)
        frise(o,p+X*8.116+Z*s*8.,Z,X,11.973,24,1)
        frise(o,p-X*3.493+Z*s*14.897,X,Z,18.815,40,1)


def dais(g,o,c,p,u,r):
    """Repos à l'écart du passage des bains."""
    axes=equerre(u)
    v=u.cross(Y)
    for x in (-1,1):
        for z in (-1,1):
            t=p+v*z*1.658+u*x*2.571
            for lot in o,c:
                lot.fut(t,t+Y*3.449,.102,.093,OUBLIE,BOIS,9)
            for y in (.16,.462,2.669,3.349):
                disque(o,t+Y*y,Y,.149,.112,FER_DORE,LAITON,10)
            o.boule(t+Y*3.609,(.139,.246,.139),EAU,ÉMAIL,11,6)
    for x in (-1.,1.):
        q=p+Y*3.241+u*2.571*x
        o.poutre(q-v*1.83,q+v*1.83,.146,OUBLIE,BOIS)
        for j in range(14):
            z=-1.636+.233*j
            def ourlet(s,t):
                k=z+s*.233
                return q+v*(k+.361*(1-t)*sin(.712*t*pi))-(Y*(2.069+.751*k*.56)*t)+u*(.128*sin(2.71*k*5.4+t*1.139)+.039)
            for n in range(6):
                a,b=n/6.,(n+1)/6.
                dess=[ourlet(.0,a),ourlet(.0,b),ourlet(1.,b),ourlet(1.,a)]
                o.face(dess if x>0 else dess[::-1],IVOIRIN if j%4 else SEL,ÉTOFFE,vent=.107)
        a=p+Y*3.247+v*1.654*x
        o.poutre(a-u*2.729,a+u*2.729,.147,OUBLIE,BOIS)
        for j in range(4):
            q=a+u*(j-1.5)*1.216
            tresse(o,q,u,r,.453,.627,True)
    for j in range(12):
        b=p+Y*3.264+u*(j-5.5)*.436
        o.bloc(b,(.389,.117,3.611),CLAIRIN,BOIS,axes)
        if j%2==0:
            g.pose("frondes","Canop%d"%(j%4),b+Y*.133,angle(u)+.559*j,(1.28,.522,1.336),161)
    for t in (-1,1):
        q=p+u*1.106*t-v*.57
        meuble(o,c,q,u,1.616,1.739,.357,OUBLIE,False,False)
        o.taille_douce(q+Y*.472,(1.658,.222,1.78),IVOIRIN,ÉTOFFE,axes,coupe=.107)
        c.bloc(q+Y*.47,(1.63,.213,1.726),IVOIRIN,PLEIN,axes)
        o.taille_douce(q+Y*.693-v*.5,(1.21,.218,.526),EAU,ÉTOFFE,axes,coupe=.086)
        rouleau(o,q+Y*.593+u*.318+v*.189,u,1.17,SEL,EAU)
    q=p+Y*2.717
    o.poutre(q,q+Y*.613,.045,FER_DORE,LAITON)
    lanterne(o,q-Y*.249,u,1.085)
    g.eclairer(q-Y*.173,"ffc496",4.611,.987)


def thermes(sortie):
    g=Fabrique("Thermes004","rovia",sortie)
    p=point(2519.,16.716,2690.)
    cle="thermes_du_lac"
    o=g.lot(cle,"ThermesDuLac")
    c=g.contact(cle,"ThermesDuLac")
    r=g.r
    pavant(o,p)
    for i,s in enumerate((-1,1)):
        a=p+X*11.947+Z*s*8.179
        dais(g,o,c,a,-Z,r)
        u=X*s
        v=Z*s
        masque(g,o,c,p-X*8.637+v*2.837+Y*.958,u,v,r,i)
        coffret(o,c,p-X*4.431+v*1.954,-u,r,SEL if s>0 else IVOIRIN)
        lin(o,p-X*3.136+v*2.873+Y*.959,-u,-v,.776,.439,SEL if s>0 else IVOIRIN,AZUR)
        lin(o,p-X*1.378+v*2.873+Y*.959,-u,-v,1.116,.611,IVOIRIN if s>0 else SEL,BRUME)
        for t in (-1.,1.):
            for j in range(3):
                q=p+X*(-11.652+j*7.781)+v*(8.129+t*5.271)+Y*.971
                if j==1 and t<0:continue
                if j in (0,2):
                    poterie(g,None,q,angle(u),r,1.48,j+i)
                else:
                    for m in (-1.,1.):rouleau(o,q+X*m*.35,u,1.,SEL,COBALT)
            lin(o,p+X*5.294+v*(8.121+.718*t)+Y*.962,-Z,X,.86,.514,CLAIRIN,EAU)
        for k in range(6):
            q=p+X*(14.158*s)+Z*(k-2.5)*6.194
            v0=X*s
            u0=Y.cross(v0)
            for sens in (-1.,1.):
                if s<0 and (k==2 and sens>0 or k==3 and sens<0):continue
                b=q+Z*2.421*sens-v0*.331+Y*6.113
                tresse(o,b,u0,r,r.uniform(1.69,3.393),1.238,True)
            f=q+Y*7.451
            cable(o,f+Z*3.166,f-Z*3.166,1.281,.049,FER_DORE,22)
            for j in range(5):
                t=(j+1)/6.
                b=f+Z*(3.166-6.332*t)-Y*(4.*1.281*t*(1.-t))
                g.pose("treilles","Glycine%d"%(j%5),b,angle(u0),.738+.473*r.random(),198)
            if (k in (0,2,4,5) and (s>0 or k!=2)):
                bleue(o,q+Y*5.772,u0,.741)
                o.poutre(q+Y*5.412,q+Y*6.167,.037,FER_DORE,LAITON)
            if s<0 and k in (2,3):continue
            for j in range(3):
                b=q+Z*(j-1)*1.615-X*s*.226
                poterie(g,c,b,angle(u0),r,r.uniform(1.27,1.731),(j+k)%5)
        for j in range(8):
            b=p-X*15.344+v*(j*1.898+3.786)+Y*1.044
            couleur(g,b,angle(v),r,1.217,4 if j%2 else 1)
        for t in (-1,1):
            b=p+X*(14.157*s)+Z*6.195*t
            ramee(g,b-X*s*.222+Y*3.748,angle(Z*s),r,4,.931,2.316,166)
        for x in (-10.746,10.464):
            q=p+X*x+v*17.651
            meuble(o,c,q,u,3.57,.711,.518,CLAIRIN,False,False)
            lin(o,q+Y*.523,u,v,1.661,.293,CLAIRIN,EAU)
            for k in (-1,1):rouleau(o,q+Y*.523+u*k*1.237,u,.981,SEL,COBALT)
    g.ajouter(cle,o,c)
    g.finir(tuple(p+Y*3.519),35.)
