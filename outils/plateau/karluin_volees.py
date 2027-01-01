"""Le fût creux du 005, ses deux portes et la montée jusqu'au cristal noir.

Une charpente de pierre carrée porte les volées basses. La rampe supérieure
suit le pourtour du cylindre. Le registre de plan est tiré des mêmes axes
que les contacts et les marches visibles, avec la hauteur de chaque repos.
"""
from karluin_mecanique import *
import karluin_cristal_plan as coupe
from karluin_cristal_plan import A,L,R,SEUIL,COULOIR,SALLE,SORTIE,COLIMAÇON

O=point(0.,0.,0.)
ONYX="273252"
NUIT="242541"
VELIN="ebca91"
NEIGE="96ecff"
OMBRE="444565"
CLAIR="7386ac"
JAIS="161d34"
SAFRAN="f7ba56"
BRUME="4a8298"
COBALT="487acd"
ROSE="f85e96"
POURPRE="ad70c8"
CUIVRES=("c58449","edbc7d","b78259","b65c45","935a4e")
PIERRES=("484d68","494b6a","545675","505274","3d435f","56576a","52546b")


def ceinture(o,p,r,ep,ton,mat=LAITON,n=72):
    anneau(o,p,X,Z,r,ep,ton,mat,n)


def trame(o,p,u,v,d,k=0,ton=SAFRAN,mat=LAITON):
    """Ligatures de cuivre autour d'une pierre. Compter les branches de haut en bas."""
    y=d*.5
    def t(x,z): return p+u*x*y+Y*z*y+v*.025
    s=1 if k%2 else -1
    pts=[t(-s*.36,.8),t(0.,.49),t(s*.36,.8),t(0.,.99)]
    o.face(pts,ton,mat)
    for i in range(3):
        h=.592-i*.627
        a=t((i%2-.5)*.09,h)
        b=t(0.,h-.57)
        w=s*(.267+.087*((k+i)%4))
        o.poutre(a,b,.052*d,ton,mat)
        o.poutre(a,t(w,h-.14-i*.088),.037*d,ton,mat)
        if (i+k)%3:
            o.poutre(b,t(-w,h-.23),.034*d,ton,mat)
        else:
            o.poutre(t(-w,h-.33),t(-w,h+.038),.047*d,ton,mat)
    clou(o,t(0.,-.771),v,.064*d,ton)


def borne(g,o,d,p,u,k,hauteur=1.327,teinte=NEIGE):
    v=u.cross(Y)
    t=p+Y*hauteur
    assise(o,p+Y*.133,(.317,.329,.312),OMBRE,BLOC,u,.034)
    o.fut(p+Y*.127,t,.114,.09,ONYX,FER,8)
    for h in (.279,hauteur*.84,hauteur):
        disque(d,p+Y*h,Y,.132,.093,CUIVRES[k%5],LAITON,8)
    o.boule(t+Y*.182,(.16,.285,.16),teinte,FEU,7,5)
    disque(o,t+Y*.416,Y,.087,.051,BRONZE,LAITON,7)
    for s in (-1,1):
        a=t+u*.124*s
        tige=[a,a+Y*.181+u*.076*s,t+Y*.439]
        if s==1: tige.append(t+Y*.516)  # Les deux branches partagent la pointe.
        d.courbe(tige,.026,BRONZE,LAITON,5)
    g.eclairer(t+Y*.232,teinte,5.47,1.411,.047)


