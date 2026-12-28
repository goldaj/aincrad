"""Gradins calcaires des lacs et orgues du ravin. Cotes issues de terrasses.py."""
from __future__ import annotations

from math import cos, sin, tau, pi
import random

from mathutils import Vector as V

from ensembles_blender import radial, limbe
from maillage import X, Y, Z, rotation, melange, ROC, LIMBE, TRONC, PETALE

# Le champ UV2.y conserve les roches de ces deux vallées sous le matériau
# commun à Dalhari, aux terrasses et aux parcs. Ces codes restent locaux.
LAC, RAVIN = 16, 17
TUF = ("ccc4a6","cdb790","e3d6af","c1ae93","b7aa8a")
BASALTE = ("63636b","444957","655857","676670","545461","554e53")
FOUGERE = ("518747","698839","93a23e","5b8c5c","558447")
JONCS = ("5d793c","818941","688f54","70943d")
PETALES = ("a2a3ee","847bd4","dadbff")
# Indices de la composition de terrasses.py. Sur les neuf roches basses
# de chaque rive, les poches de limon se concentrent près des gros blocs.
# Les numéros absents restent nus, en particulier dans l'axe du jet.
POCHES = {
    "Lac": {11:1, 16:2, 17:1, 18:1, 31:2, 32:1, 36:1, 37:2},
    "Ravin": {12:1, 13:2, 16:1, 17:2, 31:1, 33:1, 37:1, 38:2, 39:1},
}


def roche(o,r,p,w,d,h,a,fin,usage):
    """Les mêmes pans porteurs aux deux distances, avec un sommet pour les plantes."""
    lac=usage==LAC
    u,_,v=rotation(a)
    k=r.choice(TUF if lac else BASALTE)
    n=r.randrange(8,12) if lac else r.choice((5,6,6,6,6,7))
    angle=r.uniform(-.22,.22)+a*.264
    flanc=[]
    for i in range(n):
        t=angle+(i+r.uniform(-.1,.1))*tau/n
        c,s=cos(t),sin(t)
        if lac:
            # À la différence des prismes volcaniques, le tuf est entaillé
            # en oblique, avec des becs et une face plus délitée que l'autre.
            c+=.116*sin(3.*t+a)+.061*cos(5.*t+.37)
            s+=.088*cos(2.*t-a)-.072*sin(4.*t+.34)
        flanc.append((u*(c*w)+v*(s*d))*r.uniform(.81 if lac else .927,1.11 if lac else 1.04))
    toit=min(w,h)*r.uniform(-.412 if lac else -.115,.419 if lac else .115)
    devers=radial(r.uniform(0,tau))*min(w,h)*r.uniform(.039,.162)
    variations=[toit*cos(angle+i*tau/n)+r.uniform(-.104 if lac else -.038,.136 if lac else .036)*min(w,h) for i in range(n)]
    if lac:
        # Le banc se délite à une hauteur variable. Les fentes ne
        # reprennent pas systématiquement le même tour de la colonne.
        base=r.uniform(.086,.237)
        lit=r.uniform(.448,.706)
        pente=r.uniform(.846,.993)
        battue=r.uniform(.091,.236)
        profils=[(-.217,.891,.404),(base,1.,.731),(lit,pente,.922),
                 (1.-battue,r.uniform(.788,1.072),.986),(.991,r.uniform(.581,.811),1.063)]
    else:
        chanfrein=min(.084,.138*w/h)
        profils=[(-.083,1.014,.424),(.523,1.,.774),(1.-chanfrein,.971,1.),(1.,.844,1.021)]
    tons=[r.uniform(.787,1.106) for i in range(n)]
    vol=[]
    for y,q,clart in profils:
        anneau=[]
        for i,b in enumerate(flanc):
            biais=r.uniform(-.101,.086) if lac else r.uniform(-.012,.011)
            anneau.append(p+Y*y*(h+variations[i])+b*(q+biais)+devers*y)
        vol.append(anneau)
    # Une ceinture d'érosion partielle sur la couche la plus tendre.
    parois=random.Random(r.getrandbits(30))
    for j in range(len(profils)-1):
        for i in range(n):
            bas,haut=vol[j:j+2]
            b,c,e,f=bas[i-1],haut[i-1],haut[i],bas[i]
            sombre=melange(k,tons[i]*profils[j][2])
            clair=melange(k,tons[i]*profils[j+1][2])
            if fin and j==1 and parois.random()<(.463 if lac else .74):
                q=parois.uniform(.194,.771) if lac else parois.uniform(.123,.811)
                gauche=b.lerp(c,q)
                droite=f.lerp(e,q+parois.uniform(-.092,.082))
                retrait=(flanc[i]+flanc[i-1]).normalized()*min(w*.064,h*.028)
                hauteur=(.103 if lac else min(.068,.073*w/h))
                m1=gauche.lerp(droite,.057)-retrait
                m2=droite.lerp(gauche,.083)-retrait
                m3=m2.lerp(e,hauteur)+retrait*1.17
                m4=m1.lerp(c,hauteur)+retrait*1.13
                o.face([b,m1,m2,f],sombre,ROC,vent=usage)
                o.face([m1,m4,m3,m2],melange(k,tons[i]*.582),ROC,vent=usage)
                o.face([m4,c,e,m3],clair,ROC,vent=usage)
                o.face([b,c,m4,m1],sombre,ROC,vent=usage)
                o.face([m2,m3,e,f],clair,ROC,vent=usage)
            else:
                o.face([b,c,e,f],mat=ROC,tons=(sombre,clair,clair,sombre),vent=usage)
    o.face(vol[0],melange(k,.43),ROC,vent=usage)
    pic=p+Y*h+devers
    for i in range(n):
        o.face([pic,vol[-1][i],vol[-1][i-1]],melange(k,1.14*tons[i]),ROC,vent=usage)
    return pic,vol[-1]


