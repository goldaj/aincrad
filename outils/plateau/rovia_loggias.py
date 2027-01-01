"""Les salons de la rive sud et les lancettes du corps central de Yofel."""
from rovia_ogives import *
from rovia_yofel import (CENTRE,HAUT,REZ,bleue,terrasse,parapet,pose,MARCHE,AZUR,CYAN)
from rovia_rivages import angle, ramee, poterie
from rovia_squares import marqueterie
from rovia_goulets import tresse
from rovia_sylvain import drapeau, feuille_dor

ARDOISE_NUIT="343852"
EAU_VERTE="3b9388"
VERRE_BLEU="59869e"
PORCELAINE="fffcf1"
LAVANDE="aba5c4"
BRONZE="ae7148"
ALCOVE="575373"


def serti(o,p,u,v,d,k):
    """Trilobes creusés dans une traverse de pierre émaillée."""
    disque(o,p,v,d,.119,LIS,GRÈS,18)
    disque(o,p+v*.061,v,d*.843,.061,ALCOVE,ÉMAIL,16)
    trefle(o,p+v*.103,u,v,d*.724,(OPALE[6],CYAN,EAU_VERTE,OR)[k%4],3 if k%2 else 4)


def fuseau(g,o,c,p,u,v):
    """Deux pinacles octogonaux au-dessus des contreforts du grand portail."""
    a=p+Y*35.916
    h=15.416
    axes=equerre(u)
    for lot in o,c:
        lot.fut(a-Y*13.973,a+Y*h,2.479,2.423,ALBATRE,GRÈS,8,True,angle=pi/8.)
    for y,ray,haut,col in [(-12.841,2.619,1.813,NACRE),(-11.893,2.741,.348,FER_DORE),
                           (-6.113,2.631,.663,NACRE),(-.467,2.861,.793,JOINT),
                           (.128,2.943,.612,IVOIRIN),(.698,2.616,.349,FER_DORE),
                           (10.793,2.717,.712,ALBATRE),(11.293,2.874,.367,FER_DORE),
                           (12.311,2.974,.771,IVOIRIN),(14.213,3.376,.891,NACRE),
                           (14.791,3.573,.491,ALBATRE),(15.182,3.683,.381,LEAD)]:
        o.fut(a+Y*(y-haut*.5),a+Y*(y+haut*.5),ray,ray*1.03,col,GRÈS,8,True,angle=pi/8.)
    for j in range(8):
        f=radial(j*pi*.25)
        b=a+f*2.323
        w=Y.cross(f)
        # La baie étroite dans sa niche se lit en contre-jour.
        pose(g,"Baie01",b+Y*1.017,w,(.769,2.581,.792))
        serti(o,b+Y*13.276+f*.509,w,f,.516,j)
        e=a+radial((j+.5)*pi*.25)*2.429
        o.fut(e-Y*11.883,e+Y*11.511,.33,.182,IVOIRIN,GRÈS,8)
        o.poutre(e+Y*11.566,e+Y*14.371+f*.807,.297,ALBATRE,GRÈS)
        if j%2==0:
            pinacle(o,a+f*3.11+Y*14.188,.753,4.311)
    fleche(o,a+Y*15.346,3.761,15.892,8,ARDOISE_NUIT,pi/8.)
    c.fut(a+Y*15.11,a+Y*29.84,3.618,.342,IVOIRIN,PLEIN,8,True,angle=pi/8)
    for k in (-1,1):
        q=a+v*1.951+u*k*1.434-Y*14.424
        o.bloc(q+Y*1.56,(.587,4.228,.612),NACRE,GRÈS,axes)
        pinacle(o,q+Y*3.161,.579,3.416)