def balustre(o,d,c,a,b,col=BRONZE,h=1.016,n=0):
    """Le plan de contact joint les extrémités de la lisse supérieure."""
    if (b-a).length<.002: return
    n=n or max(1,ceil((b-a).length/1.39))
    u=b-a
    u.y=0.
    u.normalize()
    v=u.cross(Y)
    c.face([a-Y*.096,b-Y*.096,b+Y*h,a+Y*h],PIERRE,PLEIN)
    o.poutre(a+Y*h,b+Y*h,.107,col,LAITON,.118)
    o.poutre(a+Y*.167,b+Y*.167,.157,OMBRE,BLOC,.142)
    d.poutre(a+Y*(h-.128),b+Y*(h-.128),.047,FER_NOIR,FER,.039)
    for j in range(n+1):
        t=a.lerp(b,j/n)
        # Les volées sont posées avant les paliers. Au même pied, garder
        # leur poteau de 1,097 m qui reçoit aussi la lisse basse à 1,016 m.
        if premier_montant(o,t,"balustre"):
            o.poutre(t-Y*.091,t+Y*h,.094,FER_NOIR,FER)
        if premier_montant(d,t,"bague"):
            d.fut(t+Y*.781,t+Y*.931,.071,.091,col,LAITON,7)
        if j==n: break
        q=a.lerp(b,(j+.5)/n)
        w=(b-a)*(.474/n)
        p0=q+Y*.534
        for s in (-1,1):
            d.poutre(p0-w*s,p0+Y*.319*s,.048,col,LAITON,.041)
            d.poutre(p0-w*s,p0-Y*.319*s,.047,col,LAITON,.041)
        d.boule(p0,(.084,.114,.084),VELIN,LAITON,8,4)


def emmarchement(g,o,d,c,a,b,l,n,k):
    dh=(b.y-a.y)/n
    p=b-a
    p.y=0.
    v=p.normalized()
    u=v.cross(Y)
    w=u*(l*.5)
    h=p.length/n
    c.face([a+w,b+w,b-w,a-w],PIERRE,PLEIN)
    c.face([a-w-Y*.436,b-w-Y*.436,b+w-Y*.436,a+w-Y*.436],PIERRE,PLEIN)
    for j in range(n):
        t=a.lerp(b,(j+.5)/n)+Y*(dh*.5)
        ton=melange(CLAIR if k<4 else "505776",.913+.105*sin(j*2.381))
        o.bloc(t-Y*(dh*.5+.026),(l,dh+.052,h+.011),ton,GRÈS,equerre(u))
        q=t-v*(h*.5-.011)-Y*.023
        o.bloc(q,(l,.051,.056),VELIN if k<4 else "b4bfd4",GRÈS,equerre(u))
        for s in (-1,1):
            t0=t+w*s*.837
            d.bloc(t0+Y*.002,(.094,.013,h-.013),OR,LAITON,equerre(u))
            d.bloc(t0-v*h*.502-Y*(dh*.59),(.049,dh*.54,.043),SAFRAN if k<4 else NEIGE,FEU,equerre(u))
        if (j+1)%5==0:
            b1=t+Y*.006
            for s in (-1,1): d.poutre(b1+v*.073,b1-v*.079+u*s*.247,.018,VELIN,LAITON,.048)
    o.poutre(a-Y*.327,b-Y*.327,.361,ONYX,BLOC,l)
    for s in (-1,1):
        t=w*s
        o.poutre(a+t-Y*.141,b+t-Y*.141,.568,OMBRE,GRÈS,.19)
        o.poutre(a+t+Y*.1,b+t+Y*.1,.081,BRONZE,LAITON,.218)
        depart=a.lerp(b,1.375/p.length) if k==7 and t.x>0. else a
        balustre(o,d,c,depart+t,b+t,SAFRAN if k<4 else "8db2d7",1.097)
        for j in range(5,n-3,10):
            q=a.lerp(b,j/n)+t
            borne(g,o,d,q,u,k,1.32,SAFRAN if k<4 else NEIGE)


