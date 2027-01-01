"""Lisière du premier secteur du 006. Prototypes seuls, en mètres.

Le tronc et sa couronne dessinent la silhouette à l'horizon. Les branches
secondaires, les bouquets intermédiaires et les pousses proches se placent
par ajout, sans remplacement du tronc ni déplacement des contacts. Tous
les éléments d'un même sujet partagent strictement la même pose en jeu.
"""
from math import cos, sin, tau
from random import Random

from fabrique_blender import (
    Fabrique, point, radial, feuille, corolle, Y, melange, PLEIN,
    TRONC, ROC, MOUSSE, FRUIT,
)
from rovia_canopee import feuillage
from karluin_verger import brassee, racines

BANQUE = "lisiere"
PINS = (
    ("Pin0", 15.9, 3.32, .39, "755044", ("3d7561", "507f5c", "4d836f")),
    ("Pin1", 12.6, 2.46, .33, "785242", ("42656a", "59806f", "528685")),
    ("Pin2", 16.8, 4.77, .48, "825342", ("4c8053", "65913f", "477d5b")),
)
FEUILLUS = (
    ("Charme0", 10.83, 3.95, .38, "8c7865", ("649340", "7bad48", "91a945")),
    ("Charme1", 13.72, 4.76, .52, "706051", ("50865c", "73aa55", "699c59")),
    ("Charme2", 8.67, 3.54, .31, "776453", ("9a9f42", "c6b24e", "958c32")),
)
PRAIRIE = ("b1be56", "709a42", "6e993f", "9daf52", "668744")


def modele(g,nom,centre):
    # L'origine de l'objet dans Blender ne sert qu'à séparer les modèles pour
    # l'édition. Le GLB reçoit chaque maillage à l'origine de son propre pied.
    o=g.lot(BANQUE,nom,"Contacts" if nom.startswith("Appuis") else "Lisière",True)
    o.centre=centre
    return o


def bois(g,nom,centre):
    return [modele(g,p+nom,centre)
            for p in ("","Appuis","Canop","Ramure","CanopBrins","Pousses")]


def tronc(o,c,d,ps,rs,ton,k,r):
    o.courbe(ps,rs,ton,TRONC,7,lisser=True)
    c.courbe(ps[:5],rs[:5],"cecdb6",PLEIN,6)
    # L'empattement est dédoublé dans la banque du 005. Ses deux couches
    # restent ici ensemble, à proximité, sans boursouflure sur la silhouette.
    racines(d,d,Y*0.,rs[2]/.389,k,r)
    for i in range(7):
        a=radial(k+i*2.39)
        q=ps[1]+a*rs[1]*.91
        t=ps[2]+a*rs[2]*.95
        b=ps[3]+a*rs[3]*.925
        d.courbe([q,t,b],[.046,.027,.014],melange(ton,1.35),TRONC,4)
        if i%2==0:
            noeud=ps[3].lerp(ps[4],r.uniform(.12,.87))
            d.fut(noeud+a*rs[4]*.8,noeud+a*rs[4]*1.348+Y*.114,
                  .072,.036,melange(ton,.814),TRONC,7)


def toupet(d,p,u,r,teintes,conifere):
    """Tiges effilées et feuilles à pli central au bord des houppiers."""
    v=u.cross(Y).normalized()
    e=r.uniform(.348,.724)
    t=p+(u+Y*r.uniform(-.276,.472))*e
    d.fut(p,t,.025,.009,"6e5337",TRONC,4,cap=False)
    for i in range(3):
        q=p.lerp(t,.284+.32*i)
        for s in (-1,1):
            axe=(u+v*s*(1.34-.315*i)+Y*r.uniform(-.512,.621)).normalized()
            l=(.817 if conifere else .588)*e
            feuille(d,q,axe*l,axe.cross(Y)*l*(.105 if conifere else .365),
                    melange(r.choice(teintes),.74+i*.298),vent=13.)


