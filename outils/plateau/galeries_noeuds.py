"""Trois chambres à partir des cordes de chaque galerie.

Deux croisements à trois bras et une salle terminale à un bras. Les portées
arrivent exactement au début du radier voisin. Le côté positif de la normale
regarde vers le départ de chaque branche depuis le centre de la chambre.
"""
from galeries_objets import *
from voutes_blender import *


# (voie, indice du centre), ouvertures (voie, premier indice au joint,
# sens vu du centre, emblème de la direction), rayon extérieur et hauteur.
CARREFOURS=(
    ((5,179),((5,174,-1,3),(5,182,1,5),(16,175,-1,16)),32.,24.4),
    ((5,327),((5,325,-1,3),(5,329,1,5),(17,3,1,17)),18.,15.4),
    ((17,69),((17,66,-1,17),),21.5,17.1),
)


def intervalles(n,dernier):
    """Réserver les chambres et le tronçon urbain à leurs bâtisseurs."""
    vides={5:[(174,182),(212,269),(325,329)],16:[(175,180)],17:[(0,3),(66,69)]}
    debut=0
    for a,b in vides.get(n,()):
        if a>debut:
            yield debut,a
        debut=b
    if dernier>debut:
        yield debut,dernier


def col(n,s):
    """Longueurs réservées aux salles autonomes et à leurs tambours."""
    limites={5:((2144,96),(3917,66)),16:((2157,93),),17:((0,59),(826,76))}
    return any(abs(s-c)<d for c,d in limites.get(n,()))


def vasque(o,d,c,p,h,r,couleur):
    """Bassin de basalte. La paroi extérieure bloque le passage au bord de l'eau."""
    o.fut(p-Y*.17,p+Y*h,r*.878,r,couleur,ROC,24)
    c.fut(p-Y*.17,p+Y*(h+.147),r*.878,r,OMBRE,BLOC,24)
    anneau(o,p+Y*h,X,Z,r-.117,.226,ACIER,GRÈS,24)
    anneau(o,p+Y*(h-.211),X,Z,r-.064,.078,DORE,LAITON,24)
    disque(o,p+Y*(h+.049),Y,r-.278,.041,"256780",ÉMAIL,32)
    for k in range(3):
        anneau(d,p+Y*(h+.097),X,Z,(.244+.179*k)*r,.015,
               FROID if k==1 else TURQUOISE,ÉMAIL,36)


def filet(o,a,b,w,ton):
    """Veine d'eau décrochant d'une lèvre ou d'une faille verticale."""
    u=plat(b-a)
    v=Y*(b.y-a.y)
    o.courbe([a+u*t+v*t*t for t in (0.,.21,.38,.55,.72,.85,1.)],w,ton,ÉMAIL,7,lisser=True)
    anneau(o,b,X,Z,w*3.71,.031,"80bacc",ÉMAIL,19)


def pluie(g,o,d,c,p,rayon,hauteur):
    """La nef au sud de la grève. Pointes translucides, paroi d'eau, lacet de cuivre."""
    r=Random(1706)
    for j in range(3):
        y=hauteur*(.44+.143*j)
        e=6.112+j*2.821
        anneau(o,p+Y*y,X,Z,e,.172,BRONZE,CUIVRE,42)
        anneau(d,p+Y*(y-.173),X,Z,e,.039,EAU,LAMPE,42)
        for k in range(17):
            t=radial(2.4*j+tau*k/17)
            b=p+Y*y+t*e
            h=r.uniform(.718,3.713)
            o.fut(b,b-Y*(h*.697),.301,.165,ACIER,ÉMAIL,6)
            o.fut(b-Y*(h*.697),b-Y*h,.165,.016,"83bdd7",LAMPE if k%3==1 else ÉMAIL,6)
            d.fut(b,point(b.x,p.y+hauteur*.987,b.z),.047,.029,BRONZE,FER,6)
    for j in range(4):
        t=p+radial(j*pi/2)*6.811+Y*8.224
        g.eclairer(t,"75bad7",17.995,5.142)
    # Le grand flanc méridional est à l'opposé du passage de la grève.
    v=radial(1.838)
    u=Y.cross(v)
    b=p+v*18.436
    vasque(o,d,c,b,.722,6.176,"5b645e")
    for j in range(11):
        t=b+u*((j-5)*.732)+v*3.04
        h=10.421+1.328*sin(j*.95)
        o.fut(t,t+Y*h,.701,.347,"515767",ROC,7)
        if j%2==0:
            a=t+Y*h-v*.262
            filet(d,a,t+Y*.856-v*(2.247+.433*cos(j*2.36)),.092,EAU)
    for j in range(14):
        t=p+radial(.936+j*.131)*r.uniform(22.84,25.486)
        h=r.uniform(2.721,10.43)
        o.fut(t-Y*.219,t+Y*h,1.18,.591,melange(ACIER,r.uniform(.547,1.163)),ROC,6)
        c.fut(t-Y*.219,t+Y*h,1.163,.606,OMBRE,FER,6)
        o.fut(t+Y*h,t+Y*(h+r.uniform(.824,2.06)),.622,.064,EAU if j%4==0 else TURQUOISE,ÉMAIL,6)
    for s in (-1,1):
        g.eclairer(b+u*(s*3.268)+Y*4.137,FROID,13.826,3.737)


