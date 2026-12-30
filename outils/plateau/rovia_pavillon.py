"""Butte de l'escalier. Terrasse de pierre, abri sans murs et porte à la barque."""
from fabrique_blender import *

ORIGINE=point(-1080.,3.54,-4140.)
PIERRE="d9d4bf"
OMBRE="9da3a0"
NUIT="354964"
BLEU="417b8f"


def colonne(o,p,h,r=.214,pierre=PIERRE,luxe=True):
    """Le profil joint le tore inférieur, les cannelures et le tailloir."""
    k=r/.214
    for y,a,d,t in [(.092,.704,.184,OMBRE),(.227,.629,.096,pierre),
                    (h/k-.08,.738,.16,OMBRE),(h/k-.187,.635,.066,pierre)]:
        o.taille_douce(p+Y*y*k,(a*k,d*k,a*k),t,GRÈS,k=1,coupe=.041*k)
    profil=[(.251,.307,pierre),(.301,.314,ombre(pierre)),(.34,.277,pierre),(.381,.268,pierre),(.403,.251,pierre),
            (.426,.246,ombre(pierre)),(.465,.25,pierre),(.491,.211,pierre),
            (h/k-.714,.177,pierre),(h/k-.68,.223,ombre(pierre)),(h/k-.615,.224,pierre),
            (h/k-.562,.204,pierre),(h/k-.281,.317,pierre),(h/k-.222,.321,pierre)]
    for (a,r0,t),(b,r1,t1) in zip(profil,profil[1:]):
        if b>a: o.fut(p+Y*(k*a),p+Y*(k*b),k*r0,k*r1,t1,GRÈS,16 if luxe else 10,False,nuance=.082)
    if not luxe: return
    for d in [0.,pi*.5,pi,1.5*pi]:
        u=radial(d)
        v=u.cross(Y)
        q=p+Y*(h-.451*k)+u*.234*k
        for s in (-1,1):
            t=q+v*s*.136*k
            o.courbe([q-Y*.139*k,t-u*.031*k,t+Y*.133*k,t+Y*.15*k+u*.039*k],
                     [.024*k,.056*k,.048*k,.031*k],pierre,GRÈS,6)
            anneau(o,t+Y*.114*k+u*.062*k,v,Y,.051*k,.017*k,pierre,GRÈS,10)
        rosace(o,q+Y*.052*k+u*.05*k,-v,Y,.098*k,IVOIRE,GRÈS,5)
    for i in range(10):
        u=radial(i*tau/10)
        o.fut(p+u*.205*k+Y*.537*k,p+u*.172*k+Y*(h-.739*k),
              .017*k,.013*k,melange(pierre,.86),GRÈS,5,False)


def ombre(t):
    return melange(t,.75)


def dallage(o,centre,r):
    # Le joint bleu-vert suit les deux barques stylisées du pavement.
    disque(o,centre-Y*.217,Y,4.36,.42,OMBRE,GRÈS,48)
    for n,(a,b,nb) in enumerate([(0.,.816,1),(.874,1.519,12),(1.541,2.4,17),(2.42,3.124,24),
                                (3.15,3.91,31),(3.973,4.34,34)]):
        if not n:
            disque(o,centre-Y*.017,Y,.818,.037,PIERRE,GRÈS,40)
            continue
        for k in range(nb):
            debut=k*tau/nb+.433*n
            t=melange(r.choice([PIERRE,"d6c6a9","d5cebc","ded6c2","c2c7b9"]),r.uniform(.866,1.095))
            for j in range(3):
                u=radial(debut+tau*j/(nb*3)+(.005 if j==0 else .0))
                v=radial(debut+tau*(j+1)/(nb*3)-(.005 if j==2 else .0))
                o.face([centre+u*a,centre+v*a,centre+v*b,centre+u*b],t,GRÈS)
                if n==5:
                    ruban(o,centre+u*b-Y*.104,centre+v*b-Y*.104,Y,.21,melange(t,.739),GRÈS)
    for ray,w,ton in [(.849,.032,BLEU),(1.528,.014,OR),(2.411,.012,OR),(3.938,.039,JADE)]:
        anneau(o,centre-Y*w*.733,X,Z,ray,w,ton,ÉMAIL,72)
    rosace(o,centre+Y*.006,X,-Z,.731,JADE,ÉMAIL,12)
    disque(o,centre+Y*.008,Y,.101,.016,OR,LAITON,18)
    for i in range(24):
        v=radial(i*tau/24)
        u=Y.cross(v)
        q=centre+v*1.117+Y*.006
        o.face([q-v*.197,q+u*.104,q+v*.296,q-u*.104],BLEU if i%2 else OR,ÉMAIL)
        o.face([q+Y*.002-v*.143,q+Y*.002+u*.048,q+Y*.002+v*.166,q+Y*.002-u*.048],IVOIRE,GRÈS)


