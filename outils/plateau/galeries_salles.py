"""Les deux traversées sous les crêtes. Lieux latéraux accessibles sans marche."""
from galeries_objets import *
from voutes_blender import *


def bassin(g,o,d,c,a,n,s):
    """Les jarres sont installées du côté de l'eau au bas des deux pentes."""
    h=min(5.533,a.h-1.6)
    p=a.point(s*(a.r-1.784))
    u=a.v*s
    v=u.cross(Y)
    axes=equerre(u)
    couleur=TONS[n][3]
    o.taille_douce(p-Y*.313,(4.639,1.916,2.369),couleur,GRÈS,axes,coupe=.221)
    c.bloc(p-Y*.307,(4.636,1.901,2.371),OMBRE,BLOC,axes)
    for i in (-1,1):
        o.bloc(p+Y*.721+u*(2.201*i),(.217,.238,2.196),OMBRE,BLOC,axes)
        o.bloc(p+Y*.721+v*(1.089*i),(4.569,.242,.206),OMBRE,BLOC,axes)
        o.fut(p+u*(i*1.963)-v*.781,p+u*(i*1.963)-v*.781+Y*h,.176,.107,BRONZE,CUIVRE,9)
    pale(o,p+Y*.687,v,u,2.1,4.292,TURQUOISE,ÉMAIL)
    for j in range(-2,3):
        t=p+u*(j*.668)-v*.69
        y=h-.733-abs(j)*.423
        o.fut(t,t+Y*y,.096,.073,ACIER,FER,8)
        o.fut(t+Y*y,t+Y*y+v*.266,.171,.118,DORE,LAITON,7)
        if j%2==0:
            d.courbe([t+Y*(y-(y-.688)*k*k)+v*(.244+.583*k)
                      for k in (0.,.134,.264,.428,.6,.77,.93,1.)],.027,EAU,LAMPE,8)
            for k in (0,1):
                anneau(d,t+v*.834+Y*.711,u,v,.141+.113*k,.011,FROID,ÉMAIL,17)
    cintre(o,p-v*.675+Y*(h-.692),u,v,1.874,1.054,.211,.416,TONS[n][4],BLOC,11,
           claveaux=True,cle=.066)
    g.eclairer(p+Y*2.636+v*.183,EAU,8.331,2.557)


def orgue(g,o,d,c,a,n,s):
    """Tuyaux d'orgue dans la lande. Aiguilles basaltiques sur le bord du marais."""
    p=a.point(s*(a.r-1.278))
    u=a.v*s
    v=u.cross(Y)
    e=equerre(u)
    o.taille_douce(p-Y*.362,(8.006,2.06,1.527),TONS[n][4],BLOC,e,coupe=.105)
    c.bloc(p+Y*.935,(8.065,4.494,1.571),OMBRE,BLOC,e)
    for k in range(-5,6):
        y=2.716+cos(k*.647)*.832+sin(k*1.623)*.528+.75
        t=p+u*(k*.679)
        o.fut(t+Y*.556,t+Y*y,.284,.192,TONS[n][3],GRÈS,7)
        for h in (.725,y-.282):
            disque(o,t+Y*h,Y,.288,.205,BRONZE if n==1 else ACIER,CUIVRE,7)
        o.fut(t+Y*y,t+Y*y+Y*.414,.187,.016,TONS[n][-1],LAMPE,6)
        d.bloc(t+v*.233+Y*1.378,(.059,1.129,.071),DORE,LAITON,e)
    for s in (-1,1):
        p0=p+v*.444+u*(s*3.85)
        d.fut(p0,p0+Y*4.452,.064,.043,DORE,LAITON,8)
    g.eclairer(p+v*.798+Y*2.88,TONS[n][-1],8.886,2.89)


