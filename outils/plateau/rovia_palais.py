"""Petits palais de Rovia. Banque de volumes et de détails pour la hauteur de rue."""
from fabrique_blender import *
from rovia_pavillon import colonne

MURS=["f6ecd1","f8ecd5","eaca9f","fcf5e1","efe5d7","efe1c9","fcede1","f6f1dc","e8d1b3","e2dacf","f3e7d3","f4dfbc"]
PIERRES=["ddd3bf","d7d1bb","eee1cb","eadec5","e8e4d7","d4ccbd"]
VOLETS=["23585f","39546b","437e74","9a4935","516053","44515e","4c8485","667750","354758"]
COUVERTS=["b35734","af5036","ae4931","ca6a44","9c4431","d4683e","a45336","c26631"]
AZUR="375465"
ORIENT="ce7b42"
PLINTHE="968d80"
LIN="fef5d8"
NATURE="314e43"
NOIRCI="423633"
FONTE="37444b"
FLEURS=["fd9079","dd5298","ffd995","ffb4c0","f7faf4","9c7ce1"]


def lucarne(o,p,u,l,h,ton,r,mode,detail=None,vitre=AZUR):
    """p au pied d'une embrasure. Deux volets, traverses et rail sont en volume."""
    v=u.cross(Y)
    rayon=l*.5
    levee=min(h*.34,rayon) if mode in (0,1,3) else .0
    droit=h-levee
    cl=r.choice(PIERRES)
    axe=(u,Y,v)
    q=p+Y*droit
    # Ombre de la feuillure et menuiserie au fond de la baie.
    def fond(o,l0,hauteur,profondeur,col,matiere):
        a,b=p+v*profondeur,q+v*profondeur
        pale(o,a+Y*droit*.5,u,Y,l0,droit+.007,col,matiere)
        if hauteur>0:
            pts=[b+u*l0*.5*cos(j*pi/9)+Y*hauteur*sin(j*pi/9) for j in range(10)]
            o.face(pts,col,matiere)
    fond(o,l+.17,levee+.101 if levee else 0.,.019,"423e3e",BOIS)
    fond(o,l,levee,.038,vitre,VITRE)
    for s in (-1,1):
        a=p+u*s*(rayon+.069)
        o.bloc(a+Y*droit*.499+v*.071,(.129,droit+.026,.146),cl,GRÈS,axe)
    if levee:
        cintre(o,q+v*.066,u,v,rayon,levee,.135,.141,cl,GRÈS,10)
    else:
        o.bloc(q+v*.067+Y*.078,(l+.37,.158,.245),cl,GRÈS,axe)
    o.bloc(p+v*.119-Y*.071,(l+.483,.139,.336),cl,GRÈS,axe)
    o.bloc(p+v*.06+Y*h*.5,(.063,h,.055),ton,BOIS,axe)
    o.bloc(q+v*.061-Y*(0. if levee else h*.339),(l,.062,.054),ton,BOIS,axe)
    if detail is None: return
    if mode in (0,2):
        for s in (-1,1):
            # Paire de persiennes avec ferrures.
            q0=p+v*.084+u*s*(rayon*1.56+.156)+Y*droit*.5
            w=rayon*.88
            detail.bloc(q0,(w,droit,.073),ton,BOIS,axe)
            detail.bloc(q0+v*.041,(w*.758,droit-.241,.034),melange(ton,.57),BOIS,axe)
            for k in range(9):
                detail.bloc(q0+v*.073+Y*(k-4)*((droit-.266)/9.),(w*.796,.105,.043),ton,BOIS,axe)
            for y in (.402,-.402):
                detail.bloc(q0+v*.099+Y*droit*y,(w*.87,.036,.027),FONTE,FER,axe)
    if levee:
        for i in range(1,6):
            a=pi*i/6
            detail.poutre(q+v*.058,q+v*.058+u*rayon*cos(a)+Y*levee*sin(a),.024,ton,BOIS)
        detail.bloc(q+Y*(levee+.069)+v*.163,(.198,.209,.154),cl,GRÈS,axe)
    else:
        detail.bloc(q+Y*.156+v*.092,(l+.497,.078,.297),cl,GRÈS,axe)
    for s in (-1,1):
        detail.bloc(p+v*.108-Y*.219+u*s*rayon*.814,(.172,.202,.198),melange(cl,.77),GRÈS,axe)
    detail.bloc(p+Y*droit*.516+v*.068,(l,.042,.044),ton,BOIS,axe)


