"""Le pan nord-ouest de la tour du désert et sa couronne vue du disque."""
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from fabrique_blender import (
    BLOC, CUIVRE, FER, Fabrique, GRÈS, LAITON, LAMPE, Random, X, Y, Z, anneau, atan2, ceil, cintre, cos,
    disque, equerre, melange, pi, point, radial, sin, tau, ÉMAIL,
)
from ensembles_blender import SCENES
from dunes_parures import NUIT,BLEU,JAUNE,ETAIN,VERRE,sceau

PIED=point(3360.,13.,2720.)
PORTE=point(-17.90713,0.,-13.28971)
RAYON=26.3
CORPS="fut_des_dunes"
DETAILS="cuivres_des_dunes"
SABLE="c4956a"
CALCAIRE="c1ad8d"
ARGILE="955741"
GLAÇURE="336577"
OMBRE="4b4649"
ARDOISE_BLEUE="626f80"
ECLAT="f9c073"


def parement(o,c,a,b,bas,haut,ton):
    if (b-a).length<.001:
        return
    for lot in o,c:
        lot.face([a+Y*bas,b+Y*bas,b+Y*haut,a+Y*haut],ton,BLOC)


def assise(o,c,p,u,l,r):
    """Les joints courent jusqu'au bord réel de l'embrasure."""
    if l<.441:
        return
    axes=equerre(u)
    v=u.cross(Y)
    for y,h,prof,t in ((.196,.661,.673,OMBRE),(.726,.417,.542,ARGILE),
                       (1.004,.172,.603,CALCAIRE),(2.746,.164,.425,GLAÇURE)):
        o.bloc(p+Y*y+v*(prof*.464),(l,h,prof),t,BLOC,axes)
    c.bloc(p+v*.241+Y*.462,(l,1.311,.789),OMBRE,BLOC,axes)
    for j in range(3):
        n=ceil(l/(1.599+j*.146))
        for i in range(n):
            t=p+u*(l*((i+.5)/n-.5))+Y*(1.343+.532*j)
            o.taille_douce(t+v*.214,(l/n-.013,.519,.473),melange(SABLE,r.uniform(.748,1.211)),
                           GRÈS,axes,coupe=.019)