def balance(g,o,d,c,a):
    """Au col nord, une pesée de la forêt et de la lande entre les deux portes."""
    p,u,v=a.p,a.u.normalized(),a.v
    axes=equerre(u)
    pivot=p+Y*9.382
    o.fut(pivot,p+Y*13.657,.314,.392,BRONZE,CUIVRE,9)
    o.taille_douce(pivot,(15.041,.583,.533),CUIR,BOIS,axes,coupe=.15)
    for s in (-1,1):
        t=pivot+v*(.314*s)
        insigne(d,1,t,u*s,.862,FEU_DOUX)
        o.poutre(pivot+Y*2.87,pivot+u*(6.872*s),.153,DORE,CUIVRE)
        for k in (-1,1):
            t=p+u*(8.72*s)+v*(k*6.538)
            c.bloc(t+Y*4.62,(1.24,9.273,1.194),OMBRE,BLOC,axes)
            o.fut(t-Y*.117,t+Y*9.2,.666,.378,"927854",GRÈS,9)
            for y in (.481,2.18,7.838,9.005):
                disque(o,t+Y*y,Y,.682,.262,TONS[1][5],ÉMAIL,9)
            o.poutre(t+Y*8.46,pivot+u*(6.718*s),.286,CUIR,BOIS)
        b=p+u*(s*6.322)+Y*(1.718+.521*s)
        c.bloc(b+Y*.391,(3.519,2.272,3.519),OMBRE,BLOC,axes)
        o.fut(b-Y*.484,b,.633,1.814,BRONZE,CUIVRE,24)
        anneau(d,b,X,Z,1.768,.089,DORE,LAITON,32)
        for i in range(3):
            angle=tau*i/3
            q0=b+radial(angle)*1.676
            t=pivot+u*(s*6.318)
            o.fut(q0,t,.042,.034,DORE,LAITON,6)
            for k in range(1,9):
                anneau(d,q0.lerp(t,k*.111),u if k%2 else v,Y,.079,.014,
                       OMBRE,FER,9,rayon_v=.127)
        if s==1:
            o.fut(b,b+Y*2.014,.183,.118,CUIR,BOIS,7)
            for i in range(10):
                t=b+radial(i*2.382)*(.657+.227*cos(i)) +Y*(1.954+.661*sin(i*1.72))
                o.poutre(b+Y*1.106,t,.113,CUIR,BOIS)
                o.boule(t,(.626,.581,.698),ANIS if i%2 else OLIVE,MOUSSE,7,4)
        else:
            for i in range(13):
                t=b+radial(i*2.382)*(.966+.178*cos(i))
                q=t+Y*(1.076+.481*sin(i*1.95))
                o.fut(t,q,.342,.241,TONS[1][2],ROC,7)
                o.fut(q,q+Y*.411,.239,.014,FEU_DOUX if not i%3 else "a36446",ÉMAIL,7)
        g.eclairer(b+Y*2.092-v*2.126,FEU_DOUX if s<0 else "bcf498",9.46,3.153)
        g.eclairer(pivot+u*(s*4.36)-Y*1.248,FEU_DOUX,12.37,3.215)
    for r in (2.264,3.166,3.441):
        anneau(o,p+Y*.028,X,Z,r,.036,DORE,LAITON,48)
    for j in range(12):
        t=radial(j*pi/6.)
        d.poutre(p+t*2.491+Y*.024,p+t*3.143+Y*.024,.031,OLIVE,ÉMAIL,.187)


