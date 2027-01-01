"""Dernier village. Les logis de la cuvette bornent la place des toiles rouges.

Les dimensions, les implantations et les trois ouvertures ont une source
unique dans rovia_voiles_plan. Les façades restent détaillées dans les
ruelles extérieures. Les claires-voies des ateliers sont traversantes.
"""
from random import Random
from fabrique_blender import *
import rovia_voiles_plan as plan
from rovia_membrures import toiture,MELEZE,NOIX,CARMIN,CREME,ETAIN
from rovia_pans import chassis,dormant
from rovia_huis import mur_perce,battant
from rovia_rivages import Relief,angle
from rovia_sylvain import drapeau,feuille_dor
from rovia_ramees import arbre,couleur,poterie,ramee
from rovia_negoces import fardage

SEL="e3cda9"
BRUN="784432"
TUF="b49c84"
SABLE="ceb692"
BLEU="366176"
ECARLATE="c6493b"
FUT="754134"
MURS=("f2e3bf","dba57e","f0e2d4","d5c793","bf7860","f7e6bf","eab78b","a4c7bc")
TENTURES=(CARMIN,"257986","ad573d","427f74","545f77","873132","ba4f34","375474")
POUTRES=("643a2e","834f35","663635","73443a","703f28","74472e","713231","573732")
BANC="ferronnerie_marine"


def logis(d,i):
    x,z,w,l,a=plan.adresse(d,i)
    return point(x,plan.PLANCHER,z),radial(a),radial(a+pi*.5),w,l


def banque(g,r):
    # Le profil de vitrage reste constant et les impostes sont interchangeables.
    # Les cadres de bois conservent leur largeur en mètres, y compris au fond
    # de la venelle la plus étroite.
    for k,(volet,bois) in enumerate(zip(TENTURES,POUTRES)):
        for ajoure in (False,True):
            o=g.lot(BANC,("Jour" if ajoure else "Cadre")+str(k),modele=True)
            chassis(o,o,0*Y,X,1.284,1.626,volet,bois,r,k%2,ajoure)
            if ajoure:
                for s in (-1,1):
                    q=Y*.874+X*.477*s-Z*.213
                    o.bloc(q,(.092,1.72,.079),bois,BOIS)
                    disque(o,q+Y*.194-Z*.074,Z,.044,.135,OR,LAITON,8)
                o.bloc(Y*.802-Z*.238,(1.332,.079,.081),bois,BOIS)
            g.ajouter(BANC,o)
        o=g.lot(BANC,"PorteMarine%d"%k,modele=True)
        dormant(o,o,Y*.0,X,r,volet,bois,1.862,2.733)
        g.ajouter(BANC,o)


def fanal(o,p,u,ton):
    v=u.cross(Y)
    q=p+v*.621
    o.poutre(p,q+v*.08,.084,NOIX,BOIS,.096)
    o.poutre(p-Y*.322,q-v*.08,.076,NOIX,BOIS)
    o.fut(q,q-Y*.24,.021,.021,FER_NOIR,FER,6)
    a=q-Y*.49
    o.fut(a-Y*.219,a+Y*.219,.161,.188,"ffcb73",LAMPE,6)
    for k in range(6):
        w=radial(k*pi/3.)
        o.poutre(a+w*.161-Y*.224,a+w*.19+Y*.224,.024,OR,LAITON)
    disque(o,a-Y*.24,Y,.181,.067,FER_NOIR,FER,6)
    o.fut(a+Y*.204,a+Y*.312,.237,.044,ton,ÉMAIL,6)
    o.boule(a-Y*.327,(.039,.078,.039),OR,LAITON,6)