def seuil(g,o,c,p):
    # La séparation centrale se prolonge sur le bas-relief. Les battants
    # de pierre dépassent de part et d'autre du disque au bateau.
    c.bloc(p+Y*1.75-Z*.13,(4.55,3.5,.562),"777777")
    o.taille_douce(p+Y*1.747-Z*.221,(4.473,3.528,.61),"646f76",BLOC,k=1,coupe=.112)
    o.taille_douce(p+Y*3.431,(4.81,.292,.861),"849a9b",GRÈS,k=0,coupe=.076)
    o.taille_douce(p+Y*3.572,(5.022,.119,.967),PIERRE,GRÈS,k=0,coupe=.054)
    for s in (-1,1):
        a=p+X*(s*1.962)+Z*.153
        o.taille_douce(a+Y*1.661,(.451,3.333,.617),"adc2bf",GRÈS,coupe=.055)
        for h,w,d in [(.213,.602,.414),(.488,.564,.148),(3.212,.612,.234)]:
            o.taille_douce(a+Y*h,(w,d,w+.135),PIERRE,GRÈS,coupe=.037)
        q=p+X*.866*s+Y*1.572+Z*.107
        o.taille_douce(q,(1.701,3.136,.273),"778ea4",GRÈS,k=1,coupe=.054)
        o.taille_douce(q+Z*.136,(1.416,2.814,.071),"566f86",GRÈS,k=1,coupe=.054)
        for f in (-1,1):
            o.bloc(q+X*(.744*f)+Z*.178,(.043,2.96,.041),NUIT,ÉMAIL)
            o.bloc(q+X*(.694*f)+Z*.181,(.014,2.81,.024),OR,LAITON)
        for h in [-1.226,1.224]:
            o.bloc(q+Y*h+Z*.2,(1.716,.095,.064),"ad8054",CUIVRE)
            for x in [-.718,-.527,.527,.718]:
                disque(o,q+Y*h+Z*.251+X*x,Z,.033,.031,OR,LAITON,8)
        anneau(o,p+Y*.837+X*s*.29+Z*.412,X,Y,.105,.023,OR,LAITON,16)
        o.boule(p+Y*.941+X*s*.29+Z*.357,(.048,.053,.088),OR,LAITON,9,5)
        lanterne(o,a+Z*.643+Y*1.811,X,1.237,"a1f0ec")
        o.courbe([a+Z*.266+Y*2.345,a+Z*.612+Y*2.334,a+Z*.663+Y*2.146],.035,FER_NOIR,FER,6)
        g.eclairer(a+Z*.885+Y*1.812,"9be1ec",3.9,.984)
    centre=p+Y*1.803+Z*.312
    disque(o,centre,Z,.982,.076,"264762",ÉMAIL,52)
    for r,w,ton in [(.995,.04,OR),(.921,.021,IVOIRE),(.881,.012,OR)]:
        anneau(o,centre+Z*.042,X,Y,r,w,ton,LAITON,52)
    for j in range(3):
        q=centre+Y*(-.369-.124*j)+Z*.088
        pts=[q+X*.083*k+Y*.055*sin(.762*k+j*.44) for k in range(-8+j,9-j)]
        o.courbe(pts,.027,("75cfbe","83e6ef","86b3d5")[j],ÉMAIL,6)
    o.face([centre+Z*.099+X*x+Y*y for x,y in [(-.802,.126),(-.54,-.307),(.47,-.307),(.79,.097),(.0,-.045)]],"a66943",BOIS)
    o.courbe([centre+Z*.131+X*x+Y*y for x,y in [(-.838,.169),(-.673,.044),(-.324,-.076),(.274,-.091),(.652,.037),(.837,.191)]],.045,OR,LAITON,8)
    for s in (-1,1):
        q=centre+X*(s*.218)+Z*.131
        o.poutre(q-X*(s*.329)+Y*.485,q+X*(s*.438)-Y*.355,.051,IVOIRE,GRÈS)
        o.poutre(q+X*(s*.327)-Y*.236,q+X*(s*.478)-Y*.411,.093,OR,LAITON)
    disque(o,centre+Y*.666+Z*.078,Z,.132,.063,"f2d794",LAITON,20)
    o.bloc(centre+Z*.18,(.016,2.021,.013),NUIT,FER)
    for i in range(13):
        q=p+Y*3.42+Z*.433+X*(i-6)*.329
        rosace(o,q,X,Y,.099,JADE,ÉMAIL,6)


