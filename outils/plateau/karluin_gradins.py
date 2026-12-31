"""Les cinq ressauts de Mananarena.

Un franchissement est calé sur la direction locale de chaque sente. Deux
plans d'appui se tiennent au-dessus du profil du terrain. Les contreforts
laissent les autres chemins et les arrières de maisons utilisables.
"""
from karluin_corons import *
from karluin_parcelles import Emprise,Sol

CORPS="banquettes"
DETAIL="crampons"
CHAUX=("b69b83","c8a07f","a9806c","cca882","b4957b")
SOUTÈNEMENT=("8c5944","935238","744634","945f46","754d44","996c53")
BOIS_BRUN=("543832","6b3b31","633e2e","4c2b27")
PLANCHES=("aa6846","965537","93553a","ae7450","ad6942","c38854")
RAYONS=[68.5+i*45 for i in range(5)]


def lots(g,n):
    return motif(g,CORPS,n),motif(g,DETAIL,"Fer"+n),g.contact(CORPS,n)


def ajouter(g,n,o,d,c):
    g.ajouter(CORPS,o,c)
    g.ajouter(DETAIL,d)


def en_place(g,n,p,a,ech=(1.,1.,1.)):
    g.pose(CORPS,n,p,a,ech)
    g.pose(DETAIL,"Fer"+n,p,a,ech,128)


def vol(o,d,c,a,b,nb,l,r,i):
    # La palette passe de la pierre brute aux bordures en alliage de cuivre.
    n=l*.5
    dh=(b.y-a.y)/nb
    e=(b.z-a.z)/nb
    c.face([a-X*n,b-X*n,b+X*n,a+X*n],PIERRE)
    for k in range(nb):
        p=a.lerp(b,(k+.5)/nb)
        teinte=r.choice(CHAUX if i!=1 else PLANCHES)
        mat=GRÈS if i!=1 else BOIS
        o.bloc(p-Y*.578,(l,1.144+dh,e-.005),teinte,mat)
        d.bloc(p+Y*(.5*dh-.062)-Z*e*.5,(l,.108,.028),CHOIX[i],LAITON)
        if i!=1:
            for j in range(1,4):
                x=(j-2.-r.uniform(-.35,.35))*l/4.
                d.bloc(p+Y*(dh*.5-.009)+X*x,(.019,.032,e-.058),FERRURE,BLOC)
        for s in (-1,1):
            q=p+X*(n-.326)*s+Y*dh*.5
            d.bloc(q-Y*.006,(.192,.018,e-.025),CHOIX[i],LAITON)
            for k1 in (-1,1): clou(d,q+Z*e*.304*k1,Y,.031,FERRURE)
    for signe in (-1,1):
        m=X*(n-.109)*signe+Y*.036
        o.poutre(a+m,b+m,.267,BOIS_BRUN[i],BOIS,.232)
        o.poutre(a+m+Y*.129,b+m+Y*.129,.038,OR,LAITON,.24)
        if i!=1: rambarde(o,c,a+m+Y*.076,b+m+Y*.076,2.214,CHOIX[i],.971)
        else:
            c.face([a+m,b+m,b+m-Y*1.164,a+m-Y*1.164][::signe],PIERRE)


CHOIX=[CHANT,NICKEL,"d89b55"]


