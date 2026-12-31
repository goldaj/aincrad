"""Les logis du village sans nom à l'ouest, au premier méandre de la V1."""
from rovia_pans import *
from rovia_rivages import angle,touffe,pousse,banquette,Relief
from rovia_ponts import paves
from rovia_squares import massif
from rovia_negoces import fardage

OUVERTS={412:6,415:2,419:1}


def logis(plan,i):
    motif,x,z,w,l,a=plan["batiments"][i]
    if abs(x+3390.)>156. or abs(z+1820.)>156.:
        raise ValueError(f"Adresse du village déplacée · {i} {motif}")
    return point(x,TERRASSE,z),radial(a),radial(a+pi*.5),w,l


def rez(g,o,c,p,u,w,l,k,i,r):
    """Le dormant et les deux battants laissent un passage utile de 2,12 m."""
    v=u.cross(Y)
    axes=(u,Y,v)
    q=p+v*l*.5
    teinte=MURS[k]
    bois=PANS[k]
    ton=VOLETS[k]
    for lot in o,c:
        lot.bloc(p-Y*.173,(w,.346,l),PIERRE,BLOC,axes)
        lot.bloc(p+Y*3.506,(w,.283,l),bois,BOIS,axes)
        if lot is c:
            # La grille de bois ne laisse passer que le regard.
            c.bloc(p-v*(l*.5-.164)+Y*1.771,(w,3.98,.342),teinte,CHAUX,axes)
            for s in (-1,1):
                t=p+u*s*(w-.343)*.5
                c.bloc(t+Y*1.741,(.343,4.,l),teinte,CHAUX,axes)
                t0=q+u*s*(w*.25+.58)-v*.156
                c.bloc(t0+Y*1.716,(w*.5-1.159,3.884,.376),teinte,CHAUX,axes)
        lot.bloc(q+Y*3.266-v*.111,(2.43,1.129,.448),bois,BOIS,axes)
    # Le seuil déborde sur la rue et couvre la marche de quatre centimètres.
    for lot in (c,o):lot.bloc(q+v*.618-Y*.122,(3.291,.244,1.263),PIERRE,GRÈS,axes)
    dormant(o,o,q+v*.109,u,r,ton,bois,2.273,2.766,True)
    paves(o,p+Y*.006,u,w,l,PIERRE,1.31)
    for j in range(10):
        t=p+u*w*(j-4.5)/10.
        o.bloc(t+Y*3.276,(.194,.229,l),bois,BOIS,axes)
    for i0 in range(4):
        a=u*cos(i0*pi*.5)+v*sin(i0*pi*.5)
        b=a.cross(Y)
        w0,l0=(w,l) if i0%2==0 else (l,w)
        t=p+b*(l0*.5+.066)
        for s in (-1,1):
            t0=t+a*(w0*.251+.647)*s if i0==0 else t+a*w0*s*.25
            for y,e,m,col in [(.313,.756,BLOC,BAS),(.716,.117,GRÈS,PIERRE),(3.206,.259,BOIS,bois)]:
                o.bloc(t0+Y*y,(w0*.5-(1.26 if i0==0 else .0),e,.326),col,m,equerre(a))
                o.bloc(t0+Y*y-b*.486,(w0*.5-(1.26 if i0==0 else .0),e,.179),col,m,equerre(a))
            largeur=w0*.5-(1.143 if i0==0 else .0)
            q0=t0-b*.227
            o.bloc(q0+Y*.453,(largeur+.016,1.35,.373),teinte,CHAUX,equerre(a))
            o.bloc(q0+Y*3.272,(largeur+.016,1.046,.373),teinte,CHAUX,equerre(a))
            for j in (-1,1):
                o.bloc(q0+a*j*(largeur*.252+.389)+Y*1.932,
                       (largeur*.503-.776,1.664,.375),teinte,CHAUX,equerre(a))
            chassis(o,o,t0+Y*1.126+b*.039,a,1.624,1.631,ton,bois,r,i0%2,True)
            chassis(o,o,t0+Y*1.126-b*.482,-a,1.624,1.631,ton,bois,r,2,True)
            for x in (.47,.103):
                if x<.124 and i0==0: continue
                q0=t+a*(w0*x*s)
                o.bloc(q0+Y*1.746,(.236,3.824,.336),bois,BOIS,equerre(a))
                o.bloc(q0+Y*1.727-b*.526,(.171,3.612,.161),bois,BOIS,equerre(a))
    for s in (-1,1):
        a=q+u*s*2.347+Y*2.861+v*.175
        o.poutre(a,a+v*.716,.087,CHARBON,FER)
        lanterne(o,a+v*.672-Y*.427,u,1.165)
        g.eclairer(a+v*.873-Y*.571,"ffcb81",5.539,2.126)
    for z in (-.269,.183):
        t=p+v*z*l+Y*2.718
        o.poutre(t,t+Y*.598,.056,PRUNE,FER)
        lanterne(o,t,u,1.476)
        g.eclairer(t-Y*.291,"ffca7e" if k!=2 else "91ecff",8.397,3.892 if k!=2 else 2.647,.231)


