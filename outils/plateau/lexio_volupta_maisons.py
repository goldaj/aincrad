"""Crépis, persiennes et toits-terrasses de la ville balnéaire."""
# ruff: noqa: F403,F405
from lexio_volupta_ouvrage import *


def baie(lot,p,u,ton,l,vitre,volets):
    v=u.cross(Y)
    o,d=lot.o,lot.d
    q=p+v*.061
    pale(o,q,u,Y,l,1.739,vitre,LAMPE if vitre in FEUX else VITRE)
    cadre(o,q+v*.081,u,l+.188,1.905,ton,BOIS,.133,.154)
    o.bloc(q-Y*.985+v*.112,(l+.463,.16,.445),CREME,GRÈS,equerre(u))
    o.bloc(q+v*.076,(.078,1.739,.095),CHENE,BOIS,equerre(u))
    d.bloc(q+v*.082+Y*.312,(l,.073,.098),CHENE,BOIS,equerre(u))
    if volets:
        for s in (-1,1):
            t=q+u*s*(l*.5+.432)+v*.139
            o.bloc(t,(.521,1.739,.121),ton,BOIS,equerre(u))
            for j in range(6):
                d.bloc(t+v*.071+Y*(j-2.5)*.255,(.397,.062,.071),melange(ton,.717),BOIS,equerre(u))
    else:
        o.bloc(q+Y*1.037+v*.132,(l+.357,.124,.367),CREME,GRÈS,equerre(u))


def dalles(lot,p,u,l,col):
    v=u.cross(Y)
    lot.o.bloc(p,(l,.358,.098),col,ÉMAIL,equerre(u))
    n=round(l/.519)
    for i in range(n):
        q=p+u*l*((i+.5)/n-.5)+v*.058
        chevron(lot.d,q,u,Y,.174,.144,NACRE if i%2 else OR)


def maison(g,k):
    lot=Lot(g,MURS,"VolMaison"+str(k),True)
    o,d,r=lot.o,lot.d,lot.r
    n=DECLINS[k]
    col=TENTURES[k]
    h=4.265+3.377*(n-1)
    ton=(SEL,"f5ebd6","fef3da","edd5b3","ebe4ca","f1ddbd","ffe7c2","f6dfc3","f9d1ad")[k]
    lot.bloc(Y*((h-5.7)*.5),(19.,h+5.7,16.),ton)
    o.bloc(Y*(-2.426),(19.161,5.742,16.128),SABLE,GRÈS)
    for y,t,e,c in ((.45,.19,.298,col),(4.044,.224,.348,CREME),(h-.094,.368,.561,NACRE)):
        o.bloc(Y*y,(19.+e,t,16.+e),c,GRÈS)
    for j,u in enumerate((X,-Z,-X,Z)):
        v=u.cross(Y)
        w=19. if j%2==0 else 16.
        p=v*(8. if j%2==0 else 9.5)
        for t in (-1,1):
            q=p+u*t*(w*.5-.191)
            o.bloc(q+Y*((h-1.6)*.5),(.572,h+1.6,.392),CREME,GRÈS,equerre(u))
            for y in (.831,h-.417):
                o.bloc(q+Y*y,(.717,.214,.549),NACRE,GRÈS,equerre(u))
        if not j:
            dalles(lot,p+Y*3.721+v*.057,u,w-.772,col)
        m=5 if not j else 4 if not j%2 else 3
        for niveau in range(n):
            for i in range(m):
                x=(w-1.64)*((i+.5)/m-.5)
                if i==m//2 and not j and not niveau:
                    continue
                q=p+u*x+Y*(1.986 if not niveau else 5.779+3.377*(niveau-1))
                eclat=r.choice(FEUX) if r.random()<.19 else ("537a85" if niveau else "346273")
                baie(lot,q,u,col,1.449 if niveau else 1.814,eclat,niveau and (i+j+k+niveau)%3!=0)
                if niveau==1 and (not j and (i+k)%2==0 or j==k%3+1 and i==1):
                    q=q-Y*1.173+v*.554
                    o.bloc(q,(2.968,.192,1.185),TUF,GRÈS,equerre(u))
                    treillis(o,d,q+v*.542+Y*.078,u,2.911,.912,FERRE,5)
                    for s in (-1,1):
                        t=q+u*s*1.419
                        o.bloc(t+Y*.958,(.077,.074,1.12),FERRE,FER,equerre(u))
                        d.poutre(q+u*s*.916-v*.463-Y*.623,q+u*s*.916+v*.219,.141,TUF,GRÈS)
                    if i%2:
                        t=q+v*.604+Y*.572
                        o.bloc(t,(1.912,.281,.391),CORAIL,TERRE,equerre(u))
                        for m0 in range(-1,2):
                            touffe(d,t+Y*.129+u*m0*.497,r,.877,ROSE,6)
    p=Z*8.
    lot.bloc(p+Y*1.437+Z*.129,(2.323,2.874,.296),CHENE,BOIS)
    cadre(o,p+Y*1.443+Z*.237,X,2.447,3.051,col,BOIS,.192,.219)
    cintre(o,p+Y*2.761+Z*.234,X,Z,1.186,.602,.175,.391,NACRE,GRÈS,15,claveaux=True)
    for s in (-1,1):
        q=p+X*s*.518+Y*1.412+Z*.306
        d.bloc(q,(.917,2.364,.086),CHÂTAIGNE,BOIS)
        for y in (-.533,.611):
            cadre(d,q+Y*y+Z*.051,X,.802,.958,MIEL,BOIS,.073,.058)
        disque(d,q-X*s*.329+Z*.064,Z,.089,.092,OR,LAITON,10)
    p=p+Y*3.486
    banne(o,p,X,3.912,1.872,.425,col,9,True,SEL)
    for s in (-1,1):
        a=p+X*s*1.941
        o.poutre(a-Y*1.182,a+Z*1.766-Y*.388,.073,FERRE,FER)
        lot.lampe(a+Z*.362-Y*1.093,X,.721)
    couvert(lot,k,h,col,ton)
    lot.ajouter()


