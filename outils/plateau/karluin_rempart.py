"""Chemin de ronde du dédale. Les appuis et les joints suivent la V1.

Au pied de la paroi les prises restent visibles depuis le sud. La volée
latérale constitue le passage jouable à pied. Le chemin du haut passe entre
les deux parapets, en retrait du sommet des créneaux.
"""
from karluin_fut import *
from karluin_cristal_plan import MARCHES

MUR=point(3585.21,17.,-3215.55)
REGARD=point(3360.,35.4,-3360.)
BLEU_MUR="455d72"
TERRE_MUR="615c62"
GRÈGE="7f7d80"
CUIVRE_USÉ="9c674b"
DALLES=("63778b","566574","7b8191","54627d","617089","6b7783","53677f")


def profil_de_ronde(d):
    # Le dernier bout de la galerie recouvre le seuil de pierre. La marche
    # de contrôle s'arrête environ trois mètres avant les battants de bois.
    route=d["voies"][10][146:192]+[[3161.93,-3491.04]]
    assert len(route)==47 and route[24]==[3360,-3360]
    points=[]
    for j,(x,z) in enumerate(route):
        points.append(point(x,17.,z))
    n=MARCHES
    assert sum(n.values())==106
    for j,p in enumerate(points):
        p.y+=18.4*sum(n.get(i,0) for i in range(j))/106.
    normes=[]
    for a,b in zip(points,points[1:]):
        f=b-a
        f.y=0.
        assert (b.y-a.y)/f.length<.51
        normes.append(f.normalized().cross(Y))
    normes=[normes[0]]+normes+[normes[-1]]
    ret=[]
    for j,p in enumerate(points):
        u=(normes[j]+normes[j+1]).normalized()
        t=3.128
        if j==0: t=2.721
        if j>=44: t=2.851
        ret.append((p,u,t/u.dot(normes[j])))
    return ret,n