def pin(g,k,origine):
    nom,h,largeur,ep,ton,teintes=PINS[k]
    r=Random(60117+23*k)
    o,c,f,b,t,d=bois(g,nom,origine)
    d0=radial(1.34*k+.831)
    # Le dernier pin, plus âgé, présente une cime en table sur un long tronc.
    pente=(.523,-.379,1.625)[k]
    def axe(y):
        return Y*y+d0*(pente*(max(y,0.)/h)**1.39+.073*sin(y*1.214))
    ps=[axe(y) for y in (-1.24,.085,.539,1.746,h*.303,h*.533,h*.741,h*.953)]
    rs=[ep*u for u in (1.16,1.25,1.063,.956,.792,.558,.369,.076)]
    tronc(o,c,d,ps,rs,ton,k,r)
    n=(21,18,16)[k]
    for j in range(n):
        i=j/(n-1)
        a=j*2.39996+.718*k+r.uniform(-.27,.27)
        u=radial(a)
        v=u.cross(Y)
        y=h*((.269,.248,.497)[k]+(.623,.637,.363)[k]*i)
        s=axe(y)
        l=largeur*r.uniform(.81,1.086)*(1.-(.767,.812,.593)[k]*i**1.67)
        retombe=(.213,.279,-.125)[k]
        m=s+u*l*.597+v*r.uniform(-.175,.179)-Y*l*retombe
        q=s+u*l+Y*(.527-retombe*l+.58*i)
        if k==2: q+=Y*.704
        b.courbe([s,m,q],[ep*(.311-.169*i),ep*.121,.018],ton,TRONC,4)
        for sens in (-1,1):
            p=m.lerp(q,r.uniform(.314,.726))+v*(sens*l*.228)
            b.fut(m,p,.044,.014,ton,TRONC,4,cap=False)
            toupet(d,p,(u+v*.78*sens).normalized(),r,teintes,True)
            feuillage(t,m.lerp(p,.51),(u+Y*.61+v*.59*sens).normalized(),v,
                      (u+v*.63*sens-Y*.386).normalized(),.295*l+.236,
                      melange(r.choice(teintes),.718+.319*i),1,.316)
        toupet(d,q,u,r,teintes,True)
        # Jupes descendantes pour les pins élancés. Le pin à table garde
        # les bouts de branche dégagés sous la tranche épaisse des aiguilles.
        v0=(u+Y*(.491 if k==2 else -.641)).normalized()
        a0=Y*.693+u
        rayon=l*.437+.329
        feuillage(f,s.lerp(q,.394)+Y*rayon*.271,a0.normalized(),v,v0,
                  rayon,melange(r.choice(teintes),.826+.325*i),1,.276)
        if k==2 or j%3==0:
            feuillage(f,q-Y*.246,(u+Y).normalized(),v,(Y-u*.139).normalized(),
                      .558+.176*l,r.choice(teintes),2,.256)
        if j%4==0:
            tige=q-u*.096
            d.boule(tige-Y*.073,(.063,.148,.061),"935d38",FRUIT,5,4)
    # Les étages d'aiguilles s'étendent jusqu'à la flèche. Des bouquets
    # intérieurs cachent les joints sans transformer la ramure en cône plein.
    for j in range(10):
        f0=j/9
        y=h*((.321,.283,.614)[k]+(.596,.623,.342)[k]*f0)
        a=axe(y)
        d1=radial(j*2.399+k*.639)
        e=.53+largeur*(.476-.347*f0)
        face=(d1+Y*.341).normalized()
        feuillage(f,a-Y*e*.416,face,d1.cross(Y),(Y+d1*.261).normalized(),
                  e,melange(r.choice(teintes),.747+f0*.337),2,.279)
        brassee(t,a,e*.871,teintes,r,h=.737,nb=7)
        for jj in (-1,1):
            u=radial(j*2.399+k*.639+jj*.741)
            q=a+u*(e*1.323)-Y*e*(.513 if k!=2 else .163)
            b.fut(a,q,.074,.014,ton,TRONC,4,cap=False)
            brassee(t,q,e*.662,teintes,r,h=.439,nb=6)
    for j in range(4):
        u=radial(j*1.58+.348)
        feuillage(f,ps[-1]-Y*.312,(Y+u).normalized(),u.cross(Y),(Y+u*.591).normalized(),
                  .763,r.choice(teintes),1,.271)
    g.ajouter(BANQUE,o,c,f,b,t,d)