def fut(g):
    o=g.lot(CORPS,"FutDunes","Tour",modele=True)
    c=g.contact(CORPS,o.nom)
    r=Random(6012)
    coins=[radial(i*tau/5-pi/2)*RAYON for i in range(5)]
    for i,b in enumerate(coins):
        a=coins[(i+1)%5]
        u=(b-a).normalized()
        v=u.cross(Y)
        p=(a+b)*.5
        l=(b-a).length
        axes=equerre(u)
        # Porte calculée sur le seuil des données. Elle est décalée de 6,676 m
        # sur le pan nord-ouest par rapport au milieu géométrique de la face.
        if i==4:
            if abs((PORTE-p).dot(v))>.0001:
                raise ValueError("Seuil hors façade")
            seuil=PORTE
            cap=atan2(u.z,u.x)
            gauche,droite=seuil-u*3.743,seuil+u*3.743
            bas=((a,gauche),(droite,b))
        else:
            bas=((a,b),)
        for t,f in bas:
            parement(o,c,t,f,-.618,8.243,SABLE)
            assise(o,c,(t+f)*.5,u,(f-t).length-2.283,r)
        if i==4:
            for t,f in ((gauche,gauche-v*1.024),(droite-v*1.024,droite)):
                parement(o,c,t,f,-.295,8.243,OMBRE)
            parement(o,c,gauche-v*1.024,droite-v*1.024,-.298,8.243,NUIT)
            o.bloc(seuil+Y*8.367-v*.392,(7.542,.316,1.293),OMBRE,BLOC,axes)
        for y,h,ton in ((8.243,15.641,SABLE),(15.641,31.073,"b28a68"),
                         (31.073,57.662,"9d8269"),(57.662,83.701,"81796f"),
                         (83.701,96.386,ARDOISE_BLEUE),(96.386,100.,BLEU)):
            parement(o,c,a,b,y,h,melange(ton,r.uniform(.896,1.054)))
        for y,h,e,t in ((13.862,.431,.41,ARGILE),(14.658,1.214,.766,CALCAIRE),
                        (15.432,.263,.921,GLAÇURE),(30.938,.412,.311,ARGILE),
                        (57.392,.572,.424,OMBRE),(83.473,.446,.72,NUIT),
                        (84.036,.748,.841,ETAIN),(95.93,1.133,1.016,ETAIN),
                        (97.092,1.233,1.254,NUIT),(98.225,.981,.936,ARDOISE_BLEUE),
                        (99.341,.562,1.174,ETAIN)):
            o.bloc(p+Y*y+v*e*.352,(l-3.719,h,e),t,BLOC,axes)
        for s in (-1,1):
            voisin=i==4 and s==1
            t=p+u*(s*(13.046 if voisin else 12.063))
            y=0.
            for j,(haut,ep,ton) in enumerate(((4.621,1.804,ARGILE),(14.681,1.703,SABLE),
                                              (33.025,1.639,CALCAIRE),(66.256,1.514,"a28c75"),
                                              (88.034,1.381,ETAIN),(99.834,1.144,ARDOISE_BLEUE))):
                if voisin:
                    ep*=.743
                delta=haut-y
                o.taille_douce(t+Y*(y+.5*delta)+v*ep*.336,(ep,delta,ep*.866),
                               ton,GRÈS,axes,coupe=ep*.121)
                o.bloc(t+v*ep*.769+Y*(y+.5*delta),(.171,delta-.324,.112),GLAÇURE,ÉMAIL,axes)
                o.bloc(t+Y*(haut-.249)+v*ep*.35,(ep*1.088,.421,ep*.943),
                       JAUNE if j in (1,4) else OMBRE,LAITON if j in (1,4) else FER,axes)
                if j==0:
                    c.bloc(t+v*(ep*.335)+Y*2.236,(ep,4.925,ep*.941),OMBRE,FER,axes)
                    for m in (-1,1):
                        a0=t+u*(m*ep*.262)
                        o.taille_douce(a0+v*(ep*.771)+Y*2.216,(.087,3.588,.082),CALCAIRE,GRÈS,axes)
                        for k in range(4):
                            h=.701+k*.878
                            d0=a0+v*(ep*.801)+Y*h
                            disque(o,d0,v,.079,.102,OMBRE,FER,7)
                            disque(o,d0+v*.064,v,.051,.041,JAUNE,LAITON,7)
                    o.taille_douce(t+Y*.212+v*(ep*.474),(ep*1.092,.492,ep*.727),
                                   OMBRE,BLOC,axes,coupe=.084)
                    for k in range(3):
                        o.bloc(t+Y*(1.684+k*.37)+v*(ep*.809),(.123+k*.094,.032,.049),JAUNE,CUIVRE,axes)
                if j==1:
                    for m in (-1,1):
                        o.bloc(t+Y*9.982+v*(ep*.777)+u*(m*ep*.279),
                               (.083,8.781,.048),OMBRE,GRÈS,axes)
                y=haut
            # Gros œuvre des facettes, puis doubles cannelures de cuivre.
            w=p+u*(s*7.346)
            o.taille_douce(w+Y*50.039+v*.419,(3.933,66.038,1.336),OMBRE,BLOC,axes,coupe=.632)
            for k in (-1,1):
                d=w+u*(1.046*k)
                o.fut(d+Y*16.481+v*.718,d+Y*82.994+v*.843,.719,.412,CALCAIRE,GRÈS,7)
                o.fut(d+Y*16.853+v*1.46,d+Y*82.682+v*1.294,.096,.056,
                      GLAÇURE,ÉMAIL,7)
            o.bloc(w+v*1.117+Y*49.891,(.314,65.152,.129),JAUNE,CUIVRE,axes)
        # Le toit porte la seule surface sommitale, à Y monde 113 m.
        for lot in o,c:
            lot.face([a+Y*100.,b+Y*100.,Y*100.],BLEU,BLOC)
        g.pose(DETAILS,"TableDesVents",PIED+p,atan2(u.z,u.x))
        if i!=4:
            for x in (-7.81,0.,7.81):
                g.pose(DETAILS,"TableDuSable",PIED+p+u*x,atan2(u.z,u.x),distance=165)
        else:
            g.pose(DETAILS,"TableDuSable",PIED+p-u*7.81,cap,distance=165)
    g.ajouter(CORPS,o,c)
    g.pose(CORPS,o.nom,PIED)
    return cap