def arabesques(o,p,r):
    """Petit relief de la barque et des deux rameurs. Chaque moitié est
    taillée sur son propre vantail sans les réunir au travers du joint."""
    for s in (-1,1):
        a=p+Y*1.801+Z*.437
        u=X*s
        # Relief des rameurs au-dessus du bateau. Une silhouette d'émail
        # et une tranche éclairée sur les épaules, les coudes et les pales.
        q=a+u*.36
        o.boule(q+Y*.393+Z*.063,(.088,.105,.055),IVOIRE,GRÈS,11,7)
        o.courbe([q+Y*.241+Z*.062,q+Y*.081+Z*.058-u*.08,q+Y*.018+Z*.042-u*.123],
                 [.104,.094,.084],"e9c987",LAITON,10,lisser=True)
        for t in (0.,.047):
            o.courbe([q+Y*.271+Z*.079,q-u*.127+Y*(.171+t)+Z*.106,
                      q-u*(.197+t)+Y*(.231+t)+Z*.099],
                     [.049,.032,.029],IVOIRE,GRÈS,8,lisser=True)
        o.courbe([q+u*.113+Y*.445+Z*.06,q+u*.21+Y*.48+Z*.041,
                  q+u*.308+Y*.453+Z*.03],.012,OR,LAITON,6)
        for j in range(3):
            off=Y*(.501-.056*j)
            o.courbe([q+u*.092+off,q+u*(.154+j*.029)+Y*(.437-.04*j),
                      q+u*(.213+j*.017)+Y*(.439-.042*j)],.009,IVOIRE,GRÈS,5)
        for i in range(7):
            angle=pi*(.236+.073*i)
            b=a+u*(.804*sin(angle))+Y*(.797*cos(angle))
            disque(o,b+Z*.056,Z,.019,.053,"7af5dd",ÉMAIL,7)
        # Feuilles incrustées qui s'ouvrent en éventail aux quatre angles.
        for i in (-1,1):
            t=p+X*s*1.452+Y*(1.576+1.068*i)+Z*.325
            for j in range(6):
                m=(j+.2)*.253
                b=t-(u*cos(m)+Y*i*sin(m))*(.238+.501*sin(m*2.))
                v=(u*sin(m)-Y*i*cos(m))*.071
                centre=t.lerp(b,.664)
                o.face([t,centre+v,b,centre-v],r.choice(["7fade2","93c9c4","567796"]),ÉMAIL)
                o.courbe([t,centre+Z*.011,b],.009,OR,LAITON,6)
            rosace(o,t+Z*.022,X,Y,.094,IVOIRE,GRÈS,7)
        for i in range(5):
            q=p+u*1.351+Y*(1.071+.214*i)+Z*.317
            anneau(o,q,X,Y,.101,.01,OR,LAITON,13)
            disque(o,q,Z,.032,.018,"a1edcb",ÉMAIL,8)


