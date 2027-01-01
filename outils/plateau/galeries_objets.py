"""Petites constructions du 006. Une banque de détails près des axes souterrains."""
from fabrique_blender import *
from voutes_blender import profil

BANQUE="galeries_talpha_parures"
OMBRE="32333e"
CUIR="724a35"
BRONZE="b87645"
DORE="dab368"
OLIVE="628356"
ANIS="b1c66b"
TURQUOISE="377983"
ALBATRE="dbd3bc"
ACIER="637080"
EAU="70cae1"
FROID="9beef3"
FEU_DOUX="ffc470"

# Roche, dalle, clef de voûte, montants, joint de sol, émail et lanterne.
TONS={
    1:("a47754","957664","804831","b68d68","765044","50816f","ffd88f"),
    3:("716d72","716a64","334b58","799494","433d4d","32748a","91e3ef"),
    5:("686074","736c72","39435a","8d827c","4b4055","466b7b","ffbc73"),
    16:("657e8c","678383","294a67","a99b79","385764","428793","83d7f0"),
    17:("646c90","6b7186","334e64","838ab0","404668","5ca9bf","a7d2fc"),
}
FORMES={1:0,3:1,5:2,16:2,17:1}


def insigne(o,n,p,u,r,ton):
    """Branche de la lande, eau des marais, soleil du désert, coquille ou vasque."""
    v=u.cross(Y)
    disque(o,p,v,r,.104*r,OMBRE,FER,10)
    anneau(o,p+v*.046*r,u,Y,r*.911,r*.047,DORE,LAITON,20)
    a=p+v*.109*r
    if n==1:
        o.poutre(a-Y*r*.722,a+Y*r*.625,.063*r,DORE,LAITON)
        for i in range(3):
            for s in (-1,1):
                b=a+Y*((i-1)*r*.321)
                t=b+u*(s*(.53-.063*i)*r)+Y*(r*.259)
                o.poutre(b,t,.114*r,ton,ÉMAIL)
        disque(o,a+Y*r*.615,v,.107*r,.089*r,ton,LAMPE,8)
    if n==3:
        for i in range(-1,2):
            o.courbe([a+u*(j*.208*r)+Y*((i*.343+.092*sin(j*1.447))*r)
                      for j in range(-3,4)],.041*r,ton if i==0 else DORE,LAMPE if i==0 else LAITON,6)
    if n==5:
        disque(o,a,v,.311*r,.09*r,ton,LAMPE,8)
        for i in range(8):
            b=u*cos(i*pi/4)+Y*sin(i*pi/4)
            o.poutre(a+b*r*.435,a+b*r*.709,.062*r,DORE,LAITON)
    if n==16:
        for i in range(-3,4):
            t=i*.416
            o.poutre(a-Y*(.53*r),a+u*(.65*r*sin(t))+Y*((cos(t)-.27)*r),.083*r,
                     DORE if i%2 else ton,LAITON if i%2 else LAMPE)
    if n==17:
        for i in (-1,1):
            o.poutre(a+u*i*.608*r,a+u*i*.404*r-Y*.404*r,.083*r,DORE,LAITON)
        for y in (0,-.415):
            o.poutre(a-u*(.673+y*.588)*r+Y*y*r,a+u*(.673+y*.588)*r+Y*y*r,.09*r,ton,ÉMAIL)
        o.fut(a+Y*.212*r,a+Y*.675*r,.128*r,.019*r,ton,LAMPE,7)


