"""Une allée pour voir les toits. Les passages sous les glycines restent latéraux."""
# ruff: noqa: F403,F405
from friben_mail_bosquets import *
import friben_mail_plan as plan


def bosquet(g,sol,x,z,ton,k):
    lot=Lot(g,f"mail_ombre_{k}",f"BerceauDesGlycines{k}")
    o,c,d,r=lot.o,lot.c,lot.d,lot.r
    h=max(sol.hauteur(x+a,z+b) for a in (-3.,3.) for b in (-11.,0.,11.))+2.58
    a=P(x,h,z)
    for i in range(-2,3):
        q=a+Z*5.468*i
        cintre(o,q,X,Z,2.833,2.452,.192,.209,ton,FER,18)
        cintre(o,q-Y*.216,X,Z,2.814,2.222,.087,.138,HELIOS,LAITON,18)
        for t in (-1,1):
            p=q+X*t*2.914
            e=h-sol.hauteur(p.x,p.z)+.394
            lot.fut(p-Y*e,e,.194,CREME)
            if i<2:
                p1=p+Z*5.468
                o.poutre(p,p1,.244,ton,FER)
                treillis(o,d,p-Y*(e-.657),Z,1.687,1.08,ton,4)
                for j in range(7):
                    v=p+Z*(j+.37)*.795
                    s=r.uniform(.381,.91)
                    o.boule(v+Y*.133,(.528,.361,.682),r.choice(FEUILLES[:3]),MOUSSE,7,3)
                    for b in range(4):
                        w=v+X*r.uniform(-.476,.416)+Z*r.uniform(-.358,.416)
                        d.fut(w+Y*.161,w-Y*s,.026,.008,LAQUE,TRONC,4)
                        for y in range(4):
                            f=w-Y*s*(y*.217+.052)
                            if b<3 and k%2==0:
                                d.boule(f,(.076-.009*y,.143,.078-.009*y),r.choice(("935b9b","d39bcc","d4c0dc")),PETALE,5,3)
                            else:
                                u=radial(j*1.451+y*2.399)
                                feuille(d,f,u*.198-Y*.331,u.cross(Y)*.104,r.choice(FEUILLES))
            if i in (-1,1):
                u=t*X
                f=p+u*.36
                v=P(f.x,sol.hauteur(f.x,f.z+2.214),f.z+2.214)
                greffer(g,PAIRE[1],v,t*pi/2)
        lot.lampe(q+Y*1.952,X,1.142)
        if i==2:continue
        for j in range(1,10):
            t=pi*j/10
            p=q+X*cos(t)*2.917+Y*sin(t)*2.486
            o.poutre(p,p+Z*5.468,.089,ton,FER)
            if j%2==0:
                p=p+Y*.126
                cable(d,p,p+Z*5.468,.677,.039,OR,9)
                for b in range(7):
                    u=radial(t+b*2.399)
                    v=p+Z*(b+.453)*.792
                    d.fut(v,v+u*.383,.039,.017,CHENE,TRONC,4)
                    toupet(d,v+u*.383,u,r,FEUILLES,False)
        if (i+k)%2==0:
            q=q+Y*2.57
            for s in (-1,1):
                t=q+Z*2.736+X*s*.477
                d.courbe([q,t+X*s*.443,q+Z*5.468],[.033,.056,.031],OR,LAITON,6)
    lot.ajouter()


BERCEAUX=((-14.71,309.,BLEU),(14.71,567.,LAQUE),(-14.71,872.,PRUNE),(14.71,1052.,VIF))


def allée(g,sol,carte):
    r=Random(882831)
    def p(x,z):return P(x,sol.hauteur(x,z)-.014,z)
    for x,l,a,b in plan.seuils(carte):
        n=ceil((b-a)/5.5)
        for i in range(n):
            z=a+(b-a)*(i+.5)/n
            greffer(g,CHARMES[(int(z/34)+int(x>0))%3],p(x,z),0.,(l/4,r.uniform(.954,1.057),(b-a)/(5*n)))
        for v in (a,b):
            t=v+(1 if v==b else -1)*.786
            greffer(g,PAIRE[2],p(x,t),r.random())
    for k,(x,z,t) in enumerate(BERCEAUX):bosquet(g,sol,x,z,t,k)
    corbeilles(g,sol)
    def réserve(x,z):
        return any(abs(x-a)<5.4 and abs(z-b)<14.4 for a,b,_ in BERCEAUX) or 752<z<781
    for s in (-1,1):
        for i,z in enumerate(plan.PAIRES):
            nom=PAIRE[0] if i in (0,2,4,7,10,12) else PAIRE[2]
            greffer(g,nom,p(8.066*s,z),0.,1.161 if i in (0,10,12) else 1.)
            if nom==PAIRE[0]:
                g.eclairer(p(8.066*s,z)+Y*3.48,"ffd789",8.2,1.183)
            if réserve(s*18.,z):continue
            u=p(19.2*s,z)
            greffer(g,PAIRE[1],u,s*pi/2)
            for k in (-1,1):greffer(g,PAIRE[2],p(u.x,z+k*1.956),k,.88)
        for i in range(60):
            z=233.+15.444*i
            x=s*(16.45 if i%5 in (0,4) else 21.64)
            if réserve(x,z) or min(abs(z-j) for j in plan.BAIES)<4.2:continue
            if min(abs(z-j) for j in plan.PAIRES)<4.22 and abs(x)>17.:continue
            k=0 if (z<467 or (z>900 and i%3)) else 1
            q=p(x,z)
            greffer(g,ARBRES[k],q,r.uniform(-pi,pi),r.uniform(.847,1.118))
            for j in range(4):
                t=q+radial(j*2.4)*r.uniform(1.426,2.21)
                greffer(g,RIVES[2],p(t.x,t.z),j*1.976,r.uniform(.861,1.164),163)
        for i in range(99):
            z=227.+9.387*i
            if 752<z<781 or min(abs(z-j) for j in plan.PAIRES)<2.842:continue
            x=s*(6.417 if i%8<5 else 7.116)
            if i%8 in (0,4):greffer(g,PAIRE[3],p(x,z),0.,.942,231)
            for k in range(r.randint(1,5)):
                t=p(x+s*r.uniform(.313,.939),z+k*r.uniform(.617,1.019))
                greffer(g,RIVES[2],t,k*2.394,r.uniform(.592,.947),139)


