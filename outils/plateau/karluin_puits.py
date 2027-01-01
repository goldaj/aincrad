"""Le puits de la colline, les jardins de simples et les murs en fragments."""
from karluin_simples import *
from karluin_fete import garnir
from karluin_parcelles import Sol,Emprise
import karluin_bains_plan as bains


P=point(bourg.X0,28.10,bourg.Z0)


def source(g,o,d,c,r,relief):
    # Le carrefour des trois grands chemins est au milieu de l'unique
    # puits du plan. La grille de sauvegarde suit la couronne de fonte.
    couronne(o,P-Y*.086,1.52,.184,"654946",FER,48)
    couronne(o,P+Y*.006,1.344,.009,BLEU_NUIT,ÉMAIL,48)
    # Le noyau de marche s'achève en biseau dans la terre. Le bord
    # vertical du disque ne doit pas accrocher une botte à contre-pente.
    for i in range(40):
        a,b=[radial(k*tau/40.) for k in (i,i+1)]
        q=P+Y*.025
        c.face([q,q+b*1.516,q+a*1.516],PIERRE)
        c.face([q+a*1.516,q+b*1.516,P+b*2.489-Y*.093,P+a*2.489-Y*.093],PIERRE)
    for i in range(-8,9):
        x=i*.147
        z=sqrt(1.345**2-x*x)
        for u in (X,Z):
            q=P+u*x+Y*(.013 if u==Z else .018)
            d.bloc(q,(.041,.014,z*2.),"8e7451",LAITON,equerre(u))
    for ray in (1.376,1.492):
        anneau(o,P+Y*.012,X,Z,ray,.023,BRONZE,LAITON,48)
    for i in range(24):
        q=P+radial(i*tau/24)*1.432
        disque(d,q+Y*.017,Y,.029,.016,OR,LAITON,7)
    # Deux portiques en croix irrégulière. Les pieds évitent même le
    # quatrième chemin, une piste à flanc de colline en direction des bains.
    supports=[]
    for i,(a,ray) in enumerate(((.799,5.721),(1.932,7.618),(4.084,6.852),(5.281,6.77))):
        u=radial(a)
        v=u.cross(Y)
        t=P+u*ray
        t.y=relief.hauteur(t.x,t.z)
        h=6.718-t.y+P.y
        bloc(o,c,t+Y*(h*.5-.281),(.534,h+.591,.586),PEAU,BOIS,v,.035)
        for j in range(4):
            q=t+Y*(.31*j-.012)
            bloc(o,c,q,(1.277-j*.101,.331,1.247-j*.103),
                 (SCHISTE,PONCE,PÂLE,CALCAIRE)[j],GRÈS,v)
        for y in (1.128,1.368,h-.88,h-.453,h-.252):
            assise(d,t+Y*y,(.614,.108,.65),BRONZE,LAITON,v,.02)
        q=t+Y*h
        pout=q+u*.536
        supports.append(q)
        o.poutre(q-Y*1.791,q-u*1.586,.256,BOISERIE,BOIS)
        for s in (-1,1):
            t0=q+v*1.276*s+u*.471
            o.poutre(t0,q-u*.637,.113,PEAU,BOIS)
            lierre(d,t0,v*s,u*s,r,2.733,1.234,SAISONS[i],4)
        o.poutre(pout-v*1.584,pout+v*1.584,.229,PEAU,BOIS)
        baladeuse(g,o,d,q-u*1.829-Y*1.087,v,.859,CHAUDS[i%len(CHAUDS)],1.067,8.081,1.79)
    pivot=P+Y*6.718
    for i,(a,b) in enumerate(zip(supports,supports[1:]+supports[:1])):
        u=(a-pivot).normalized()
        o.poutre(pivot,a+u*.981,.396,PEAU,BOIS,.442)
        o.poutre(a,b,.214,BOISERIE,BOIS)
        t=(b-a).normalized()
        v=t.cross(Y)
        for j in range(25):
            p=a.lerp(b,(j+.5)/25.)
            tige(d,p-Y*.092,t,v,r,i+j)
        q=a.lerp(b,.098)
        lierre(d,q,t,v,r,1.917,(a-b).length*.287,SAISONS[3],7)
        haut=pivot+Y*3.11
        o.face([a+Y*.209,b+Y*.209,haut],BADIGEON[i+3],ARDOISE)
        d.face([b+Y*.156,a+Y*.156,haut-Y*.08],BOISERIE,BOIS)
        o.poutre(a+Y*.198,haut,.156,BRONZE,CUIVRE)
        for j in range(4):
            t=(j+1)*.177
            d.poutre((a+Y*.241).lerp(haut,t),(b+Y*.241).lerp(haut,t),.079,BRONZE,CUIVRE)
    o.fut(haut,haut+Y*1.871,.161,.051,OR,LAITON)
    girouette=haut+Y*1.316
    disque(o,girouette,Z,.309,.121,BADIGEON[1],ÉMAIL)
    rosace(o,girouette+Z*.074,X,Y,.269,OR,LAITON)
    flamme(o,girouette+X*1.133,X,Z,1.791,.737,"a9502d",CHANT,.672)
    axe=pivot-Y*1.395
    for s in (-1,1):
        a=axe+Z*.847*s
        o.poutre(a,a+Y*1.455,.192,BOISERIE,BOIS)
    o.fut(axe-Z*1.033,axe+Z*1.033,.277,.277,PEAU,BOIS,14)
    roue(o,axe-Z*1.211,X,Y,.951,10,bois=True)
    roue(o,axe+Z*1.211,X,Y,.951,10,bois=True)
    for i in range(22):
        anneau(d,axe+Z*((i-10.5)*.064),X,Y,.291,.034,CHANT,BOIS,18)
    pot(o,P+Y*3.239,.431,.658,PONCE,True,16)
    for s in (-1,1):
        o.courbe([P+X*.296*s+Y*3.861,P+X*.17*s+Y*4.183,axe+X*.218*s],.041,CORDAGE,BOIS)
    gerbe(d,P+Y*3.894,r,1.477,True,AROMATES,18)