def portail(o,d,p,u,w,h,t,r):
    v=u.cross(Y)
    rayon=w*.5
    haut=h-rayon
    s=p+Y*haut
    pierre=r.choice(PIERRES)
    bois=r.choice([FONCE,"734535","845032","486b65","6c482f"])
    o.bloc(p+Y*haut*.5+v*.019,(w,haut,.089),bois,BOIS,(u,Y,v))
    o.face([s+u*rayon*cos(j*pi/15)+Y*rayon*sin(j*pi/15)+v*.053 for j in range(16)],AZUR,VITRE)
    cintre(o,s+v*.12,u,v,rayon,rayon,.223,.275,pierre,GRÈS,13,claveaux=True,cle=.06)
    o.bloc(s+v*.091,(w,.091,.119),NOIRCI,BOIS,(u,Y,v))
    for j in range(1,9):
        a=pi*j/9
        d.poutre(s+v*.081,s+v*.09+u*rayon*cos(a)+Y*rayon*sin(a),.034,t,BOIS)
    for signe in (-1,1):
        q=p+u*signe*(rayon+.113)
        o.bloc(q+Y*haut*.5+v*.12,(.234,haut,.264),pierre,BLOC,(u,Y,v))
        for y in (.106,haut-.06):
            d.taille_douce(q+Y*y+v*.127,(.353,.15,.391),pierre,GRÈS,(u,Y,v),coupe=.012)
        q=p+u*signe*w*.25
        for y in [.254,.731]:
            d.bloc(q+v*.086+Y*haut*y,(w*.434,haut*.399,.055),melange(bois,1.31),BOIS,(u,Y,v))
            d.bloc(q+v*.126+Y*haut*y,(w*.391,haut*.347,.044),melange(bois,.768),BOIS,(u,Y,v))
        a=p+u*signe*.119+v*.172+Y*1.03
        disque(d,a,v,.044,.044,OR,LAITON,8)
        anneau(d,a+v*.057-Y*.079,u,Y,.073,.014,OR,LAITON,8)
    d.bloc(p+Y*haut*.5+v*.107,(.053,haut,.119),NOIRCI,BOIS,(u,Y,v))
    d.taille_douce(p+Y*.073+v*.248,(w+.721,.149,.576),pierre,GRÈS,(u,Y,v))

def balconnet(o,d,p,u,w,r,style):
    v=u.cross(Y)
    axes=(u,Y,v)
    col=r.choice(PIERRES)
    t=FONTE if style%3==0 else col
    mat=FER if style%3==0 else GRÈS
    o.bloc(p+v*.439,(w,.183,1.),col,GRÈS,axes)
    for s in (-1,1):
        q=p+u*s*(w*.5-.087)
        o.bloc(q+v*.823+Y*.471,(.183,.991,.181),col,GRÈS,axes)
        d.bloc(q+v*.807+Y*1.015,(.235,.108,.241),LIN,GRÈS,axes)
        d.bloc(q+v*.388+Y*.911,(.074,.095,.846),t,mat,axes)
        d.courbe([q-Y*.57,q-Y*.29+v*.189,q-Y*.173+v*.611,q-Y*.057+v*.792],
                 [.13,.096,.088,.07],melange(col,.69),GRÈS,6)
    for h in (.941,.226):
        o.bloc(p+Y*h+v*.83,(w,.098,.159),t,mat,axes)
    nb=int(w/.241)
    for k in range(1,nb):
        q=p+v*.83+u*w*(k/nb-.5)
        if mat==FER:
            d.courbe([q+Y*.214,q+v*.128+Y*.363,q+v*.154+Y*.563,q+Y*.833,q+Y*.96],
                     .019,FONTE,FER,4,lisser=True)
            disque(d,q+Y*.479+v*.134,Y,.041,.045,OR,LAITON,5)
        else:
            d.fut(q+Y*.243,q+Y*.45,.058,.094,col,GRÈS,6,False)
            d.fut(q+Y*.45,q+Y*.785,.094,.048,col,GRÈS,6,False)
            d.fut(q+Y*.785,q+Y*.919,.047,.093,col,GRÈS,6,False)


