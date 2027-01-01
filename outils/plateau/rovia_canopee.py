"""L'arbre du pavillon, les bouquets des corniches et les jachères humides."""
from fabrique_blender import *

COEUR=point(-1080.,0.,-4140.)
TONS=("84b443","8cc242","78a253","97bc43","83b453","9cbf43")


def hauteur(x,z):
    # Le profil réel de la butte, sans la berge après le cordon de sable.
    def suave(a,b,q):
        t=min(1.,max(0.,(q-a)/(b-a)))
        return t*t*(3.-2.*t)
    ilot=sqrt(x*x+z*z)
    masque=suave(.9,3.8,abs(x-.11*max(0.,z)))
    y=3.38-2.27*suave(4.1,14.8,ilot)
    a,c=x-1080.,z-4140.
    gres=sin(a*.092+c*.29)*cos(c*.191-a*.132)
    return y+.52*masque*suave(4.3,9.,ilot)*(1.-suave(10.5,15.,ilot))*(.69+.33*gres)


def feuillage(o,p,avant,u,v,rayon,ton,code,voile=.067):
    """Chaque pousse est attachée au rameau et plissée le long de la nervure.
    Les normales orientées par bouquet évitent de lire les plans du feuillage.
    """
    base=p-v*rayon*.247
    for s in (-1,1):
        a,b=base+u*s*rayon,base
        c=b+v*rayon*1.63+avant*rayon*voile
        d=a+v*rayon*1.63-avant*rayon*voile
        col0=melange(ton,.591)
        col1=melange(ton,1.171)
        normals=[(avant+Y*.16+u*.284*s).normalized(),avant,(avant+v*.39).normalized(),(avant+v*.32+u*.294*s).normalized()]
        o.face([a,b,c,d],ton,PLEIN,[(.5+.5*s,1.),(.5,1.),(.5,.0),(.5+.5*s,.0)],vent=float(code),
               tons=[col0,col0,col1,ton],normales=normals)


def modeles(g):
    for k in range(7):
        r=Random(513362+k*51)
        o=g.lot("frondes","Canop%d"%k,"Houppiers",True)
        ton=TONS[k%6] if k!=5 else "92b33e"
        for j in range(23):
            a=2.39996*j
            d=radial(a)
            h=r.uniform(-.272,1.09)
            rho=sqrt(max(.0,1.-h*h))
            s=r.uniform(.546,.977)
            p=(d*rho+Y*h*.728)*s
            u=d.cross(Y)
            v=(Y*r.uniform(.22,1.31)-d*(h+r.uniform(-.17,.23))).normalized()
            avant=(d*rho+Y*(.72+h*.7)).normalized()
            nuance=r.uniform(.641,1.279)*(.86+.491*h)
            code=r.choice([0,1,1,2,2,2]) if k<6 else 3
            feuillage(o,p,avant,u,v,r.uniform(.547,.913),melange(ton,nuance),code,.163)
        g.ajouter("frondes",o)
    for k in range(4):
        r=Random(27691*k)
        o=g.lot("frondes","CanopTapis%d"%k,"Orées",True)
        # Feuilles verticales, variantes d'herbe et touches fleuries.
        for i in range(5):
            a=2.39996*i
            d=radial(a)
            u=d.cross(Y)
            p=d*r.uniform(.02,.175)+Y*r.uniform(.06,.099)
            v=(Y+d*.318).normalized()
            code=4 if k!=2 else 5
            feuillage(o,p,(Y+d).normalized(),u,v,r.uniform(.13,.239),
                      ("adcc57","8fc047","b2d876","94bb49")[k],code,.11)
        g.ajouter("frondes",o)