def moulin(g,o,d,c,a):
    """Les eaux du marais longent l'axe du passage et l'enjambent par un aqueduc."""
    p,u,v=a.p,a.u.normalized(),a.v
    axes=equerre(u)
    t=a.point(6.418,4.252)
    c.bloc(t,(1.718,7.608,7.586),OMBRE,BLOC,axes)
    for s in (-1,1):
        m=t+u*(s*.76)
        for r,w,teinte in ((3.552,.217,CUIR),(3.317,.081,DORE),(1.134,.129,BRONZE),(.645,.204,CUIR)):
            anneau(o,m,v,Y,r,w,teinte,BOIS if teinte==CUIR else CUIVRE,32)
        for j in range(12):
            b=v*cos(tau*j/12)+Y*sin(tau*j/12)
            o.poutre(m+b*.557,m+b*3.436,.175,CHENE,BOIS,.234)
            disque(d,m+b*3.32+u*(s*.142),u,.081,.167,DORE,LAITON,7)
    for j in range(24):
        b=v*cos(tau*j/24)+Y*sin(tau*j/24)
        o.poutre(t+b*3.602-u*.933,t+b*3.602+u*.933,.129,CHENE,BOIS,.441)
    o.fut(t-u*1.669,t+u*3.691,.462,.538,ACIER,FER,12)
    disque(o,t-u*1.712,u,.721,.284,OMBRE,FER,12)
    insigne(d,3,t-u*1.897,v,.536,EAU)
    for s in (-1,1):
        b=t-u*1.269+v*(s*1.796)-Y*4.324
        o.bloc(b+Y*.406,(.791,.951,1.316),OMBRE,BLOC,axes)
        o.poutre(b,t-u*1.269,.421,CUIR,BOIS)
        c.bloc(b+Y*.891,(.684,2.184,.947),CUIR,BLOC,axes)
    b=a.point(6.671,.08)
    o.bloc(b,(4.031,.277,11.431),TONS[3][4],BLOC,axes)
    pale(o,b+Y*.149,v,u,11.047,3.719,TURQUOISE,ÉMAIL)
    for s in (-1,1):
        o.bloc(b+u*(s*1.951)+Y*.145,(.156,.267,11.267),ACIER,FER,axes)
        c.bloc(b+u*(s*1.953)+Y*.156,(.169,.282,11.29),ACIER,FER,axes)
    q=a.point(.017,8.243,2.336)
    o.bloc(q,(16.197,.651,1.562),TONS[3][3],BLOC,axes)
    for s in (-1,1):
        o.bloc(q+Y*.412+v*(s*.682),(16.161,.26,.282),ACIER,FER,axes)
        o.fut(p+v*2.338+u*(s*7.626),q+u*(s*7.626),.426,.276,ACIER,GRÈS,9)
        c.bloc(p+v*2.338+u*(s*7.626)+Y*4.,(.891,8.,.881),ACIER,BLOC,axes)
    for j in range(7):
        m=p+u*(5.921+.161*j)+v*3.144
        d.courbe([m+Y*8.371,m+v*.328+Y*8.124,m+v*.714+Y*6.112,m+v*.846+Y*.272],.035,
                 "629eb9" if j%2 else FROID,LAMPE if j%3==0 else ÉMAIL,6)
    for s in (-1,1):
        g.eclairer(t-u*2.315+v*(s*2.52),EAU,11.86,3.141)
    g.eclairer(q-Y*1.7,FROID,12.531,3.324)
    bassin(g,o,d,c,a,3,-1)


def halte(g,o,d,c,n,j,a):
    if n in (5,16,17):
        return souterrains(g,o,d,c,n,j,a)
    if n==1:
        if j==0:
            orgue(g,o,d,c,a,n,-1)
        elif j==1:
            balance(g,o,d,c,a)
        else:
            bassin(g,o,d,c,a,n,1)
    if n==3:
        if j==0:
            bassin(g,o,d,c,a,n,-1)
        elif j==1:
            moulin(g,o,d,c,a)
        else:
            orgue(g,o,d,c,a,n,1)
    if n in (1,3):
        signe=1 if j==0 else -1
        if j!=1:
            g.pose(BANQUE,"TalphaBenne",a.point(signe*(a.r-1.074)),a.angle+signe*pi/2)