def palier(g,o,d,c,p,ouvert,k):
    bloc(o,c,p-Y*.347,(2*L,.694,2*L),OMBRE,GRÈS,coupe=0.)
    assise(o,p-Y*.472,(2*L+.102,.124,2*L+.102),CUIVRES[k%5],LAITON,X,.038)
    rosace(d,p+Y*.012,X,-Z,.666,CUIVRES[k%5],LAITON,k%5+5,VELIN)
    ceinture(d,p+Y*.01,.919,.031,OR,LAITON,32)
    for i,v in enumerate((X,Z,-X,-Z)):
        u=Y.cross(v)
        q=p+v*L
        t=q-v*.229
        d.bloc(t+Y*.002,(2*L-.453,.018,.112),CUIVRES[k%5],LAITON,equerre(u))
        if i not in ouvert:
            balustre(o,d,c,q-u*L,q+u*L,BRONZE if k<4 else CLAIR)
        else:
            for s in (-1,1): balustre(o,d,c,q+u*s*1.56,q+u*s*L)
    # Piles en retrait et consoles portent les angles libres depuis le mur.
    axe0=point(p.x,0.,p.z).normalized()
    if p.y>3.9:
        ancrage=p+axe0*(14.681-hypot(p.x,p.z))
        o.poutre(p-Y*.556,ancrage-Y*.556,.646,ONYX,BLOC,1.339)
        o.poutre(p-Y*.622,ancrage-Y*3.072,.443,CLAIR,GRÈS,.655)
        o.poutre(p-Y*.841,ancrage-Y*3.301,.102,BRONZE,LAITON,.704)


def passerelle(o,d,c,a,b,w=3.12):
    v=(b-a).normalized()
    u=v.cross(Y)
    l=(b-a).length
    p=(a+b)*.5
    bloc(o,c,p-Y*.26,(w,.52,l),OMBRE,GRÈS,u,coupe=0.)
    for s in (-1,1):
        q=u*s*w*.5
        o.poutre(a+q-Y*.289,b+q-Y*.289,.139,BRONZE,LAITON,.151)
        d.poutre(a+q*.846+Y*.003,b+q*.846+Y*.003,.019,VELIN,GRÈS,.093)
        balustre(o,d,c,a+q,b+q)
    n=ceil(l/.845)
    for j in range(n):
        t=a.lerp(b,(j+.5)/n)
        o.bloc(t+Y*.002,(w*.765,.012,l/n-.013),gout(j),BLOC,equerre(u))


def faucon(o,p,u,v,e,ton):
    """Lames de cuivre en éventail sur la rive du pont."""
    for s in (-1,1):
        a=p+Y*.153*e+u*.091*s*e
        for k in range(6):
            t=k/5.
            n=u*s*(.42+.955*t)+Y*(-.453+.866*t+.327*t*t)
            b=a+n*e
            c=a+(n+Y*.141+u*(.118-.219*t)*s)*e
            o.face([a-v*.04*e,b,c],ton if k%2 else VELIN,LAITON)
            o.face([c,b,a+v*.046*e],CUIVRES[k%5],LAITON)
            o.poutre(a,b,.032*e,ton,LAITON)
        b=a+Y*.436*e+u*s*.997*e
        o.poutre(a,b,.113*e,ton,LAITON)
    o.fut(p-Y*.551*e,p+Y*.293*e,.043*e,.167*e,ton,LAITON,7)
    o.boule(p+Y*.311*e,(.139*e,.153*e,.142*e),VELIN,LAITON,9,6)
    o.fut(p+Y*.271*e,p+v*.281*e+Y*.236*e,.124*e,.019*e,ton,LAITON,5)