def caisse_fleurs(o,p,u,ton,r,n=13,w=1.68):
    """Jardinière à joues d'argile. Les tiges sont prises dans le terreau."""
    v=u.cross(Y)
    o.taille_douce(p,(w,.223,.324),"b7603f",TERRE,(u,Y,v),coupe=.016)
    o.bloc(p+Y*.082,(w+.051,.076,.349),"c77a46",GRÈS,(u,Y,v))
    o.bloc(p+Y*.118,(w*.97,.034,.268),"4d402b",BLOC,(u,Y,v))
    for k in range(n):
        q=p+u*(r.uniform(-.478,.478)*w)+Y*.111+v*r.uniform(-.126,.133)
        j=radial(r.uniform(0.,tau))
        z=j.cross(Y)
        e=r.uniform(.18,.353)
        t=q+j*e*.476+Y*e
        o.poutre(q,t,.012,"345634",BOIS)
        for f in (1,-1):
            feuille(o,q,z*f*.176+Y*.12+v*.104,j*.089,r.choice(["406937","50853d","749538","4d793e"]))
        for i in range(3):
            a=radial(r.uniform(0.,tau))
            b=a.cross(Y)
            rosace(o,t+a*.061+Y*r.uniform(-.051,.041),b,(Y-a*.573).normalized(),r.uniform(.044,.109),
                   melange(ton,r.uniform(.79,1.3)),PETALE,r.randint(4,6),bouton="ffc667")


def pampre(o,p,u,r,ton,longueur=1.51,floraison=True):
    """Grappe de glycines ou de bougainvillées le long d'un sarment en relief."""
    v=u.cross(Y)
    phi=r.uniform(0.,tau)
    def lieu(t):
        return p+u*.098*sin(phi+t*5.)-Y*t*longueur+v*(.074+.15*sin(t*3.1+phi))
    o.courbe([lieu(j/7) for j in range(8)],[.034*(1.-j/9) for j in range(8)],"54522c",TRONC,5)
    for k in range(15):
        t=k/15.
        a=radial(t*27.+phi)
        q=lieu(t)
        e=r.uniform(.163,.342)*(1.-.463*t)
        feuille(o,q,a*e-Y*e*.68,a.cross(Y)*e*.39,r.choice(["538c37","366533","83a341","61964a"]))
        if floraison and k in (3,6,10,12):
            q+=a*e*.51
            for j in range(15):
                f=j/15
                b=radial(2.4*j+phi)
                c=q+b*(.091-.079*f)-Y*.559*f
                z=b.cross(Y)
                rosace(o,c,z,(Y+b*.642).normalized(),(.101-.061*f)*r.uniform(.717,1.133),
                       melange(ton,r.uniform(.692,1.384)*(.751+.62*f)),PETALE,4,bouton=LIN)


def stores(o,p,u,w,d,ton,r,creux=.17):
    v=u.cross(Y)
    for s in (-1,1):
        q=p+u*s*w*.485
        o.poutre(q-Y*.893,q+v*d-Y*creux,.056,FONCE,BOIS)
        o.poutre(q,q+v*d-Y*creux,.064,FONCE,BOIS)
    a=p+v*d-Y*creux
    o.poutre(a-u*w*.53,a+u*w*.53,.063,FONCE,BOIS)
    n=2*int(w/.702)+1
    for i in range(n):
        t=ton if i%2==0 else LIN
        s=p+u*w*(i/n-.5)
        b=s+u*w/n
        def toile(q,j):
            return q+v*d*j-Y*(creux*j+.104*sin(pi*j))
        for j in range(4):
            q,z=j*.25,(j+1)*.25
            o.face([toile(s,q),toile(b,q),toile(b,z),toile(s,z)],t,ÉTOFFE,
                   [(0.,q),(1.,q),(1.,z),(0.,z)],vent=.009)
        q,z=toile(s,1.),toile(b,1.)
        contour=[q,z]+[z.lerp(q,j/8)-Y*(.109+.116*sin(pi*j/8)) for j in range(9)]
        o.face(contour,t,ÉTOFFE,vent=.024)
    for s in (-1.,1.): disque(o,a+u*s*w*.538,u,.071,.061,OR,LAITON,8)


