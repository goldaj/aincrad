"""Trois interprétations de la forêt soignée, des terres cuites aux pierres moussues."""
# ruff: noqa: F403,F405
from friben_rameaux_bois import *


def treille(l,a,u,k):
    o,d,r=l.o,l.d,l.r
    v=u.cross(Y)
    t=(JADE,BLEU,PRUNE)[k]
    for j in range(5):
        h=3.651+1.013*sin(j*pi*.25)
        b=a+u*(8.868+j*3.411)
        c=b+Y*h
        cintre(o,c,v,u,3.98,h*.877,.139,.198,t,FER,21)
        for s in (-1,1):
            p=b+v*4.05*s
            l.fut(p,h+.084,.136,GRÈGE)
            if j==4:continue
            t1=p+u*1.697
            t2=a+u*(8.868+(j+1)*3.411)+Y*(3.651+1.013*sin((j+1)*pi*.25))
            o.poutre(c+v*4.05*s,t2+v*4.05*s,.161,OR,LAITON)
            x=t1-v*.932*s
            l.bloc(x+Y*.453,(3.076,.908,1.746),TUF,BLOC,u)
            o.bloc(x+Y*.91,(2.88,.071,1.571),BRUN,TERRE,equerre(u))
            for z in range(5):
                p=x+Y*.932+u*(z-2)*.49
                h0=r.uniform(1.158,2.411)
                o.fut(p,p+Y*h0,.041,.016,LIERRE,TRONC,5)
                for i in range(8):
                    q=p+Y*h0*(i*.103+.054)
                    w=radial(i*2.399+j+k)
                    feuille(o,q,w*.508+Y*.329,w.cross(Y)*.226,r.choice(FEUILLES))
                teinte=("eba955","df739b","f2e7a9")[k]
                corolle(d,p+Y*h0,u,(Y+s*v*.613).normalized(),.309,teinte,nb=8,relief=True)
            if s==1:
                for i in range(10):
                    def pan(z,q):
                        w=pi*(q/10.)
                        p=(t2 if z else c)
                        return p+v*4.082*cos(w)+Y*(p.y-a.y)*.887*sin(w)
                    t0,t3,t4,t5=pan(0,i),pan(1,i),pan(1,i+1),pan(0,i+1)
                    o.poutre(t0,t3,.071,OR,LAITON)
                    if i%3==0:
                        o.poutre(t0,t4,.048,JADE,FER)
                        o.poutre(t3,t5,.048,JADE,FER)
                    else:
                        o.face([t0,t3,t4,t5],("76b1a2","75aaa7","b9d1c5")[(k+j)%3],VITRE)
                q=c.lerp(t2,.5)+Y*3.16
                o.poutre(q,q-Y*.991,.063,OR,LAITON)
                l.lampe(q-Y*1.331,v,1.261)
    q=a+u*22.531
    treillis(o,d,q,v,7.645,1.296,t,9)
    for s in (-1,1):poterie(l,q-u+v*2.478*s,1.27,t)