def charme(g,k,origine):
    nom,h,largeur,ep,ton,teintes=FEUILLUS[k]
    o,c,f,b,t,d=bois(g,nom,origine)
    r=Random(64518+k*83)
    biais=radial(1.281*k)
    ps=[Y*j+biais*(a*ep) for j,a in (
        (-1.142,0),(.09,0),(.458,.08),(1.739,-.38),(h*.398,.57),
        (h*.577,1.11),(h*.768,.273),(h*.889,1.274))]
    rs=[ep*x for x in (1.138,1.296,1.129,.953,.791,.57,.327,.134)]
    tronc(o,c,d,ps,rs,ton,k+3,r)
    for j in range(13):
        i=j/12.
        u=radial(2.39996*j+.891*k)
        v=u.cross(Y)
        base=ps[3+j//4].lerp(ps[4+j//4],.083+.144*(j%4))
        l=largeur*r.uniform(.815,1.023)*(1.-.821*i**2)
        q=Y*(h*(.391+.508*i+.082*r.random()))+u*l+biais*(i*.611)
        t1=base.lerp(q,.418)+v*.374-Y*.133
        t2=base.lerp(q,.731)-v*.061-Y*.496
        # Quatre charpentières restent visibles de loin sous la couronne.
        if j<4:
            o.courbe([base,t1,t2],[ep*.515,ep*.387,ep*.164],ton,TRONC,4)
            b.fut(t2,q,ep*.171,.023,ton,TRONC,5)
        else:
            b.courbe([base,t1,t2,q],[ep*.424,ep*.287,ep*.167,.025],ton,TRONC,5)
        taille=r.uniform(.289,.379)*largeur
        teinte=melange(r.choice(teintes),.75+i*.46)
        for sens in (-1,1):
            dev=(v*sens+u*.483).normalized()
            w=t1.lerp(q,.67)+dev*taille*.88+Y*taille*.227
            b.courbe([t1,t2.lerp(w,.595)-Y*.239,w],[.071,.046,.017],ton,TRONC,4)
            toupet(d,w,dev,r,teintes,False)
            toupet(d,w-v*sens*.026,(dev+u).normalized(),r,teintes,False)
            brassee(t,w,taille*.654,teintes,r,h=.611,nb=4)
            feuillage(f,q.lerp(t1,.202)+v*sens*.3*taille,(dev+Y*.731).normalized(),
                      dev.cross(Y),(Y+dev*.165).normalized(),taille,teinte,2 if k!=1 else 3,.223)
        # Quelques rameaux rentrent vers l'intérieur de l'arbre. Les branches
        # basses sont plus lumineuses à découvert que dans le cœur du bouquet.
        if j<9:
            centre=t2.lerp(t1,.331)+Y*(taille*.314)
            brassee(t,centre,taille*.759,teintes,r,h=.618,nb=7)
        toupet(d,q,u,r,teintes,False)
        brassee(t,q,taille*.745,teintes,r,h=.649,nb=5)
    g.ajouter(BANQUE,o,c,f,b,t,d)

def fougeres(o,r,k):
    for j in range(7):
        a=j*2.39+r.uniform(-.164,.164)
        u=radial(a)
        v=u.cross(Y)
        h=r.uniform(.476,.827)*(1.36 if k else .934)
        l=r.uniform(.541,.883)*(1. if not k else .864)
        ton=r.choice(("469355","7caa43","509552") if not k else ("8aa13f","b7a233","7d9529"))
        def tige(a):
            return u*l*a+Y*(h*a*(2.37-1.841*a)-.045)
        for t in range(6):
            i=(t+1)/7
            p=tige(i)
            f=tige(i-1/7)
            o.face([f+v*.011,f-v*.011,p-v*.009,p+v*.009],melange(ton,1.31),FRUIT)
            for s in (-1,1):
                d=v*s*(l*.312*sin(i*3.026)**.827)+(tige(i+.118)-p)*.841
                feuille(o,p,d,(u+Y*(1.-2*i)).normalized()*(.041*l*s),ton)
        feuille(o,tige(6/7),tige(1.)-tige(6/7),v*.026,ton)


def herbes(o,r,k):
    n=(24,19,32)[k]
    for j in range(n):
        d=radial(2.3999*j+k)
        v=d.cross(Y)
        h=r.uniform(.211,.444)*(1.347,.985,1.044)[k]
        p=d*r.uniform(.039,.381)-Y*.051
        q=p+Y*h*.712+d*h*.185
        t=p+Y*h+d*h*r.uniform(.281,.825)
        w=r.uniform(.014,.029)
        ton=r.choice(PRAIRIE)
        # Chaque lame plie devant la lumière. Une seule pointe en mouvement.
        o.face([p-v*w,p+v*w,q+v*w*.655,q-v*w*.655],ton,PLEIN,
               vent=[32.,32.,32.+h*.542,32.+h*.542],
               tons=[melange(ton,.46)]*2+[ton]*2)
        o.face([q-v*w*.655,q+v*w*.655,t],ton,PLEIN,
               vent=[32.+h*.542,32.+h*.542,32.+h],tons=[ton,ton,melange(ton,1.446)])
        if k==0 and j%5==1:
            debut=len(o.uv2)
            o.fut(t,t+Y*h*.276+d*.057,.019,.008,"dbb670",PLEIN,4)
            # L'épi suit le même mouvement que la pointe de la lame.
            o.uv2[debut:]=[(PLEIN,1.-(32.+h))]*(len(o.uv2)-debut)


def asters(o,r,k):
    for j in range(4+k):
        u=radial(j*2.3999+.511*k)
        v=u.cross(Y)
        p=u*(.184+.092*cos(3.13*j))-Y*.07
        h=r.uniform(.386,.693)
        q=p+Y*h*.549-u*.054
        bout=p+Y*h+u*.124
        o.courbe([p,q,bout],[.013,.011,.006],"66813c",FRUIT,4)
        for s in (-1,1):
            feuille(o,q+(p-q)*s*.333,u*(s*.154)+Y*.113,v*.036,"769f43")
        axe=(u+Y*r.uniform(-.5,.51)).normalized()
        corolle(o,bout,axe,v,.092 if not k else .076,
                r.choice(("dbb7fc","a887df","bf9dfa") if not k else ("f0dfab","ffe9ce","efd593")),
                nb=10 if not k else 8,bouton="f4ad42")
    for j in range(13):
        u=radial(j*2.3999)
        feuille(o,u*.034-Y*.036,u*r.uniform(.151,.321)+Y*r.uniform(.084,.393),
                u.cross(Y)*r.uniform(.031,.077),r.choice(PRAIRIE))


def buisson(g,k,origine):
    nom="Aubepine%d"%k
    o=modele(g,nom,origine)
    d=modele(g,"Fleurs"+nom,origine)
    f=modele(g,"Canop"+nom,origine)
    r=Random(63202+89*k)
    tons=("657935","608441","8cb24c") if not k else ("688c47","618f54","7d9d59")
    for j in range(11):
        u=radial(j*2.3999)
        v=u.cross(Y)
        a=u*r.uniform(.024,.141)-Y*.115
        q=u*r.uniform(.379,.861)*(1.189 if k else .947)+Y*r.uniform(.533,1.074)*(1.194 if not k else .906)
        m=a.lerp(q,.524)-Y*.154
        o.courbe([a,m,q],[.053,.036,.012],"645135",TRONC,4)
        brassee(f,m+Y*.129,.281,tons,r,h=.603,nb=3)
        brassee(f,q,.387,tons,r,h=.438,nb=4)
        for i in range(6):
            t=m.lerp(q,.169+i*.16)
            d1=radial(i*2.399+j)
            feuille(o,t,d1*r.uniform(.183,.318)+Y*.137,d1.cross(Y)*.109,r.choice(tons))
        for i in range(3):
            p=q+v*(i-1)*.177+u*r.uniform(.098,.297)+Y*r.uniform(.075,.193)
            d.fut(q,p,.012,.007,"87a851",FRUIT,3,cap=False)
            corolle(d,p,(u-Y*.615).normalized(),v,r.uniform(.055,.108),
                    r.choice(("fff6d8","f1e7cd","f2eade")),nb=5,bouton="e9b151")
    g.ajouter(BANQUE,o,d,f)


def rocher(g,k,origine):
    nom="Schiste%d"%k
    o=modele(g,nom,origine)
    c=modele(g,"Appuis"+nom,origine)
    r=Random(64556+k*53)
    x,y,z=((.996,.901,.753),(1.682,1.452,1.109),(1.237,.477,.844))[k]
    couleur=("87939b","7f8290","a49781")[k]
    # Les facettes de la roche et celles de sa collision utilisent les mêmes
    # anneaux. Les touffes et l'épaisseur des mousses restent purement visuelles.
    couronnes=[]
    for h,e in ((-.37,.883),(.184,1.),(.815,.769),(1.,.492)):
        rang=[]
        for i in range(8):
            a=i*tau/8+.22*k
            t=e*r.uniform(.893,1.129)
            rang.append(point(x*(cos(a)*t+h*.126),y*h*(1.+.118*cos(1.47*i)),z*sin(a)*t))
        if couronnes:
            bas=couronnes[-1]
            for i in range(8):
                # Verrouiller la diagonale des pans gauches.
                for tri in ([bas[i-1],rang[i-1],rang[i]],[bas[i-1],rang[i],bas[i]]):
                    o.face(tri,melange(couleur,r.uniform(.718,1.203)),ROC)
                    c.face(tri,"b8b6a9")
        couronnes.append(rang)
    centre=sum(rang,Y*0.)/8
    for i in range(8):
        tri=[centre,rang[i],rang[i-1]]
        o.face(tri,melange(couleur,1.07),ROC)
        c.face(tri,"b8b6a9")
        if i not in (2,3,7):
            p=centre.lerp(rang[i],r.uniform(.521,.778))
            o.boule(p,(x*.289,y*.119,z*.351),r.choice(("6b8534","608041","8d993c")),MOUSSE,6,3)
            for j in range(4):
                u=radial(j*2.399+i)
                feuille(o,p+Y*.042,u*.166+Y*r.uniform(.111,.307),u.cross(Y)*.041,r.choice(PRAIRIE))
    g.ajouter(BANQUE,o,c)


def construire(racine,nom):
    g=Fabrique(nom,"stachion",racine)
    for k in range(3):
        pin(g,k,point(16*(k-1),0,-12))
        charme(g,k,point(16*(k-1),0,4))
        rocher(g,k,point(5*(k-1),0,13))
    for k in range(2):
        buisson(g,k,point(5*(k-.5),0,17))
    for j,(cle,nb,recette) in enumerate((("Fougere",2,fougeres),
                                         ("Herbes",3,herbes),
                                         ("Asters",2,asters))):
        for k in range(nb):
            o=modele(g,cle+str(k),point(2.5*(k-1),0,20+j*2))
            recette(o,Random(69001+j*151+k),k)
            g.ajouter(BANQUE,o)
    g.finir(Y*5.,39.,appuis=[BANQUE])