def tables(g):
    o=g.lot(DETAILS,"TableDesVents","Tables",modele=True)
    p=point(0,49.94,.253)
    o.taille_douce(p,(8.922,66.863,.766),OMBRE,BLOC,coupe=.281)
    o.bloc(p+Z*.399,(7.616,65.851,.204),GLAÇURE,ÉMAIL)
    for s in (-1,1):
        a=p+X*(3.785*s)
        o.taille_douce(a+Z*.543,(.351,65.953,.36),JAUNE,CUIVRE)
        for i in range(9):
            b=a+Y*((i-4)*7.744)
            o.bloc(b+Z*.863,(.519,1.756,.351),BLEU,FER)
            o.bloc(b+Z*1.065,(.226,.34,.098),VERRE,LAMPE)
    for i in range(7):
        a=p+Y*((i-3)*9.078)+Z*.56
        for s in (-1,1):
            t=X*(s*3.212)
            o.poutre(a+t,a+Y*4.197,.319,ETAIN,CUIVRE)
            o.poutre(a+t,a-Y*4.197,.329,ETAIN,CUIVRE)
        if i in (0,3,6):
            sceau(o,a+Z*.17,X,Y,2.371,SABLE,ECLAT)
        else:
            disque(o,a,Z,.921,.316,NUIT,FER,10)
            o.fut(a+Z*.163,a+Z*.526,.671,.157,JAUNE,LAITON,5)
    # Échappée haute de la tour. Cinq plaques ajourées sous la corniche.
    for j in range(5):
        a=point((j-2)*4.467,87.813,.147)
        h=2.379+.916*cos((j-2)*1.246)
        o.bloc(a,(3.076,5.224,.317),NUIT,BLOC)
        cintre(o,a+Y*2.612,X,Z,1.379,h,.394,.722,ETAIN,BLOC,13,claveaux=True,cle=.207)
        for s in (-1,1):
            o.fut(a+X*(1.343*s)-Y*2.851+Z*.135,a+X*(1.343*s)+Y*2.684+Z*.135,
                  .249,.152,ARDOISE_BLEUE,GRÈS,8)
        o.bloc(a+Z*.211,(.528,4.545,.177),GLAÇURE,ÉMAIL)
        o.fut(a-Y*1.957+Z*.306,a+Y*(1.833+.316*cos(j*2.502))+Z*.306,
              .089,.021,VERRE,LAMPE,6)
    for j in range(-8,9):
        p=point(j*1.373,97.213,1.049)
        o.bloc(p,(.771,1.527,.413),ARDOISE_BLEUE,BLOC)
        o.bloc(p+Z*.291,(.301,.581,.226),JAUNE,LAITON)
    g.ajouter(DETAILS,o)
    o=g.lot(DETAILS,"TableDuSable","Tables",modele=True)
    for i in range(-3,4):
        h=1.266+4.433*cos(i*.392)
        p=point(i*.748,2.96,.144)
        o.taille_douce(p+Y*h*.5,(.681,h,.357),CALCAIRE,BLOC,coupe=.073)
        o.bloc(p+Y*h*.5+Z*.211,(.326,h-.361,.103),ARGILE,GRÈS)
        for j in range(abs(i)+1):
            o.bloc(p+Y*(.633+j*.312)+Z*.276,(.178,.141,.032),JAUNE,CUIVRE)
    cintre(o,Y*8.367+Z*.173,X,Z,2.54,2.89,.523,.547,OMBRE,GRÈS,13,claveaux=True,cle=.286)
    sceau(o,Y*8.284+Z*.472,X,Y,1.662,ARDOISE_BLEUE,ECLAT)
    g.ajouter(DETAILS,o)