def seuil(g,o,c,p,u,largeur,k,i,r):
    v=u.cross(Y)
    axes=equerre(u)
    ouvert=i in plan.OUVERTS
    ton,bois=TENTURES[k],POUTRES[k]
    q=p+v*.017
    if ouvert:
        for s in (-1,1):
            t=q+u*s*(largeur*.5+.013)
            battant(o,c,t-v*.109,-u*s,largeur*.5,2.836,s*pi*.542,.128,ton)
            o.bloc(t+u*s*.12+Y*1.438,(.251,2.874,.34),bois,BOIS,axes)
            o.bloc(t+u*s*.141+Y*.261,(.307,.538,.424),TUF,BLOC,axes)
        o.bloc(p+Y*2.965,(largeur+.862,.254,.49),bois,BOIS,axes)
    else:
        g.pose(BANC,"PorteMarine%d"%k,q,angle(u),1.)
    # Marquise avec une rive festonnée. La pointe de l'étrave est reprise
    # en ferronnerie au-dessus des portes sur la place.
    a=p+Y*3.125+v*.069
    longueur=largeur+.994
    for j in range(11):
        b=a+u*(j-5)*longueur/11.
        d=b+v*1.232-Y*.318
        teinte=ton if j not in (1,9) else CREME
        o.poutre(b,d,longueur/11.+.004,teinte,BOIS,.087)
        o.bloc(d,(longueur/11.+.006,.178,.117),bois,BOIS,axes)
        if j%2==0:
            o.fut(d-Y*.143,d-Y*.031,.035,.092,OR,LAITON,7)
    for s in (-1,1):
        a0=a+u*s*(largeur*.5+.237)
        o.poutre(a0-Y*.826,a0+v*1.079-Y*.325,.115,bois,BOIS)
        fanal(o,a0+u*s*.276-Y*.326,u,ton)
        if i%2==0 or ouvert:
            disque(o,a0-v*.039-Y*.627,v,.134,.119,ETAIN,FER,10)
    if ouvert:
        g.eclairer(p+v*.72+Y*2.312,"ffbe77",5.2,1.67,.124)


def rebord(o,p,u,v,n,index):
    # La couleur de la teinture, les épis et les flacons du relais se
    # lisent aussi de la rue lorsque les portes sortent du champ.
    if n==plan.RELAIS:
        for i in range(2+index%2):
            t=p+u*((i-.5)*.212-.177)
            verre=("276363","499a93","a86032")[(i+index)%3]
            h=.144+.048*((i+index)%4)
            o.fut(t,t+Y*h,.082,.091,verre,ÉMAIL,11)
            o.fut(t+Y*h,t+Y*(h+.056),.091,.033,verre,ÉMAIL,11)
            disque(o,t+Y*(h+.107),Y,.034,.106,verre,ÉMAIL,9)
            disque(o,t+Y*(h+.164),Y,.038,.045,MELEZE,BOIS,9)
            disque(o,t+Y*(h*.571),Y,.09,.078,CREME,CHAUX,12)
        return
    if n==plan.FOURNIL:
        t=p+u*(.275 if index%3 else -.251)
        o.fut(t,t+Y*.23,.094,.121,"c38661",ÉMAIL,11)
        disque(o,t+Y*.23,Y,.129,.054,CREME,ÉMAIL,12)
        for i in range(9):
            b=t+radial(i*2.39)*.126+Y*(.561+i*.025)
            o.poutre(t+Y*.186,b,.012,"b08136",BOIS)
            for k in range(5):
                d=radial(k*2.02)*.019
                o.boule(b+d+Y*k*.026,(.022,.038,.022),("e9ab3e","ffdd83")[k%2],FRUIT,6,3)
        return
    for j in (-1,1):
        t=p+u*(.387*j)
        o.fut(t,t+Y*.256,.081,.109,BLEU if j==1 else CREME,ÉMAIL,11)
        disque(o,t+Y*.261,Y,.117,.032,OR,LAITON,10)
        for i in range(5):
            m=t+Y*(.527+i*.028)+radial(i*2.33)*.116
            o.poutre(t+Y*.212,m,.014,"50783f",BOIS)
            o.boule(m,(.066,.054,.066),("587bce","91c9ef","f7e3ad")[i%3],PETALE,7,4)


