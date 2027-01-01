"""Une façade d'émail traversée d'arcades. Motif commun aux kiosques du parvis."""
# ruff: noqa: F403,F405
from lexio_casino_ouvrage import *
from lexio_casino_hall import lustre


def couronne(lot,p,r,h,ton,n):
    """Profil réglé par les nervures du dôme. Alternance à la couture des lés."""
    o,d=lot.o,lot.d
    disque(o,p+Y*h*.089,Y,1.067*r,.249*h,CREME,GRÈS,n)
    for y,l,c in ((.224,1.119,OR),(.327,.915,TUF)):
        disque(o,p+Y*y*h,Y,r*l,.124*h,c,GRÈS,n)
    disque(o,p+Y*.311*h,Y,.967*r,.132*h,INDIGO,ÉMAIL,n)
    for k in range(n):
        def nervure(a):
            u=radial(tau*a/n)
            return [p+Y*y*h+u*(s*r) for y,s in ((.363,.995),(.494,.964),(.718,.759),
                                                  (.889,.471),(1.,.073))]
        for j,(a,b,c,t) in enumerate(zip(nervure(k),nervure(k)[1:],nervure(k+1),nervure(k+1)[1:])):
            o.face([a,b,t,c],melange(ton,1.+.129*(k%2)+.034*j),TUILE)
            o.poutre(a,b,.026*r,BRONZE,LAITON)
        if r>3.1:
            u=radial(tau*(k+.5)/n)
            chevron(d,p+u*r*.966+Y*h*.301,u.cross(Y),Y,.126*r,.053*h,OR)
    disque(o,p+Y*1.063*h,Y,r*.047,.337*h,OR,LAITON,10)
    o.boule(p+Y*1.159*h,(.084*r,)*3,OR,LAITON,12,6)


def hauteur(g):
    lot=Lot(g,"veranda","Belvédère")
    o=lot.o
    for x in (835.,848.,861.):
        for z in (3575.,3583.641,3597.47):
            pilier(lot,P(x,HAUT,z),4.911,.358,TUF)
            palme(lot,P(x+1.528,HAUT,z+.298),1.473,BRONZE)
        for z in (3579.116,3594.836):
            p=P(x+1.438,HAUT,z)
            tapis(o,p+Y*.018,X,6.42,3.717,PRUNE if z<3580. else LAGON)
            assise(lot,p-X*1.957,-Z,CIEL,1.024,2.38)
            assise(lot,p+X*1.957,Z,VELOURS,1.024,2.38)
            lot.fut(p,p+Y*.518,.357,.684,MIEL,BOIS,10)
            disque(o,p+Y*.548,Y,.763,.072,NACRE,GRÈS,10)
            pot(o,p+Y*.576,.149,.271,BRONZE,True)
            touffe(o,p+Y*.834,lot.r,.588,ROSE)
            lustre(lot,p+Y*4.876,1.279,PEAU)
    # Baldaquin de la rotonde, quatre lanternons d'angle.
    couronne(lot,P(847.91,TOIT,3589.5),9.108,8.233,PETROLE,32)
    for x in (833.683,862.18):
        for z in (3575.117,3604.048):
            couronne(lot,P(x,TOIT,z),3.284,4.619,LAGON,16)
    lot.ajouter()