def reserver(relief):
    sol=Sol(16.)
    axes=bourg.axes(relief.plan)
    for k,trajet in axes.items():
        largeur={"rue47":5.51,"rue48":4.076,"rue49":4.076,
                 "cote_des_pres":5.486,"poternes":5.456,
                 "romarin":2.122,"sauge":2.206,"treilles":2.326,
                 "pignon":1.827,"source":1.452}.get(k,3.456)
        sol.rue([(x,z) for x,y,z in trajet],largeur,k)
    for k,x,z,a,w,e,h,fx,fz in bourg.maisons(relief.plan):
        sol.reserver(Emprise(x,z,w+1.66,e+1.86,a,"logis"))
        sol.reserver(Emprise(fx,fz,w+1.45,3.539,a,"seuil"))
    sol.reserver(Emprise(*bains.MAISON,14.93,12.67,bains.ANGLE,"bains"))
    sol.reserver(Emprise(P.x,P.z,15.46,15.38,0.,"puits"))
    return sol


def coin(g,o,d,c,r,sol,relief):
    # Le grand verger est plus bas que le faîte. Les deux arbres du plan
    # gardent leur centre, même contre le rang extérieur des toits.
    for typ,x,z,w,e,a in relief.plan["batiments"]:
        if typ!="arbre" or hypot(x-P.x,z-P.z)>158: continue
        p=point(x,relief.hauteur(x,z),z)
        planter(g,r.randrange(6),p,a,1.127)
        sol.reserver(Emprise(x,z,6.1,6.1,a,"arbre"))
    for j in range(8):
        t=P+radial(.277+j*tau/8.)*14.178
        if not sol.prendre(Emprise(t.x,t.z,4.76,4.76,0.,"tilleul")): continue
        t.y=relief.hauteur(t.x,t.z)
        planter(g,(j+2)%6,t,1.39*j,1.223)
    for j in range(20):
        u=radial(j*2.399)
        p=P+u*r.uniform(17.,24.12)
        v=u.cross(Y)
        angle=atan2(v.z,v.x)
        if not sol.prendre(Emprise(p.x,p.z,3.68,1.73,angle,"banc"),.27): continue
        p.y=relief.hauteur(p.x,p.z)-.019
        garnir(g,p,v,r.randrange(7,11))
    # Les fragments de l'ancien clos apparaissent entre les bouquets,
    # sur la lisière. L'ouverture est conçue avant les arbres.
    for i in range(61):
        a=i*tau/61.
        u,v=radial(a),radial(a+pi*.5)
        p=P+u*r.uniform(151.6,155.7)
        p.y=relief.hauteur(p.x,p.z)
        if i%7 in (0,1,2): continue
        if not sol.prendre(Emprise(p.x,p.z,14.918,3.41,a+pi*.5,"ruine")): continue
        if i%5==1:
            for j in (-1,1):
                q=p+v*4.86*j
                colonne(o,c,q,.696,5.646,PONCE,n=12)
            cintre(o,p+Y*5.36,v,-u,4.628,3.211,.791,1.271,PIERRE,21,claveaux=True,cle=.159)
            for s in (-1,1):
                lierre(d,p+v*s*2.21+Y*8.796-u*.571,v,-u,r,3.77,3.557,SAISONS[3],7)
        else:
            h=r.uniform(1.09,3.75)
            for j in (-1,1):
                q=p+v*5.017*j
                colonne(o,c,q,.674,h+1.129,PONCE,brisee=True,n=12)
            for j in range(7):
                q=p+v*(j-3)*1.246
                haut=h*r.uniform(.313,1.)
                bloc(o,c,q+Y*(haut*.5-.129),(1.241,haut+.269,1.411),r.choice((PIERRE,PONCE,PÂLE)),BLOC,v,.094)
                lierre(d,q+Y*haut-u*.651,v,-u,r,min(haut,2.127),1.236,SAISONS[i%4],4)
        for t in (p-u*1.173,p-u*1.433+v*4.181):
            gerbe(d,t,r,1.659,True,SAISONS[i%4],18)