def lambris(o,p,u,v,l,h,xs,k,n,face,porte=0.):
    """Le dormant rejoint le parement, le bas des murs reçoit les coups de banc."""
    axes=equerre(u)
    couleur=TENTURES[k]
    bois=POUTRES[k]
    fond=p-v*.347
    pourtour=((-l*.5,-porte*.5),(porte*.5,l*.5)) if porte else ((-l*.5,l*.5),)
    for x0,x1 in pourtour:
        milieu=fond+u*(x0+x1)*.5
        nb=ceil((x1-x0)/.367)
        for j in range(nb):
            m=(j+.5)/nb
            a=fond+u*(x0+m*(x1-x0))
            o.bloc(a+Y*.451-v*.019,((x1-x0)/nb-.008,.762,.058),
                   melange(bois,1.12+.071*sin(j*7.761)),BOIS,axes)
        for y,ha,prof,ton in [(.09,.168,.126,bois),(.819,.064,.149,couleur),(.884,.091,.171,bois)]:
            o.bloc(milieu+Y*y-v*(prof*.5-.014),(x1-x0,ha,prof),ton,BOIS,axes)
    for y,ha,prof,ton in [(2.978,.151,.117,bois),(3.094,.056,.091,couleur),(h-.138,.203,.241,bois)]:
        o.bloc(fond+Y*y-v*prof*.5,(l,ha,prof),ton,BOIS,axes)
    for j in (-1,1):
        a=fond+u*j*(l*.5-.48)
        o.bloc(a+Y*h*.5-v*.087,(.236,h,.219),bois,BOIS,axes)
        o.poutre(a+Y*2.961-v*.079,a-u*j*.881+Y*(h-.139)-v*.079,.161,bois,BOIS)
        if porte:
            t=fond+u*j*(porte*.5+.131)-v*.052
            o.bloc(t+Y*1.436,(.237,2.911,.147),bois,BOIS,axes)
    for x in xs:
        a=fond+u*x
        for s in (-1,1):
            o.bloc(a+u*s*.691+Y*1.833-v*.038,(.127,1.76,.141),bois,BOIS,axes)
            t=a+u*(s*.449)-v*.191+Y*.988
            o.poutre(t,t+Y*.194+v*.152,.082,MELEZE,BOIS)
        o.bloc(a+Y*.969-v*.088,(1.664,.107,.296),MELEZE,BOIS,axes)
        o.bloc(a+Y*2.748-v*.069,(1.756,.136,.273),bois,BOIS,axes)
        # Le bord du lambrequin reprend la couleur du puits.
        for j in range(9):
            b=a+Y*2.629-v*.179+u*(j-4)*.173
            c=CREME if j%4==0 else couleur
            o.bloc(b,(.174,.194,.071),c,ÉTOFFE,axes)
            disque(o,b-Y*.084,v,.087,.068,c,ÉTOFFE,10)
            disque(o,b-Y*.089-v*.039,v,.018,.009,OR,LAITON,8)
        indice=k+round(x)+face
        if indice%2:rebord(o,a-v*.137+Y*1.027,u,v,n,indice)


def enseigne(o,p,u,i):
    v=u.cross(Y)
    t=p+Y*3.478+v*1.446
    for s in (-1,1):
        a=t+u*s*.696
        o.poutre(a,a-v*1.477,.084,OR,LAITON)
        o.poutre(a,a-v*1.298+Y*.461,.062,ETAIN,FER)
        anneau(o,a,u,Y,.111,.022,OR,LAITON,12)
        disque(o,a,v,.056,.218,OR,LAITON,10)
    disque(o,t,v,.527,.103,NOIX,BOIS,30)
    disque(o,t+v*.056,v,.473,.037,BLEU,ÉMAIL,30)
    anneau(o,t+v*.088,u,Y,.448,.026,OR,LAITON,28)
    a=t+v*.106
    if i==plan.VOILERIE:
        o.face([a-u*.061+Y*.324,a-u*.356-Y*.22,a-u*.061-Y*.188],CREME,ÉMAIL)
        o.face([a+u*.026+Y*.256,a+u*.026-Y*.168,a+u*.346-Y*.142],ECARLATE,ÉMAIL)
        o.poutre(a-Y*.276-u*.253,a-Y*.24+u*.262,.058,SABLE,BOIS)
    elif i==plan.FOURNIL:
        disque(o,a,v,.297,.078,"d28538",GRÈS,26)
        for j in (-1,0,1):
            t=a+u*j*.124+v*.048
            o.courbe([t-Y*.213-u*.114,t-Y*.092-u*.036,t+Y*.018,t+Y*.211+u*.123],
                     [.006,.028,.039,.004],CREME,BOIS,8)
    else:
        for i in range(8):
            n=u*sin(i*pi/4)+Y*cos(i*pi/4)
            for s in (-1,1):
                o.face([a,a+n*(.378 if i%2==0 else .242),a+n*.072+n.cross(v)*s*.067],
                       CREME if s==1 else CARMIN,ÉMAIL)
        disque(o,a+v*.014,v,.067,.041,OR,LAITON,13)