def envol(g,o,d):
    for k in (-1,1):
        for i in (-1,1):
            t=point(4.784*i,38.26,A+k*1.516)
            assise(o,t+Y*.579,(.64,1.161,.629),ONYX,GRÈS,X,.084)
            assise(o,t+Y*1.129,(.771,.217,.816),CLAIR,GRÈS,X,.044)
            faucon(d,t+Y*1.747,X,-Z*k,.833,CUIVRES[1 if k==1 else 3])
            disque(o,t+Y*1.133-Z*.456*k,Z,.167,.136,NEIGE if k<0 else SAFRAN,FEU,9)
            g.eclairer(t+Y*1.423-Z*k*.543,"ffb65f" if k>0 else "93c7ff",6.374,2.573,.041)
    # Les fanaux de la passerelle se reflètent dans le cuivre au droit
    # des deux paliers intermédiaires, même quand la lanterne est coupée.
    for i,(x,h,z) in enumerate([(-A,25.02,-4.099),(A,SEUIL,4.118)]):
        for s in (-1,1):
            q=point(x+1.548*s,h,z)
            borne(g,o,d,q,Z,i+s,1.29,NEIGE if i==0 else SAFRAN)
    # Une ouverture haute toutes les deux travées, puis une frise d'astres
    # au-dessus du pont. La galerie des inscriptions reste dégagée.
    for j in range(12):
        v=radial(pi*(2*j+.5)/12.)
        u=Y.cross(v)
        q=v*14.514
        for i,h in enumerate((5.618,20.971,34.924,49.547,65.213)):
            if (i==0 and v.z>.82) or (i==1 and v.x>.94): continue
            t=q+Y*(h+1.83*cos(j*2.634+i*.82))
            col=PIERRES[(2*j+i)%7]
            assise(o,t,(1.946,5.464,.162),col,BLOC,u,.064)
            assise(d,t-v*.084,(1.687,5.011,.141),JAIS,BLOC,u,.074)
            for s in (-1,1):
                a=t+u*s*.716-v*.206
                d.poutre(a-Y*2.33,a+Y*2.33,.047,BRONZE,LAITON)
                d.poutre(a+Y*2.33,t-v*.173+Y*3.074,.089,CUIVRES[2],LAITON)
            t-=v*.243
            couleur=NEIGE if i%2 else SAFRAN
            if (i+j)%3:
                for k in (-1,0,1):
                    a=t+u*.344*k
                    o.poutre(a-Y*(1.838-.652*abs(k)),a+Y*(1.913-.611*abs(k)),.045,
                             couleur if not k else CUIVRES[1],FEU if not k else LAITON)
                disque(d,t,-v,.312,.093,BRONZE,LAITON,8)
                disque(d,t-v*.057,-v,.194,.079,couleur,FEU,8)
            else:
                trame(d,t,-u,-v,2.754,j,VELIN,LAITON)
                disque(o,t+Y*1.912,-v,.143,.111,couleur,FEU,7)


def pendule(g,o,d):
    """Un balancier à contrepoids signale le passage de la spirale côté nord."""
    q=Y*53.171
    for j in range(8):
        v=radial(j*pi/4.)
        u=Y.cross(v)
        t=v*5.571
        a=t+Y*71.43
        o.poutre(a,Y*71.43,.471,ONYX,BLOC,.687)
        b=q+t+Y*(3.74*cos(3.313*j))
        o.poutre(a,b,.079,BRONZE,LAITON)
        for k in (-1,1):
            c=b+Y*k*1.387
            o.fut(b,c,.614,.036,BRUME if k<0 else COBALT,ÉMAIL,6)
            for i in range(6):
                d.poutre(b+radial(i*pi/3.)*.586,c,.046,VELIN,LAITON)
        ceinture(o,b,.656,.077,BRONZE,LAITON,18)
        disque(o,b+v*.696,v,.181,.113,NEIGE if j%2 else SAFRAN,FEU,6)
        c=q+(t*.514)+Y*4.211
        cable(d,a,c,.761,.063,BRONZE,15)
        d.poutre(c,q+Y*4.211,.113,CUIVRES[j%5],LAITON)
    for k in (0,1):
        u=(X,Z)[k]
        v=u.cross(Y)
        t=q+Y*(1.984 if not k else -3.72)
        rayon=3.478 if not k else 2.288
        anneau(o,t,u,Y,rayon,.226,CUIVRES[1+k],LAITON,48)
        anneau(d,t,u,Y,rayon-.31,.069,NEIGE if not k else ROSE,FEU,48)
        for j in range(36):
            x=u*cos(j*pi/18.)+Y*sin(j*pi/18.)
            d.poutre(t+x*(rayon+.09),t+x*(rayon+.407),.103,VELIN,LAITON,.23)
            if j%3==0:
                o.poutre(t+x*(rayon-.371),t+x*(rayon-.731),.071,VELIN,LAITON)
        for j in range(6):
            x=u*cos(j*pi/3.)+Y*sin(j*pi/3.)
            o.poutre(t,t+x*(rayon-.085),.094,BRONZE,LAITON,.113)
        disque(o,t,v,.619,.721,ONYX,FER,16)
        for s in (-1,1):
            disque(o,t+v*s*.433,v,.431,.216,NEIGE if not k else SAFRAN,FEU,9)
            g.eclairer(t+v*s*1.316,"659cff" if not k else "ff9167",10.217,4.127,.037)
    o.fut(q-Y*6.672,Y*72.,.073,.156,CUIVRES[2],LAITON,10)
    o.boule(q-Y*6.667,(.611,.719,.671),BRONZE,LAITON,12,8)