def penne(o,r,p,direction,longueur,teinte):
    """Rachis courbe au milieu de deux rangs de folioles de plus en plus brèves."""
    largeur=Y.cross(direction)
    montee=r.uniform(.09,.68)
    nb=r.randint(9,13)
    def axe(t):
        return p+longueur*(direction*t+Y*(montee*t+.267*sin(pi*t)-.191*t*t))
    points=[axe(i/nb) for i in range(nb+1)]
    rayons=[.0064*(1.-.84*i/nb) for i in range(nb+1)]
    o.courbe(points,rayons,teinte,LIMBE,4)
    for signe in (-1,1):
        for j in range(1,nb):
            t=(j+.37*signe)/nb
            q=axe(t)
            v=(.057+.133*sin(t*pi)**.66)*(1.-.61*t)
            axe_lateral=longueur*v*(signe*largeur+direction*(.417+.579*t)-Y*(.119+.71*t))
            fil=direction*(.206*longueur*v)
            pli=axe_lateral*.466+Y*(.049*longueur*v)
            limbe(o,[q,q+pli-fil,q+axe_lateral,q+pli+fil],melange(teinte,r.uniform(.748,1.297)))
    limbe(o,[axe(.918),axe(.97)-largeur*.023,axe(1.09),axe(.97)+largeur*.019],teinte)