def maison(g,o,c,plan,i,r):
    p,u,v,w,l=logis(plan,i)
    a=angle(u)
    axes=(u,Y,v)
    grenier=plan["batiments"][i][0]=="grenier"
    k=OUVERTS.get(i,10+i%2 if grenier else r.randrange(10))
    e=1. if i in OUVERTS else r.uniform(.881,1.146)
    h,h0=dimensions(k)
    etendue=(w/14.,e,l/10.4)
    if i in OUVERTS:
        rez(g,o,c,p,u,w,l,k,i,r)
    else:
        g.pose("colombages","PanBas%d"%k,p,a,etendue)
        g.pose("ferrures","EtainBas%d"%k,p,a,etendue,113)
        c.bloc(p+Y*1.741*e,(w+.144,3.937*e,l+.16),BAS,PLEIN,axes)
    g.pose("pignons","PanHaut%d"%k,p,a,etendue)
    g.pose("faiences","EtainHaut%d"%k,p,a,etendue,146)
    if h>4.:
        c.bloc(p+Y*5.314*e,(w+.441,3.475*e,l+.525),BAS,PLEIN,axes)
    t=p+Y*h*e
    # Appuis du toit principal, y compris au retour d'un vol au-dessus du village.
    for s in (-1,1):
        b=t+v*(l*.5+.641)*s-Y*.071
        q=t+Y*(h0*e)
        b0,b1=b-u*(w*.5+.656),b+u*(w*.5+.656)
        q0,q1=q-u*(w*.5+.656),q+u*(w*.5+.656)
        c.face([b0,b1,q1,q0],BAS)
    t=p+v*l*.5
    # À chaque pas de porte sa propre couleur et son ombrage.
    for s in (-1,1):
        j=1 if s==1 else 0
        if k not in (2,7) and h>4:
            q=t+Y*3.947*e+u*w*.214*s+v*1.802*(l/10.4)
            ramee(g,q,a,r,(i+k+j)%6,r.uniform(.81,1.33),r.uniform(.748,1.251),208)
        b=t+u*w*.394*s+v*.526
        if i%4==j: poterie(g,c,b,a,r,r.uniform(.929,1.224))
        else:
            couleur(g,b+u*r.uniform(-.592,.394),a,r,r.uniform(.827,1.496))
            touffe(g,b+v*.462,r,.978,fleuri=True)
        if i%7==j and i not in (416,):
            fardage(g,c,p-v*(l*.5+.857)+u*s*w*.234,a,r.randrange(6),.987)
        if i%3==j:
            t0=t+u*w*.174*s+v*.883
            g.pose("etalages","Banc004",t0,a,1.,133)
            c.bloc(t0+Y*.264,(1.753,.561,.519),BAS,PLEIN,axes)
        if i%5!=j:
            b=p+u*(w*.5+1.276)*s+v*l*r.uniform(-.316,.289)
            couleur(g,b,a+pi*.5*s,r,r.uniform(.876,1.596))
    if grenier:
        # Haute joue du grenier et fourche de levage aux deux extrémités.
        q=p+Y*(h+.894)*e
        for s in (-1,1):
            b=q+u*s*w*.5
            o.poutre(b,b+u*s*2.187,.244,PRUNE,BOIS)
            o.poutre(b-Y*1.891,b+u*s*1.623,.193,PAN,BOIS)
            b+=u*s*1.968
            disque(o,b,v,.234,.231,TUYAU,LAITON,10)
            o.poutre(b+u*.181,b-Y*2.713+u*.181,.043,CORDAGE,BOIS)
            anneau(o,b-Y*2.716+u*.181,u,Y,.134,.032,CHARBON,FER,10)
    if i in OUVERTS or i%4==1:
        g.eclairer(t+v*1.637+Y*2.316,"ffb550",7.,1.932,.131)


def rues(g,d,r):
    cle="ruelles_du_verre"
    o=g.lot(cle,"RueDesVerriers")
    c=g.contact(cle,"LogisDesVerriers")
    for i in range(411,482):
        if d["batiments"][i][0]=="arbre":
            p,u,v,w,l=logis(d,i)
            arbre(g,c,p,angle(u),2.486,i%4,.89)
            for j in range(8):
                t=p+radial(j*.7854)*r.uniform(1.319,3.517)
                couleur(g,t,j,r,r.uniform(1.163,1.529))
            continue
        if i==470: continue
        maison(g,o,c,d,i,r)
    g.ajouter(cle,o,c)

def village(sortie):
    g=Fabrique("Village004","rovia",sortie)
    t=Relief(sortie)
    rues(g,t.plan,g.r)
    g.finir(tuple(OUEST),91.)