def pignon(g,o,c):
    # La rose d'origine reste en saillie. La nouvelle arcade est concentrique
    # au portail et ne masque pas les baies du cinquième niveau.
    p=point(2610.,HAUT,2690.)-Z*34.922
    for s in (-1,1):
        u=X*s
        v=Z*s
        a=p+v*31.138
        for t in (-1,1):
            b=a+u*t*16.314+v*.869
            fuseau(g,o,c,b,u,v)
            # Larmiers à crochets séparés par un retrait d'ombre.
            bord=a+u*t*18.831+Y*35.78+v*1.877
            faite=a+Y*51.816+v*1.877
            for delta,col,largeur in [(.0,LEAD,.384),(.337,IVOIRIN,.618),(.731,FER_DORE,.133)]:
                o.poutre(bord+Y*delta,faite+Y*delta,largeur,col,GRÈS)
            for k in range(1,13):
                q=bord.lerp(faite,k/13.)+Y*.582
                o.fut(q,q+Y*.717,.214,.114,ALBATRE,GRÈS,7)
                feuille_dor(o,q,u,Y,1.246,.221,FER_DORE)
            for j in range(3):
                q=a+u*t*(5.107+j*3.712)+Y*36.399+v*1.887
                fenetre(o,q,u,2.426,5.77-2.*j,2.311,False,j)
            for j in (-1,1):
                q=a+u*t*(6.517+4.208*(j+1))+v*.526
                o.fut(q,q+Y*34.72,.617,.496,NACRE,GRÈS,11)
                for k in (3.761,8.471,13.33,21.814,29.178,34.424):
                    disque(o,q+Y*k,Y,.769,.471,IVOIRIN,GRÈS,11)
                for i in range(4):
                    f=q+Y*(15.319+i*4.186)+v*.483
                    o.bloc(f,(.83,1.671,.262),ALCOVE,GRÈS,equerre(u))
                    feuille_dor(o,f+v*.164-Y*.738,u,Y,1.54,.308,LIS,GRÈS)
        cintre(o,a+Y*26.061+v*.655,u,v,6.037,6.037,.562,.867,IVOIRIN,
               GRÈS,37,claveaux=True,cle=.168)
        q=a+Y*39.623+v*1.881
        disque(o,q,v,2.561,.183,LEAD,ARDOISE,31)
        serti(o,q+v*.137,u,v,2.318,1)
        for t in (-1,1):
            drapeau(o,a+u*t*11.331+Y*35.072+v*1.526,u,v,1.479,13.911,VERRE_BLEU)
        pinacle(o,faite+Y*.166,1.261,5.123)
    # Lanternon visible entre les deux flèches depuis la jetée.
    a=p+Y*48.944
    for lot in o,c:
        lot.fut(a-Y*5.168,a+Y*7.731,7.352,6.139,ALBATRE,GRÈS,12,True,angle=pi/12)
    disque(o,a+Y*7.718,Y,6.812,.477,FER_DORE,LAITON,12)
    disque(o,a+Y*8.179,Y,7.183,.561,LIS,GRÈS,12)
    for j in range(12):
        v=radial(pi*j/6.)
        pose(g,"Baie01",a+v*6.428+Y*1.311,Y.cross(v),(1.142,1.711,.769))
    fleche(o,a+Y*8.498,7.388,9.174,12,TOITS[0],pi/12.)
    c.fut(a+Y*8.285,a+Y*17.666,7.11,.126,ALBATRE,PLEIN,12)