def arche(o,c,n):
    """Clefs et claveaux séparés. L'intrados porte en retrait du gabarit de marche."""
    _,_,_,pierre,_,email,lueur=TONS[n]
    for s in (-1,1):
        p=X*(s*4.183)
        c.bloc(p+Y*2.186,(.653,4.886,.789),OMBRE,BLOC)
        o.taille_douce(p+Y*2.195,(.616,4.927,.619),pierre,BLOC,coupe=.129)
        for y,h,t in ((.287,.753,OMBRE),(.741,.181,email),(4.012,.261,email),(4.415,.407,pierre)):
            o.taille_douce(p+Y*y,(.82,h,.879),t,BLOC,coupe=.115)
        for z in (-1,1):
            t=p+Z*(z*.324)
            if n==1:
                o.fut(t+Y*.866,t+Y*3.905,.189,.128,CUIR,BOIS,9)
                for k in range(3):
                    disque(o,t+Y*(1.231+k*.264),Y,.217,.092,DORE,LAITON,9)
            elif n in (3,17):
                for i in (-1,1):
                    b=t+X*(i*.141)
                    o.fut(b+Y*.793,b+Y*3.975,.081,.052,ACIER,FER,8)
                o.bloc(t+Y*2.216,(.043,2.567,.043),lueur,LAMPE)
            else:
                o.poutre(t+Y*.816,t+Y*4.086,.146,CUIR,BOIS)
                o.poutre(t+Y*3.341,t+Y*4.628-X*(s*.741),.176,CUIR,BOIS)
        for y in (.882,3.825):
            o.bloc(p+Y*y,(.713,.11,.828),BRONZE,LAITON)
    pts=profil(FORMES[n],4.5,6.38)[2:-2]
    for i,((x,y),(xx,yy)) in enumerate(zip(pts,pts[1:])):
        p=point(x,y,0.)
        q=point(xx,yy,0.)
        a=p.lerp(q,.007)
        b=q.lerp(p,.007)
        v=(b-a).normalized()
        u=v.cross(Z)
        e=.244 if FORMES[n]==1 else .414 if i%2 else .368
        # La portée s'ouvre au-dessus des dalles. Les fers sont noyés dans le joint.
        o.bloc((a+b)*.5+u*(e*.47),((b-a).length,e,.616),
               melange(pierre,.844+.219*(i%2)),BLOC,(v,u,-Z))
        for s in (-1,1):
            o.poutre(a+u*.111+Z*(s*.322),b+u*.111+Z*(s*.322),.083,email,ÉMAIL,.16)
    o.taille_douce(Y*6.101,(.724,.821,.871),OMBRE,FER,coupe=.117)
    for s in (-1,1):
        insigne(o,n,Y*6.001+Z*(.431*s),X*s,.392,lueur)


def lampe(o,n):
    *_,email,lueur=TONS[n]
    p=Z*.284
    o.bloc(Y*.061+Z*.038,(.373,1.592,.15),OMBRE,FER)
    o.poutre(-Y*.609,p+Y*.178,.109,CUIR,BOIS)
    o.fut(p-Y*.316,p+Y*.299,.153,.197,lueur,LAMPE,7)
    for i in range(5):
        d=radial(tau*i/5)
        o.fut(p-Y*.327+d*.182,p+Y*.339+d*.211,.019,.013,BRONZE,LAITON,6)
    for s in (-1,1):
        t=p+Y*(s*.341)
        disque(o,t,Y,.245,.097,email,ÉMAIL,10)
        o.fut(t,t+Y*(s*.182),.217,.076,DORE,LAITON,10)
    anneau(o,p+Y*.543,X,Y,.123,.021,DORE,CUIVRE,12)

def gres(o,n):
    r=Random(471*n+16)
    for i in range(5):
        e=r.uniform(.288,.669)
        p=point((i-2)*.314,r.uniform(-.094,.147),r.uniform(-.127,.126))
        o.boule(p,(e,.588*e,.713*e),melange(TONS[n][0],r.uniform(.547,1.33)),ROC,6,3)
    if n in (1,3):
        for i in range(17):
            t=point(r.uniform(-.633,.633),.108,r.uniform(.026,.236))
            a=r.uniform(.127,.528)
            b=t+radial(i*2.39)*a+Y*(.597*a)
            o.fut(t,b,r.uniform(.044,.094),.006,OLIVE if i%2 else ANIS,MOUSSE,5)
    else:
        for i in range(7):
            t=point(r.uniform(-.537,.537),.168,r.uniform(.042,.291))
            b=t+Y*r.uniform(.232,.817)+radial(i*2.39)*.247
            o.fut(t,b,.069,.081,TONS[n][5],ÉMAIL,5)
            o.fut(b,b+(b-t)*.241,.083,.01,TONS[n][6] if i%2 else EAU,LAMPE,5)


def urnes(o):
    for i in range(3):
        p=point((i-1)*.551,-.117,.18 if i==1 else 0.)
        h=.783 if i==0 else .533+.286*i
        coupes=((0.,.132),(.319,.263),(.697,.237),(.849,.127),(.94,.124),(1.,.168))
        for j,((y,r),(t,k)) in enumerate(zip(coupes,coupes[1:])):
            o.fut(p+Y*y*h,p+Y*t*h,r,k,("9c5439","387674","d79163")[i] if j!=3 else DORE,TERRE,10,cap=False)
        disque(o,p+Y*(h-.026),Y,.143,.019,OMBRE,FER,10)
        for s in (-1,1):
            anneau(o,p+Y*h*.72+X*(s*.218),X,Y,.107,.027,BRONZE,TERRE,12)
        for y in (.481,.564):
            anneau(o,p+Y*h*y,X,Z,.253-(y-.481)*.143,.019,ALBATRE,ÉMAIL,14)