def toit(o,d,centre,u,w,l,h,r,ton,pignon=False,teinte="f3ead4",mat=TUILE,*,contact=None):
    """Croupes ou deux pignons, arêtiers de tuiles rondes et corniche en retrait."""
    v=u.cross(Y)
    a,b=w*.5+.642,l*.5+.643
    plat=b if pignon else max(.51,b-a*.746)
    def versant(points,uv):
        if contact is not None:
            # La face supérieure doit arrêter le rayon avant le plafond.
            if (points[1]-points[0]).cross(points[2]-points[0]).y<0.:
                points,uv=points[::-1],uv[::-1]
            contact.face(points,ton,PLEIN)
        o.face(points,ton,mat,uv)
        o.face([q-Y*.171 for q in reversed(points)],FONCE,BOIS)
    for s in (-1,1):
        t=centre+v*s*b
        q=centre+Y*h+v*s*plat
        if not pignon:
            versant([t-u*a,t+u*a,q],[(0.,0.),(a*.71,.0),(a*.355,h*.461)])
            for signe in (-1,1):
                o.poutre(t+u*a*signe+Y*.037,q+Y*.037,.164,melange(ton,.914),mat)
        else:
            ancre=centre+v*s*l*.5
            joue=[ancre-u*w*.5,ancre+u*w*.5,ancre+Y*h]
            if contact is not None:
                if s<0:joue.reverse()
                contact.face(joue,teinte,PLEIN)
            o.face(joue,teinte,CHAUX)
            for x in (-1.,1.):
                o.poutre(t+u*a*x-Y*.064,q-Y*.064,.168,FONCE,BOIS)
                o.poutre(t+u*a*x+Y*.032,q+Y*.032,.123,ton,mat)
            disque(o,ancre+Y*h*.374+v*.037*s,v,.536,.141,teinte,GRÈS,16)
            disque(o,ancre+Y*h*.374+v*.124*s,v,.374,.121,AZUR,VITRE,16)
            anneau(d,ancre+Y*h*.374+v*.2*s,u,Y,.388,.046,OR,LAITON,19)
            for j in range(6):
                a0=pi*j/6.
                b0=(u*cos(a0)+Y*sin(a0))*.351
                z=ancre+Y*h*.374+v*.21*s
                d.poutre(z+b0,z-b0,.022,FONCE,BOIS)
        o.poutre(t-u*a,t+u*a,.147,melange(ton,.874),mat,.182)
        q=centre+u*s*a
        versant([q-v*b,q+v*b,centre+Y*h+v*plat,centre+Y*h-v*plat],
                [(-b*.347,.0),(b*.347,.0),(plat*.347,a*.431),(-plat*.347,a*.431)])
        o.poutre(q-v*b,q+v*b,.162,melange(ton,.749),mat,.182)
        for i in range(int(l/.462)+1):
            loc=q-v*(l*.5-i*l/int(l/.462))
            d.poutre(loc-u*s*.786-Y*.25,loc-Y*.112,.152,NOIRCI,BOIS,.105)
    a0=centre+Y*(h+.034)
    o.fut(a0-v*(plat+.051),a0+v*(plat+.051),.181,.181,melange(ton,1.071),mat,8)
    for i in range(2 if r.random()<.54 else 1):
        q=centre+u*r.choice([-1.,1.])*a*r.uniform(.313,.718)+v*r.uniform(-.404,.404)*l
        m=r.uniform(.652,1.)
        k=h*.683+r.uniform(.191,1.56)
        o.bloc(q+Y*k*.5,(m*.73,k,m*.83),teinte,BLOC,(u,Y,v))
        if contact is not None:
            contact.bloc(q+Y*k*.5,(m*.73,k,m*.83),teinte,PLEIN,(u,Y,v))
            if i%2==0:
                contact.fut(q+Y*k,q+Y*(k+.876),m*.402,m*.63,ton,PLEIN,8)
            else:contact.bloc(q+Y*k,(m,.18,m*1.11),ton,PLEIN,(u,Y,v))
        if i%2==0:
            o.fut(q+Y*k,q+Y*(k+.742),m*.402,m*.611,teinte,GRÈS,8)
            o.fut(q+Y*(k+.741),q+Y*(k+.872),m*.649,m*.63,ton,TERRE,8)
            disque(o,q+Y*(k+.876),Y,m*.527,.012,NOIRCI,BOIS,8)
        else:
            o.bloc(q+Y*k,(m,.18,m*1.11),melange(ton,.762),GRÈS,(u,Y,v))