def gout(j):
    return ("777c93","80798b","7c7f95")[j%3]


def nefs(g,o,d,c):
    sections=coupe.tracer()
    marches=[s for s in sections if s["cle"].startswith("loge") or s["cle"] in ("fleche","orfraie","faucons")]
    for k,s in enumerate(marches):
        a,b=[point(*p) for p in s["points"]]
        emmarchement(g,o,d,c,a,b,s["largeur"],s["marches"],k)
    for k,(x,y,z,libre) in enumerate([
        (A,4.6,-A,(1,2)),(-A,9.2,-A,(0,1)),(-A,13.8,A,(0,3)),(A,SEUIL,A,(2,3)),
        (A,SEUIL,0.,(0,1,2)),(-A,25.02,0.,(0,3)),(-A,25.02,-A,(0,1)),
        (A,31.64,-A,(1,2)),(A,38.26,A,(2,3))]):
        palier(g,o,d,c,point(x,y,z),libre,k)
    for x,z,u,v,y in [
        (A,A-L,A,L,SEUIL),(A+L,0.,14.72,0.,SEUIL),
        (-A,-L,-A,-A+L,25.02),(A-L,A,-A,A,38.26)]:
        passerelle(o,d,c,point(x,y,z),point(u,y,v))


def spirale(g,o,d,c,sections,derniere=False):
    """Les nez sont horizontaux. Les deux arêtes du rampant restent jointives."""
    origine=point(0.,0.,-COLIMAÇON) if derniere else O
    ton=NEIGE if derniere else "9ae0ed"
    points=coupe.assembler(sections)
    n=len(points)-1
    w=sections[0]["largeur"]*.5
    def limites(j):
        a=point(*points[j])
        u=point(a.x-origine.x,0.,a.z-origine.z).normalized()
        return a,u
    for j in range(n):
        a,u=limites(j)
        b,v=limites(j+1)
        h=Y*(b.y-a.y)
        p,q,t,z=a-u*w,a+u*w,b+v*w,b-v*w
        # Le dessous conserve la hauteur de la marche précédente.
        couleur=("7798ab" if j%4 else "9fbacb") if derniere else PIERRES[j%7]
        dessous=Y*(.269 if derniere else .448)
        c.face([p,q,t,z],BLANC_CONTACT)
        c.face([p-dessous,z-dessous,t-dessous,q-dessous],BLANC_CONTACT)
        couv=[p+h,q+h,t,z]
        o.face(couv if derniere else couv[::-1],couleur,GRÈS)
        if h.y>.0001: o.face([p,q,q+h,p+h],ONYX,GRÈS)
        o.face([p-dessous,q-dessous,t-dessous,z-dessous],NUIT,BLOC)
        o.face([p-dessous,p+h,z,z-dessous],OMBRE,BLOC)
        o.face([q-dessous,t-dessous,t,q+h],OMBRE,BLOC)
        o.poutre(p+h,q+h,.041,"d3e2d8" if derniere else "c3bea8",GRÈS,.046)
        for s in (-1,1):
            t0=a+u*(s*w)
            t1=b+v*(s*w)
            o.poutre(t0-Y*.142,t1-Y*.142,.094,CLAIR if derniere else BRONZE,LAITON,.061)
            pos=t0+h-u*(s*.191)-Y*.067
            d.bloc(pos,(.187,.049,.048),ton,FEU,equerre(u))
        if j%3==0:
            e,f=limites(min(j+3,n))
            for s in (-1,1):
                t0=a+u*(s*(w-.033))
                t1=e+f*(s*(w-.033))
                balustre(o,d,c,t0,t1,CLAIR if derniere else CUIVRES[2],1.041,2 if derniere else 1)
        if j%18==8 and not derniere:
            borne(g,o,d,a-u*(w-.035),u,j,1.386,"77eafc" if j%4 else "ffd096")
        if j%6==2 and not derniere:
            # Deux goussets reprennent la poussée sur le parement cylindrique.
            q0=a-u*1.52-Y*.431
            q1=a+u*(14.891-R)-Y*.431
            o.poutre(q0,q1,.29,CLAIR,BLOC,.376)
            o.poutre(q0+u*.44,q1-Y*2.381,.211,BRONZE,FER,.248)
            o.poutre(q0+u*1.82,q1-Y*2.191,.134,CLAIR,FER,.128)
        if derniere and j%8==4:
            borne(g,o,d,a-u*(w-.04),u,j,1.222,"a5eeff")
    if not derniere: return
    q=point(0.,SORTIE,0.)
    bloc(o,c,q+X*2.11-Y*.193,(4.22,.386,2*w),CLAIR,GRÈS,coupe=0.)
    for s in (-1,1):
        a=q+Z*w*s
        balustre(o,d,c,a,a+X*4.181,CLAIR)
    # Le noyau de la spirale arrive à fleur de cristal sur les deux faces.
    for j in range(10):
        p=origine+Y*(SALLE+j*1.5)
        o.fut(p,p+Y*1.5,1.797,1.797,ONYX,BLOC,24)
        ceinture(o,p+Y*.037,1.797,.054,CLAIR,LAITON,24)
    disque(c,origine+Y*(SALLE+7.5),Y,1.782,15.,PIERRE,PLEIN,24)
    for k in range(16):
        u=radial(k*pi/8.)
        a=origine+u*1.803+Y*SALLE
        d.poutre(a,a+Y*15.,.033,NEIGE,FEU,.029)