def echos(g,o,d,c,p,rayon,hauteur):
    v=radial(-1.842)
    u=Y.cross(v)
    a=p+v*12.388
    for j in range(-4,5):
        h=6.014+1.944*cos(j*.759)
        b=a+u*(j*1.546)-v*(j*j*.166)
        v0=(p-b).normalized()
        u0=Y.cross(v0)
        t=b+Y*h
        o.fut(b,t,.412,.153,"6e7989",FER,8)
        c.fut(b,t,.412,.153,OMBRE,FER,8)
        disque(o,b+Y*.436,Y,.589,.764,"4a5967",GRÈS,8)
        anneau(o,t,u0,Y,1.334,.134,BRONZE,CUIVRE,18)
        anneau(d,t+v0*.041,u0,Y,1.117,.049,EAU,LAMPE,18)
        insigne(d,17,t+v0*.142,u0,.72,FROID)
        if j%3==0:
            g.eclairer(t+v0*1.571,EAU,11.306,3.744)
    for k in range(5):
        y=7.538+k*.658
        anneau(o,p+Y*y,X,Z,1.941+k*.847,.118,BRONZE,CUIVRE,28)
    for j in range(7):
        a=p+radial(tau*j/7)*5.32
        o.fut(a+Y*9.711,a+Y*14.638,.092,.047,BRONZE,FER,7)
        disque(o,a+Y*8.852,Y,.352,1.805,FROID,LAMPE,8)
    g.eclairer(p+Y*6.834,EAU,17.657,4.632)

def lanterne(g,o,d,c,p,a,jours):
    """Le dernier bras s'arrête aux premières vasques et reste relié à son retour."""
    v=-a.v
    u=Y.cross(v)
    y=p.y+20.591
    for A,B in pairwise(jours+[jours[0]]):
        nappe(o,c,[A,B,point(B.x,y,B.z),point(A.x,y,A.z)],"596579",ROC)
    disque(o,point(p.x,y,p.z),Y,3.719,.08,"9fe4f8",LAMPE,38)
    for k in range(3):
        anneau(o,p+Y*(17.041+1.481*k),X,Z,3.387,.152,BRONZE,CUIVRE,30)
    for i in range(3):
        t=p+v*(6.968+3.839*i)+u*((i-1)*1.227)
        r=3.282+.349*i
        h=.719+1.455*i
        vasque(o,d,c,t,h,r,("4c6b7b","587a83","688499")[i])
        for j in range(6):
            if i:
                a0=t+Y*(h+.139)-v*(r-.293)+u*(.235*(j-2.5))
                b=a0-v*1.163-Y*1.45
                filet(d,a0,b,.069,TURQUOISE if j%2 else EAU)
            else:
                q0=t+u*(j-3)*.517+v*.731
                disque(d,q0+Y*.903,Y,.121,.137,EAU,LAMPE,8)
        g.eclairer(t+Y*(h+1.331)-v*.881,"7bd8e2",8.659,2.553)
    for j in range(-5,6):
        b=p+v*(17.127-.136*j*j)+u*(j*1.466)
        h=5.152+1.271*sin(j*1.041)
        o.fut(b,b+Y*h,.966,.643,ACIER,ROC,7)
        c.fut(b,b+Y*h,.936,.654,OMBRE,FER,7)
        o.fut(b+Y*h,b+Y*(h+.951),.659,.034,EAU if j%3 else FROID,ÉMAIL,7)
    for k in (-1,1):
        for j in range(8):
            b=p+u*(k*(8.336+.672*cos(j)))+v*(j*1.644+.389)
            g.pose(BANQUE,"TalusTalpha17",b,j*2.35,.93+.414*sin(j*.237))
    g.eclairer(p+Y*13.948,"b9e8ff",17.68,6.821)
    g.eclairer(p+Y*5.237,"a1e9fa",13.272,4.522)