def facade(g):
    lot=Lot(g,"nacre","Façades")
    o,d=lot.o,lot.d
    faces=[(830.01,3589.5,Z,36.363),(847.95,3571.431,-X,35.887),
           (865.89,3589.5,-Z,36.363),(847.95,3607.793,X,35.887)]
    for j,(x,z,u,l) in enumerate(faces):
        v=u.cross(Y)
        pas=l/9
        for h in (SOL,ETAGE,HOTEL,HAUT):
            haut=h==HAUT
            p=P(x,h,z)
            baies=[(0.,6.021,0.,4.336)] if not j and h==SOL else []
            if haut:
                baies=[(pas*k,pas-.653,0.,4.375) for k in range(-4,5)]
            lot.paroi(p,u,l,5.183,.475,baies,NACRE)
            p+=v*.239
            # Cordon de faïence sous le bandeau continu.
            for y,e,k,col in ((.271,.552,.28,TUF),(4.417,.189,.149,PETROLE),
                              (4.698,.227,.334,CREME),(4.893,.147,.482,SEL),(5.112,.105,.546,OR)):
                if y<.4 and h==SOL and not j:
                    for s in (-1,1):
                        o.bloc(p+Y*y+u*s*(l+6.212)*.25,((l-6.212)*.5,e,k),col,GRÈS,equerre(u))
                else:
                    o.bloc(p+Y*y,(l+.37,e,k),col,GRÈS,equerre(u))
            for i in range(-4,5):
                if not j and h==SOL and abs(i)<2:
                    continue
                q=p+u*i*pas
                if haut:
                    a=q-v*.157
                    cintre(o,a+Y*3.097,u,v,pas*.5-.331,1.142,.232,.663,CREME,GRÈS,12)
                    lot.rampe(a-u*pas*.428,a+u*pas*.428)
                elif h==HOTEL and ((j==1 and q.x>850.3) or (j==2 and q.z<3585.841)):
                    applique_diamant(o,q+Y*2.445,u,1.029,INDIGO)
                else:
                    baie(lot,q+Y*2.09,u,PETROLE if i%2 else BLEU,1.994,
                         lot.r.choice((INDIGO,CIEL,PEAU,FEUX[0])),False)
                    coquille(o,q+Y*3.128+v*.188,u,1.124,CIEL if i%2 else PETROLE)
                    if i%2 and h==ETAGE:
                        treillis(o,d,q+Y*.785+v*.491,u,2.834,.871,BRONZE)
                        o.bloc(q+Y*.676+v*.336,(3.084,.18,.831),SEL,GRÈS,equerre(u))
                        for s in (-1,1):
                            touffe(o,q+Y*.852+v*.279+u*s*.962,lot.r,.946,ROSE)
                a=q-u*pas*.5
                o.bloc(a+Y*2.429,(.322,4.862,.261),SEL,GRÈS,equerre(u))
                for y in (.635,4.137):
                    o.bloc(a+Y*y,(.461,.22,.337),TUF,GRÈS,equerre(u))
        # Muret de toiture et guirlande de perles.
        p=P(x,TOIT,z)
        o.bloc(p+Y*.319,(l+.294,.689,.389),SEL,GRÈS,equerre(u))
        o.bloc(p+Y*.715,(l+.486,.141,.557),TUF,GRÈS,equerre(u))
        for k in range(-4,5):
            o.boule(p+u*pas*k+Y*.947,(.248,)*3,OR,LAITON,10,5)
    # Le tympan central prend la largeur de trois modules.
    seuil(lot,P(SALLE[0],SOL,3589.5),Z,5.91)
    lot.porte(P(830.,SOL,3589.5),-Z,6.021,4.205,GRENAT)
    for s in (-1,1):
        pilier(lot,P(829.573,SOL,3589.5+s*3.648),4.676,.382)
        lot.applique(P(829.657,SOL+2.543,3589.5+s*4.913),Z,1.226)
    a=P(829.486,SOL+4.316,3589.5)
    o.bloc(a+Y*.453,(.662,.897,8.659),CREME,GRÈS)
    coquille(o,a-X*.342+Y*.543,Z,3.862,INDIGO)
    cintre(o,a-X*.311+Y*.543,Z,-X,3.96,3.31,.284,.532,IVOIRE,GRÈS,24,claveaux=True,cle=.159)
    lot.ajouter()


def parvis(g):
    lot=Lot(g,"parvis","Parvis")
    o=lot.o
    p=P(800.,12.013,3589.5)
    pale(o,p,X,-Z,21.,27.,CREME,GRÈS)
    for r,col,h in ((9.4,TUF,.009),(8.867,NACRE,.014),(6.691,PETROLE,.022),(6.391,SEL,.03)):
        disque(o,p+Y*h,Y,r,.008,col,ÉMAIL,36)
    for i in range(24):
        u=radial(i*tau/24)
        chevron(o,p+Y*.049+u*7.75,u,Y.cross(u),.937,.568,CIEL if i%2 else LAGON)
    for i in range(8):
        u=radial(i*tau/8)
        chevron(o,p+Y*.051+u*3.3,u,Y.cross(u),2.716,.846,BRONZE)
    for s in (-1,1):
        for t in (-1,1):
            a=p+X*8.01*s+Z*10.227*t
            lot.fut(a-Y*.212,a+Y*.649,2.133,2.087,TUF,GRÈS,16)
            disque(o,a+Y*.651,Y,2.157,.143,CREME,GRÈS,16)
            disque(o,a+Y*.744,Y,2.,.091,PETROLE,GRÈS,16)
            pilier(lot,a+Y*.756,4.291,.419)
            couronne(lot,a+Y*5.017,1.582,1.857,INDIGO,14)
            for k in range(8):
                u=radial(k*pi/4)
                pot(o,a+Y*.786+u*1.417,.376,.527,PRUNE,True)
                touffe(o,a+Y*1.299+u*1.417,lot.r,1.126,lot.r.choice(JASMIN))
            for k in (-1,1):
                lot.applique(a+Y*3.124+Z*.348*k,X*k)
            assise(lot,a-Z*3.349*t,-X*t,VELOURS,.929,3.51)
            palme(lot,a-X*3.621*s,1.679,LAGON)
        for x in (815.32,821.56):
            a=P(x,12.001,3589.5+s*6.561)
            palme(lot,a,2.24,INDIGO)
            assise(lot,a-Z*2.284*s,-X*s,PRUNE,1.177,3.65)
    lot.ajouter()