def maison(g,k):
    r=Random(5501+821*k)
    o=g.lot("palazzi","Palazzo%d"%k,"Maisons",True)
    d=g.lot("parures","Finition%d"%k,"Baies et balcons",True)
    w,l=11.,12.
    murs=MURS[k]
    pierre=PIERRES[k%6]
    volets=VOLETS[(k*7+4)%len(VOLETS)]
    niveaux=[2,3,3,4,3,2,3,3,4,3,2,3][k]
    etage=[3.03,3.52,3.29,3.04][k%4]
    rdc=3.948 if k not in (1,5,9) else 4.472
    h=rdc+etage*(niveaux-1)
    # Soubassement et rez-de-chaussée avec chaînage aux quatre angles.
    o.bloc(Y*h*.5,(w,h,l),murs,CHAUX)
    o.bloc(Y*.237,(w+.203,.566,l+.203),PLINTHE,BLOC)
    if k%4==0:
        o.bloc(Y*(rdc*.5),(w+.027,rdc-.032,l+.027),melange(pierre,.938),BLOC)
    for y,saillie,ep,ton,mat in [(rdc-.22,.08,.314,pierre,GRÈS),
                       (rdc+.014,.16,.169,LIN,GRÈS),(h-.337,.17,.276,melange(pierre,.914),GRÈS),
                       (h-.146,.26,.119,FONCE,BOIS),(h-.033,.33,.138,pierre,GRÈS)]:
        o.bloc(Y*y,(w+2*saillie,ep,l+2*saillie),ton,mat)
    for a in range(4):
        u=radial(pi*a/2)
        v=u.cross(Y)
        largeur,prof=(w,l) if a%2==0 else (l,w)
        p=v*prof*.5
        axes=u,Y,v
        coin=p-u*(largeur*.5-.16)
        o.bloc(coin-u*.018+Y*h*.5,(.469,h,.193),pierre,GRÈS,axes)
        for j in range(1,int(h/.577),2):
            d.bloc(coin+Y*j*.577,(.539,.558,.218),melange(pierre,r.uniform(.79,1.091)),GRÈS,axes)
        if a==0 or (a==2 and k%3):
            portail(o,d,p,u,r.uniform(1.58,2.273),rdc-.686,volets,r)
            for s in (-1,1):
                q=p+u*s*(3.25 if k%3 else 3.14)
                lucarne(o,q+Y*.746,u,1.612,rdc-1.482,volets,r,k%2,d)
                if k%3!=1:
                    stores(d,q+Y*(rdc-.747),u,3.47,1.54,r.choice([volets,"b73f36","e1b254","458881"]),r,.611)
            if a==0:
                q=p-u*1.632+Y*2.941
                d.courbe([q,q+v*.49+Y*.196,q+v*.78,q+v*.78-Y*.209],.031,FONTE,FER,6)
                lanterne(d,q+v*.78-Y*.537,u,1.124)
                d.bloc(q-Y*.649,(.327,.149,.405),pierre,GRÈS,axes)
        else:
            for j in range(3):
                q=p+u*(j-1)*3.419+Y*.923
                lucarne(o,q,u,1.32,rdc-1.762,volets,r,1 if k%2 else 4,d)
                if (a+j+k)%4==0:
                    d.bloc(q+Y*.719+v*.239,(1.623,.129,.421),pierre,GRÈS,axes)
                    for s in (-1,1): d.bloc(q+Y*.269+v*.213+u*.739*s,(.11,1.,.276),pierre,GRÈS,axes)
                    for i in range(-4,5): d.bloc(q+Y*.312+v*.365+u*.147*i,(.024,.928,.024),FONTE,FER,axes)
        for j in range(1,niveaux):
            y=rdc+etage*(j-1)
            mode=(k+j+a//2)%5
            proche=a%2==0
            loggia=proche and j==1 and k%3!=2
            n=4 if (a%2 or mode in [1,3]) else 3
            if loggia:
                balconnet(o,d,p+Y*(y+.17),u,7.877 if mode in [1,3] else 4.746,r,k)
                if mode in [1,3]: n=5
            for i in range(n):
                e=(i-(n-1)*.5)
                q=p+u*e*(1.526 if n==5 else 2.597 if n==4 else 3.333)
                pleine=loggia and (n==5 or abs(e)<=.6)
                bas=.278 if pleine else .737
                l0=1.244 if n==5 else 1.091 if n==4 else 1.39
                lucarne(o,q+Y*(y+bas),u,l0,etage-bas-.496,volets,r,mode,d)
                if not loggia and (i+2*j+k+a)%4==0:
                    d.bloc(q+Y*(y+bas-.021)+v*.189,(1.52,.146,.418),pierre,GRÈS,axes)
                    if a==0: caisse_fleurs(d,q+Y*(y+bas+.121)+v*.256,u,r.choice(FLEURS),r,6,1.25)
            if k%4==2:
                d.bloc(p+Y*(y+etage-.243)+v*.047,(largeur-.22,.082,.148),pierre,GRÈS,axes)
        if k%3==0:
            for i in range(17):
                d.bloc(p+Y*(h-.496)+u*(i-8)*.595,(.172,.194,.348),pierre,GRÈS,axes)
        if a%2:
            q=p+u*(largeur*.5-.647)+v*.197
            d.fut(q+Y*.32,q+Y*(h-.136),.086,.092,"597878",CUIVRE,7)
            for y in range(1,int(h),2): disque(d,q+Y*y,Y,.111,.049,FONTE,FER,8)
    toit(o,d,Y*h,X,w,l,r.uniform(2.04,3.463),r,COUVERTS[k%8],k in (2,4,6,9,10),murs)
    g.ajouter("palazzi",o)
    g.ajouter("parures",d)


def ornements(g):
    for k in range(5):
        r=Random(2117+257*k)
        o=g.lot("treilles","Glycine%d"%k,"Plantes grimpantes",True)
        ton=["956bc9","d84c78","e89e9f","efdb83","a174e3"][k]
        o.courbe([point(x,.087*sin(x*3),.08) for x in (-2.23,-1.47,-.82,-.093,.568,1.38,2.263)],
                 [.037,.051,.068,.074,.057,.042,.027],"756438",TRONC,5)
        for j in range(13):
            p=X*(j-6)*.347+Y*r.uniform(-.061,.068)+Z*.094
            pampre(o,p,X,r,ton,r.uniform(.731,2.537),j%3!=1)
        g.ajouter("treilles",o)
    for k in range(5):
        o=g.lot("treilles","Vasque%d"%k,"Jardinières",True)
        caisse_fleurs(o,X*0.,X,FLEURS[k],Random(4200+k),18)
        g.ajouter("treilles",o)


def palais(sortie):
    g=Fabrique("Maisons004","rovia",sortie)
    for k in range(12): maison(g,k)
    ornements(g)
    g.finir((0.,6.,0.),18.)