def serres(g):
    l=Lot(g,"rameaux_serres","PétalesDuLevant")
    o,d=l.o,l.d
    q=ici(27,36.,plan.JARDIN,0.)
    dalle(l,q,50.,50.,2.486,GRÈGE)
    t1,t2=[P(*p) for p in plan.jardin()]
    gradins(o,l.c,[t1,t2],4.182,teinte=TUF,socle=OCRE,bas=14.524,pente=.188)
    for s in (-1,1):
        a,b=q-X*25.+Z*s*25.,q+X*25.+Z*s*25.
        palissade(l,a,b)
        palissade(l,a,q-X*25.+Z*2.114*s)
        for w in (-1,1):
            for k in range(3):
                p=q+X*w*(11.2+k*3.61)+Z*s*(14.231-k*.137)
                l.bloc(p+Y*.412,(3.465,.824,2.914),OCRE,BLOC)
                pousse(g,5,p+Y*.907,k,1.227,164)
                touffe(d,p+Y*1.028,l.r,1.747,FLEURS[k])
            c=q+X*w*19.531+Z*s*19.516
            poterie(l,c,1.922,JADE)
    palissade(l,q+X*25.+Z*25.,q+X*25.-Z*25.)
    for k,u in enumerate((X,-Z,Z)):treille(l,q,u,k)
    for j in range(16):
        t=radial(j*tau/16)
        p=q+t*6.782
        chevron(d,p+Y*.018,t,t.cross(Y),.943,.311,JADE)
        if j%4:
            t0=q+t*8.15
            poterie(l,t0,1.212,JADE if j%2 else BLEU)
    for y,r,t in ((.215,4.7,NUIT),(.486,4.314,GRÈGE),(.653,4.102,LAGON)):
        disque(o,q+Y*y,Y,r,.311,t,BLOC if t!=LAGON else VITRE,44)
    anneau(o,q+Y*.747,X,Z,4.33,.217,GRÈGE,GRÈS,44)
    l.c.fut(q,q+Y*.847,4.691,4.428,TUF,PLEIN,23)
    l.fut(q,4.128,.515)
    for y,r in ((3.973,2.196),(5.279,1.316)):
        o.fut(q+Y*(y-.411),q+Y*y,r*.34,r,OCRE,GRÈS,17)
        disque(o,q+Y*y,Y,r,.168,CIEL,VITRE,17)
        anneau(d,q+Y*y,X,Z,r,.109,OR,LAITON,34)
        for k in range(11):
            a=radial(k*tau/11)
            p=q+Y*y+a*r
            b=p+a*(.651 if y>5. else 1.029)-Y*(1.243 if y>5. else 3.183)
            o.courbe([p,p+a*.324+Y*.169,p.lerp(b,.313)+a*.234+Y*.398,b],
                     [.057,.069,.056,.084],"9cdad6",VITRE,6)
            d.boule(b,(.183,.147,.179),NACRE,VITRE,7,4)
    o.fut(q+Y*3.84,q+Y*7.453,.314,.087,JADE,ÉMAIL,11)
    for k in range(10):
        u=radial(k*tau/10)
        feuille(o,q+Y*5.313,u*1.411+Y*2.417,u.cross(Y)*.516,OR,0.,LAITON)
    disque(o,q+Y*7.776,Y,.353,.734,LUNE,LAMPE,12)
    l.g.eclairer(q+Y*5.973,"ffcf91",11.861,1.831)
    l.ajouter()


def pierres(g,sol):
    l=Lot(g,"rameaux_rocs","TroisPierresDrapees")
    o,d,c=l.o,l.d,l.c
    for s in (-1,1):
        p=solnu(sol,29,-35.+s*4.,s*18.,-.367)
        aiguille(l,p,10.326,8.833+s*1.365,8.784,"786d64")
        for i in range(9):
            u=radial(i*tau/9)
            pousse(g,6,p+u*6.218+Y*(7.728+s*1.136),i*tau/9-pi*.5,1.474,256)
        for i in range(13):
            t=p+radial(i*tau/13)*(10.317+i%3)
            t.y=sol.hauteur(t.x,t.z)
            pousse(g,5,t,i,1.415,132)
    a=ici(29,-58.527,plan.DALLE,0.)
    for j in range(17):
        u=radial(j*tau/17)
        b=a+u*5.185
        # La troisième pierre s'étage au droit du palier et porte les deux limons.
        if abs(u.z)<.62 and u.x>0:continue
        p=b.copy()
        p.y=sol.hauteur(p.x,p.z)-.719
        o.fut(p,b-Y*.416,3.314,1.732,"81746b",ROC,8,nuance=.17)
        c.fut(p,b-Y*.426,3.126,1.689,BRUN,PLEIN,7)
        pousse(g,6,b+u*1.35-Y*.487,atan2(u.z,u.x)-pi*.5,1.473,224)
    o.fut(a-Y*15.25,a-Y*.146,6.527,5.062,"7d726c",ROC,16)
    c.fut(a-Y*15.25,a-Y*.32,6.291,4.798,"7d726c",PLEIN,10)
    dalle(l,a,9.054,11.548,.737,TUF)
    p=a-X*4.527
    palissade(l,p+Z*5.774,p-Z*5.774)
    for s in (-1,1):
        t=p+Z*s*5.774
        palissade(l,t,t+X*9.054)
        palissade(l,t+X*9.054,t+X*9.054-Z*4.193*s)
        poterie(l,a+Z*4.332*s,1.361,JADE)
    v=volée(l,plan.roc(),3.151,OCRE,LIERRE)
    for a,u,_ in v[1:-1]:
        for s in (-1,1):
            p=a+u*1.219*s
            t=P(p.x,sol.hauteur(p.x,p.z)-.841,p.z)
            o.fut(t,p-Y*.411,.345,.258,BRUN,TRONC,8)
            c.fut(t,p-Y*.441,.352,.264,BRUN,PLEIN,7)
            if s==1:o.poutre(p-Y*.62,p-u*2.524*s-Y*.614,.24,OCRE,BOIS)
            if (p-t).length>4.:
                o.fut(p+u*.329*s,p+u*.329*s+Y*1.229,.066,.059,BRUN,FER,6)
                l.lampe(p+u*.329*s+Y*1.471,X,1.214)
    l.ajouter()