def bouquets(g,o,d,c,a,n,s,champignons):
    """Lisière de concrétions ou colonie de champignons en gradins."""
    r=Random(round(a.s))
    p=a.point(s*(a.r-1.771))
    u=a.v*s
    v=u.cross(Y)
    axes=equerre(u)
    profondeur=min(1.411,a.r-5.751)
    o.taille_douce(p-Y*.411,(8.611,2.073,profondeur*2),TONS[n][4],ROC,axes,coupe=.332)
    c.bloc(p-Y*.382,(8.58,2.071,profondeur*2),OMBRE,BLOC,axes)
    for k in range(-6,7):
        ton=r.choice((TURQUOISE,"5a86a1","6a9c92","629397")) if not champignons else r.choice(
            ("99915c","77856e","885f56","9c744b"))
        t=p+u*(k*.606)+v*r.uniform(-.731,.236)
        h=r.uniform(1.784,min(5.123,a.h*.49))
        o.fut(t,t+Y*h,.469,.246 if champignons else .407,ton,ROC,7)
        c.fut(t,t+Y*h,.467,.247 if champignons else .403,OMBRE,FER,7)
        if champignons:
            e=r.uniform(.841,1.12)
            o.boule(t+Y*h,(e,e*.469,e),ton,MOUSSE,9,4)
            anneau(d,t+Y*(h-.178),X,Z,e*.89,.037,ANIS,LAMPE,17)
            for i in range(3):
                d.fut(t+Y*h+radial(i*2.39)*e*.494,t+Y*(h-.667)+radial(i*2.39)*e*.478,
                      .028,.009,OLIVE,MOUSSE,6)
        else:
            o.fut(t+Y*h,t+Y*(h+.894),.409,.018,TONS[n][-1] if k%4==0 else ton,ÉMAIL,7)
            for j in range(2):
                q0=t+v*(.477+.139*j)
                d.fut(q0+Y*.556,q0+Y*(h*(.45+.23*j))+u*((j-.5)*.371),
                      .157,.033,EAU if j else DORE,ÉMAIL,6)
    g.eclairer(p+Y*2.818+v*1.713,ANIS if champignons else EAU,9.221,3.519)


def treuil(g,o,d,c,a,n,s):
    p=a.point(s*(a.r-1.976))
    u=a.v*s
    v=u.cross(Y)
    e=equerre(u)
    h=min(6.853,a.h*.678)
    for i in (-1,1):
        t=p+u*(i*2.464)
        c.bloc(t+Y*h*.453,(.691,h+.933,1.561),OMBRE,BLOC,e)
        o.bloc(t-Y*.081,(.873,1.377,1.577),TONS[n][3],BLOC,e)
        for j in (-1,1):
            o.poutre(t+v*(j*.336),t+Y*h,.324,CHENE,BOIS)
        for y in (.743,2.347,h-.336):
            d.bloc(t+Y*y,(.461,.192,.933),BRONZE,CUIVRE,e)
        o.poutre(t+Y*(h-1.648),p+Y*h+u*(i*.601),.263,CUIR,BOIS)
    o.bloc(p+Y*h,(6.262,.418,.433),CHENE,BOIS,e)
    for i in (-1,1):
        t=p+Y*(h-.524)+v*(i*.283)
        disque(o,t,v,.413,.18,OMBRE,FER,14)
        disque(o,t+v*(.102*i),v,.188,.146,BRONZE,CUIVRE,9)
    b=p+Y*1.528
    c.bloc(b,(2.111,1.122,1.174),CUIR,BOIS,e)
    for i in (-1,1):
        for j in (-1,1):
            d.fut(b+u*(i*.971)+v*(j*.537),p+Y*(h-.514)+u*(i*.361)+v*(j*.217),.031,.031,CORDAGE,BOIS,7)
    o.taille_douce(b,(2.102,1.114,1.168),CHENE,BOIS,e,coupe=.047)
    for j in (-1,0,1):
        o.bloc(b+u*(j*.837),(.083,1.201,1.242),OMBRE,FER,e)
    g.eclairer(p+v*.93+Y*(h-.942),FEU_DOUX,7.728,2.697)


def astrolabe(g,o,d,c,a,n,s):
    """Le soleil du désert se lève côté sables. Sa mécanique se lit depuis les deux sens."""
    u,v=a.u.normalized(),a.v
    r=min(a.h*.235,4.35)
    p=a.point(0.,a.h*.597)
    for i in range(3):
        q0=u*cos(i*1.047)+v*sin(i*1.047)
        anneau(o,p,q0,Y,r*(1.-i*.138),.133,BRONZE if i!=1 else DORE,LAITON,38)
        for j in range(12):
            b=q0*sin(j*pi/6)+Y*cos(j*pi/6)
            d.poutre(p+b*r*(1.-i*.138),p+b*r*(.919-i*.138),.066,DORE,LAITON)
    o.boule(p,(r*.411,)*3,FEU_DOUX,LAMPE,12,8)
    for i in range(7):
        t=radial(tau*i/7)
        q0=p+t*(r+.852)+Y*(.933*sin(i*2.314))
        o.poutre(p+t*r*.514,q0,.057,DORE,LAITON)
        o.boule(q0,(.348,)*3,ACIER if i%2 else BRONZE,ÉMAIL,8,4)
    for i in (-1,1):
        t=a.point(i*(a.r-2.116))
        o.fut(t-Y*.431,t+Y*(a.h*.477),.671,.336,TONS[n][3],GRÈS,9)
        c.fut(t-Y*.421,t+Y*(a.h*.477),.657,.344,OMBRE,BLOC,9)
        o.poutre(t+Y*(a.h*.457),p+u*(i*r),.319,ACIER,FER)
        g.eclairer(p+v*(i*r*.753)-Y*1.8,"ffc164",17.312,4.276)
    o.fut(p,p+Y*(a.h*.481),.126,.287,BRONZE,CUIVRE,9)