def escalier(g,i):
    n="Degres%d"%i
    o,d,c=lots(g,n)
    r=Random(519813+i*541)
    a=point(0.,.028,-9.6)
    b=point(0.,2.57,.0)
    h=point(0.,4.226,4.7)
    vol(o,d,c,a,b,15,6.8,r,i)
    vol(o,d,c,b,h,10,6.8,r,i)
    # La tangente supérieure du terrain n'est horizontale qu'à +8,5 m.
    # Le palier recouvre aussi la petite différence en biais sur les pistes.
    fin=point(0.,4.226,10.05)
    c.face([h-X*3.4,fin-X*3.4,fin+X*3.4,h+X*3.4],PIERRE)
    for j in range(10):
        q=h.lerp(fin,(j+.5)/10)
        o.bloc(q-Y*.423,(6.8,.844,.531),r.choice(CHAUX if i!=1 else PLANCHES),GRÈS if i!=1 else BOIS)
        for s in (-1,1):
            d.bloc(q+X*s*3.074,(.192,.02,.516),CHOIX[i],LAITON)
            clou(d,q+X*s*3.074+Y*.006,Y,.032,FERRURE)
    for s in (-1,1):
        x=X*s*3.331
        o.poutre(h+x,fin+x,.189,BOIS_BRUN[i],BOIS,.152)
        c.face([h+x,fin+x,fin+x-Y*1.164,h+x-Y*1.164][::s],PIERRE)
    for s in (-1,1):
        for j,t in enumerate((a,b,h)):
            p=t+X*s*3.301
            w=.55 if j==1 else .451
            ht=3.12 if j==1 else 1.316
            axe_bois(o,d,p-Y*1.193,X,ht+1.193,w,r.choice(BOIS_BRUN),False)
            c.bloc(p+Y*(.5*ht-.536),(w,ht+1.097,w),PIERRE,PLEIN)
            for h1 in (.157,1.04):
                frettage(d,p+Y*h1,X,w,.117,CHOIX[i])
            assise(o,p+Y*(ht-.054),(w+.187,.192,w+.187),CHOIX[i],LAITON)
            if j==1:
                lanterne(o,p+Y*(ht+.463),X,1.317,CHAUDS[i])
                q=p+Y*2.965
                o.poutre(q-X*.131*s,q-X*1.039*s,.133,FER_BRUNI,FER)
                flamme(d,q-X*.653*s-Y*.086,X,Z,.717,1.325,[SUREAU,PETROLE,MAUVE][i],OR,.241)
            else:
                couronne(d,p+Y*(ht+.102),.134,.151,NICKEL,LAITON,8)
    ajouter(g,n,o,d,c)


def etai(g,i):
    # Bief de dix mètres. L'arrière se fond dans l'ancienne pente, le toit
    # de terre est praticable si l'on vient des maisons du replat.
    n="Mur%02d"%i
    o,d,c=lots(g,n)
    r=Random(514754+365*i)
    l=10.
    h=4.177
    t=point(.0,h,-2.047)
    mat=PIERRE if i%2 else FUMEE
    b=point(.0,1.57,2.549)
    o.bloc(b,(l,5.,9.2),mat,GRÈS)
    c.bloc(b,(l,5.19,9.21),PIERRE,PLEIN)
    o.bloc(t+Z*4.631-Y*.121,(l,.242,9.36),melange(CHAUX[i%5],.737),GRÈS)
    for j in range(9):
        q=t-Y*(.221+j*.429)
        if i<2 or i==4:
            o.bloc(q-Z*.077,(l,.418,.207),r.choice(SOUTÈNEMENT),BOIS)
        else:
            for k in range(5):
                moellon(o,q-Z*.065+X*(k-2.)*2.,1.977,.408,.284,X,r.choice(CHAUX),.045,r.random())
    for k in range(4):
        q=t+X*((k-1.5)*2.48)
        axe_bois(o,d,q-Y*4.091-Z*.31,X,4.174,.34,r.choice(BOIS_BRUN),False)
        for y in (.222,1.251,2.431,3.456):
            frettage(d,q-Y*y-Z*.31,X,.342,.193,FER_BRUNI)
        q-=Z*.64
        o.poutre(q-Y*1.721-Z*.659,q-Y*.497,.297,PEAU,BOIS,.301)
        c.bloc(q-Z*.113-Y*1.959,(.32,3.675,.838),PIERRE,PLEIN)
        if i in (0,1,3):
            boite=q-Y*.053-Z*.091
            d.bloc(boite,(1.772,.383,.442),BOIS_BRUN[i],BOIS)
            for j in range(6):
                gerbe(d,boite+Y*.184+X*(j-2.5)*.283,r,r.uniform(.81,1.343),j%3!=0,HOUBLON,8)
        elif i==4:
            d.fut(q-Y*.086,q-Y*.512,.476,.306,OXYDE,FER,9)
            d.fut(q-Y*.168,q-Y*.478,.363,.27,FERRURE,FER,9)
        elif k in (0,3):
            ronce(d,q+Y*.126-Z*.023,X,-Z,1.942,r,.031,HOUBLON)
    if i!=5:
        rambarde(o,c,t+X*4.982+Z*.187,t-X*4.982+Z*.187,2.037,
                 (CHANT,MELÈZE,PETROLE,OXYDE,FER_BRUNI)[i],.965)
    bloc(o,c,t+Z*.015,(l,.314,.549),r.choice(BOIS_BRUN),BOIS)
    ajouter(g,n,o,d,c)