def direction(g,o,d,p,t,n):
    """Reconnaître le lieu vers lequel part chaque bras, depuis les deux autres."""
    couleur=TONS[n][-1]
    u=t.u.normalized()
    v=t.v
    # Le revers du panneau est visible dès l'entrée dans la salle.
    a=t.point(0,5.931,.083)
    for signe in (-1,1):
        insigne(d,n,a+v*(signe*.148),u*signe,.731,couleur)
    for s in (-1,1):
        b=t.point(s*4.211)
        o.taille_douce(b+Y*2.231,(.482,4.482,.532),TONS[n][3],BLOC,equerre(u),coupe=.117)
        o.fut(b+Y*.391-v*.296,b+Y*4.032-v*.296,.049,.048,couleur,LAMPE,6)
        for h in (.442,4.251):
            o.bloc(b+Y*h,(.637,.282,.833),BRONZE,CUIVRE,equerre(u))
    b=plat(t.p-p)
    v0=b.normalized()
    u0=Y.cross(v0)
    # Les traits sont des filets d'orientation au ras du sol.
    for sign in (-1,1):
        lien=p+v0*4.29+u0*(sign*1.34)+Y*.037
        bout=t.point(sign*1.43,.037)
        o.poutre(lien,bout,.027,TONS[n][5],ÉMAIL,.129)
        for i in range(5):
            q0=lien.lerp(bout,(i+.584)/5.106)
            o.bloc(q0+Y*.018,(.189,.028,.436),couleur,LAMPE,equerre(u0))
    g.eclairer(t.point(0.,3.439,-1.37),couleur,10.368,3.146)


def chambres(g,coupes_):
    for k,((n,i),sorties,rayon,haut) in enumerate(CARREFOURS):
        p=coupes_[n][i].p
        cle="galerie_talpha_salle%d"%(k+1)
        o=g.lot(cle,"SalleTalpha%d"%(k+1))
        d=g.lot(cle,"ProcheSalleTalpha%d"%(k+1))
        c=g.contact(cle,o.nom)
        bras=[coupes_[v][j].vers(s) for v,j,s,_ in sorties]
        teintes=TONS[16 if k==0 else 17]
        puits=salle(o,c,p,bras,rayon,haut,teintes[0],teintes[1],177+k,jours=3.5 if k==2 else 4.712 if k==0 else 0.)
        for t,(_,_,_,b) in zip(bras,sorties):
            direction(g,o,d,p,t,b)
        aiguillage(g,o,d,c,p,bras,[b for _,_,_,b in sorties])
        corniches(g,o,d,c,p,bras,rayon,haut,k)
        if k==0:
            # Fentes hautes entre dalles. Le plafond de terrain reste opaque.
            for A,B in pairwise(puits+[puits[0]]):
                nappe(o,c,[A,B,B+Y*.923,A+Y*.923],TONS[5][4],ROC)
            disque(o,p+Y*(haut+.864),Y,4.811,.079,"f9e9bd",LAMPE,40)
            for i in range(-3,4):
                o.taille_douce(p+Y*(haut+.163)+X*(i*1.286),(1.004,.468,9.531),
                               "4c6168",ROC,coupe=.212)
            g.eclairer(p+Y*(haut-2.2),"efe5b6",19.6,6.852)
            pluie(g,o,d,c,p,rayon,haut)
        elif k==1:
            echos(g,o,d,c,p,rayon,haut)
        else:
            lanterne(g,o,d,c,p,bras[0],puits)
        for r in (3.413,3.882):
            anneau(o,p+Y*.026,X,Z,r,.036,DORE,LAITON,36)
        g.ajouter(cle,o,d,c)

