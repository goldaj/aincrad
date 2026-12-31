"""Les deux chemins de fer des ateliers, les enseignes et les accotements.

Les rails affleurants font le tour des couronnes de rayon 91 et 181 m.
Les passages sont prioritaires. Les portiques rejoignent deux appuis libres
au-dessus des voies, même si deux rues se recouvrent en partie.
"""
from karluin_cours import *
from karluin_parcelles import Sol

RUES="roulages"
PRES="ecrous"
PIEDS="cendres"
TOUFFES="saxifrages"
PEINTURE=("376564","a44630","73658f","b98c46","814432","4f686e")
FEU=("f68a45","ffbd67","ffcc9b","ffd589")
SOUTIEN=("563a31","845b39","653f35","925632")
CRAIE=("f7db8f","e9ae69","edca80","f6dc99")


def morceau(g,nom):
    return motif(g,RUES,nom),motif(g,PRES,nom+"Fin"),g.contact(RUES,nom)


def poser(g,nom,p,a,ech=1.,distance=0):
    g.pose(RUES,nom,p,a,ech,distance)
    g.pose(PRES,nom+"Fin",p,a,ech,123)


def saisir(g,nom,o,d,c):
    g.ajouter(RUES,o,c)
    g.ajouter(PRES,d)


def perche(o,d,c,x,h,k):
    p=X*x
    v=1. if x>0. else -1.
    ton=PEINTURE[k]
    bloc(o,c,p+Y*.167,(1.076,1.391,1.079),SABLE[4],BLOC)
    o.bloc(p+Y*.893,(.956,.132,.954),ACIER,FER)
    c.bloc(p+Y*(h*.5),(.392,h+.012,.396),PIERRE)
    axe_bois(o,d,p+Y*.913,X,h-.86,.393,SOUTIEN[k%4])
    for h1 in (.154,.831,1.19,1.67,h-1.756,h-.321):
        frettage(d,p+Y*h1,X,1.037 if h1<.9 else .405,.13,FER_BRUNI if h1<1.6 else BRONZE)
    for s in (-1,1):
        a=p+Y*1.436+Z*.224*s
        o.bloc(a,(.64,.873,.094),ton,BOIS)
        disque(d,a,Z,.304,.144,BRONZE,LAITON,10)
        rosace(d,a+Z*.084*s,X*s,Y,.279,ton,ÉMAIL,6+k,OR)
        o.poutre(p+Y*(h-1.573),p+Y*(h-.392)+Z*1.044*s,.117,MELÈZE,BOIS)
    o.poutre(p+Y*(h-.326)-Z*1.172,p+Y*(h-.326)+Z*1.172,.153,SOUTIEN[k%4],BOIS)
    t=p+Y*(h+.034)
    o.fut(t,t+Y*.973,.399,.025,ton,CUIVRE,8)
    d.boule(t+Y*1.051,(.126,.21,.126),BRONZE,LAITON,7,5)
    for s in (-1,1):
        q=p+Y*(h-.536)+Z*1.049*s
        d.poutre(q,q-Y*.36,.046,FER_NOIR,FER)
        lanterne(d,q-Y*.614,X,1.17,FEU[k%4])
    a=p+Y*2.822
    b=a+X*v*1.386+Y*.362
    o.poutre(a,b,.148,SOUTIEN[k%4],BOIS)
    o.poutre(a-Y*.76,b-X*v*.134,.114,ACIER,FER)
    flamme(o,a.lerp(b,.55),X,Z,.916,1.842,ton,CRAIE[k%4],.229)