def cretes(o,p,u,w,d,h,*,contact=None):
    """Couverture à croupes. Une face par rang de tuiles dans les quatre pans."""
    v=u.cross(Y)
    for s in (-1,1):
        for normal,tan,a,b,x in [(v*s,u*s,w*.5,d*.5,(w-d)*.5),(u*s,v*(-s),d*.5,w*.5,0.)]:
            def rive(t,signe):
                return p+tan*(signe*(a*(1.-t)+x*t))+normal*(b*(1.-t)+(w-d)*.5*t*abs(normal.dot(u)))+Y*h*t
            if contact is not None:
                # Quatre pans plans. Les ardoises seules ont quatorze rangs.
                bord=[rive(0.,-1.),rive(0.,1.),rive(1.,1.)]
                if x>.001:bord.append(rive(1.,-1.))
                contact.face(bord,ARDOISE_NUIT,PLEIN)
            for k in range(14):
                t=k/14.
                f=(k+1)/14.
                a0,b0,a1,b1=rive(t,-1.),rive(t,1.),rive(f,-1.),rive(f,1.)
                q=[a0,b0,b1,a1] if (a1-b1).length>.01 else [a0,b0,a1]
                o.face(q,melange(ARDOISE_NUIT,1.+.096*cos(k*.669)),ARDOISE)
                o.poutre(a0+normal*.037,b0+normal*.037,.079,LEAD,GRÈS)
            o.poutre(rive(.0,-1),rive(1.,-1),.169,FER_DORE,LAITON)
    if w>d+.1:
        o.poutre(p-u*(w-d)*.5+Y*h,p+u*(w-d)*.5+Y*h,.288,FER_DORE,GRÈS)


def palmes(o,p,u,v,a,h):
    """Jambages avec assises à doucine et feuilles d'acanthe."""
    colonne(o,p,h,a,IVOIRIN,False)
    for y,rayon,ep,col in [(1.149,1.31, .213,NACRE),(1.386,1.21,.111,FER_DORE),
                           (h-.894,1.27,.086,FER_DORE),(h-.331,1.573,.283,ALBATRE)]:
        disque(o,p+Y*y,Y,rayon*a,ep,col,GRÈS,14)
    for s in (-1,1):
        for t in (u,v):
            feuille_dor(o,p+t*s*a*.971+Y*(h-1.024),Y.cross(t)*s,Y,.752,a*.43,FER_DORE)
    disque(o,p-Y*.005,Y,a*1.478,.197,NACRE,GRÈS,13)


def jours(g,o,c,p,u,n,r,grille=False,plein=False):
    """Le cœur du salon reste ouvert. Les arcades sont lisibles sur les deux faces."""
    pas=5.684
    v=u.cross(Y)
    h=7.567
    axes=equerre(u)
    for j in range(n+1):
        q=p+u*(j-n*.5)*pas
        if not plein or j not in (0,n):
            palmes(o,q,u,v,.391,h)
            c.fut(q,q+Y*(h+.28),.471,.465,NACRE)
            o.bloc(q+Y*(h+1.561),(1.037,3.717,1.063),NACRE,BLOC,axes)
            pinacle(o,q+Y*11.638,.669,3.389)
            if j%2==0:
                a=q+v*.439+Y*10.312
                ramee(g,a,angle(v),r,4,1.391,1.751,247)
        if j==n:continue
        q+=u*pas*.5
        a=q+Y*h
        arc(o,a,u,v,2.447,3.054,.363,1.17,ALBATRE,14)
        arc(o,a,u,v,2.31,2.918,.108,1.235,FER_DORE,12,LAITON)
        for t in (-1,1):
            b=a+u*t*1.16
            arc(o,b,u,v,1.14,1.496,.136,.606,IVOIRIN,9)
            # Moulures du remplage et pendentif en laiton.
            if t==1:o.fut(a-Y*.468,a+Y*.171,.09,.179,FER_DORE,LAITON,8)
            serti(o,a+v*t*.382+Y*1.817,u*t,v*t,.671,j)
        if grille:
            # La travée centrale ouvre sur la terrasse des trois arches.
            if n==5 and j==2:continue
            parapet(g,o,c,q,u,5.668)
            if j%2==0:
                a=q-v*.212+Y*6.369
                lanterne(o,a,u,1.837,"ffdf99")
                o.poutre(a+Y*.563,a+Y*1.932,.039,BRONZE,LAITON)
        elif j%2==0:
            poterie(g,c,q+u*1.69,angle(u),r,1.426,1)
    for h,e,d,col in [(10.974,.622,1.432,NACRE),(11.516,.542,1.719,IVOIRIN),
                      (11.926,.241,1.87,LEAD),(12.218,.42,2.097,ALBATRE)]:
        o.bloc(p+Y*h,(n*pas+.914,e,d),col,GRÈS,axes)