def parement(g,o,d,c):
    """L'intrados est continu. Les pressions des volées passent dans le mur."""
    n=48
    disque(o,O-Y*.37,Y,14.971,.74,OMBRE,GRÈS,72)
    disque(c,O-Y*.38,Y,14.91,.76,PIERRE,PLEIN,72)
    for j in range(n):
        a,b=[radial(k*tau/n)*14.78 for k in (j,j+1)]
        c.face([a,b,b+Y*COULOIR,a+Y*COULOIR],PIERRE,PLEIN)
        o.face([a,b,b+Y*COULOIR,a+Y*COULOIR],JAIS,BLOC)
        if j%2==0:
            v=a.normalized()
            u=Y.cross(v)
            t=a-v*.207
            for y,h in ((0.,18.4),(18.4,19.86),(38.26,33.96)):
                if y==0. and abs(t.x)<2.78 and t.z>0.: continue
                if y==18.4 and abs(t.z)<1.76 and t.x>0.: continue
                o.bloc(t+Y*(y+h*.5),(.541,h,.46),ONYX,GRÈS,equerre(u))
                d.poutre(t+Y*y-v*.232,t+Y*(y+h)-v*.232,.108,BRONZE,LAITON,.115)
                for s in range(4):
                    m=t+Y*(y+h*(s+.5)/4)
                    assise(d,m,(.729,.351,.571),CLAIR,GRÈS,u,.066)
                    assise(d,m+Y*.119,(.765,.093,.592),BRONZE,LAITON,u)
    for k in range(62):
        y=(COULOIR/62.)*(k+.5)
        for j in range(n):
            angle=tau*(j+.5*(k%2))/n
            v=radial(angle)
            u=Y.cross(v)
            t=v*14.825+Y*y
            o.bloc(t,(1.919,COULOIR/62.-.023,.298),PIERRES[(k*13+j*23)%7],GRÈS,equerre(u))
    for k,y in enumerate((.52,4.52,9.12,13.72,18.305,24.924,31.54,38.116,46.6,55.6,62.2,70.746)):
        for dy,rayon,ep,color in [(-.253,14.52,.194,ONYX),(.0,14.55,.081,BRONZE),(.19,14.611,.086,CLAIR)]:
            ceinture(o,Y*(y+dy),rayon,ep,color,GRÈS if dy else LAITON,64)
    # Quatre grand-piliers et les arcs qui reprennent le pont des faucons.
    for j in range(4):
        u=radial(j*pi*.5)
        v=u.cross(Y)
        p=(u+v)*5.035
        colonne(o,c,p,.771,17.92,CLAIR,False,16,False)
        colonne(o,c,p+Y*17.902,.657,19.944,OMBRE,False,16,False)
        for y in (17.88,37.924):
            cintre(o,v*5.035+Y*(y-3.98),u,v,4.39,3.051,.73,.975,OMBRE,GRÈS,21,claveaux=True,cle=.207)
            for s in (-1,1):
                cintre(d,v*(5.035+s*.516)+Y*(y-3.98),u,v,4.469,3.11,.132,.093,BRONZE,LAITON,21)
            o.bloc(p+Y*y,(2.43,.611,2.44),ONYX,BLOC,equerre(u))
    ceinture(o,Y*.026,5.87,.043,BRONZE,LAITON,64)