def enseigne(g,k):
    n="Portique%d"%k
    o,d,c=morceau(g,n)
    h=(7.531,7.133,7.831,6.821)[k]
    for s in (-1,1): perche(o,d,c,5.51*s,h,k)
    v=Y*(h-.313)
    a,b=v-X*5.51,v+X*5.51
    accent=PEINTURE[k]
    if k==0 or k==2:
        o.poutre(a-X*.574,b+X*.574,.406,SOUTIEN[k],BOIS,.49)
        c.bloc(v,(12.313,.417,.469),PIERRE,PLEIN)
        cintre(o,v-Y*2.661,X,Z,5.352,2.127,.254,.276,accent,BOIS,24)
        for j in range(13):
            x=(j-6)*.805
            p=v+X*x
            t=p-Y*(2.63-2.127*sqrt(1.-(x/5.352)**2))
            o.poutre(p,t,.086,FER_BRUNI,FER)
            for s in (-1,1):
                clou(d,p+Z*s*.237,Z*s,.096)
                clou(d,t+Z*s*.142,Z*s,.052)
        for s in (-1,1):
            t=v+Z*s*.374
            frise(d,t-Z*s*.122,X*s,Z*s,10.821,.276,CRAIE[k],accent,18)
            disque(o,t,Z,.861,.207,accent,BOIS,18)
            roue(d,t+Z*s*.157,X,Y,.872,9,21)
            rosace(d,t+Z*s*.319,X*s,Y,.315,FER_BLEUTE,ÉMAIL,7,OR)
        for s in (-1,1):
            t=v+X*s*3.47-Y*1.022
            o.poutre(t,t-Y*.562,.051,BRONZE,LAITON)
            lanterne(o,t-Y*1.027,X,1.614,FEU[k])
            t=v+Z*.141-X*s*4.932-Y*1.821
            flamme(o,t,X,Z,.778,2.773,accent,CRAIE[k],.18)
    else:
        for j in (-1,0,1):
            z=Z*j*.969
            bas=1.286 if j==0 else .798
            cable(o,a+z,b+z,bas,.043,FERRURE,21)
            for i in range(-5,6):
                x=.926*i
                p=v+z+X*x-Y*(bas*(1.-(x/5.51)**2))
                col=PEINTURE[(abs(i*3)+j+k)%len(PEINTURE)]
                if j==0 and i%2==0:
                    t=p-Y*(.612+.112*sin(i))
                    d.poutre(p,t,.022,BRONZE,LAITON)
                    lanterne(o,t,X,1.378,FEU[abs(i+k)%4])
                elif j!=0:
                    q=p-Y*(.646+.207*sin(i*1.17+j+k))
                    o.face([p-X*.369,q,p+X*.369],col,ÉTOFFE)
                    o.face([p+X*.37,q,p-X*.37],col,ÉTOFFE)
                    d.poutre(p-X*.37,q,.019,CHANT,BOIS)
                    d.poutre(p+X*.37,q,.019,CHANT,BOIS)
                    disque(d,p.lerp(q,.301),Z,.107,.041,CRAIE[k],ÉMAIL,7)
    saisir(g,n,o,d,c)


FER_BLEUTE="333c45"