def racines(o):
    r=Random(6494)
    for i in range(8):
        p=point(r.uniform(-1.6,1.6),.089,0.)
        h=r.uniform(.746,2.973)
        pts=[p+Y*(-h*j/5)+X*(.367*sin(i+j*.957))+Z*(.168+.113*cos(j*3.23)) for j in range(6)]
        o.courbe(pts,[.094,.088,.071,.061,.041,.016],CUIR,BOIS,6,lisser=True)
        for j in (2,4):
            q=pts[j]
            t=q+X*(r.choice((-1,1))*.274)-Y*.385+Z*.118
            o.poutre(q,t,.047,CUIR,BOIS)
            o.boule(t,(.109,.185,.049),OLIVE if i%2 else ANIS,MOUSSE,5,3)


def aiguilles(o):
    r=Random(8867)
    for i in range(12):
        p=point(r.uniform(-1.389,1.389),.096,r.uniform(-.364,.364))
        h=r.uniform(.352,1.854)
        o.fut(p-Y*h,p,.016,.147,"8b969c" if i%2 else ACIER,ROC,6)
        if i%3==0:
            o.boule(p-Y*h,(.034,.063,.034),EAU,LAMPE,5,3)


def chariot(o,c):
    o.bloc(Y*.418,(1.967,.196,1.095),CUIR,BOIS)
    c.bloc(Y*.565,(2.,1.183,1.288),CUIR,BOIS)
    for i in (-1,1):
        for j in range(4):
            y=.575+.151*j
            o.bloc(Y*y+Z*(i*.576),(1.942,.131,.086),CHENE,BOIS)
            o.bloc(Y*y+X*(i*.967),(.091,.137,1.152),CUIR,BOIS)
        for k in (-1,1):
            p=X*(k*.619)+Z*(i*.653)+Y*.302
            disque(o,p,Z,.324,.113,OMBRE,FER,12)
            disque(o,p+Z*(.051*i),Z,.202,.045,BRONZE,CUIVRE,9)
            o.bloc(X*(k*.901)+Z*(i*.596)+Y*.816,(.093,.736,.126),OMBRE,FER)
    for i in range(7):
        a=point(-.724+.237*i,.863,.197*cos(2.314*i))
        o.boule(a,(.32,.31,.334),"857361",ROC,6,3)


def banque(g,voies):
    def lot(nom):
        return g.lot(BANQUE,nom,"Petites pieces",modele=True)

    for n in voies:
        o=lot(f"ArcheTalpha{n}")
        c=g.contact(BANQUE,o.nom)
        arche(o,c,n)
        g.ajouter(BANQUE,o,c)
        o=lot(f"FilonTalpha{n}")
        filon(o,n)
        g.ajouter(BANQUE,o)
        o=lot(f"FlammeTalpha{n}")
        lampe(o,n)
        g.ajouter(BANQUE,o)
        o=lot(f"TalusTalpha{n}")
        gres(o,n)
        g.ajouter(BANQUE,o)
    for nom,f in (("TalphaJarres",urnes),("TalphaRacines",racines),("TalphaAiguilles",aiguilles)):
        o=lot(nom)
        f(o)
        g.ajouter(BANQUE,o)
    o=lot("TalphaBenne")
    c=g.contact(BANQUE,o.nom)
    chariot(o,c)
    g.ajouter(BANQUE,o,c)

def filon(o,n):
    """Des lames de minerai dans la roche, avec une cassure propre à chaque région."""
    r=Random(n*731)
    for k in range(-4,5):
        e=r.uniform(.433,1.091)
        p=X*(k*.421)+Y*(.423*sin(k*.921)+.15*r.random())
        v=Y*e+X*.296+Z*.057
        o.fut(p-v,p+v,.271,.126,melange(TONS[n][2],.924+r.random()*.423),ROC,6)
        o.fut(p-v*.787+Z*.229,p+v*.786+Z*.145,.047,.012,
              TONS[n][-1] if k%4==0 else TONS[n][5],LAMPE if k%4==0 else ÉMAIL,6)
    if n in (1,3):
        for i in (-1,1):
            o.fut(X*(i*1.798)-Y*1.171,X*(i*1.798)+Y*1.283,.086,.093,ACIER,FER,6)
        for y in (-1.145,1.227):
            o.bloc(Y*y,(3.719,.182,.276),CUIR,BOIS)
        insigne(o,n,Z*.354,X,.503,TONS[n][-1])