def battant(g,o,d,c,p,u,k,largeur,haut):
    """Cintre de pierre et porte cerclée. Le nu du battant donne le seuil."""
    v=u.cross(Y)
    h=haut*.82
    r=largeur*.5
    col=(SAFRAN,NEIGE,"c1e3ff")[k]
    vantail(o,p,u,largeur,h,("754640","3e505b","393d62")[k],CUIVRES[k],12,k!=1)
    c.bloc(p+Y*haut*.5,(largeur+.26,haut,.28),PIERRE,PLEIN,equerre(u))
    plaque=p+Y*h
    cintre(o,plaque,u,v,r,haut-h,.34,.649,CLAIR,GRÈS,19,claveaux=True,cle=.183)
    cintre(o,plaque+v*.345,u,v,r+.198,haut-h+.171,.071,.071,BRONZE,LAITON,19)
    for i in range(18):
        def lune(j):
            a=pi*j/18.
            return plaque+u*(r*cos(a))+Y*((haut-h)*sin(a))
        o.face([plaque,lune(i),lune(i+1)],BRUME if i%2 else BLEU_NUIT,ÉMAIL)
    for j in range(5):
        h0=h*(j+1)/6.
        a=p+Y*h0+v*.174
        o.bloc(a,(largeur,.043,.039),BRONZE,LAITON,equerre(u))
        for s in (-1,1):
            clou(d,a+u*r*s*.819,v,.048)
    for s in (-1,1):
        a=p+u*s*(r+.199)
        colonne(o,None,a,.22,h+.115,CLAIR,False,14)
        q=a+v*.334+Y*h*.82
        dangler(g,d,q,u,5.61,1.396,1.072,col)
        o.poutre(q+Y*.351,a+Y*(h*.82+.513),.064,BRONZE,LAITON)
        c.bloc(a+Y*h*.5,(.381,h,.49),PIERRE,PLEIN,equerre(u))
    t=p+Y*(h*.559)+v*.271
    for rayon,ep,ton,mat in [(.764,.043,CUIVRES[2],LAITON),(.676,.018,col,FEU),(.537,.026,VELIN,LAITON)]:
        anneau(d,t,u,Y,rayon*r*.689,ep,ton,mat,32)
    disque(o,t-v*.036,v,.359*r,.064,JAIS,ÉMAIL,16)
    trame(d,t,u,v,.658*r,k,col,FEU)