def occuper(g,r,sol,relief):
    # Priorité aux grands houppiers là où deux bâtiments laissent un jour.
    def cote(a,ray):
        u=radial(a)
        v=u.cross(Y)
        p=P+u*ray
        p.y=relief.hauteur(p.x,p.z)
        return p,v,a+pi*.5
    for j in range(1620):
        p,v,a=cote(j*2.39996,r.choice([r.uniform(35.,132.),r.uniform(144.,159.)]))
        e=r.uniform(.841,1.352)
        if not sol.prendre(Emprise(p.x,p.z,5.834*e,5.634*e,a,"arbre"),.36): continue
        planter(g,r.randrange(6),p,a,e,r.choice((-1,-1,-1,0,1,3)))
    for rayon in (31.,71.,111.):
        for j in range(round(tau*rayon/4.61)):
            a=j*4.61/rayon
            p,v,t=cote(a,rayon+(-1 if j%2 else 1)*(3.176 if rayon>31. else 3.974))
            if not sol.prendre(Emprise(p.x,p.z,1.344,1.344,t,"lanterne"),.254): continue
            if j%4==0: garnir(g,p,v,j%3,.9,True)
            else: garnir(g,p,v,r.randrange(11,15),r.uniform(.677,1.061))
    for j in range(3900):
        p,v,a=cote(j*2.39996,sqrt(r.uniform(179.,154.8**2)))
        longueur=r.uniform(.69,1.24)
        if not sol.prendre(Emprise(p.x,p.z,4.247*longueur,1.26,a,"haie"),.161): continue
        semer(g,r.choice((0,1,2,3) if (p-P).length>27. else (0,3)),p,a,(longueur,r.uniform(.81,1.132),1.))
    # Petits massifs perméables. Leur hauteur reste bien inférieure au
    # champ de vision. Semis plus dense au pied des dalles de la colline.
    for j in range(6386):
        u=radial(j*2.39996)
        ray=sqrt(r.uniform(41.,(32. if j<426 else 164.)**2))
        p=P+u*ray
        a=r.uniform(0.,tau)
        # Largeur d'une tête fleurie, vent et étalement des feuilles compris.
        ecart=min(abs(ray-d) for d in bourg.ALLÉES)
        if ecart<2.289 or not sol.disponible(Emprise(p.x,p.z,1.316,1.316,a)): continue
        p.y=relief.hauteur(p.x,p.z)
        semer(g,r.randrange(4,16),p,a,r.uniform(.72,1.36))


def construire(racine,nom):
    g=Fabrique(nom,"karluin",racine)
    relief=lecture(racine)
    o,c=paire(g,"puisard","PuitsDeLaColline")
    d=g.lot("puisard","ProchePuits")
    r=Random(565516)
    source(g,o,d,c,r,relief)
    sol=reserver(relief)
    coin(g,o,d,c,r,sol,relief)
    occuper(g,r,sol,relief)
    g.ajouter("puisard",o,d,c)
    g.finir(P,46.)