def lierre(o,p):
    from rovia_palais import pampre
    r=Random(47122)
    for i in [0,1,3,4,5,7]:
        a=radial(pi*(.25*i-.125))
        u=Y.cross(a)
        q=p+a*3.921+Y*3.728
        for j in range(4):
            t=q+u*(j-1.42)*.199
            pampre(o,t,u,r,r.choice(["dfdcff","c2baf4","e2caef"]),
                   r.uniform(.451,1.347)*(1.298 if i in (0,4) else .79),j in (1,3))
        if i not in (0,4,7): continue
        def sur_pierre(t):
            return p+a*3.616+Y*(.024+3.254*t)+u*.236*cos(9.*t)+a*.251*sin(9.*t)
        o.courbe([sur_pierre(t/48) for t in range(49)],[.035*(1.-t/57) for t in range(49)],"655533",TRONC,5)
        for k in range(30):
            b=radial(k*2.429)
            v=sur_pierre(k/30)
            feuille(o,v,b*.157-Y*r.uniform(.039,.156),b.cross(Y)*.061,r.choice(["6f953a","94ae4a","639635"]))

def couverture(o,centre,r):
    # Le toit à huit pans incurvés reste ouvert sur ses entraits. Une rangée
    # de tuiles canal forme la tranche bien visible depuis le bas du sentier.
    profils=[(4.79,4.147),(4.36,4.217),(3.36,4.496),(2.14,5.016),(.83,5.756),(.23,6.418)]
    for i in range(8):
        a,b=[radial(k*pi*.25-pi*.125) for k in (i,i+1)]
        milieu=(a+b).normalized()
        lat=(b-a).normalized()
        def cote(j,v):
            d,h=profils[j]
            return centre+a.lerp(b,v)*d+Y*(h+.136*(2.*v-1.)**2*d/4.79)
        for k in range(len(profils)-1):
            t=cote(k,0.)
            q=cote(k,1.)
            z=cote(k+1,1.)
            p=cote(k+1,0.)
            o.face([p,z,q,t],r.choice(["dc8363","d26946","db704a","d86e48"]),TUILE)
            o.face([t-Y*.189,q-Y*.189,z-Y*.189,p-Y*.189],"8e5544",BOIS)
        for j in range(13):
            v=(j+.5)/13.
            p=cote(0,v)
            t=cote(1,v)
            o.poutre(p-Y*.132,t-Y*.132,.144,"844435",BOIS,.234)
            o.courbe([p,t,cote(2,v),cote(3,v),cote(4,v),cote(5,v)],
                     [.086,.081,.067,.039,.025,.008],r.choice(["c37458","af4d37","d87c52"]),TERRE,7,True,lisser=True)
            disque(o,p+milieu*.021,milieu,.066,.045,"a0462f",TERRE,10)
            disque(o,p+milieu*.051,milieu,.029,.041,"d99565",TERRE,7)
        o.courbe([cote(j,0)+Y*.037 for j in range(6)],[.149,.139,.118,.098,.094,.069],
                 "a94935",TERRE,9,lisser=True)
        for j in [0.,.333,.667]:
            points=[cote(k,j)-Y*.234 for k in range(6)]
            for p,q in zip(points,points[1:]):
                o.poutre(p,q,.128 if j else .193,"71432b",BOIS)
        for h,d,t,e,mat in [(3.859,3.98,PIERRE,.236,GRÈS),(3.971,4.066,OMBRE,.102,GRÈS),
                            (4.031,4.131,IVOIRE,.087,GRÈS),(3.689,3.91,BLEU,.114,ÉMAIL)]:
            o.poutre(centre+a*d+Y*h,centre+b*d+Y*h,e,t,mat,.47)
        for j in range(11):
            v=(j+.5)/11
            p=centre+a.lerp(b,v)*4.37+Y*3.911
            o.taille_douce(p,(.139,.177,.428),IVOIRE,GRÈS,axes=(-lat,Y,milieu),coupe=.016)
        o.poutre(centre+Y*3.94,centre+a*3.74+Y*3.94,.163,FONCE,BOIS)
        for h,d in [(4.16,3.336),(4.692,2.214)]:
            o.poutre(centre+a*d+Y*h,centre+b*d+Y*h,.129,CHENE,BOIS)
        rosace(o,centre+a*4.12+Y*3.843,lat,Y,.131,OR,LAITON,7)
    for h,d,k,t in [(3.897,.469,.165,FONCE),(3.736,.311,.177,OR),(6.319,.369,.136,FONCE),
                    (6.453,.291,.141,JADE),(6.541,.31,.069,OR)]:
        disque(o,centre+Y*h,Y,d,k,t,LAITON if t==OR else BOIS,16)
    o.fut(centre+Y*6.549,centre+Y*7.346,.162,.018,JADE,CUIVRE,10)
    o.boule(centre+Y*6.89,(.155,.175,.155),OR,LAITON,12,6)
    o.boule(centre+Y*7.217,(.065,.071,.065),OR,LAITON,9,5)