def table(g,o,c,p,u,r,bleu=False):
    v=u.cross(Y)
    axes=equerre(u)
    for s in (-1,1):
        a=p+u*s*1.173
        colonne(o,a,.71,.131,NACRE,False)
        o.bloc(a+Y*.098,(.361,.193,.851),NACRE,GRÈS,axes)
    for lot in o,c:
        lot.bloc(p+Y*.736,(3.127,.152,1.094),LIS,GRÈS,axes)
    c.bloc(p+Y*.345,(2.776,.687,.713),MARCHE,PLEIN,axes)
    for s in (-1,1):
        q=p+v*s*.452+Y*.818
        o.bloc(q,(2.887,.014,.028),FER_DORE,LAITON,axes)
    for j in range(4):
        q=p+u*(j-1.5)*.732+Y*.814
        disque(o,q,Y,.244,.034,VERRE_BLEU,ÉMAIL,17)
        disque(o,q+Y*.019,Y,.202,.036,IVOIRIN,ÉMAIL,19)
        a=q+Y*.123
        o.fut(a-Y*.089,a+Y*.092,.081,.142,LAVANDE if bleu else PORCELAINE,ÉMAIL,16)
        disque(o,a+Y*.096,Y,.141,.02,FER_DORE,LAITON,19)
        disque(o,a+Y*.108,Y,.122,.01,"934c1a",ÉMAIL,19)
        anneau(o,a+u*.14,u,Y,.071,.014,FER_DORE,LAITON,11)
        b=q+v*.302
        disque(o,b+Y*.018,Y,.078,.031,LIS,GRÈS,13)
        o.fut(b,b+Y*.241,.06,.044,VERRE_BLEU,ÉMAIL,11)
        for k in range(3):
            t=b+radial(k*2.091)*.051+Y*r.uniform(.313,.444)
            o.poutre(b+Y*.197,t,.014,"42764b",TRONC)
            corolle(o,t,u,Y,.071,("e1a1bd","f6dfd4","f5e8a9")[k],nb=9,relief=True)
    for s in (-1,1):
        b=p+v*1.263*s
        o.taille_douce(b+Y*.472,(2.819,.188,.533),LAVANDE if bleu else "ae6464",ÉTOFFE,axes)
        c.bloc(b+Y*.293,(2.804,.582,.55),IVOIRIN,PLEIN,axes)
        for k in (-1,1):
            q=b+u*k*1.079
            o.bloc(q+Y*.226,(.309,.429,.452),NACRE,GRÈS,axes)
            for y in (.061,.367):o.bloc(q+Y*y,(.372,.095,.553),FER_DORE,GRÈS,axes)