def bouquet(o,r,p,taille,ravin):
    """Fleurs à gorge jaune sur chaque touffe. Les hampes partent dans la pierre."""
    phase=r.uniform(.0,tau)
    verts=("66793c","4b672f","8e893d","597942") if ravin else JONCS
    for j in range(r.randint(8,14)):
        u,_,v=rotation(phase+j*2.39996+r.uniform(-.31,.31))
        z=r.uniform(.182,.493)*taille if ravin else r.uniform(.28,.612)*taille
        u*=r.uniform(.16,.455)*taille
        v*=r.uniform(.037,.081)*taille
        centre=p+u*.44+Y*z*.716
        limbe(o,[p,centre+v,p+u+Y*z,centre-v],r.choice(verts))
    for j in range(r.randint(2,5) if ravin else r.randint(3,7)):
        u,_,v=rotation(phase+j*2.4+r.random())
        z=r.uniform(.38,.738)*taille
        q=p+u*taille*r.uniform(.112,.316)+Y*z
        o.courbe([p,p.lerp(q,.49)+Y*z*.139,q],(.007,.005,.0035),"859647",TRONC,4)
        teinte=r.choice(("f07942","d55145","ffaf39") if ravin else PETALES)
        hauteur=r.uniform(.042,.083)*taille
        for i in range(5):
            lat,_,axe=rotation(tau*i/5+z)
            bout=q+(axe+Y*.326+v*.154)*hauteur
            bord=lat*.389*hauteur
            limbe(o,[q,bout*.72+q*.28+bord,bout,bout*.72+q*.28-bord],teinte,PETALE)
        o.courbe([q-Y*.004,q+Y*(hauteur*.25)],(.212*hauteur,.263*hauteur),"f6cc50",PETALE,5)


AIGUILLES=("294f43","365947","3c6449","4f7349","6a8548","3d6751")


def rameau(o,r,p,u,v,L,fin):
    """Étages de courtes pousses relevées vers la lumière."""
    q=p+u*L+Y*L*r.uniform(.09,.42)
    if fin:
        o.courbe([p,p.lerp(q,.549)-Y*.051,q],[L*.027,L*.017,L*.006],"71492e",TRONC,5)
    n=7 if fin else 4
    depart=r.random()
    germe=r.choice(AIGUILLES)
    for i in range(n):
        t=(i+1)/n
        pied=p.lerp(q,t)-Y*.051*sin(t*pi)
        axe=u*.54+v*((1 if i%2 else -1)*(.87-.46*t))+Y*(.17+.45*t)
        b=L*(.537-.246*t)
        g=pied+axe*b*.531
        k=melange(germe,.76+.34*t)
        # Chaque toupet s'ouvre en longues pointes, avec un cœur plus sombre.
        pointe=g+axe*b*.462+Y*.24*b
        bas=g-axe*b*.478-Y*b*.083
        a=axe.cross(Y).normalized()
        c=axe.cross(a).normalized()
        autour=[]
        dents=9 if fin else 5
        for j in range(dents):
            angle=tau*j/dents+depart
            bout=g+b*(a*.531*cos(angle)+c*.449*sin(angle)+axe*.119*sin(j*9.71))
            autour.append(bout)
        for j in range(dents):
            x,y=autour[j-1],autour[j]
            o.face([pointe,x,y],melange(k,1.12+.394*sin(j*3.928)),LIMBE)
            o.face([bas,y,x],melange(k,.664),LIMBE)
            if fin:
                bout=(x+y)*.5
                tige=bout+(bout-g)*.474+axe*(b*.587)
                limbe(o,[x,bout.lerp(g,.527),y,tige],melange(k,1.224))


