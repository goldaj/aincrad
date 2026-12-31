"""Les cinq halles du cercle supérieur.

Galerie octogonale, siège à dossier chantourné, flèche de métal polychrome.
Les panneaux de l'octogone pivotent vers la rue de la couronne la plus proche.
"""
from karluin_tasses import *
from karluin_mine import passerelle

BATI="halles"
DETAIL="meneaux"
NOTES=("471f35","314554","7f412a","46305a","24514b")
BOIS_OMBRE="412d2c"
MELASSE="643931"
CUIVRES=("7c3334","31675f","914834","436579","897134")
PAS=tau/8.
H=4.147
R=4.274
Y0=Y*.316
T=R*cos(PAS*.5)


def jouer(o,d,c,r,i):
    v=-X if i%2 else X
    # À gauche et à droite, le coffre et le banc laissent un axe libre.
    p=v*2.248+Y0
    q=Y.cross(v)
    bloc(o,c,p+Y*.242,(2.374,.481,.686),CHOCOLAT,BOIS,q)
    bloc(o,c,p+v*.296+Y*.698,(2.417,.522,.141),BOIS_OMBRE,BOIS,q,.026)
    for k in (-1,1):
        a=p+q*1.126*k-v*.269+Y*.475
        d.poutre(a,a+Y*.236,.083,CUIVRES[i],BOIS)
        d.poutre(a+Y*.236,a+Y*.236+v*.649,.076,MELÈZE,BOIS)
        disque(d,a+Y*.234,v,.076,.129,BRONZE,LAITON,10)
    for j in range(3):
        q0=p+q*(j-1)*.719
        assise(d,q0+Y*.503-v*.026,(.681,.098,.514),melange(CUIVRES[i],1.319),ÉTOFFE,q,.039)
        assise(d,q0+Y*.813+v*.236,(.689,.336,.136),CUIVRES[i],ÉTOFFE,q,.048)
        d.bloc(q0+Y*.326-v*.349,(.688,.229,.054),NOTES[i],BOIS,equerre(q))
        rosace(d,q0+Y*.339-v*.381,q,Y,.093,CHANT,ÉMAIL,7)
    a=Y0-v*2.404
    bloc(o,c,a+Y*.501,(2.746,1.012,.913),NOTES[i],BOIS,q)
    bloc(o,c,a+Y*1.047,(2.915,.135,1.063),MELASSE,BOIS,q)
    for h in (.18,.82): frise(d,a+Y*h+v*.472,q,v,2.712,.139,OR,CHOCOLAT,13)
    for s in (-1,1):
        p=a+q*s*.884+Y*1.115
        if i in (0,1):
            verseuse(d,p,q,r.uniform(1.13,1.63),POTERIE[1+i])
            tasse(d,p-q*s*.347-v*.064,q,LAQUE if i==0 else PORCELAINE)
        elif i==2:
            caisse(d,p,(.697,.367,.479),q,False,PEAU)
            charbon(o,d,p+Y*.346,q,.663,.447,r,n=13,e=.103)
        elif i==3:
            pot(d,p,.324,.41,r.choice(ARGILES),True)
            gerbe(d,p+Y*.361,r,1.739,True,HOUBLON,19)
        else:
            for j in (-1,1):
                baril(d,p+q*j*.218,.491,.161,9,False,PEAU if s==1 else CHENE)
    p=a+Y*1.115
    if i<2:
        plat(d,p,.252)
        une_tarte(d,p+Y*.02,r,.215)
    else:
        lanterne(d,p+Y*.389,q,1.073,"ffce86")
    # Respirations et bacs sous les jours latéraux.
    for s in (-1,1):
        t=Y0-Z*2.748+X*1.469*s
        baril(d,t,.762,.319,10,True,CHOCOLAT)
        gerbe(d,t+Y*.698,r,2.121,True,HOUBLON)
        c.bloc(t+Y*.444,(.617,.876,.648),PIERRE,PLEIN)