def astres(g,o,d,c):
    """L'axe des astres n'occupe que le vide sous la passerelle du milieu."""
    p=Y*.036
    disque(c,p+Y*.407,Y,2.658,.871,PIERRE,PLEIN,24)
    for k in range(4):
        t=p+Y*(.221*k)
        disque(o,t,Y,2.712-k*.219,.253,PIERRES[k],GRÈS,32)
        ceinture(o,t+Y*.079,2.706-k*.219,.037,CUIVRES[k],LAITON,40)
    for j in range(8):
        v=radial(j*pi*.25)
        u=Y.cross(v)
        q=p+v*1.669+Y*.829
        o.fut(q,q+Y*1.87-v*.472,.197,.047,BRONZE,LAITON,9)
        o.boule(q-v*.472+Y*1.87,(.146,.146,.146),NEIGE,FEU,9,5)
        t=v*2.997+Y*.014
        u0=t+v*2.576
        d.poutre(t,u0,.024,BRONZE,LAITON,.079)
        for s in (-1,1): d.poutre(t+u*.823*s+v*.464,u0,.019,VELIN,LAITON,.049)
    # Trois orbites désaxées forment un jour entre la porte et l'escalier.
    t=p+Y*6.44
    for j in range(3):
        v=radial(j*1.78)
        u=Y.cross(v)
        axe=(Y+v*(.18+.31*j)).normalized()
        r=2.69+j*.587
        anneau(o,t,u,axe,r,.115,CUIVRES[j],LAITON,64)
        for k in range(36):
            a=tau*(k+.28*j)/36
            n=cos(a)*u+sin(a)*axe
            q=t+n*r
            if (k+j*3)%11==0:
                o.boule(q,(.219,.219,.219),NEIGE if j==2 else OR,FEU,14,9)
            else: d.poutre(q,q-n*.259,.033,VELIN,LAITON)
    disque(o,p+Y*9.918,Y,.053,18.424,BRONZE,LAITON,9)
    for k in range(2):
        s=(-1,1)[k]
        o.fut(t,t+Y*2.287*s,.91,.023,NEIGE if k else COBALT,FEU if k else ÉMAIL,7)
        ceinture(o,t+Y*s*1.17,.617,.046,OR,LAITON,26)
    ceinture(o,t,1.036,.109,VELIN,LAITON,24)
    g.eclairer(t,"4dcbdc",11.,5.17,.13)
    for k in range(4):
        v=radial(k*pi*.5)
        u=Y.cross(v)
        o.poutre(Y*18.02+v*4.97,Y*18.02,.37,ONYX,BLOC,.493)
        o.poutre(Y*17.796+v*4.97,Y*17.796,.073,CUIVRES[k],LAITON,.083)
        dangler(g,d,v*3.47+Y*17.374,u,8.52,3.717,1.578,"eba661")
    # Les contreforts de la première volée ferment la poche sous sa pente.
    for j in range(12):
        t=point(A,0.,A-L-(j+.5)*(2*A-2*L)/12.)
        h=max(.071,(j-.69)*4.6/12.)
        bloc(o,None,t+Y*h*.5,(3.081,h,(2*A-2*L)/12.+.025),PIERRES[(j+1)%7],BLOC,coupe=.0)
    for s in (-1,1):
        a=point(A+s*1.537,0.,A-L)
        b=point(A+s*1.537,0.,-A+L)
        c.face([a,b,b+Y*4.62],BLANC_CONTACT)
    q=point(A,0.,-A+L)
    c.bloc(q+Y*2.013,(3.071,4.099,.098),PIERRE,PLEIN)