def branches(g,o,c):
    r=g.r
    ecorce="765845"
    def p(x,y,z):
        return COEUR+point(x,hauteur(0.,-10.)+y,z-10.)
    pied=p(0,0,0)
    # Le fût ploie vers le bois d'amont avant de s'ouvrir en deux fourches.
    tronc=[p(0,-.55,0),p(.07,.08,.04),p(-.186,.877,.167),p(-.232,1.541,.28),
           p(-.113,2.091,.373),p(.408,3.32,.522),p(.758,4.059,.475),
           p(1.48,4.76,.331),p(1.94,5.51,.435),p(2.31,6.65,.742),p(2.43,7.44,.997),
           p(2.317,8.514,1.38),p(1.57,9.78,1.613),p(.41,11.123,1.918),p(-.67,12.34,2.42)]
    ep=[1.297,1.137,.924,.776,.749,.763,.768,.656,.577,.473,.406,.321,.236,.163,.074]
    o.courbe(tronc,ep,ecorce,TRONC,16,lisser=True)
    for j in range(9):
        c.fut(tronc[j],tronc[j+1],ep[j]*.877,ep[j+1]*.877,PIERRE,PLEIN,9)
    for i in range(19):
        u=radial(tau*i/19)
        v=u.cross(Y)
        mesures=min(r.uniform(2.998,5.321),4.278 if u.z>0 else 4.367)
        root=[tronc[3]+u*.467,tronc[2]+u*.682,tronc[1]+u*.968]
        for j in range(1,7):
            q=pied+u*(.779+j*(mesures-.779)/6)+v*.292*sin(.891*j+i)
            q.y=hauteur(q.x+1080.,q.z+4140.)+.044*(5-j)
            root.append(q)
        o.courbe(root,[.131,.31,.36,.33,.204,.174,.098,.064,.019],
                 melange(ecorce,r.uniform(.656,1.196)),TRONC,9,lisser=True)
        for j in (3,5):
            t=root[j]
            f=t+v*r.uniform(-.61,.61)+u*r.uniform(.761,1.277)
            f.y=hauteur(f.x+1080.,f.z+4140.)-.074
            o.courbe([t,t.lerp(f,.4)+v*.138,f],[.091,.062,.015],ecorce,TRONC,6,lisser=True)
    # Des épaules visibles sous le feuillage évitent le pin parasol.
    bras=[(4,[-1.88,3.51,.63],[-3.16,4.13,1.06],[-4.25,5.49,1.811],[-5.37,6.74,2.184],[-6.93,7.584,2.13]),
          (5,[-1.21,4.716,.095],[-1.631,6.011,-.52],[-2.13,7.279,-1.47],[-3.533,8.918,-1.687],[-4.318,10.43,-1.06]),
          (6,[1.918,4.641,-.447],[3.432,5.084,-1.768],[4.42,5.445,-2.636],[5.53,6.879,-3.862],[7.821,7.485,-4.134]),
          (7,[2.937,5.121,.764],[4.579,5.682,1.327],[5.919,6.144,1.937],[7.673,7.218,2.382],[9.04,7.948,3.204]),
          (8,[1.638,6.509,1.455],[.931,7.269,2.721],[.972,8.213,4.456],[.639,9.326,5.659],[-1.737,10.686,6.503]),
          (9,[3.416,7.523,.393],[4.529,8.054,.151],[5.708,9.774,.437],[5.738,10.584,.427],[5.663,11.695,.982]),
          (10,[1.19,7.892,-.443],[-.597,8.763,-1.551],[-1.213,10.19,-3.637],[-1.541,11.763,-4.374],[-1.537,12.663,-5.224]),
          (12,[2.376,10.623,1.053],[3.227,11.784,1.266],[3.046,12.337,1.082],[2.901,13.597,1.217],[2.31,14.104,1.579])]
    def bouquet(p0,e):
        g.pose("frondes","Canop%d"%r.randrange(6),p0,r.uniform(.0,tau),(e*1.127,e*.813,e*1.045))
    for k,*segments in bras:
        # Le grand houppier s'étale à l'est sur le bord du lagon. Le fût
        # et le passage sur la butte gardent leur position et leur hauteur.
        pts=[tronc[k]]+[p(v[0]*(1.+.267*(i+1)/len(segments)),v[1],v[2]*1.116)
                        for i,v in enumerate(segments)]
        base=ep[k]*.742
        o.courbe(pts,[base*z for z in (1.,.817,.667,.492,.304,.094)],ecorce,TRONC,12,lisser=True)
        axe=(pts[-1]-pts[-2]).normalized()
        for j in range(2,6):
            a=pts[j]
            for signe in (-1,1):
                q=radial(atan2(axe.z,axe.x)+signe*r.uniform(.463,1.877))
                l=r.uniform(1.441,3.363)
                b=a+q*l*.547+Y*r.uniform(.342,1.087)
                d=b+q*l*.439+Y*r.uniform(.569,1.731)+axe*.5
                t=base*(.153+.418*(6-j)/4)
                o.courbe([a,b,d],[t,t*.463,.04],melange(ecorce,1.096),TRONC,7,lisser=True)
                for f in (-1,1):
                    v=q.cross(Y)*f
                    z=d+v*r.uniform(.527,1.556)+Y*r.uniform(.384,1.281)
                    o.courbe([b,d+v*.435,z],[.063,.041,.013],ecorce,TRONC,5)
                    bouquet(z,r.uniform(1.093,1.971))
                bouquet(d,r.uniform(1.484,2.265))
        bouquet(pts[-1],1.853)
    bouquet(tronc[-1],2.386)


PIERRE="d9d4bf"


def couverture(g):
    r=g.r
    for _ in range(3380):
        a=r.uniform(.0,tau)
        d=r.uniform(4.413,14.038)
        x,z=cos(a)*d,sin(a)*d
        bord=abs(x-.11*z)+.187*sin(z*2.7)
        if z>0. and bord<1.064: continue
        if sin(1.918*x+z)*.35+cos(2.641*z-.616*x)*.42<-.315 and r.random()<.673: continue
        y=hauteur(x,z)
        e=r.uniform(.541,1.216)
        if z>0. and bord<1.549: e*=.61
        k=r.choice([0,1,1,2,3,3])
        # Le sentier est mouillé, le sable de l'anse reste visible au
        # pied de la butte. Réduire les touffes vers sa lisière irrégulière.
        distance=d+.42*sin(a*7.33)+.29*cos(a*3.57)
        e*=min(1.,max(.096,(14.-distance)*.451))
        direction=r.uniform(0.,tau)
        if e>.236:
            g.pose("frondes","CanopTapis%d"%k,COEUR+point(x,y-.061*e,z),direction,e,93)
    for i in range(114):
        a=r.uniform(.0,tau)
        d=r.uniform(5.246,13.834)
        x,z=cos(a)*d,sin(a)*d
        if z>0 and abs(x-.11*z)<1.933: continue
        h=hauteur(x,z)
        e=min(1.,max(.21,(14.14-d)*.561))
        g.pose("fougeres","Palmure%d"%r.randrange(3),COEUR+point(x,h-.069,z),a,e*r.uniform(.51,1.496),122)


def canopee(sortie):
    g=Fabrique("Canopee","rovia",sortie)
    modeles(g)
    o=g.lot("arbre","GrandFeuillu")
    c=g.contact("arbre","Racines")
    branches(g,o,c)
    couverture(g)
    g.ajouter("arbre",o,c)
    g.finir(COEUR+point(0.,7.,-10.),23.)