def chemins(g,sol):
    """Les joints et les bordures suivent le relief physique, y compris au pied du ponant."""
    for nom,(a,b,z) in plan.LIGNES.items():
        l=Lot(g,"mail_sentier_"+nom.lower(),"Clavettes"+nom)
        o,r=l.o,l.r
        large=nom=="Echancrure"
        teinte=(SABLE if large else CREME)
        n=ceil(abs(b-a)/.849)
        u=1 if b>a else -1
        def p(x,t,y=0.):return P(x,sol.hauteur(x,z+t)+y,z+t)
        for i in range(n):
            x=a+(b-a)*i/n
            x1=a+(b-a)*(i+1)/n
            # Petites dalles à quatre coins mesurés. Les bords disparaissent dans la terre.
            for j in range(-2,2):
                k,l0=(j*.786+.012,(j+1)*.786-.013)
                q=[p(x+u*.015,k,.023),p(x+u*.015,l0,.023),p(x1-u*.015,l0,.023),p(x1-u*.015,k,.023)]
                o.face(q if u>0 else list(reversed(q)),melange(teinte,r.uniform(.828,1.087)),BLOC)
            for s in (-1,1):
                w=s*1.689
                o.poutre(p(x,w,-.042),p(x1-u*.014,w,-.042),.189,TUF,GRÈS,.208)
                e=(x-a)*u
                if not large and (abs(abs(x)-28)<3.71 or abs(x)<10.3):continue
                if large and -3666<x<-3638:continue
                if i%17==4 and e>2.91 and abs(b-x)>4.:
                    greffer(g,PAIRE[3],p(x,s*2.449),r.random(),1.)
                if i%7 not in (0,1,6):continue
                t=s*r.uniform(2.122,3.682)
                greffer(g,RIVES[2],p(x,t,-.028),r.random()*pi,r.uniform(.632,1.208),141)
                if i%28==1 and abs(x)>39 and abs(b-x)>11.8 and not large:
                    greffer(g,ARBRES[i%3],p(x,s*7.75),i*.976,r.uniform(.827,1.069))
        l.ajouter()


def corbeilles(g,sol):
    """Le ruban de pierre blanche s'ouvre régulièrement vers les contre-allées."""
    for k in range(5):
        l=Lot(g,f"mail_corbeilles_{k}",f"RubanPrincier{k}")
        o,d,r=l.o,l.d,l.r
        def p(x,z,y=0.):return P(x,sol.hauteur(x,z)+y,z)
        for s in (-1,1):
            for i in range(10):
                a=224.87+18.837*(i+10*k)
                if 731.<a<784.:continue
                h=1.526
                n=9 if i%3 else 6
                for j in range(n):
                    z=a+h*j
                    x=s*5.648
                    o.poutre(p(x,z,-.064),p(x,z+h-.027,-.064),.461,
                            (CREME,TUF,CREME,NACRE)[(j+k)%4],BLOC,.216)
                    if j in (0,n-1):
                        f=p(x,z+h*.50,.049)
                        chevron(d,f,X,Z,.177,.539,VIF if k%2 else LAQUE)
                if i%4==0:continue
                # Sol préparé sous une bordure en croissant aux tons alternés.
                z=a+h*n*.5
                t=z+1.406
                if min(abs(t-z0) for z0 in plan.PAIRES)<4.387:continue
                for j in range(9):
                    u=(j-4)*.785
                    q=p(s*(8.641-u*u*.118),t+u,-.116)
                    greffer(g,CORBEILLES[(k+i)%4],q,(j%2)*pi+r.uniform(-.18,.18),r.uniform(.949,1.053),212)
        l.ajouter()