def sabords(g,o,c,p,u,largeur,h,k,n,face,ouvert,r):
    v=u.cross(Y)
    axes=equerre(u)
    avant=face==0
    l=largeur
    porte=2.868 if ouvert else 1.862
    trous=[(.0,porte,.0,2.868)] if avant else []
    # Réserver une bande pleine pour les contrevents de la porte et l'enseigne.
    cote=.337*l
    if avant and l<12.5:cote=.347*l
    xs=[-cote,cote] if avant else [l*x for x in ((-.324,.0,.324) if l>=11.4 else (-.236,.236))]
    if avant and l>=16.83:xs=[-.392*l,-.211*l,.211*l,.392*l]
    if face==2 and n==plan.FOURNIL:xs=xs[:-1]  # conduit et réserve de bois
    if face==2 and n==plan.RELAIS:xs=[x for x in xs if x!=.0]  # rose des caps
    for x in xs:trous.append((x,1.284,1.021,2.647))
    if ouvert:
        mur_perce(o,c,p-v*.174,u,l,h,.348,trous,MURS[k],CHAUX)
        lambris(o,p,u,v,l,h,xs,k,n,face,porte if avant else .0)
        if avant:enseigne(o,p,u,n)
    for x in xs:
        q=p+u*x+Y*1.021
        g.pose(BANC,("Jour" if ouvert else "Cadre")+str(k),q,angle(u),1.)
        if ouvert:c.bloc(q-v*.151+Y*.813,(1.286,1.629,.061),NOIX,PLEIN,axes)
        if (avant or face==2 and k%2) and (n+int(x))%3!=1:
            ramee(g,q+v*.316-Y*.102,angle(u),r,(k+n)%6,.625,.43,113)
    bois=POUTRES[k]
    if avant:seuil(g,o,c,p,u,porte,k,n,r)
    # Soubassement interrompu pour les vantaux et leurs seuils.
    for s in (-1,1):
        demi=(l-porte)*.5 if avant else l*.5
        a=p+u*s*(l-demi)*.5
        o.bloc(a+Y*.232,(demi,.563,.184),TUF,BLOC,axes)
        o.bloc(a+Y*.55+v*.073,(demi,.098,.175),SABLE,GRÈS,axes)
        b=p+u*s*(l*.5-.122)
        o.bloc(b+Y*h*.5,(.247,h,.254),bois,BOIS,axes)
        for y in (.316,h-.425):
            o.bloc(b+Y*y,(.318,.186,.305),ETAIN,FER,axes)
    if h>5.98:
        # Deux rangs de baies pour les maisons du second cercle.
        o.bloc(p+Y*3.481+v*.083,(l+.319,.264,.337),bois,BOIS,axes)
        nb=3 if l>11.2 else 2
        for j in range(nb):
            x=(j-(nb-1)*.5)*(l-3.827)/(nb-1)
            q=p+u*x+Y*4.31
            g.pose(BANC,"Cadre%d"%((k+4)%8),q,angle(u),1.)
            if face==0 and j==1:
                ramee(g,q+v*.291-Y*.1,angle(u),r,(k+4)%6,.744,.596,142)
        for s in (-1,1):
            q=p+u*s*(l*.5-.218)+v*.117
            o.poutre(q+Y*4.402,q+Y*3.546-u*s*.876,.162,bois,BOIS)
    o.bloc(p+Y*(h-.096),(l+.267,.232,.311),bois,BOIS,axes)
    if face in (0,2):
        for j in range(9):
            b=p+u*((j-4)*l/9.334)+Y*(h-.336)+v*.117
            o.bloc(b,(.134,.221,.442),TENTURES[k],BOIS,axes)
            disque(o,b+v*.228,v,.042,.034,OR,LAITON,8)