def coquille(g,o,d,c,a,n,s):
    """Un éventail nacré, cinq cintres et des gongs d'épaisseurs différentes."""
    u,v=a.u.normalized(),a.v
    r=min(a.r-1.812,6.821)
    h=min(a.h*.407,6.191)
    for i in range(-2,3):
        t=a.point(0,h,4.633*i)
        e=.414+.092*cos(i*1.41)
        cintre(o,t,u,v,r,h*.649,e,.51,ALBATRE,GRÈS,17,claveaux=True,cle=.093)
        for k in (-1,1):
            b=t+u*(k*(r+.194))-Y*h
            c.fut(b-Y*1.557,b+Y*h,.317,.231,OMBRE,BLOC,8)
            o.fut(b-Y*1.571,b+Y*h,.331,.236,TONS[n][3],GRÈS,8)
            for y in (1.257,h-.223):
                disque(o,b+Y*y,Y,.386,.283,BRONZE,CUIVRE,9)
            if i%2==0:
                v0=b+Y*2.824
                insigne(d,16,v0-u*(k*.331),v*k,.546,FROID)
        l=.523+.174*(i+2)
        b=t+Y*(h*.441)
        disque(o,b,v,l,.189,BRONZE,CUIVRE,20)
        anneau(d,b+v*(.112*s),u,Y,.867*l,.047,DORE,LAITON,20)
        o.fut(b+Y*l,b+Y*(h*.723),.068,.046,DORE,LAITON,6)
    for k in (-1,1):
        g.eclairer(a.point(0,h*.732,k*6.66),EAU,13.881,3.737)


# L'ordre suit le passage de la tourbière au désert et les retours du lac.
# Les salles de jonction sont ménagées par galeries_noeuds.
METIERS={
    5:("mousses","orgue","bassins","pierres","soleil","treuil","bassins","mousses",
       "treuil",None,"coquille","orgue","treuil","coquille","pierres",None,"orgue",
       "soleil","treuil","pierres","soleil"),
    16:("orgue","mousses","coquille","bassins","pierres","coquille","treuil",
        "orgue","bassins","pierres",None),
    17:(None,"pierres","coquille","orgue",None),
}


def souterrains(g,o,d,c,n,j,a):
    motif=METIERS[n][j]
    signe=-1 if (j+n)%2 else 1
    if motif is None:
        return
    if motif in ("mousses","pierres"):
        bouquets(g,o,d,c,a,n,signe,motif=="mousses")
    else:
        recettes={"orgue":orgue,"bassins":bassin,"treuil":treuil,"soleil":astrolabe,"coquille":coquille}
        recettes[motif](g,o,d,c,a,n,signe)
    # Les détours se terminent sur les accessoires du métier voisin.
    if motif not in ("coquille","soleil"):
        p=a.point(-signe*(a.r-1.412),0.,1.211)
        g.pose(BANQUE,"TalphaBenne",p,a.angle-signe*pi/2)
        for i in range(3):
            m=a.point(-signe*(a.r-1.122),0.,-2.256+i*.916)
            g.pose(BANQUE,f"TalusTalpha{n}",m,a.angle-signe*pi/2,1.116+.342*i,distance=125)
        g.eclairer(p+a.u*signe+Y*2.146,TONS[n][-1],8.27,1.672)
    elif a.r>10.9:
        bouquets(g,o,d,c,a,n,signe,False)
        if motif=="soleil":
            treuil(g,o,d,c,a,n,-signe)
