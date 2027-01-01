"""Goskai, ville à l'aplomb du secteur méridional du plan 006-v1.

Le cercle habité, les lots, la rue traversante et les onze rues du plan
gouvernent l'implantation. La galerie des lentilles et les verreries sont
des inventions. La grève et les galeries au-delà des raccords sont séparées.
"""
import csv
import json
from math import atan2,cos,sin,pi,tau,radians

from fabrique_blender import (
    Fabrique,ROOT,point as p,X,Y,Z,equerre,radial,cable,melange,lanterne,
    anneau,disque,pale,ÉMAIL,LAITON,BLOC,GRÈS,PLEIN,BOIS,ROC,FER,LAMPE,
    CUIVRE,ÉTOFFE,
)
from stachion_rues import socle,lumignon
from stachion_goskai_voute import prisme,chambre
from stachion_goskai_habitat import (
    BASE,FIN,ADRESSES,logis,public,arbre,kiosque,OR,NACRE,SEL,BRUME,NOIX,MIEL,
    COQUILLE,CIEL,AMBRE,ETAIN,GRÉSÉ,globes,massif,veilleuse,
)
from gradins_blender import gradins,balustrade


DONNEES=ROOT/"docs/cartes/006-v1/donnees"
C=p(35.,-36.,3230.)
SUSPENDUS={603,608,628,630,641,676,770,826,833,860,866}
RAYON=274.


def parcelles():
    with (DONNEES/"implantations.csv").open(encoding="utf-8-sig",newline="") as f:
        for i,ligne in enumerate(csv.DictReader(f,strict=True)):
            x,z,l,e,a=[float(ligne[k]) for k in ("x_est_m","y_sud_m","largeur_m","profondeur_m","angle_horaire_deg")]
            q=p(x,C.y,z)
            if (q-C).length<=253.:
                yield i,ligne["type"],q,radians(a),l,e


def lire(trace):
    return [p(x,C.y,z) for x,z in trace]


def chevalet(g,i,q,u,l,e,voie):
    """Les onze volumes qui recoupent la rue portent sur ses flancs.

    Les piles restent à l'extérieur de l'enveloppe projetée de la voie.
    Les consoles et entraits franchissent la chaussée au-dessus de 3 m.
    """
    cle="goskai_ponts"
    nom="GosConsole"+str(i)
    o=g.lot(cle,nom)
    c=g.contact(cle,nom)
    d=g.lot(cle,"Proche"+nom)
    v=u.cross(Y)
    positions=[((t-q).dot(u),(t-q).dot(v)) for t in voie]
    xcut=[]
    h=e*.435+3.46
    for (x,z),(b,t) in zip(positions,positions[1:]):
        if max(z,t)<-h or min(z,t)>h or min(abs(x),abs(b))>l*1.6:
            continue
        if abs(z-t)<.0002:
            xcut+=[x,b]
        else:
            for y in (max(min(z,t),-h),min(max(z,t),h)):
                xcut.append(x+(b-x)*(y-z)/(t-z))
    if not xcut:
        raise ValueError(f"Goskai · rue perdue sous le lot {i}")
    ht=4.62
    portees=0
    socle(o,c,q+Y*(ht-.236),(l*.897,.467,e*.875),BRUME,GRÈS,u)
    for s,limite in ((-1,min(xcut)-3.393),(1,max(xcut)+3.393)):
        span=l*.424-limite*s
        if span<.57:continue
        portees+=1
        a=q+u*(limite+s*span*.5)
        socle(o,c,a+Y*2.091,(span,4.313,e*.792),"88716a",BLOC,u)
        for t in (-1,1):
            b=a+v*(t*e*.397)
            o.bloc(b+Y*.331,(span+.182,.734,.316),ETAIN,ROC,equerre(u))
            o.bloc(b+Y*3.679,(span+.08,.176,.199),OR,CUIVRE,equerre(u))
            if span>1.3:
                lumignon(d,b+Y*2.303,u*t,"ffd695")
        for t in (-.299,0.,.299):
            b=q+v*(t*e)+u*limite
            o.poutre(b+Y*3.187,b+Y*4.186-u*s*1.768,.227,MIEL)
            o.poutre(b+Y*4.067-u*s*1.628,b+Y*4.067+u*s*.354,.211,NOIX)
            for y in (.63,2.846):
                o.bloc(b+Y*y,(.225,.363,.647),ETAIN,GRÈS,equerre(u))
            o.bloc(b+Y*1.739,(.182,3.717,.48),COQUILLE,GRÈS,equerre(u))
    if not portees:
        raise ValueError(f"Consoles invisibles sous le lot {i}")
    for t in range(-2,3):
        q0=q+v*(e*.182*t)
        o.bloc(q0+Y*4.112,(l*.923,.285,.307),NOIX,BOIS,equerre(u))
        o.bloc(q0+Y*4.135,(l*.931,.107,.194),OR,LAITON,equerre(u))
    for t in (-1,1):
        a=q+v*(e*.428*t)
        o.bloc(a+Y*4.471,(l*.894,.175,.273),GRÉSÉ[i%12],ÉMAIL,equerre(u))
        for j in range(-4,5):
            d.bloc(a+u*(j*l*.089)+Y*4.486,(.16,.192,.305),OR,LAITON,equerre(u))
    g.ajouter(cle,o,d,c)
    return q+Y*ht