def salons(g,o,c,s,r):
    # L'axe du passage est suffisamment derrière la ligne des balustrades
    # pour traverser d'une galerie à l'autre sans marcher sur les fleurs.
    p=point(2610.+s*42.476,REZ+.021,2690.+114.331)
    r0=5.684
    x=r0*2.5
    z=r0*2.
    terrasse(o,c,p,31.782,24.721,7.757)
    terrasse(o,c,point(2610.+s*18.688,REZ+.011,2796.431),21.134,5.629,1.132)
    for t in (-1,1):
        jours(g,o,c,p+Z*z*t,X*t,5,r,t>0)
        jours(g,o,c,p+X*x*t,-Z*t,4,r,s==t,True)
    # Parement sombre derrière les baies du fond. On distingue à la fois
    # les embrasures et le reste du jardin depuis l'intérieur du salon.
    for j in (0,1,3,4):
        q=p+X*(j-2)*r0-Z*(z+.237)
        for lot in (o,c):lot.bloc(q+Y*5.424,(5.367,10.746,.639),ALBATRE,BLOC)
        for k in (-1,1):
            pose(g,"Baie11",q+Z*.391*k+Y*.867,X*k,(1.287,1.398,1.222))
    cretes(o,p+Y*12.388,X,30.674,24.874,4.212,contact=c)
    o.bloc(p+Y*12.,(29.433,.511,23.318),IVOIRIN,BLOC)
    c.bloc(p+Y*12.,(29.433,.67,23.318),IVOIRIN,PLEIN)
    # Voûte rayonnante au-dessus du médaillon de sol.
    marqueterie(o,p+Y*.036,4.474,.654,18,(AZUR,FER_DORE),EAU_VERTE,1)
    for j in range(10):
        u=radial(j*pi*.2)
        a=p+Y*11.294
        b=a+u*10.17
        o.courbe([a,b-u*3.539-Y*.453,b-Y*.962],[.195,.132,.124],NACRE,GRÈS,8)
        f=b-Y*1.059
        tresse(o,f,u,r,r.uniform(1.714,3.583),1.389,True)
        o.poutre(f,f+Y*2.111,.079,BRONZE,LAITON)
    anneau(o,p+Y*10.234,X,Z,10.134,.145,FER_DORE,LAITON,49)
    anneau(o,p+Y*7.933,X,Z,2.918,.133,BRONZE,LAITON,31)
    for j in range(8):
        a=p+Y*7.927+radial(j*pi*.25)*2.918
        cable(o,p+Y*11.522,a,.083,.045,FER_DORE,9)
        o.fut(a-Y*.389,a,.072,.054,LEAD,FER,8)
        bleue(o,a-Y*.934,radial(pi*j*.25),.671)
    g.eclairer(p+Y*7.269,"b4deff",9.22,1.632)
    u=X*s
    table(g,o,c,p+u*8.112+Z*4.371,X,r,s<0)
    table(g,o,c,p+u*8.827-Z*3.176,Z,r,s<0)
    for j in range(4):
        q=p-u*10.411+Z*(j*.629+7.299)
        poterie(g,c,q+u*(1.384*j),angle(u),r,r.uniform(1.147,1.832),j)
    for j in range(9):
        if j==4:continue
        a=p+X*(j-4)*3.356+Z*12.021+Y*.875
        ramee(g,a,.0,r,4 if j%2 else 1,1.337,2.079,336)
    # Arcade du soubassement. La plante humide descend au ras de la grève.
    for j in range(6):
        q=p+X*(j-2.5)*5.998+Z*12.426
        for lot in o,c:lot.bloc(q-Y*4.147,(1.021,8.371,2.112),NACRE,BLOC)
        if j==5:continue
        a=q+X*2.999-Y*3.737
        cintre(o,a,X,Z,2.511,2.748,.567,1.952,ALBATRE,GRÈS,15,claveaux=True,cle=.133)
        q=a+Z*.296-Y*3.441
        o.bloc(q+Y*1.764,(5.118,3.517,1.017),ALCOVE,BLOC)
        for n in range(-4,5):o.fut(q+X*n*.527+Z*.652,q+X*n*.527+Z*.652+Y*3.484,.052,.054,LEAD,FER,7)
    for k in (-1,1):
        b=p+X*15.291*k+Z*12.199
        for lot in o,c:lot.fut(b-Y*8.731,b+Y*.479,1.071,.741,IVOIRIN,GRÈS,12)
        disque(o,b+Y*.612,Y,.979,.326,NACRE,GRÈS,13)
        poterie(g,c,b+Y*.819,angle(X),r,1.542,1)


def loggias(sortie):
    g=Fabrique("Loggias004","rovia",sortie)
    cle="aiguilles_d_ivoire"
    o=g.lot(cle,"FleuronsDeLaRose")
    c=g.contact(cle,"HauteRose")
    pignon(g,o,c)
    g.ajouter(cle,o,c)
    for s in (-1,1):
        nom="Saphir" if s<0 else "Porcelaine"
        cle="salon_"+nom.lower()
        o=g.lot(cle,"Salon"+nom)
        c=g.contact(cle,"Salon"+nom)
        salons(g,o,c,s,Random(593+s))
        g.ajouter(cle,o,c)
    g.finir(tuple(CENTRE+Y*15.739+Z*50.),217.)