def portail(g,angle):
    """Sas rentrant, deux vantaux de bronze et verrière en pointe."""
    u=radial(angle)
    v=u.cross(Y)
    seuil=PIED+PORTE
    o=g.lot(CORPS,"SeuilDesDunes","Seuil",modele=True)
    c=g.contact(CORPS,o.nom)
    c.bloc(point(0,4.052,-.837),(7.498,8.314,.32),NUIT,BLOC)
    for s in (-1,1):
        p=X*(s*1.859)
        o.taille_douce(p+Y*4.112-Z*.861,(3.686,8.263,.328),ARGILE,CUIVRE,coupe=.096)
        o.bloc(p+Y*3.818-Z*.676,(3.156,6.689,.147),OMBRE,FER)
        for h in (.741,6.288):
            o.bloc(p+Y*h-Z*.549,(3.389,.452,.173),SABLE,GRÈS)
            for i in range(5):
                t=p+X*((i-2)*.604)+Y*h-Z*.438
                o.fut(t,t+Z*.097,.103,.057,JAUNE,LAITON,6)
        for i in range(7):
            t=p+X*((i-3)*.417)
            o.taille_douce(t+Y*3.557-Z*.517,(.356,4.882,.172),GLAÇURE if i%2 else BLEU,
                           ÉMAIL,coupe=.052)
        for j in (-1,1):
            q0=p+X*(1.495*j)
            o.bloc(q0+Y*3.531-Z*.369,(.072,4.819,.117),JAUNE,LAITON)
            for i in range(6):
                disque(o,q0+Y*(1.5+i*.817)-Z*.299,Z,.055,.047,ETAIN,FER,7)
        a=p-X*(1.234*s)+Y*1.416-Z*.348
        anneau(o,a,X,Y,.211,.041,JAUNE,LAITON,19)
        o.fut(a+Y*.206-Z*.084,a+Y*.206+Z*.113,.077,.042,ETAIN,FER,8)
        b=X*(s*4.431)
        o.taille_douce(b+Y*4.179+Z*.416,(1.371,8.377,1.356),CALCAIRE,BLOC,coupe=.21)
        c.bloc(b+Y*4.183+Z*.532,(1.428,8.545,1.282),CALCAIRE,BLOC)
        for y in (.491,1.437,7.233,8.291):
            o.taille_douce(b+Y*y+Z*.457,(1.42,.726,1.411),OMBRE,GRÈS,coupe=.086)
            o.bloc(b+Y*(y+.348)+Z*.518,(1.394,.076,1.462),JAUNE,CUIVRE)
        for j in (-1,1):
            a=b+X*(j*.344)+Z*1.108
            o.fut(a+Y*1.827,a+Y*6.858,.153,.102,GLAÇURE,ÉMAIL,9)
            o.fut(a+Y*2.047+Z*.144,a+Y*6.673+Z*.103,.039,.037,ECLAT,LAMPE,7)
        for h in (.493,1.439):
            for i in (-1,0,1):
                disque(o,b+X*(i*.382)+Y*h+Z*1.174,Z,.101,.082,ARGILE,FER,7)
                disque(o,b+X*(i*.382)+Y*h+Z*1.212,Z,.066,.049,JAUNE,LAITON,7)
        for k in range(9):
            h=2.152+k*.519
            a=b+Y*h+Z*1.135
            for m in (-1,1):
                o.poutre(a+Y*.139,a+X*(m*.153),.033,ARGILE,CUIVRE)
                o.poutre(a-Y*.139,a+X*(m*.153),.033,ETAIN,CUIVRE)
            disque(o,a,Z,.044,.038,ECLAT if k in (0,4,8) else OMBRE,LAMPE if k in (0,4,8) else FER,6)
        g.eclairer(seuil+u*(s*4.222)+v*1.849+Y*3.731,ECLAT,8.156,2.471)
    for i in range(3):
        cintre(o,Y*8.262+Z*.469,X,Z,3.349+i*.64,3.557+i*.638,.57,1.128,
               (ARGILE,CALCAIRE,OMBRE)[i],BLOC,19,claveaux=True,cle=.231)
    for i in range(17):
        a=(i+.5)*pi/17
        p=point(4.278*cos(a),8.262+4.488*sin(a),1.054)
        disque(o,p,Z,.138,.093,GLAÇURE,ÉMAIL,6)
        disque(o,p+Z*.052,Z,.072,.054,ECLAT,LAMPE,6)
    o.bloc(point(0,7.644,-.366),(7.383,1.103,.343),NUIT,FER)
    for j in range(-6,7):
        o.bloc(point(j*.515,7.645,-.172),(.186,.771,.133),ETAIN,FER)
    sceau(o,point(0,4.279,-.306),X,Y,1.723,SABLE,ECLAT)
    sceau(o,point(0,9.359,.264),X,Y,1.59,ARDOISE_BLEUE,VERRE)
    g.ajouter(CORPS,o,c)
    g.pose(CORPS,o.nom,seuil,angle)
    g.eclairer(seuil+Y*5.736+v*.717,ECLAT,8.214,2.035)


def construire(racine,nom="TourDesDunes"):
    SCENES[nom]="stachion"
    g=Fabrique(nom,"stachion",racine)
    angle=fut(g)
    tables(g)
    portail(g,angle)
    # Conserver les contacts et les visuels de chaque module sur la même case.
    for banque in g.lots.values():
        for o in banque:
            if o.name.endswith("SeuilDesDunes"):
                o.location=(46.,0.,0.)
            elif o.name=="TableDesVents":
                o.location=(81.,0.,0.)
            elif o.name=="TableDuSable":
                o.location=(61.,0.,0.)
    g.finir(point(27.,47.,0.),130.,appuis=[CORPS])


if __name__=="__main__":
    sortie=Path(sys.argv[sys.argv.index("--")+1])
    (sortie/"jeu/monde").mkdir(parents=True,exist_ok=True)
    construire(sortie)