def bosquet(g,sol):
    l=Lot(g,"rameaux_cercles","CultureDesSousBois")
    o,d,r=l.o,l.d,l.r
    def p(u,v,h=.0):return solnu(sol,11,8.+u,25.+v,h)
    # Trois plates-bandes de champignons. Un passage libre depuis la terre cuite.
    for j in range(84):
        t=radial(j*tau/84)
        v=t.cross(Y)
        a,b=j*tau/84,(j+1)*tau/84
        for e in (9.187,12.133):
            if 57<=j<=67:continue
            u,w=radial(a),radial(b)
            q=p(u.x*e,u.z*e)
            z=p(w.x*e,w.z*e)
            o.poutre(q,z,.261,OCRE,BLOC,.302)
        if 59<=j<=67 or j%28 in range(11,17):continue
        for e in (6.136,15.471):
            q=p(t.x*e,t.z*e)
            pousse(g,5,q,j,r.uniform(.748,1.176),154)
        if j%14==3:
            q=p(t.x*14.9,t.z*14.9)
            pousse(g,4,q,j,.855)
    for k in range(3):
        q=p(-2.828+2.641*k,.743+1.013*(k%2))
        t=q+Y*(1.343+.368*k)
        o.courbe([q-Y*.417,q+Y*.494,t],[.587,.459,.418],OCRE,TRONC,11)
        o.fut(t,t+Y*.362,1.711,1.419,BRUN,BOIS,21)
        c=t+Y*.356
        l.c.fut(q-Y*.414,c,.926,1.616,TUF,PLEIN,9)
        for j in range(18):
            u=radial(j*tau/18)
            disque(o,c+u*1.374,Y,.228,.186,OCRE,TERRE,7)
        pousse(g,5,c+Y*.062,k,1.432)
        for j in range(5):touffe(d,c+radial(j*2.399)*1.111,r,.832,FLEURS[k])
    for i in range(7):
        q=p(-3.568,-19.861+i*1.357)
        b=p(.321,-19.861+i*1.357)
        o.poutre(q-Y*.051,b-Y*.051,.347,TUF,BLOC,.151)
    for s in (-1,1):
        for j in range(6):
            q=p(s*4.477,-18.611+2.043*j)
            pousse(g,5,q,j,1.084,127)
        t=p(4.451*s,-12.876)
        l.fut(t-Y*.416,3.728,.317)
        l.lampe(t+Y*3.71,X,1.349)
    m=p(0.,-12.876,3.221)
    cintre(o,m,X,Z,4.259,2.897,.335,.476,OCRE,BLOC,24,claveaux=True)
    for i in range(17):
        a=pi*(i+.22)/17
        q=m+X*4.399*cos(a)+Y*3.102*sin(a)
        o.boule(q,(.447,.391,.62),r.choice(FEUILLES),MOUSSE,6,3)
        touffe(d,q+Y*.171,r,.928,FLEURS[i%3])
    for s in (-1,1):
        t=solnu(sol,11,18.*s,-8.671,-.261)
        aiguille(l,t,2.414,2.936,2.641,"82745b")
    l.ajouter()