def pin(o,p,a,fin):
    """Un tronc tordu, visible au premier coude en descendant du ravin."""
    u,_,v=rotation(a)
    r=random.Random(74102)
    tronc=[p+u*x+v*z+Y*y for x,y,z in
           ((0,-.416,0),(.027,.29,0),(.09,.664,-.096),(.662,1.418,-.23),
            (.643,1.892,-.278),(.366,2.038,-.135),(.344,2.321,.05),
            (.716,2.803,.132),(1.682,3.319,.144),(1.816,3.708,.245),
            (1.774,4.189,.137),(2.093,4.536,.186),(2.419,4.76,.219))]
    o.courbe(tronc,[.325,.256,.242,.216,.193,.162,.161,.141,.129,.104,.081,.047,.015],
             "694537",TRONC,11 if fin else 6)
    if fin:
        for i in range(6):
            lat=radial(tau*i/6)
            o.courbe([tronc[1],p+lat*.291,p+lat*.65-Y*.175,p+lat*.763-Y*.61],
                     (.114,.123,.064,.023),"7b523c",TRONC,6)
    for i,(no,dx,dz,dy,ampleur) in enumerate((
        (3,-1.7,-.966,.622,.824),(4,1.73,.941,.248,1.088),(6,-.62,1.425,.379,.624),
        (7,1.524,-1.65,.026,.841),(7,-1.43,.47,.322,.927),
        (8,1.75,.081,.233,1.008),(9,-.263,.954,.479,.744),
        (10,.961,-.669,.178,.877),(11,-1.52,-.47,.171,.726),(12,.772,.095,.189,.863))):
        q=tronc[no]
        axe=u*dx+v*dz
        lat=Y.cross(axe).normalized()
        points=[q,q+axe*.236-Y*.177,q+axe*.657+lat*.118+Y*.041,q+axe+Y*dy]
        o.courbe(points,[.076,.054,.042,.016],"684331",TRONC,7 if fin else 4)
        for j in range(9):
            b=radial(j*2.39996+i*.267)
            pied=points[-1] if j%3 else points[-2]
            tete=pied+b*r.uniform(.164,.564)+Y*r.uniform(.036,.349)
            o.courbe([pied,tete],[.027,.01],"795038",TRONC,4)
            rameau(o,random.Random(i*4187+j),tete,b,Y.cross(b),ampleur*r.uniform(.748,1.264),fin)


def ressaut(o,nom,d,cours,fin):
    """Les quarante bases et les points d'eau sont ceux du plan calculé."""
    lac=nom=="Lac"
    for i,(graine,x,z,y,w,h,a) in enumerate(d["pieces"]):
        r=random.Random(graine)
        p=V((x,y,z))
        bord=i%20
        if lac:
            # La dalle fait saillie sur l'assise du dessous. Petits éboulis
            # entre les deux bancs de rive et au débouché du bassin.
            n=1 if bord>10 else min(5,1+int(h/r.uniform(3.82,6.574)))
            parts=[r.uniform(.568,1.497) for _ in range(n)]
            cumul=0.
            phase=r.uniform(.0,tau)
            g=r.uniform(.813,1.196)
            for j,part in enumerate(parts):
                pas=h*part/sum(parts)
                b=cumul/h
                rayon=w*(.989-.166*b+.091*sin(phase+j*7.52))
                q=p+Y*cumul+radial(phase)*w*b*.329+radial(phase+pi*.5)*w*.147*sin(j*4.667)
                debord=1.+min(.157,.261*parts[j+1]/part) if j+1<n else 1.
                haut,anneau=roche(o,r,q,rayon,rayon*g,pas*debord,a+j*.387,fin,LAC)
                cumul+=pas
                # Une poche de terre sur certaines banquettes, au contact du
                # triangle supérieur et en dehors du ressaut de l'assise suivante.
                if fin and j+1<n and haut.y>cours["bas"]+.34 and (j+2*i)%3==1:
                    hasard=random.Random(graine+9847+j)
                    rive=max(range(len(anneau)),key=lambda k:(anneau[k]-q).xz.length)
                    coin=anneau[rive]*.72+anneau[rive-1]*.26+haut*.02-Y*.017
                    vol=(coin-haut).normalized()
                    vol.y=0.
                    vol.normalize()
                    for k in range(5):
                        angle=(k-2.)*.62
                        axe=vol*cos(angle)+Y.cross(vol)*sin(angle)
                        penne(o,hasard,coin,axe,hasard.uniform(.53,1.32),hasard.choice(FOUGERE))
        else:
            # Une gerbe de prismes joints, au-dessus d'un socle irrégulier.
            n=6 if bord<=10 and w>1.8 else (3 if w>=1.12 else 0)
            phase=r.uniform(.0,tau)
            rayon=w*(.529 if n==6 else .725 if n else 1.)
            haut,anneau=roche(o,r,p,rayon,rayon*.992,h,a,fin,RAVIN)
            for j in range(n):
                c=phase+(j+r.uniform(-.041,.041))*tau/n
                q=p+radial(c)*w*(.629 if n==6 else .548)
                e=w*r.uniform(.407,.536)
                m=r.uniform(.643,1.177) if bord<=10 else r.uniform(.859,1.014)
                roche(o,r,q,e,e*r.uniform(.849,1.162),h*m,a+.088*j,fin,RAVIN)
            if i==8:
                pin(o,haut,cours["a"],fin)
        if not fin or haut.y<cours["bas"]+.137:
            continue
        bas=bord>10
        if bas and i not in POCHES[nom]:
            continue
        r=random.Random(graine+43171)
        if lac:
            # Fixer les frondes sur la dernière couronne, jamais en l'air.
            nombre=3 if w>2.31 else (0 if bas and w<1.38 else 1)
            for j in range(nombre):
                k=r.randrange(len(anneau))
                base=haut*.195+anneau[k-1]*.476+anneau[k]*.329-Y*.018
                longueur=min(w*.666,r.uniform(.36,1.254))
                for b in range(6):
                    penne(o,r,base,radial(b*2.4+i*.633),longueur*r.uniform(.681,1.324),r.choice(FOUGERE))
        nombre=POCHES[nom][i] if bas else int(i!=8 and r.random()<(.47 if lac else .36))
        # La touffe se plante dans un triangle du chapeau, à l'écart de
        # son sommet. Sur un même banc la seconde reprend plus bas et plus court.
        k=r.randrange(len(anneau))
        taille=r.uniform(.736,1.472) if lac else r.uniform(.637,1.314)
        for j in range(nombre):
            k=(k+j*r.randint(1,2))%len(anneau)
            t=r.uniform(.39,.73)
            point=haut.lerp(anneau[k-1].lerp(anneau[k],r.uniform(.13,.84)),t)
            if point.y>cours["bas"]+.097:
                bouquet(o,r,point-Y*.021,taille*(.61 if j else 1.),not lac)
    if lac:
        pied_lac(o,fin,cours)