def quartiers(g,lots,voie):
    maisons=[logis(g,k) for k in range(12)]
    publics={i:public(g,i) for i in ADRESSES}
    arbres=[arbre(g,k) for k in range(3)]
    halles=[kiosque(g,k) for k in range(3)]
    if not set(ADRESSES).union(SUSPENDUS)<={i for i,t,*_ in lots if t=="toit"}:
        raise ValueError("Revoir les références de parcelles de Goskai")
    for i,typ,q,a,l,e in lots:
        u=radial(a)
        v=u.cross(Y)
        if typ=="toit":
            k=(i*17+i//3+int((q-C).length/12.))%12
            if i in SUSPENDUS:
                q=chevalet(g,i,q,u,l,e,voie)
                k=(1,3,6,7)[i%4]
            publics.get(i,maisons[k]).poser(q,a,(l/14.,1.,e/10.),112 if i in publics else 77)
            if i not in publics:
                g.eclairer(q+v*(.475*e)+Y*2.314+u*(1.71*l/14.),"ffbb72",5.91,1.18)
            else:
                for s in (-1,1):
                    g.eclairer(q+v*(e*.24*s)+Y*3.74+u,"ffce86",8.956,2.114)
                    g.eclairer(q+v*(e*.597*s)+Y*2.34,SEL,5.83,1.51)
                if i==592:
                    g.eclairer(q-u*3.693+Y*1.58,"ff8126",4.91,1.817,.034)
        elif typ=="arbre":
            arbres[(i+i//3)%3].poser(q,a,l/10.)
            g.eclairer(q+Y*3.319,NACRE,8.41,1.673)
        elif typ=="kiosque":
            halles[i%3].poser(q,a,l/10.,98)
            g.eclairer(q+Y*3.012,"ffce81",7.21,2.314)
        elif typ!="portail":
            raise ValueError(typ)


def construire(racine,nom="GoskaiStachion"):
    g=Fabrique(nom,"stachion",racine)
    plan=json.loads((DONNEES/"traces.json").read_text(encoding="utf-8-sig"))
    voie=lire(plan["voies"][5]["trace"][212:270])
    lots=list(parcelles())
    if len(lots)!=282 or lots[0][1]!="portail" or (lots[0][2]-C).length>.01:
        raise ValueError("Le repère central de Goskai a changé")
    chambre(g,"goskai_roche",C,RAYON,[(voie[0],voie[1]),(voie[-1],voie[-2])])
    quartiers(g,lots,voie)
    rues(g,plan,voie)
    promenade(g)
    astre(g,*lots[0][3:])
    jardins(g,lots,plan,voie)
    for ligne,banque in enumerate((BASE,FIN)):
        index=0
        for ob in g.lots[banque]:
            if not ob.name.startswith("Appuis"):
                index+=1
            ob.location=(19.*(index%8),-17.*(index//8+ligne*4),0.)
    g.finir(C+Y*9.,291.,appuis=[BASE])


def pave(o,pts,demi,h,ton,lien,*,ferme=False,fil=False):
    """Pierre continue découpée aux bissectrices et filet minéral des traversées."""
    if ferme and (pts[0]-pts[-1]).length>.01:
        raise ValueError("Couronne ouverte sur le plan")
    axes=[(y-x).normalized() for x,y in zip(pts,pts[1:])]
    bords=[]
    for i,c in enumerate(pts):
        avant=axes[i-1] if i or ferme else axes[0]
        apres=axes[i] if i<len(axes) else axes[0 if ferme else -1]
        f=(avant+apres).normalized()
        u=Y.cross(f)/avant.dot(f)
        bords.append((c+Y*h,u))
    for j,((a,u),(b,v)) in enumerate(zip(bords,bords[1:])):
        def ruban(x,y,teinte,matiere,decal=0.):
            p0,p1,p2,p3=a+u*x,b+v*x,b+v*y,a+u*y
            pts=[q+Y*decal for q in (p0,p1,p2,p3)]
            o.face(pts,teinte,matiere)
        ruban(-demi,demi,melange(ton,1.+.041*cos(j*2.479)),BLOC)
        for t in (-1,1):
            x=t*(demi-.174)
            ruban(x-.12,x+.12,lien,GRÈS,.004)
            if fil:
                x=t*(demi-.381)
                ruban(x-.042,x+.042,OR,LAITON,.006)
        if fil:
            # Courte clé de laiton sur la rive des neuf tranches.
            for k in range(3):
                r=(k+.5)/3
                t=(a.lerp(b,r))+Y*.009
                w=u.lerp(v,r).normalized()
                for s in (-1,1):
                    centre=t+w*s*(demi-.638)
                    pale(o,centre,w,w.cross(Y),.198,.214,NACRE if k==1 else SEL,ÉMAIL)


def rues(g,plan,voie):
    cle="goskai_rues"
    o=g.lot(cle,"GosPaves")
    for i in range(61,72):
        r=plan["rues"][i]
        pts=lire(r["trace"])
        if i<67:
            pts[0]=C+(pts[1]-C).normalized()*9.09
            pave(o,pts,.5*r["largeur"],.021,"b79b7e",GRÉSÉ[(i*3)%11],fil=True)
        else:
            pave(o,pts,.5*r["largeur"],.009,"987b6b" if i%2 else "987e70",COQUILLE,ferme=True)
    pave(o,voie,2.489,.034,"a58269",BRUME,fil=True)
    g.ajouter(cle,o)


def promenade(g):
    """Passerelle ouverte sur la ville, deux volées radiales dans des intervalles de rues."""
    cle="goskai_galerie"
    o=g.lot(cle,"GosTribune")
    c=g.contact(cle,"GosTribune")
    d=g.lot(cle,"ProcheGosTribune")
    n,ri,re,haut=54,26.34,30.04,4.36
    pas=tau/n
    seuils=(15,43)
    for i in range(n):
        a,b=radial(pas*i),radial(pas*(i+1))
        v=(a+b).normalized()
        u=Y.cross(v)
        q=C+Y*haut
        r0=q+a*ri
        r1=q+b*ri
        r2=q+b*re
        r3=q+a*re
        for lot in (c,o):
            lot.face([r0,r1,r2,r3],melange("c8a47a",.966+.051*sin(i*3.556)),BLOC)
            lot.face([x-Y*.47 for x in (r0,r3,r2,r1)],NOIX,BOIS)
        for s,(x,y) in enumerate(((r0,r1),(r3,r2))):
            o.face([x,y,y-Y*.47,x-Y*.47],BRUME,GRÈS)
            o.poutre(x-Y*.326,y-Y*.326,.093,OR,LAITON,.153)
            if i in seuils and s==0:
                continue
            c.face([x-Y*.459,y-Y*.459,y+Y*1.011,x+Y*1.011],BRUME)
            o.poutre(x+Y*.989,y+Y*.989,.115,MIEL,BOIS,.158)
            o.poutre(x+Y*.167,y+Y*.167,.187,BRUME,GRÈS,.238)
            o.fut(x,x+Y*1.035,.112,.085,ETAIN,FER,7)
            disque(d,x+Y*1.043,Y,.123,.082,OR,LAITON,7)
            for k in range(1,7):
                t=x.lerp(y,k/7)
                o.fut(t+Y*.238,t+Y*.974,.029,.026,OR,LAITON,4)
                if k%2==0:
                    prisme(d,t+Y*.371,t+Y*.826,.078,NACRE,ÉMAIL)
        if i in seuils:
            bas=C+v*13.39
            palier=(r0+r1)*.5
            l=(r1-r0).length
            vol=gradins(o,c,[bas,palier],l,teinte="be9677",socle=BRUME,nez=OR,bas=C.y-.16,bord=.136)
            for s in (-1,1):
                balustrade(o,c,vol,s*(l*.5-.068),pierre=BRUME,metal=OR,main=MIEL,
                           rythme=3.246,hauteur=1.006,colonnes=True,bornes=False)
                q0=bas+u*((l*.5-.079)*s)
                o.fut(q0,q0+Y*1.511,.18,.118,ETAIN,BLOC,8)
                prisme(o,q0+Y*1.366,q0+Y*2.032,.201,NACRE,LAMPE,7)
            g.eclairer(bas+Y*2.036,NACRE,5.826,1.661)
        # Suspentes et consoles de l'anneau, au-dessus des traversées.
        if i%3==0:
            t=C+a*((ri+re)*.5)
            o.poutre(t+Y*(haut-.577)-a*2.183,t+Y*(haut-.577)+a*2.183,.272,NOIX,BOIS)
            for s in (-1,1):
                b0=t+Y*(haut-.623)+a*s*2.067
                o.fut(b0,b0+Y*29.476,.063,.071,OR,CUIVRE,5)
                for y in (1.773,2.073,5.124):
                    disque(o,b0+Y*y,Y,.17,.126,OR,LAITON,6)
            lanterne(o,t+Y*3.021,u,.986,SEL)
            o.fut(t+Y*3.228,t+Y*3.691,.038,.038,NOIX,FER,5)
            if i%6==0:
                g.eclairer(t+Y*2.978,"ffcb81",8.612,2.716)
    for i in (34,48,94,111,151,171,222,236,281,295,341,351):
        v=radial(radians(i))
        u=Y.cross(v)
        t=C+v*28.184
        o.fut(t-Y*.166,t+Y*3.942,.848,.41,COQUILLE,BLOC,9,nuance=.113)
        c.fut(t-Y*.16,t+Y*3.947,.88,.524,NOIX,PLEIN,9)
        for y,r,h in ((.346,.982,.776),(.984,.876,.175),(2.914,.594,.123),(3.616,.769,.44)):
            disque(o,t+Y*y,Y,r,h,BRUME if h>.26 else OR,GRÈS,9)
        for s in (-1,1):
            o.poutre(t+Y*2.968,t+u*s*2.66+Y*3.88,.269,NOIX)
            for y in (1.551,2.278):
                disque(d,t+v*s*.679+Y*y,v,.193,.196,OR,LAITON,7)
                disque(d,t+v*s*.812+Y*y,v,.134,.119,NACRE,ÉMAIL,7)
    g.ajouter(cle,o,d,c)


def astre(g,angle,largeur,profondeur):
    """Le repère affleure dans le pavé. L'instrument reste suspendu autour de lui."""
    cle="goskai_astre"
    o=g.lot(cle,"GosAstrolabe")
    d=g.lot(cle,"ProcheGosLentilles")
    u=radial(angle)
    v=u.cross(Y)
    q=C+Y*.046
    disque(o,q-Y*.063,Y,10.856,.134,ETAIN,BLOC,72)
    disque(o,q-Y*.026,Y,9.816,.072,BRUME,GRÈS,72)
    for r,e,col in ((10.124,.046,OR),(9.704,.032,SEL),(6.613,.042,OR),(3.214,.045,NACRE)):
        anneau(o,q,X,Z,r,e,col,LAITON if col==OR else ÉMAIL,72)
    for i in range(72):
        t=tau*i/72+angle
        n=radial(t)
        m=n.cross(Y)
        pas=.84 if i%3==0 else .282
        pale(o,q+n*(9.508-pas*.5)+Y*.017,n,-m,pas,.12,SEL if i%8 else NACRE,ÉMAIL)
        if i%8==0:
            z=q+n*7.627+Y*.018
            for s in (-1,1):
                o.face([z+n*.923,z+m*.363*s,z-n*.821],NACRE if s==1 else OR,ÉMAIL)
            d.face([q+Y*.026+n*6.37,q+Y*.026+n*3.481+m*.17,q+Y*.026+n*3.481-m*.17],OR,CUIVRE)
    pale(o,q+Y*.023,u,-v,largeur,profondeur,CIEL,ÉMAIL)
    for j in range(9):
        x=q+u*((j-4)*largeur/9)+Y*.029
        pale(o,x,u,-v,largeur/10.02,profondeur*.832,BRUME,GRÈS)
        pale(o,x+Y*.006,u,-v,.111,.296,SEL if j!=4 else NACRE,LAMPE)
    # Trois cercles de lecture inclinés dont les pivots se croisent sur la lentille.
    milieu=C+Y*11.287
    o.fut(milieu,milieu+Y*19.991,.086,.159,OR,LAITON,8)
    for i in range(3):
        a=radial(angle+i*tau/3)
        b=a.cross(Y)
        axe=(Y+b*(.21+.544*i)).normalized()
        r=4.147+.985*i
        anneau(o,milieu,a,axe,r,.138,OR if i%2 else MIEL,CUIVRE,48)
        anneau(o,milieu,a,axe,r-.298,.043,NACRE,ÉMAIL,48)
        for j in range(24):
            t=tau*(j+.5)/24
            w=a*cos(t)+axe*sin(t)
            o.fut(milieu+w*(r-.315),milieu+w*(r+.166),.055,.052,OR,LAITON,5)
            if j%3==1:
                b0=milieu+w*r
                d.boule(b0,(.224,.224,.224),SEL,ÉMAIL,8,4)
        o.poutre(milieu-a*r,milieu+a*r,.112,OR,LAITON)
    o.boule(milieu,(2.154,2.677,2.154),NACRE,LAMPE,24,12)
    for j in range(9):
        a=angle+j*tau/9
        n=radial(a)
        anneau(o,milieu,n,Y,2.196,.064,OR,CUIVRE,24,fin=pi*2,rayon_v=2.706)
        r=8.037+.424*cos(j*2.7)
        haut=milieu+n*r+Y*(3.28+1.106*cos(j*2.664))
        bas=C+n*r+Y*(5.684+.714*sin(j*2.42))
        # Tirant haut, embout de suspension, contrepoids et lentille suspendue.
        o.fut(haut,haut+n*4.116+Y*18.231,.074,.096,OR,LAITON,6)
        o.fut(bas,haut,.061,.071,OR,LAITON,6)
        o.poutre(milieu+n*2.024+Y*.141,haut,.113,NOIX,BOIS)
        for p0 in (haut,bas):
            o.fut(p0-Y*.174,p0+Y*.163,.422,.257,OR,CUIVRE,10)
            disque(d,p0+Y*.16,Y,.312,.088,SEL,LAMPE,12)
        prisme(o,bas-Y*.079,bas-Y*(1.744+.179*cos(2.84*j)),.441,NACRE,LAMPE,8)
        anneau(o,bas-Y*.735,Y.cross(n),Y,.691,.056,OR,LAITON,18,rayon_v=1.135)
        cable(o,haut,milieu+Y*8.112,.582,.068,OR,n=7)
    disque(o,milieu+Y*7.919,Y,1.441,.489,OR,CUIVRE,24)
    globes(o,d,milieu+Y*8.086,1.581,2.437,CIEL)
    g.eclairer(milieu,NACRE,19.41,4.031)
    g.eclairer(C+Y*3.589,"ffe3a2",11.87,2.691)
    g.ajouter(cle,o,d)


def jardins(g,lots,plan,voie):
    """Réserver les 12 axes et les emprises avant de poser les bornes lumineuses."""
    fleurs=[massif(g,j) for j in range(3)]
    feux=[veilleuse(g,j) for j in range(3)]
    cle="goskai_parvis"
    o=g.lot(cle,"GosParvis")
    d=g.lot(cle,"ProcheGosEmaux")
    for j,t in enumerate((41,101,159,230,288,347)):
        a=radians(t)
        v=radial(a)
        u=Y.cross(v)
        k=j%3
        jardin=C+v*36.213
        fleurs[k].poser(jardin,a+pi*.5,1.173,99)
        disque(o,jardin-Y*.038,Y,4.522,.103,"9d8976",BLOC,24)
        anneau(d,jardin+Y*.018,X,Z,4.232,.057,OR,CUIVRE,24)
        g.eclairer(jardin-v*1.163+Y*3.411,NACRE,8.483,2.473)
        if j not in (1,4):
            q=C+v*18.725
            fleurs[(k+1)%3].poser(q,a-pi*.5,.838)
            g.eclairer(q-v+Y*2.88,SEL,6.712,1.764)
            disque(o,q-Y*.041,Y,3.713,.118,"998577",BLOC,24)
        # Bannières en éventail sur les traverses du promenoir.
        centre=C+v*28.231
        for s in (-1,1):
            t=centre+u*(s*3.29)+v*2.294
            o.fut(t+Y*4.137,t+Y*9.336,.068,.084,OR,LAITON,6)
            o.poutre(t+Y*4.026,t+Y*4.026-v*1.127,.113,NOIX)
            prisme(o,t+Y*9.24,t+Y*9.757,.143,SEL,LAMPE)
        def fil(t):
            return centre+u*(t*3.29)+v*2.294+Y*(8.488+.708*t*t)
        o.courbe([fil(i/8) for i in range(-8,9)],.033,OR,LAITON,5)
        for i in range(-4,5):
            x,y=fil((i-.439)/4.545),fil((i+.439)/4.545)
            r=(x+y)*.5-Y*(1.796-.183*abs(i))+v*.218
            a0=x.lerp(r,.572)-u*.103+v*.143
            b0=y.lerp(r,.572)+u*.103+v*.143
            o.face([x,y,b0,a0],GRÉSÉ[j],ÉTOFFE)
            o.face([a0,b0,r],COQUILLE if i%2 else GRÉSÉ[j],ÉTOFFE)
            d.poutre(a0,b0,.029,OR,CUIVRE)
            prisme(d,r,r-Y*.189,.072,NACRE,LAMPE)
    g.ajouter(cle,o,d)

    chemins=[(2.5,voie)]
    for i in range(61,72):
        r=plan["rues"][i]
        chemins.append((r["largeur"]*.5,lire(r["trace"])))
    emprises=[(q,radial(a),radial(a+pi*.5),l*.5,e*.5) for i,typ,q,a,l,e in lots]
    def libre(pied):
        for q,u,v,l,e in emprises:
            r=pied-q
            if abs(r.dot(u))<l+1.339 and abs(r.dot(v))<e+1.339:
                return False
        for demi,axe in chemins:
            for a,b in zip(axe,axe[1:]):
                x=b-a
                t=max(0.,min(1.,(pied-a).dot(x)/x.length_squared))
                if (pied-a-x*t).length<demi+1.097:
                    return False
        return True
    for i in range(61,67):
        axe=chemins[i-60][1]
        for j in range(2,len(axe)-1):
            a,b=axe[j:j+2]
            u=Y.cross((b-a).normalized())
            s=1 if (i+j)%2 else -1
            for t in (.414,.817,.168,.628):
                q=a.lerp(b,t)+u*s*4.417
                if libre(q):
                    v=-u*s
                    k=(i*2+j)%3
                    feux[k].poser(q,atan2(v.z,v.x)-pi*.5)
                    g.eclairer(q+v*.728+Y*(2.578+.446*k),(NACRE,SEL,AMBRE)[k],6.92,1.428)
                    break