def couvert(lot,k,h,col,ton):
    o,d=lot.o,lot.d
    if k%3==1:
        for s in (-1,1):
            a=Y*(h+2.964)
            b=Y*h+Z*8.637*s
            o.face([a-X*10.,a+X*10.,b+X*10.,b-X*10.][::-s],CORAIL if k!=7 else PETROLE,TUILE)
            o.poutre(b-X*10.,b+X*10.,.336,CHENE)
            t=X*s*9.501
            o.face([t+Y*h-Z*8.,t+a,t+Y*h+Z*8.][::s],ton,CHAUX)
            for j in range(15):
                q=X*(j-7)*1.392
                d.poutre(a+q,b+q,.094,CHÂTAIGNE,TERRE)
        o.poutre(a-X*10.,a+X*10.,.421,BRAISE,TERRE)
    else:
        for s in (-1,1):
            o.bloc(Y*(h+.372)+Z*7.877*s,(19.,.82,.322),SEL,CHAUX)
            o.bloc(Y*(h+.372)+X*9.333*s,(.372,.82,15.913),SEL,CHAUX)
            o.bloc(Y*(h+.807)+Z*7.877*s,(19.221,.133,.481),col,ÉMAIL)
        t=P(-3.9 if k%2 else 3.9,h,-1.62)
        o.bloc(t+Y*1.165,(6.698,2.399,6.016),ton,CHAUX)
        o.bloc(t+Y*2.362,(7.022,.239,6.238),NACRE,GRÈS)
        if k%3==0:
            o.boule(t+Y*2.445,(2.928,2.483,2.928),col,ÉMAIL,16,8)
            o.fut(t+Y*4.793,t+Y*5.832,.171,.025,OR,LAITON,8)
        else:
            for j in (-1,0,1):
                o.bloc(t+Z*3.069+Y*1.35+X*j*1.482,(.639,.976,.164),col,BOIS)
        t=Y*h+Z*4.393
        for s in (-1,1):
            for t0 in (-1,1):
                q=t+X*s*4.308+Z*t0*1.842
                o.poutre(q,q+Y*2.731,.18,CHENE)
            o.poutre(t+Y*2.722-X*4.77+Z*s*1.842,t+Y*2.722+X*4.77+Z*s*1.842,.161,MIEL)
        for j in range(-6,7):
            q=t+X*j*.712+Y*2.851
            o.poutre(q-Z*2.186,q+Z*2.186,.176,MIEL)
            if j%3!=1:
                pale(o,q+Y*.1,X,-Z,.647,4.173,col if j%2 else NACRE,ÉTOFFE)