def la_maison(g,o,c,d,i,r):
    p,u,v,w,l=logis(d,i)
    axes=(u,Y,v)
    ouvert=i in plan.OUVERTS
    k={plan.VOILERIE:0,plan.FOURNIL:5,plan.RELAIS:1}.get(i,(i*5+i//3)%8)
    h=6.839 if i in plan.GUET else 6.393 if i not in plan.TOITS_RONDS and i%3==0 else 3.891+.152*(i%4)
    if ouvert:h=4.513 if i==plan.VOILERIE else 4.141
    if ouvert:
        c.bloc(p-Y*.132,(w,.264,l),MELEZE,PLEIN,axes)
        nb=round(l/.353)
        for j in range(nb):
            a=p+v*((j+.5-nb*.5)*l/nb)-Y*.138
            o.bloc(a,(w,.274,l/nb-.007),melange(MELEZE,r.uniform(.81,1.08)),BOIS,axes)
        # Traces des clous au-dessus des solives, même à la porte.
        for j in range(nb):
            a=p+v*((j+.5-nb*.5)*l/nb)
            for s in (-1,1):
                for x in (.167,.418):
                    disque(o,a+u*s*w*x,Y,.017,.007,ETAIN,FER,6)
    else:
        o.bloc(p+Y*(h*.5-.146),(w,h+.292,l),MURS[k],CHAUX,axes)
        c.bloc(p+Y*(h*.5-.131),(w+.151,h+.262,l+.151),NOIX,PLEIN,axes)
    for face,(a,e,taille) in enumerate(((p+v*l*.5,u,w),(p+u*w*.5,-v,l),
                                      (p-v*l*.5,-u,w),(p-u*w*.5,v,l))):
        sabords(g,o,c,a,e,taille,h,k,i,face,ouvert,r)
    t=p+Y*h
    if ouvert:
        # Les entraits supportent les luminaires, sans montant dans l'aire
        # de tracé. Au-dessus du panier du boulanger on voit le vrai rampant.
        for s in (-1,0,1):
            q=t+v*(s*l*.314)
            o.bloc(q-Y*.111,(w,.251,.277),POUTRES[k],BOIS,axes)
            for j in (-1,1):
                a=q+u*j*w*.36
                o.poutre(a,a+u*j*w*.116-Y*.916,.216,NOIX,BOIS)
        for j in (-1,1):
            b=t+u*j*w*.237
            fanal(o,b-v*.621-Y*.214,u,TENTURES[k])
            g.eclairer(b-Y*1.013,"ffcc8f",6.36,2.214,.274)
    toiture(o,c,t,u,w,l,i,MURS[k],POUTRES[k],r)
    if i in plan.GRENIERS:
        # La poutre de levage sort sous la quille du grenier. Guindeau,
        # flasque et cordage de chanvre appartiennent à cette remise.
        q=t+v*l*.5+Y*.41
        o.bloc(q+v*.85,(.196,.221,2.366),MELEZE,BOIS,axes)
        b=q+v*1.921-Y*.176
        disque(o,b,u,.192,.076,NOIX,BOIS,12)
        for s in (-1,1):
            disque(o,b+u*.068*s,u,.224,.056,OR,LAITON,12)
            disque(o,b+u*.116*s,u,.084,.071,FER_NOIR,FER,8)
        o.courbe([b-v*.179,b+Y*.178,b+v*.194,b+v*.194-Y*1.256],.029,CORDAGE,BOIS,6)
        anneau(o,b+v*.194-Y*1.31,u,Y,.096,.019,ETAIN,FER,13)
    for j in (-1,1):
        a=p+v*(l*.5+1.151)+u*j*(w*.5-.912)
        if (i+j)%3==0:
            poterie(g,c,a,angle(u)+1.2*j,r,.966)
        elif i in plan.GRENIERS and j==1:
            fardage(g,c,a,angle(u),i%4,.693)
    if i in plan.GUET or i==plan.RELAIS:
        drapeau(o,p+v*(l*.5+.288)+Y*(h-.26)+u*w*.394,u,v,1.146,2.437,TENTURES[k])


def voiles(sortie,controle=None):
    g=Fabrique("Voiles004","rovia",sortie)
    d=Relief(sortie).plan
    banque(g,g.r)
    for j,(debut,fin) in enumerate(plan.GROUPES):
        cle=plan.coque(debut)
        o=g.lot(cle,"LogisAuxVoiles%d"%j)
        c=g.contact(cle,"MaisonsAuxVoiles%d"%j)
        for i in range(debut,fin):
            if i in plan.ARBRES:
                p,u,v,w,l=logis(d,i)
                arbre(g,c,p,angle(u),2.797,i%2+2,1.096)
                for k in range(13):
                    q=p+radial(k*2.452)*g.r.uniform(1.527,3.717)
                    couleur(g,q,angle(u)+k,g.r,g.r.uniform(1.154,1.814),k%5)
            else:
                la_maison(g,o,c,d,i,Random(427663+i*737))
        g.ajouter(cle,o,c)
    if controle is not None:return controle(g)
    g.finir((plan.PUITS[0],plan.PLANCHER,plan.PUITS[1]),114.)