def croisement(liste,rayon):
    for (x,z),(u,v) in zip(liste,liste[1:]):
        if not min(hypot(x,z),hypot(u,v))<=rayon<max(hypot(x,z),hypot(u,v)): continue
        if hypot(x,z)>hypot(u,v): x,z,u,v=u,v,x,z
        dx,dz=u-x,v-z
        f=x*dx+z*dz
        a=dx*dx+dz*dz
        t=(-f+sqrt(f*f+a*(rayon*rayon-x*x-z*z)))/a
        return x+t*dx,z+t*dz,atan2(dz,dx)-pi*.5
    raise ValueError(f"Chemin sans passage vers {rayon} m")


def axes(plan):
    return [*plan["annexes"][31:39],
            *[[q for q in t if hypot(*q)<340.] for t in (plan["voies"][0],plan["voies"][3],plan["voies"][6])]]


def reserve(plan):
    s=Sol()
    for typ,x,z,w,e,a in plan["batiments"]:
        if hypot(x,z)>=310.: continue
        if typ=="arbre": w=e=3.63
        if typ=="boutique": w+=5.61; e+=9.586
        s.reserver(Emprise(x,z,w+.59,e+.49,a,typ))
    s.reserver(Emprise(-10.,281.,66.,24.,0.,"bascule"))
    return s


def placer(g,relief):
    r=Random(550211)
    plan=relief.plan
    s=reserve(plan)
    rues=axes(plan)
    # La route vers la forêt coupe la ville suivant deux directions.
    jonction=rues[8].index([0,0])
    rues.append(rues[8][jonction:])
    rues[8]=rues[8][:jonction+1]
    divers=Sol()
    for t in rues: divers.rue(t,4.87)
    comptes=[]
    for i,rayon in enumerate(RAYONS):
        y=9.+i*4.2
        franchi=0
        for j,t in enumerate(rues):
            x,z,a=croisement(t,rayon)
            q=point(x,y,z)
            m=q+radial(a+pi/2)*.22
            em=Emprise(m.x,m.z,7.63,19.96,a,"grès")
            if not s.disponible(em,.146): continue
            if j in (8,9,10,11):
                # Si les chemins se croisent, conserver le grand plan incliné.
                prio=Sol()
                for k,autre in enumerate(rues):
                    if k!=j: prio.rue(autre,5.644)
                if not prio.disponible(em,.352): continue
            else:
                prio=Sol()
                for autre in rues[8:]: prio.rue(autre,5.821)
                if not prio.disponible(em,.241): continue
            s.reserver(em)
            k=i%2 if j>=8 else (j+i)%3
            if g: en_place(g,"Degres%d"%k,q,a)
            franchi+=1
            if g: g.eclairer(q+radial(a)*3.243+Y*6.131,CHAUDS[k],7.812,1.44)
        # Trumeaux et baies libres alternent. Contrôle du nu extérieur,
        # les quatre derniers mètres de la banquette entrent dans le remblai.
        div=ceil(tau*rayon/10.7)
        nb=0
        for j in range(div):
            if j%6==4 and (i+j)%3!=0: continue
            a=tau*(j+.53)/div
            u=radial(a)
            q=u*(rayon-.248)+Y*y
            e=Emprise(q.x,q.z,9.816,4.842,a-pi*.5,"talus")
            if not divers.disponible(e,.375) or not s.prendre(e,.19): continue
            k=r.randrange(6)
            if g: en_place(g,"Mur%02d"%k,q,a-pi*.5,(.991,1.,1.))
            nb+=1
        comptes.append((franchi,nb))
    print("Escaliers et soutènements par gradin",comptes)
    return s


def construire(racine,nom):
    g=Fabrique(nom,"karluin",racine)
    relief=lecture(racine)
    for i in range(3): escalier(g,i)
    for i in range(6): etai(g,i)
    placer(g,relief)
    g.finir(ZERO,28.,appuis=[CORPS])