def figuier(g,k):
    lot=Lot(g,FLEURS,"VolFiguier"+str(k),True)
    o,d,r=lot.o,lot.d,lot.r
    f=g.lot(CANOP,"CanopVolFiguier"+str(k),modele=True)
    t=P(0.,-.796,0.)
    bout=P(.457,4.718,-.128)
    o.courbe([t,t+Y*1.656,t+Y*3.191-X*.244,bout],(.621,.424,.317,.196),CHENE,TRONC,9,lisser=True)
    lot.c.fut(t,bout,.564,.292,CHENE,PLEIN,8)
    for i in range(7):
        a=radial(2.399*i)
        p=P(0.,2.679+.283*i,0.)
        q=p+Y*r.uniform(1.81,2.633)+a*r.uniform(1.566,2.588)
        o.courbe([p,p+a*1.357+Y*.857,q],(.212,.183,.076),CHENE,TRONC,7,lisser=True)
        brassee(f,q,2.229,TERRASSES,r,.613,33)
        for j in (-1,1):
            v=Y.cross(a)
            b=q+v*1.32*j-Y*.569
            d.poutre(q-a*.46,b,.069,CHENE,TRONC)
            brassee(f,b,1.176,TERRASSES,r,.619,16)
            d.boule(b-Y*.232,(.136,.186,.145),OR if k else SAFRAN,FRUIT,7,5)
    lot.ajouter()
    g.ajouter(CANOP,f)


def arbre(g,p,k,e=1.,angle=0.):
    nom="VolFiguier"+str(k)
    poser(g,FLEURS,nom,p,angle,e,proche=91)
    g.pose(CANOP,"Canop"+nom,p,angle,e)


def sechoir(g,k):
    """Étals à auvents de toile et claies de céramique, à toucher du regard."""
    lot=Lot(g,OBJETS,"VolEtal"+str(k),True)
    o,d,r=lot.o,lot.d,lot.r
    ton=TENTURES[k]
    lot.bloc(Y*.127,(4.47,1.417,1.344),CHÂTAIGNE,BOIS)
    o.bloc(Y*.878,(4.712,.179,1.529),MIEL,BOIS)
    for s in (-1,1):
        p=X*s*2.036
        lot.bloc(p+Y*1.286-Z*.534,(.184,3.567,.166),CHENE,BOIS)
        o.poutre(p-Z*.641+Y*3.08,p+Z*1.495+Y*2.62,.104,CHENE)
    o.bloc(Y*3.022-Z*.571,(4.77,.164,.153),CHENE,BOIS)
    banne(o,Y*3.118-Z*.727,X,5.079,2.317,.465,ton,9,True,SEL)
    for i in range(-3,4):
        p=X*i*.532+Y*.981
        if k%2:
            pot(o,p,.249,.552-.041*(i%3),r.choice((INDIGO,LAGON,TUF)),True,8)
            if i%2:
                touffe(d,p+Y*.469,r,.75,ROSE,9)
        else:
            o.bloc(p+Y*.074,(.493,.19,1.09),TUF,BOIS)
            for m in (-1,1):
                for j in range(4):
                    q=p+Y*.221+Z*(j-1.5)*.243+X*m*.118
                    o.boule(q,(.119,.133,.102),(SAFRAN,CORAIL,"a7b83a")[i%3],FRUIT,6,3)
                    feuille(d,q+Y*.119,X*.104+Y*.07,Z*.068,TERRASSES[2],14.)
    for j in range(-3,4):
        chevron(d,Y*.487+Z*.679+X*j*.559,X,Y,.188,.161,ton)
    lot.ajouter()


def quartiers(g,sol):
    for k in range(len(DECLINS)):
        maison(g,k)
    for k in range(4):
        sechoir(g,k)
    for k in range(2):
        figuier(g,k)
    reserves=list(emprises(ROOT))
    for typ,i,x,z,a,k,y in parcelles(ROOT,sol):
        u=X*cos(a)+Z*sin(a)
        v=u.cross(Y)
        p=P(x,y,z)
        if typ=="arbre":
            arbre(g,p,i%2,1.134)
        elif typ=="kiosque":
            poser(g,OBJETS,"VolEtal1",p,a)
        else:
            poser(g,MURS,"VolMaison"+str(k),p,a,proche=128)
            if i%3!=1 and x<700.:
                t=p+v*11.827+u*(4.297 if i%2 else -4.297)
                t.y=sol.hauteur(t.x,t.z)
                if libre(reserves,t.x,t.z,3.327):
                    if i%5 and not (z>3760. and x>591.):
                        poser(g,OBJETS,"VolEtal"+str(i%4),t,a,proche=64)
                    else:
                        arbre(g,t,i%2,.867,a)