def joints(o,d,c,marches,debut,fin,numero):
    a,u,l=debut
    b,v,w=fin
    delta=b-a
    delta.y=0.
    m=marches or max(2,round(delta.length/1.26))
    # Les marches traversent tout le tablier. Les deux appuis se partagent
    # l'arête aux coudes, y compris au palier devant les prises.
    h=Y*((b.y-a.y)/m)
    for k in range(m):
        e=k/m
        f=(k+1)/m
        t=a.lerp(b,e)
        s=a.lerp(b,f)
        i=(u*l).lerp(v*w,e)
        j=(u*l).lerp(v*w,f)
        p0,p1,p2,p3=t-i,t+i,s+j,s-j
        c.face([p0,p1,p2,p3],PIERRE,PLEIN)
        c.face([p3-Y*.63,p2-Y*.63,p1-Y*.63,p0-Y*.63],PIERRE,PLEIN)
        q0,q1=p0+h,p1+h
        if marches:
            o.face([p0,p1,q1,q0],OMBRE,BLOC)
            o.poutre(q0,q1,.048,PIERRE,GRÈS,.037)
        for g in range(3):
            x0,x1=g/3.,(g+1)/3.
            aa=q0.lerp(q1,x0)
            bb=q0.lerp(q1,x1)
            cc=p3.lerp(p2,x1)
            dd=p3.lerp(p2,x0)
            o.face([aa,bb,cc,dd],DALLES[(k*7+g*43+numero*11+k//2)%7],GRÈS)
            if not marches:
                d.poutre(aa,bb,.018,ONYX,BLOC,.013)
                d.poutre(bb,cc,.019,ONYX,BLOC,.012)
        for s in (-1,1):
            x=t+s*i+h
            y=b.lerp(a,1.-f)+s*j
            z0=x-h-Y*.641
            z1=y-Y*.641
            o.face([x,y,z1,z0],BLEU_MUR,GRÈS)
            o.poutre(x-s*i*.193+Y*.006,y-s*j*.193+Y*.006,.026,PIERRE,GRÈS,.137)
            if k%4==0:
                u1=x-s*i*.194
                o.poutre(u1+Y*.027,u1-s*i*.097+Y*.027,.049,BRONZE,LAITON,.117)
        o.face([p0-Y*.636,p3-Y*.636,p2-Y*.636,p1-Y*.636],ONYX,BLOC)
    for s in (-1,1):
        p=a+s*u*l
        q=b+s*v*w
        o.poutre(p-Y*.592,q-Y*.592,.146,BRONZE,LAITON,.367)
        if numero==0: continue
        if numero in [23,24] and s>0: continue
        parapet(o,d,c,p,q,numero,s)


def parapet(o,d,c,p,q,k,s):
    longueur=(q-p).length
    t=q-p
    t.y=0.
    t.normalize()
    u=t.cross(Y)*s
    n=max(1,round(longueur/1.317))
    c.face([p-Y*.143,q-Y*.143,q+Y*1.04,p+Y*1.04],PIERRE)
    o.poutre(p+Y*.266,q+Y*.266,.747,OMBRE,BLOC,.453)
    o.poutre(p+Y*.644,q+Y*.644,.167,PIERRE,GRÈS,.592)
    o.poutre(p+Y*.726,q+Y*.726,.049,BRONZE,LAITON,.477)
    for j in range(n):
        a=p.lerp(q,(j+.5)/n)
        h=1.061+.193*cos(j+k*1.33+s)
        if j%2==0 and k>6: h+=.45
        l=longueur/n-.018
        moellon(o,a+Y*.369,l,.477,.497,t,DALLES[(j+3*k)%7],.047,j+k)
        if (j+k)%3:
            moellon(o,a+Y*(.686+.5*(h-.686)),l*.802,h-.686,.467,t,GRÈGE,.061,k)
            assise(d,a+Y*h,(l*.881,.131,.552),PIERRE,GRÈS,t,.026)
        else:
            d.poutre(a-t*l*.484+Y*1.018,a+t*l*.484+Y*1.018,.083,FER_NOIR,FER)
            for s0 in (-1,1):
                q0=a+t*l*s0*.309
                d.poutre(q0+Y*.723,q0+Y*1.038,.082,BRONZE,LAITON)
        if (j+k*3+s)%5==0:
            b=a-u*.271+Y*.359
            disque(d,b,-u,.186,.078,CUIVRE_USÉ,LAITON,10)
            disque(d,b-u*.041,-u,.099,.063,CLAIR,ÉMAIL,7)


def pont(g,o,d,c,debut,fin,i):
    a,u,l=debut
    b,v,w=fin
    delta=b-a
    delta.y=0.
    longueur=delta.length
    t=delta.normalized()
    y=17.
    if i<7:
        # Le premier ouvrage est plein, avec des joues qui suivent la pente.
        for s in (-1,1):
            p=a+u*(l-.162)*s
            q=b+v*(w-.162)*s
            if max(p.y,q.y)<17.19: continue
            t0,t1=point(p.x,16.76,p.z),point(q.x,16.76,q.z)
            for obj in (o,c): obj.face([t0,t1,q,p],TERRE_MUR,BLOC)
            nb=max(2,round(longueur/2.781))
            for j in range(nb):
                x=p.lerp(q,(j+.5)/nb)
                h=(x.y-17.)-.657
                if h<=.071: continue
                m=ceil(h/1.211)
                for k in range(m):
                    q0=point(x.x,16.91+(k+.5)*h/m,x.z)
                    moellon(d,q0,longueur/nb-.027,h/m-.017,.378,t,
                            DALLES[(k+j+i)%7],.081,k+j)
        if i==6:
            bloc(o,c,b-Y*9.336,(.443,17.886,5.984),BLEU_MUR,BLOC,t,.0)
        return
    if i==45: return
    q=point(a.x,y,a.z)
    v0=t.cross(Y)
    # Piles à talons. Les voûtes laissent passage sous le tablier.
    bloc(o,c,q+Y*8.944,(2.09,18.066,5.916),BLEU_MUR,BLOC,t,.073)
    for h,lx,h0,lz,col in [(.181,3.892,.591,7.26,ONYX),(.661,3.434,.51,6.917,GRÈGE),
                        (1.021,3.17,.399,6.664,PIERRE),(12.716,2.669,.431,6.548,CLAIR),
                        (13.037,2.914,.286,6.758,ONYX),(17.471,3.776,.592,6.513,CLAIR)]:
        bloc(o,c,q+Y*h,(lx,h0,lz),col,GRÈS,t,.069)
    for s in (-1,1):
        p=q+v0*s*2.983
        for j in range(9):
            moellon(o,p+Y*(1.231+(j+.5)*1.24),1.843,1.219,.371,t,DALLES[(j+i+s)%7],.087,j)
        assise(o,p+Y*10.267+v0*s*.186,(1.12,3.161,.182),ONYX,BLOC,t,.032)
        trame(d,p+Y*10.267+v0*s*.304,t*s,v0*s,2.17,i,VELIN,LAITON)
        if (i+s)%6==0:
            t0=p+Y*12.193+v0*s*.613
            flamme(d,t0,t*s,v0*s,1.36,5.767,"853c44" if s>0 else "403957",VELIN,.3)
            for w0 in (-1,1):
                d.poutre(t0+t*.616*w0,t0+t*.616*w0-v0*s*.648,.058,BRONZE,LAITON)
    if longueur>=4.991:
        centre=q+t*longueur*.5
        portee=longueur-2.039
        levee=min(portee*.507,4.117)
        voute(o,c,centre,t,portee,13.191,levee,5.927,17.825,TERRE_MUR,16,.468)
        for s in (-1,1):
            x=centre+v0*s*3.018+Y*13.19
            cintre(o,x,t,v0,.5*portee+.143,levee+.243,.351,.377,GRÈGE,GRÈS,17,claveaux=True,cle=.168)
            d.poutre(x-t*(portee*.5)+Y*4.144,x+t*(portee*.5)+Y*4.144,.103,GRÈGE,GRÈS,.228)
    if i%2==0:
        s=(-1 if i%4==0 else 1)
        p0=a+u*s*(l-.067)
        borne(g,o,d,p0,t,i,1.979,NEIGE if i%6 else SAFRAN)
    if i in (12,18,29,36,41):
        q=a+Y*.006
        for s in (-1,1):
            colonne(o,c,q+u*s*2.779,.447,3.922,GRÈGE,False,14)
            t0=q+u*s*2.706+Y*3.674
            dangler(g,d,t0+t*.581,u,6.036,1.927,1.223,SAFRAN if i%2 else NEIGE)
            o.poutre(t0+Y*.374,t0+t*.611+Y*.374,.093,BRONZE,LAITON)
        cintre(o,q+Y*3.778,u,t,2.406,2.037,.539,.826,CLAIR,GRÈS,19,claveaux=True,cle=.319)
        cintre(d,q+Y*3.778,u,t,2.449,2.071,.079,.951,BRONZE,LAITON,19)
        o.bloc(q+Y*6.447,(1.32,.513,1.31),ONYX,BLOC,equerre(u))
        o.boule(q+Y*6.826,(.314,.461,.314),BRONZE,LAITON,12,8)


def prises(g,o,d,c):
    # Le dernier pan se retourne au nord de l'arrivée. La terre au pied
    # de la paroi se prolonge jusqu'à la tranche de nuages de l'est.
    ancrage=MUR-Z*4.16
    rayon=4838.52
    extremite=sqrt(rayon*rayon-ancrage.z**2)-ancrage.x
    longueur=extremite+8.8
    q=ancrage+X*(extremite-8.8)*.5
    r=Random(550083)
    bloc(o,c,q+Y*9.538-Z*1.63,(longueur,19.65,3.26),ONYX,BLOC,X,.02)
    for j in range(17):
        nb=14 if j%2 else 15
        for k in range(nb):
            t=q+Y*(.566+j*1.129)+X*((k+.5)/nb-.5)*longueur
            moellon(o,t+Z*.019,longueur/nb-.029,1.112,.458,X,r.choice(DALLES),.076,k+18*j)
    for j in range(2):
        haut=18.951+j*.464
        assise(o,q+Y*haut-Z*1.473,(longueur+.257,.456,3.949),[CLAIR,GRÈGE][j],GRÈS,X,.043)
    merlons(o,c,q+Y*19.639-Z*.667,X,longueur,1.32,.82,GRÈGE,nb=18)
    for k in range(7):
        a=q+X*(k-3)*(longueur-2.51)/6.
        if abs(a.x-MUR.x)<3.: continue
        colonne(o,c,a+Z*.14,.794,18.816,GRÈGE,False,14)
        frise(d,a+Y*12.841+Z*1.077,X,Z,1.42,.362,BRONZE,BLEU_MUR)
    for j in range(33):
        a=ancrage+Y*(.46+j*.536)+Z*.297+X*((1 if j%2 else -1)*.447+sin(.613*j)*.241)
        moellon(d,a,r.uniform(.314,.549),r.uniform(.146,.241),r.uniform(.232,.44),
                 X,r.choice(("918a76","91887e","988f7e","837563")),.046,j)
    for s in (-1,1):
        t=ancrage+X*s*2.03+Z*.361+Y*3.786
        dangler(g,d,t+Z*.431,X,6.184,2.14,1.572,SAFRAN)
        d.poutre(t+Y*.471-Z*.113,t+Y*.471+Z*.537,.13,FER_NOIR,FER)
    t=MUR+X*11.024+Z*2.181
    # Éperon détaché à l'extrémité de l'escalier.
    colonne(o,c,t,1.46,7.411,GRÈGE,True,16)
    for j in range(3):
        q0=MUR+Z*1.857-X*(6.284+j*1.421)
        moellon(o,q0+Y*(.243+j*.357),1.434,.727+j*.713,1.717,X,GRÈGE,.15,j)
        c.bloc(q0+Y*(.243+j*.357),(1.428,.726+j*.713,1.717),PIERRE)


def belvedere(g,o,d,c,lignes):
    q,u,w=lignes[24]
    t=Y.cross(u)
    avant=lignes[23][0]+lignes[23][1]*lignes[23][2]
    apres=lignes[25][0]+lignes[25][1]*lignes[25][2]
    m=q+u*w
    p=m+u*3.651
    # Le tablier se dilate sur la droite du virage. La dalle triangulée
    # rejoint exactement les trois sommets du parapet occidental.
    bord=[avant]+[p+u*6.267*cos(j*pi/16.)+t*6.267*sin(j*pi/16.) for j in range(-8,9)]+[apres]
    for j,(a,b) in enumerate(zip(bord,bord[1:])):
        o.face([m,b,a],DALLES[(j*31+2)%7],GRÈS)
        c.face([m,b,a],PIERRE,PLEIN)
        o.face([a,b,b-Y*.881,a-Y*.881],GRÈGE,GRÈS)
        o.face([m-Y*.881,a-Y*.881,b-Y*.881],TERRE_MUR,BLOC)
        d.poutre(m+Y*.006,a+Y*.006,.019,BRONZE,LAITON,.061)
        o.poutre(a-Y*.729,b-Y*.729,.117,BRONZE,LAITON,.193)
        balustre(o,d,c,a,b,"876651",1.097)
        if j in [1,5,12,16]:
            x=a if j<9 else b
            borne(g,o,d,x,t,j,1.97,SAFRAN)
            colonne(o,c,x-u*.768-Y*18.4,.849,17.713,CLAIR,False,14)
            o.poutre(x-Y*.772,x-u*3.061-Y*4.381,.438,BLEU_MUR,BLOC,.644)
    for r in [1.777,2.411,2.578,3.396]:
        ceinture(d,p+Y*.011,r,.034,BRONZE,LAITON,40)
    for j in range(8):
        v=radial(j*pi*.25)
        q0=p+v*2.412+Y*.017
        for s in (-1,1):
            t0=q0+Y.cross(v)*.391*s
            d.face([q0-v*.63,t0,q0+v*.897],VELIN if j==0 else PIERRE,ÉMAIL)
    # Deux piles gardent le cadrage sur le ciel. De l'autre côté,
    # les rainures de la table d'orientation indiquent les trois routes.
    for s in (-1,1):
        a=p+t*s*4.721
        colonne(o,c,a,.559,4.217,PIERRE,False,16,True)
        assise(o,a+Y*4.313,(1.681,.387,1.681),ONYX,GRÈS,t,.071)
        o.fut(a+Y*4.427,a+Y*5.313,.291,.608,BRONZE,LAITON,12)
        d.boule(a+Y*5.412,(.541,.543,.541),NEIGE,FEU,9,6)
        g.eclairer(a+Y*5.694,"c9e6f4",8.,2.751)
        flamme(o,a+Y*4.232+u*.863,t,u,1.24,2.686,"464664",VELIN,.123)
    q0=p-t*3.276+u*2.398
    disque(c,q0+Y*.512,Y,.954,1.031,PIERRE,PLEIN,16)
    o.fut(q0,q0+Y*.934,.862,.594,BLEU_MUR,GRÈS,14)
    disque(o,q0+Y*.964,Y,1.123,.192,CLAIR,GRÈS,24)
    disque(o,q0+Y*1.061,Y,1.037,.044,ONYX,ÉMAIL,28)
    for i in range(64):
        v=radial(i*pi/32.)
        q1=q0+Y*1.091
        d.poutre(q1+v*(.76 if i%4 else .61),q1+v*.988,.026,VELIN,LAITON,.024)
        if i%16==0: d.poutre(q1,q1+v*.614,.041,BRONZE,LAITON,.049)
    for i,x in enumerate((BASE,point(1960.,17.,-1630.),MUR)):
        v=(x-REGARD).normalized()
        a=q0+Y*1.107
        d.poutre(a,a+v*.813,.053,OR,LAITON,.069)
        d.boule(a+v*.813,(.074,.091,.074),[NEIGE,JADE,ROSE][i],ÉMAIL,8,5)


def construire(racine,nom):
    g=Fabrique(nom,"karluin",racine)
    plan=json.loads((Path(racine)/"jeu/monde/karluin.json").read_text(encoding="utf-8"))
    lignes,marches=profil_de_ronde(plan)
    for k,(n,m) in enumerate(((0,7),(7,14),(14,22),(22,28),(28,34),(34,40),(40,46))):
        cle="ronde"+str(k)
        o,c=paire(g,cle,"Rempart%d"%k)
        d=g.lot(cle,"ProcheRempart%d"%k)
        for i in range(n,m):
            joints(o,d,c,marches.get(i,0),lignes[i],lignes[i+1],i)
            pont(g,o,d,c,lignes[i],lignes[i+1],i)
        if n==0: prises(g,o,d,c)
        if k==3: belvedere(g,o,d,c,lignes)
        g.ajouter(cle,o,d,c)
    g.finir(REGARD+Y*2.,76.)