def aiguillage(g,o,d,c,p,bras,signes):
    """Les trois aiguilles dessinent le plan de la salle sous les pas."""
    index=[]
    for t,marque in zip(bras,signes):
        v=plat(t.p-p).normalized()
        u=Y.cross(v)
        index.append((atan2(v.z,v.x),marque))
        ton=TONS[marque][-1]
        q=p+Y*.037
        for s in (-1,1):
            t0=q+v*1.847+u*(s*.532)
            sol(o,None,[q+v*.407,t0,q+v*3.247],DORE if s==1 else TONS[marque][5],LAITON)
            o.poutre(t0+Y*.014,q+v*3.247+Y*.014,.039,ton,LAMPE)
        disque(o,q+v*2.147,Y,.182,.039,ton,ÉMAIL,8)
    disque(o,p+Y*.033,Y,.39,.057,BRONZE,CUIVRE,12)
    disque(o,p+Y*.059,Y,.218,.019,FROID,LAMPE,8)
    if len(bras)==1:
        return
    index.sort()
    for (a,n),(b,m) in pairwise(index+[index[0]]):
        v=radial(a+.5*((b-a)%tau))
        u=Y.cross(v)
        t=p+v*7.674
        c.fut(t,t+Y*3.727,.778,.384,OMBRE,BLOC,8)
        o.fut(t,t+Y*1.241,.781,.582,"625a62",GRÈS,8)
        o.fut(t+Y*1.234,t+Y*3.839,.487,.309,"50647a",GRÈS,8)
        for h,e in ((.167,.841),(1.173,.67),(1.341,.54),(2.914,.431),(3.531,.487)):
            disque(o,t+Y*h,Y,e,.121,DORE,LAITON,8)
        o.fut(t+Y*3.871,t+Y*4.766,.307,.021,FROID,LAMPE,7)
        for j,numero in ((a,n),(b,m)):
            # Faces inclinées vers les approches voisines.
            vers=(radial(j)*10.-v*7.674).normalized()
            l=Y.cross(vers)
            insigne(d,numero,t+Y*2.22+vers*.468,l,.511,TONS[numero][-1])
            q=t+Y*3.136
            d.poutre(q,q+vers*1.279,.127,DORE,LAITON,.189)
            d.fut(q+vers*.973,q+vers*1.574,.184,.023,TONS[numero][-1],ÉMAIL,5)
        g.eclairer(t-v*.971+Y*3.219,"ffd7a1",8.06,2.267)


def corniches(g,o,d,c,p,bras,r,h,indice):
    """Piles de lave et croûtes claires contre les pans entre les ouvertures."""
    hasard=Random(918+indice)
    teintes=("586278","71717b","547380")
    nb=round(r*1.332)
    for i in range(nb):
        a=tau*i/nb+.412
        v=radial(a)
        u=Y.cross(v)
        t=p+v*r*hasard.uniform(.813,.874)
        # Le coude précédant une ouverture n'est pas forcément radial.
        directions=[plat(b.p-p).normalized() for b in bras]
        if any((t-b.p).length<9.21 for b in bras) or any(
                (t-p).dot(e)>0 and abs((t-p).dot(Y.cross(e)))<7.718 for e in directions):
            continue
        if indice==2 and (t-p).dot(bras[0].v)<-10.:
            continue
        e=hasard.uniform(.687,1.416)
        sommet=t+Y*h*hasard.uniform(.398,.638)+v*hasard.uniform(-.731,.922)
        o.fut(t-Y*.219,sommet,e,e*.478,melange(teintes[indice],hasard.uniform(.623,1.261)),ROC,6)
        c.fut(t-Y*.209,sommet,e,e*.468,OMBRE,BLOC,6)
        for j in range(3):
            b=t+u*hasard.uniform(-1.217,1.221)-v*hasard.uniform(.341,.957)
            hauteur=hasard.uniform(.441,2.518)
            o.fut(b,b+Y*hauteur,.382,.031,teintes[(indice+1)%3],ROC,6)
        if i%2==0:
            b=t-v*e
            d.fut(b+Y*.127,b+Y*hasard.uniform(1.33,2.92),.078,.011,EAU,LAMPE,5)
            if i%4==0:
                g.eclairer(b-v*.621+Y*1.449,"56afce",6.729,1.367)