def pavillon(sortie):
    g=Fabrique("Pavillon","rovia",sortie)
    r=g.r
    cle="pavillon"
    o=g.lot(cle,"Dome_des_sources")
    c=g.contact(cle,"Escalier")
    p=ORIGINE
    dallage(o,p,r)
    disque(c,p-Y*.167,Y,4.162,.334,PIERRE,PLEIN,40)
    # Le bord du dallage s'enfonce dans la sente sur la moitié sud.
    for i in range(20):
        a,b=radial(pi*i/20),radial(pi*(i+1)/20)
        t=[p+a*4.121,p+b*4.121,p+b*5.13-Y*.252,p+a*5.13-Y*.252]
        o.face(t,melange(PIERRE,.93+.077*sin(2.61*i)),GRÈS)
        c.face([q-Y*.002 for q in t])
    for i in range(8):
        a,b=[radial(k*pi*.25-pi*.125) for k in (i,i+1)]
        q=p+a*3.61
        colonne(o,q,2.838)
        disque(c,q+Y*1.521,Y,.259,3.045,PIERRE,PLEIN,10)
        u=(b-a).normalized()
        v=(a+b).normalized()
        z=p+(a+b)*1.805+Y*2.822
        rayon=3.61*sin(pi*.125)-.178
        cintre(o,z,u,v,rayon,.638,.236,.396,OMBRE,n=17)
        cintre(o,z+v*.214,u,v,rayon,.645,.24,.082,PIERRE,n=17,claveaux=True,cle=.046)
        cintre(o,z-v*.214,u,v,rayon,.639,.209,.081,PIERRE,n=17,claveaux=True,cle=.052)
        cintre(o,z+v*.258,u,v,rayon+.069,.741,.038,.033,IVOIRE,n=21)
        for s in (-1,1):
            for j in range(10):
                ua,ub=[s*rayon*k/10 for k in (j,j+1)]
                A=z+u*ua+Y*(.633*sqrt(1.-(ua/rayon)**2))
                B=z+u*ub+Y*(.633*sqrt(1.-(ub/rayon)**2))
                for face in (-1,1):
                    v0=v*.173*face
                    o.face([A+v0,B+v0,z+u*ub+Y*.941+v0,z+u*ua+Y*.941+v0],PIERRE,GRÈS)
        if i%2==1:
            t=p+a*3.11+Y*2.736
            o.courbe([t+Y*.336,t+Y*.984],.019,OR,LAITON,6)
            lanterne(o,t,u,1.119)
            g.eclairer(t,"ffd691",4.153,.733,.21)
    battants=g.lot(cle,"Battants")
    seuil(g,battants,c,p-Z*.971)
    # Ajouter le volume de la porte avant le registre des contacts.
    couverture(o,p,r)
    arabesques(battants,p-Z*.971,r)
    lierre(o,p)
    g.ajouter(cle,o,battants,c)
    g.finir(p,13.)