def pied_lac(o,fin,cours):
    """Petits cônes de tuf partiellement noyés et frondes poussant entre les dalles."""
    from eclats_blender import cote
    for i,(x,z,e,h,a) in enumerate((
        (-11.6,19.7,2.38,4.09,.19),(-8.1,20.7,1.9,2.97,.91),(-7.3,22.4,1.24,1.41,.84),
        (-9.8,24.8,1.97,1.04,.47),(-8.6,26.8,1.13,.91,-.32),(-7.1,31.9,1.19,.67,.91),
        (14.3,18.26,1.76,1.85,-.83),(17.65,20.2,2.31,1.26,-.44),
        (17.89,22.7,1.11,.78,.28),(18.56,29.3,1.37,.91,-.41),
        (21.9,31.6,1.26,.78,.46))):
        r=random.Random(13717+i)
        for j in range(32):
            rayon=e if not j else e*r.uniform(.31,.77)*.864**j if j<9 else r.uniform(.061,.37)
            q=V((x,0.,z)) if not j else V((x+r.gauss(0.,e*.75),0.,z+r.gauss(.31,e*1.03)))
            saillie=h if not j else rayon*r.uniform(.439,.974) if j<9 else min(.089,rayon*.325)
            if q.length+rayon>41. or q.z<16. or abs(q.x-.166*q.z)<6.13 or (not fin and saillie<=.09):
                continue
            q.y=cote(o.centre.x+q.x,o.centre.z+q.z)-.38*saillie
            if q.y+1.38*saillie<cours["bas"]-.21:
                continue
            haut,anneau=roche(o,random.Random(i*809+j),q,rayon,rayon*.739,saillie*1.38,a+.317*j,fin,LAC)
            if fin and j<6 and haut.y>cours["bas"]+.083:
                g=random.Random(3361+i*172+j)
                base=haut.lerp(anneau[1].lerp(anneau[2],.273),.417)-Y*.036
                for k in range(7):
                    penne(o,g,base,radial(k*2.4+i),g.uniform(.441,1.18),g.choice(FOUGERE))