def halle(g,i):
    n="Halle%d"%i
    o=motif(g,BATI,n)
    d=motif(g,DETAIL,"Etals%d"%i)
    c=g.contact(BATI,n)
    r=Random(550618+778*i)
    base=CUIVRES[i]
    bois=NOTES[i]
    h=H+(.537 if i in (1,3) else .0)
    # La fondation descend dans la pente, trois marches ouvrent côté rue.
    for t in (o,c):
        t.fut(-Y*1.513,Y0,R+.133,R+.133,FOYER if t is o else PIERRE,BLOC,8,angle=PAS*.5)
    disque(o,Y0-Y*.134,Y,R+.219,.144,PÂLE,GRÈS,16)
    disque(o,Y0+Y*.011,Y,2.854,.027,CHOCOLAT,BOIS,24)
    disque(o,Y0+Y*.024,Y,2.672,.023,MELÈZE,BOIS,24)
    for j in range(14):
        a=tau*j/14.
        q=Y0+radial(a)*1.13+Y*.035
        d.bloc(q,(.584,.019,.202),base,ÉMAIL,equerre(radial(a)))
    rosace(d,Y0+Y*.046,X,-Z,.731,base,ÉMAIL,8,OR)
    passerelle(o,d,c,Z*5.627+Y*.023,Z*3.982+Y*.318,2.83,.153,.562,False)
    for j in range(8):
        v=radial(PAS*j)
        u=Y.cross(v)
        q=v*T+Y0
        L=R*sin(PAS*.5)
        p=q-u*L
        axe_bois(o,d,p,u,h,.346,bois)
        c.bloc(p+Y*h*.5,(.381,h,.384),PIERRE,PLEIN,equerre(u))
        for y in (.238,1.203,h-1.08,h-.393):
            frettage(d,p+Y*y,u,.383,.146,BRONZE)
        a,b=q-u*L+Y*h,q+u*L+Y*h
        o.poutre(a,b,.327,bois,BOIS,.43)
        for k in (-1,1):
            p0=q+u*L*k+Y*(h-1.)
            o.poutre(p0,q+u*(L-.911)*k+Y*(h-.096),.143,PEAU,BOIS)
        cintre(d,q+Y*(h-.913),u,v,L-.188,.617,.131,.224,OR,LAITON,12)
        frise(d,q+Y*(h-.016)+v*.226,u,v,2.*L,.22,CHANT,base,15)
        if j==2: continue
        rambarde(o,c,p,p+u*2.*L,1.23,bois,1.028)
        if j%2==1 or j==6:
            t=q+Y*(h-.288)
            banne(o,t,u,2.881,.909,.611,base,7,True,ECRU,.076)
            jardiniere(d,q+Y*.971+v*.178,u,r,HOUBLON)
            for k in (-1,1):
                lierre(d,t+u*k*1.13+v*.236,u,v,r,r.uniform(.81,1.711),.529,brins=2)
        else:
            t=q+Y*(h-.174)+v*.533
            o.poutre(t,t-v*.536,.097,FER_BRUNI,FER)
            lanterne(d,t-Y*.471,u,1.087,LAIT)
            d.poutre(t,t-Y*.247,.038,BRONZE,LAITON)
    # Brisis de cuivre entre la saillie et la chambre d'évent.
    p=Y0+Y*h
    w=2.374+.46*i
    for j in range(16):
        a,b=[radial(k*pi/8) for k in (j,j+1)]
        for k,(ray,y1,r2,y2) in enumerate([(5.061,-.144,3.713,.416),(3.713,.416,1.381,w-.963),
                                          (1.381,w-.963,1.278,w-.731)]):
            s,t,q,z=p+a*ray+Y*y1,p+b*ray+Y*y1,p+a*r2+Y*y2,p+b*r2+Y*y2
            o.face([s,q,z,t],melange(base,1.+.119*sin(3.128*j+k)),CUIVRE)
            o.face([s-Y*.121,t-Y*.121,z-Y*.121,q-Y*.121],CHOCOLAT,BOIS)
            c.face([s,q,z,t],PIERRE)
            o.poutre(s,q,.082,OR,LAITON)
            if k!=1: o.poutre(s,t,.168,BOIS_OMBRE,BOIS)
            if k==1:
                for m in range(3):
                    d.poutre(s.lerp(q,(m+.616)/3.),t.lerp(z,(m+.616)/3.),.043,melange(base,1.16),CUIVRE)
    for j in range(8):
        v=radial(j*PAS)
        u=Y.cross(v)
        q=p+Y*(w-.728)+v*1.006
        o.bloc(q+Y*.488,(.861,.977,.169),CHAUDS[i%5],LAMPE,equerre(u))
        for k in (-1,0,1):
            t=q+u*k*.412+v*.089
            d.poutre(t,t+Y*1.019,.091,bois,BOIS)
    disque(o,p+Y*(w-.723),Y,1.323,.212,BOIS_OMBRE,BOIS,16)
    coupole(o,p+Y*(w+.183),1.324,.838,base,16,5,OR)
    disque(o,p+Y*(w+1.434),Y,.061,1.181,OR,LAITON,10)
    anneau(o,p+Y*(w+1.88),X,Y,.427,.051,OR,LAITON,17)
    rosace(d,p+Y*(w+1.88),X,Y,.347,base,ÉMAIL,5,MELÈZE)
    for j in range(5):
        a=p-Y*.702+radial(tau*j/5.)*1.029
        d.poutre(a,a+Y*.732,.024,BRONZE,LAITON)
        lanterne(d,a-Y*.338,X,.827,LAIT)
    jouer(o,d,c,r,i)
    g.ajouter(BATI,o,c)
    g.ajouter(DETAIL,d)


def construire(racine,nom):
    g=Fabrique(nom,"karluin",racine)
    relief=lecture(racine)
    nb=0
    for typ,x,z,w,e,a in relief.plan["batiments"]:
        if typ!="kiosque" or hypot(x,z)>300.: continue
        i=nb
        halle(g,i)
        y=relief.hauteur(x,z)
        if hypot(x,z)<226. or hypot(x,z)>248.5: a+=pi
        p=point(x,y,z)
        v=radial(a+pi*.5)
        m=p+v*5.627
        assert abs(relief.hauteur(m.x,m.z)-y)<.034,(i,p,m)
        g.pose(BATI,"Halle%d"%i,p,a)
        g.pose(DETAIL,"Etals%d"%i,p,a,1.,151)
        g.eclairer(p+Y*3.391,"ffc577",7.491,2.123)
        nb+=1
    assert nb==5
    g.finir(Y*3.24,13.3,appuis=[BATI])