def poste(g,k):
    n="Arret%d"%k
    o,d,c=morceau(g,n)
    ton=PEINTURE[k]
    if k<3:
        # Barrière de décharge, tas de minerai et deux bras de signal.
        for s in (-1,1):
            p=X*s*1.838
            h=1.193 if s==1 else 2.71
            axe_bois(o,d,p-Y*.233,X,h,.214,SOUTIEN[k])
            bloc(o,c,p+Y*.212,(.523,.772,.49),SABLE[4],BLOC)
            c.bloc(p+Y*h*.5,(.247,h,.261),PIERRE)
            if s==1: continue
            t=p+Y*2.256
            o.poutre(t-X*.157,t+X*.861,.106,FER_NOIR,FER)
            o.poutre(t-Y*.513,t+X*.672,.07,ACIER,FER)
            lanterne(o,t+X*.734-Y*.353,X,1.091,FEU[k])
            o.bloc(t-Y*.77-Z*.137,(.734,.578,.087),ton,BOIS)
            rosace(d,t-Y*.77-Z*.187,-X,Y,.249,CHANT,ÉMAIL,6)
        o.bloc(Y*.641,(3.661,.293,.123),SOUTIEN[k],BOIS)
        for i in range(3):
            p=X*((i-1)*1.157)+Y*.655-Z*.074
            d.bloc(p,(.667,.171,.035),ton,BOIS)
            for s in (-1,1): clou(d,p+X*.24*s-Z*.024,-Z,.039)
        c.bloc(Y*.442,(3.611,.943,.184),PIERRE)
        if k==2:
            for i in range(3):
                p=X*(i-1)*.924-Z*.56
                caisse(o,p,(.771,.712,.731),X,i==2,SOUTIEN[i])
                c.bloc(p+Y*.363,(.789,.736,.742),PIERRE)
            baril(d,-Z*.54+Y*.711,.623,.262,10)
        elif k==1:
            for j in range(4):
                t=-Z*(.326+.254*(j%2))+Y*(.113+.228*(j//2))
                disque(o,t,X,.129,2.412,FER_BRUNI,FER,10)
                for s in (-1,1):
                    disque(d,t+X*1.163*s,X,.147,.079,CHANT,LAITON,10)
                    disque(d,t+X*1.212*s,X,.093,.027,FERRURE,FER,10)
            c.bloc(-Z*.438+Y*.196,(2.432,.524,.614),PIERRE)
        else:
            charbon(o,d,-Z*.542+Y*.037,X,2.712,.467,Random(613),n=19,e=.231)
    else:
        # Butoirs courts sur les descentes et attaches destinées aux chariots.
        bloc(o,c,Y*.016,(.936,.772,.921),SABLE[2],BLOC)
        disque(o,Y*.696,Y,.172,.828,FER_BLEUTE,FER,10)
        for y in (.402,.71,1.084): disque(o,Y*y,Y,.234,.104,BRONZE,LAITON,10)
        anneau(d,Y*.72+Z*.233,X,Y,.176,.039,BRONZE,LAITON,14)
        disque(d,Y*.838+Z*.182,Z,.084,.173,ACIER,FER,9)
        c.bloc(Y*.639,(.43,.918,.427),PIERRE)
    saisir(g,n,o,d,c)


def voie(g):
    # Tronçon centré sur l'origine. Un axe commun pour le coussinet, le fer
    # et les petits enjoliveurs. Courbure inférieure à 1 cm aux raccords.
    o=motif(g,PIEDS,"Rail")
    for j in (-1,1):
        p=Z*j*.684
        o.bloc(p+Y*.003,(2.611,.037,.199),FER_BRUNI,FER)
        o.bloc(p+Y*.023,(2.617,.024,.094),"95857b",FER)
    for i in range(4):
        x=(i-1.5)*.65
        o.bloc(X*x-Y*.021,(.161,.067,1.869),SOUTIEN[(i+2)%4],BOIS)
        for j in (-1,1):
            p=X*x+Z*j*.561+Y*.017
            o.bloc(p,(.086,.034,.084),BRONZE,LAITON)
    g.ajouter(PIEDS,o)
    for k in range(4):
        n="Charroi%d"%k
        o,d,c=morceau(g,n)
        p=-Y*.101
        berline(o,d,c,p,X,Random(k+311),PEINTURE[k],k==0 or k==3)
        if k==2:
            for i in range(3):
                t=p+X*(i-1)*.719+Y*1.143
                baril(o,t,.883,.317,10,i==1,SOUTIEN[i])
        saisir(g,n,o,d,c)


def touffe(g,k):
    r=Random(519823+k)
    n="CanopPave%d"%k
    f=motif(g,TOUFFES,n)
    o=motif(g,PIEDS,"Poudres%d"%k)
    vrac=("465032","686932","7f8837","829439","9ca834") if k<3 else ("ad762b","74852d","bbc950","818239","b79441")
    for j in range(7):
        x,z=r.uniform(-.761,.761),r.uniform(-.139,.139)
        t=X*x+Z*z-Y*.052
        e=r.uniform(.216,.468)*(1. if k%2 else .751)
        for i in range(4):
            u=radial(r.uniform(0.,tau))
            v=u.cross(Y)
            u1=(Y-u*r.uniform(.13,.92)).normalized()
            a=(u+Y*r.uniform(.243,.582)).normalized()
            feuillage(f,t+Y*e*.44+u*e*.27,a,v,u1,e,r.choice(vrac),4+i%2,.108)
        if j%2==1 or k==0: continue
        if k==1 or k==3:
            u=radial(r.uniform(.0,tau))
            for i in range(4):
                t0=t+u*(i-2)*.12
                b=t0+Y*e*1.07+radial(i*2.39)*.113
                o.fut(t0,b,.012,.007,r.choice(vrac),BOIS,4)
                o.boule(b,(.047,.042,.049),r.choice(("f0ac41","ed8047","f7e899","e76b4c")),BLOC,5,3)
    for j in range(12):
        t=X*r.uniform(-1.093,1.093)+Z*r.uniform(-.331,.331)
        w=r.uniform(.026,.128)
        o.boule(t-Y*.007,(w,w*.67,w*.971),r.choice(SABLE+MINERAI),ROC,5,2,.216)
    g.ajouter(TOUFFES,f)
    g.ajouter(PIEDS,o)


def talus(g,k):
    n="CanopGres%d"%k
    f=motif(g,TOUFFES,n)
    o=motif(g,PIEDS,"Ecailles%d"%k)
    r=Random(550922+k)
    # Touffe allongée dans le sens de la ligne de niveau. Les pousses aval
    # sont ancrées au-dessous de la pierre, même en pente.
    for i in range(13):
        b=r.uniform(-.168,.168)
        x=r.uniform(-1.716,1.716)
        p=X*x+Z*b-Y*(.127+b*.286)
        u=radial(r.uniform(.0,tau))
        e=r.uniform(.333,.637)
        ton=r.choice(("6d762f","76872d","a1aa38","b49a47","5f752e"))
        for j in range(3):
            u=radial((i+j*.34)*2.39996)
            a=(u+Y*r.uniform(.407,.798)).normalized()
            v=(Y-u*r.uniform(.341,.891)).normalized()
            feuillage(f,p+Y*.151,a,u.cross(Y),v,e,ton,(4,4,5)[j],.178)
    for i in range(7):
        x=r.uniform(-1.417,1.417)
        w=r.uniform(.143,.283)
        p=X*x+Z*.137-Y*(.106+.119*sin(i*.713))
        o.boule(p,(1.874*w,.937*w,.983*w),r.choice(SABLE+MINERAI[:2]),ROC,7,3,.306)
    g.ajouter(TOUFFES,f)
    g.ajouter(PIEDS,o)


def segment(t,pas):
    e=.0
    for (x,z),(l,b) in zip(t,t[1:]):
        w=hypot(l-x,b-z)
        if w<.0001: continue
        u=point((b-z)/w,.0,(x-l)/w)
        while e<w:
            yield point(x+(l-x)*e/w,.0,z+(b-z)*e/w),u
            e+=pas
        e-=w


def couloirs(plan):
    rues=axes(plan)
    j=rues[8].index([0,0])
    rues.append(rues[8][j:])
    rues[8]=rues[8][j::-1]
    rues[9]=rues[9][::-1]
    return rues


def disponible(s,exclure):
    sortie=Sol()
    for cle,items in s.cases.items():
        sortie.cases[cle].extend(q for q in items if not exclure(q))
    return sortie


def portail(g,relief,s,ecran,centre,u,k):
    a=atan2(u.z,u.x)
    for w in (5.497,4.783,6.853,8.084,9.047):
        # Tenir les pieds écartés même dans les rues qui se superposent.
        for dx in (.0,1.073,-1.073,2.1,-2.1):
            t=centre+u*dx
            if not ecran.disponible(Emprise(t.x,t.z,w*2.37,2.349,a),.11): continue
            pieds=[t-u*w,t+u*w]
            reserves=[Emprise(p.x,p.z,.225*w,2.411,a,"anse") for p in pieds]
            if any(not s.disponible(q,.155) for q in reserves): continue
            cotes=[relief.hauteur(round(p.x,5),round(p.z,5)) for p in pieds]
            y=min(cotes)
            if max(cotes)-y>.459: continue
            if abs(relief.hauteur(t.x,t.z)-y)>.58: continue
            for q in reserves: s.reserver(q)
            ecran.reserver(Emprise(t.x,t.z,w*2.492,4.716,a,"portique"))
            v=.981+.071*sin(t.x*.437)
            poser(g,"Portique%d"%k,t+Y*y,a,(w/5.51,v,1.))
            if k%2:
                g.eclairer(t+Y*(4.537*v+y),FEU[k],7.381,1.076)
            else:
                g.eclairer(t+Y*(5.193*v+y)+u*w*.608,FEU[k],7.629,1.31)
            return True
    return False


def ferrer(g,relief,s,r):
    voies=disponible(s,lambda q:q.usage=="rue" and abs(q.b-3.086)<.001)
    total=0
    for i,rayon in enumerate((89.141,182.862)):
        n=ceil(tau*rayon/2.597)
        l=rayon*sin(pi/n)*2.
        a=rayon*cos(pi/n)
        y=relief.hauteur(rayon,.0)
        for j in range(n):
            t=tau*j/n
            p=radial(t)*a
            z=relief.hauteur(round(p.x,5),round(p.z,5))
            assert abs(z-y)<.008,(i,j,y,z)
            for dx in (-l*.5,.0,l*.5):
                for dz in (-.927,.927):
                    coin=p+radial(t+pi*.5)*dx+radial(t)*dz
                    assert abs(relief.hauteur(round(coin.x,5),round(coin.z,5))-y)<.008
            g.pose(PIEDS,"Rail",p+Y*z,t+pi*.5,(l/2.6,1.,1.),159)
        for j in range(13+9*i):
            t=(j+r.uniform(.057,.723))*tau/(13+9*i)
            for m in (-1,0,1) if r.random()<.263 else (0,):
                angle=t+m*3.017/rayon
                q=radial(angle)*rayon+Y*y
                e=Emprise(q.x,q.z,3.027,2.151,angle+pi*.5,"wagon")
                if not voies.prendre(e,.087): continue
                s.reserver(e)
                poser(g,"Charroi%d"%r.randrange(4),q,angle+pi*.5,1.,239)
                total+=1
    return total


def autour(g,relief):
    r=Random(601734)
    s=semer(None,relief)
    rues=couloirs(relief.plan)
    ecran=disponible(s,lambda q:q.usage=="rue")
    n=0
    for i in [8,11,10,9,2,6,0,4,3,7,5,1]:
        limite=3 if i<8 else 4
        dernier=point(.0,.0,.0)
        nombre=0
        # Préférer les approches du bourg et garder la lecture des rampes.
        for p,u in reversed(list(segment(rues[i],4.61))):
            rayon=p.length
            if rayon<35. or rayon>283. or (p-dernier).length<53.: continue
            if i>=8 and nombre==0: k=(0,2,1,3)[i-8]
            else: k=r.choice([0,1,1,2,3])
            if not portail(g,relief,s,ecran,p,u,k): continue
            n+=1
            nombre+=1
            dernier=p
            if nombre>=limite: break
    wagons=ferrer(g,relief,s,r)
    arrets=0
    autres=0
    for i in [8,11,10,9,2,6,0,4,3,7,5,1]:
        for p,u in segment(rues[i],5.531):
            if p.length<32.846 or p.length>291.: continue
            for b in (-1,1):
                if r.random()<(.161 if i>=8 else .389): continue
                q=p+u*(4.092+(1.093 if i>=8 else .0)+r.uniform(-.255,1.336))*b
                q.y=relief.hauteur(q.x,q.z)
                a=atan2(u.z,u.x)-pi*.5*b
                k=r.choice((0,0,1,2,3,3,4,4,5,5))
                if k<3:
                    if not libre(s,relief,q,a,4.337,2.18,.21,.172,"arrêt"): continue
                    poser(g,"Arret%d"%k,q,a,1.,216)
                    arrets+=1
                elif k==3:
                    if not libre(s,relief,q,a,1.089,1.147,.291,.26,"attache"): continue
                    poser(g,"Arret%d"%k,q,a,1.,134)
                    autres+=1
                else:
                    e=r.uniform(.727,.994)
                    if not libre(s,relief,q,a,2.98*e,1.957*e,.124,.197,"jardin"): continue
                    loc=r.choice((0,1,2,5,6,7))
                    nom="Ruelle%d"%loc
                    g.pose(OSSATURE,nom,q,a,e,228)
                    g.pose(FINITIONS,nom+"Pres",q,a,e,97)
                    if loc<=2: g.eclairer(q+Y*e*3.351,CHAUDS[loc],6.462,1.178)
                    autres+=1
    print("Portiques",n,"berlines",wagons,"postes",arrets,"bornes",autres)
    # Pousses très basses. Dans les trous de la chaussée, passage libre sur
    # au moins quatre mètres. Contrôler le pied des deux bouts de la touffe.
    passage=Sol(11.)
    for i,t in enumerate(rues):
        passage.rue(t,5.917 if i in (8,11) else 4.197)
    for i,t in enumerate(relief.plan["annexes"][39:44]):
        passage.rue(t,5.716 if i in (1,3) else 4.347)
    for nom,t in relief.plan["detours"].items():
        if nom in ("cafe","veranda","bascule","tambour") or nom.startswith("halle"):
            passage.rue(t,2.273)
    taches=Sol(5.)
    herbes=0
    def herbe(p,a,taille):
        nonlocal herbes
        if max(abs(p.x),abs(p.z))<25.: return
        taille*=.843
        q=Emprise(p.x,p.z,1.625*taille,.596*taille,a)
        if not passage.disponible(q,.16) or not taches.disponible(q): return
        y=relief.hauteur(round(p.x,5),round(p.z,5))
        u=radial(a)*taille*.791
        v=radial(a+pi*.5)*taille*.235
        if any(abs(relief.hauteur(t.x,t.z)-y)>.067 for t in (p-u,p+u,p-v,p+v)): return
        taches.reserver(q)
        k=r.choice((0,1,2,2,3,4,4,5))
        h=p+Y*(y-.039)
        g.pose(TOUFFES,"CanopPave%d"%k,h,a,taille,85)
        g.pose(PIEDS,"Poudres%d"%k,h,a,taille,64)
        herbes+=1
    for j in range(6):
        base=46.+45.*j
        nb=round(tau*base/1.524)
        for k in range(nb):
            t=tau*(k+r.random())/nb
            for b in (-1,1):
                if .237*sin(t*53)+.344*cos(t*17)+r.random()<.427: continue
                rayon=base+b*r.uniform(3.128,5.352)
                if j==5 and sin(t)>.811 and abs(cos(t))<.171: continue
                herbe(radial(t)*rayon,t+pi*.5+r.uniform(-.52,.52),r.uniform(.611,1.504))
    for j,t in enumerate(rues):
        for p,u in segment(t,1.288):
            if p.length<33. or p.length>294.: continue
            for b in (-1,1):
                if r.random()<.39: continue
                q=p+u*b*(r.uniform(2.762,4.846)+(.739 if j>7 else .0))
                herbe(q,atan2(u.z,u.x)+pi*.5+r.uniform(-.394,.394),r.uniform(.561,1.541))
    bandes=0
    for i in range(5):
        for cote in (-6.218,-3.88,1.91,5.956):
            rayon=68.5+i*45.+cote
            n=ceil(tau*rayon/3.348)
            for j in range(n):
                t=tau*(j+r.uniform(-.34,.34))/n
                if r.random()+.194*cos(21.*t+i)-.173*sin(64.*t)<.268: continue
                p=radial(t)*(rayon+r.uniform(-.62,.62))
                a=t+pi*.5
                taille=r.uniform(.654,1.213)
                q=Emprise(p.x,p.z,3.717*taille,1.076*taille,a)
                if not passage.disponible(q,.402) or not taches.disponible(q): continue
                y=relief.hauteur(round(p.x,5),round(p.z,5))
                u=radial(a)*taille*1.738
                if any(abs(relief.hauteur(l.x,l.z)-y)>.149 for l in (p-u,p+u)): continue
                taches.reserver(q)
                k=r.randrange(3)
                h=p+Y*(y-.049)
                g.pose(TOUFFES,"CanopGres%d"%k,h,a,taille,96)
                g.pose(PIEDS,"Ecailles%d"%k,h,a,taille,88)
                bandes+=1
    print("Coussins",herbes,"talus",bandes)


def construire(racine,nom):
    g=Fabrique(nom,"karluin",racine)
    relief=lecture(racine)
    for k in range(4):
        enseigne(g,k)
        poste(g,k)
    for k in range(6): touffe(g,k)
    for k in range(3): talus(g,k)
    voie(g)
    autour(g,relief)
    g.finir(Y*3.561,17.,appuis=[RUES])
