"""Œil du sel, dans l'épaule occidentale de la grève.

Lumière de faille, druse ouverte et porche de visée. Tous les chemins
suivent le terrain existant, même à l'intérieur de la géode.
"""
# ruff: noqa: F403,F405
from stachion_talpha_roche import *
from stachion_talpha_campagne import immortelles


def cristal(lot,p,v,l,e,tons=NACRE):
    """Prisme de quartz bicolore, terminaison asymétrique et cœur limpide."""
    a=v.normalized()
    u=a.cross(Z if abs(a.z)<.884 else X).normalized()
    w=a.cross(u)
    angles=[(u*cos(j*tau/6.)+w*sin(j*tau/6.))*e for j in range(6)]
    t=p+a*l*.77
    fin=p+a*l+u*e*.224
    for j in range(6):
        b=angles[j]
        c=angles[(j+1)%6]
        lot.o.face([p+b,p+c,t+c*.814,t+b*.814],mat=ÉMAIL,
                   tons=[tons[0],tons[1],tons[1+j%2],tons[2]])
        lot.o.face([t+b*.814,t+c*.814,fin],mat=ÉMAIL,tons=[tons[1],tons[2],tons[-1]])
        if e>.121 and j%2==0:
            lot.d.poutre(p+b,t+b*.824,.013,tons[3],ÉMAIL)
            lot.d.poutre(t+b*.824,fin,.011,tons[3],ÉMAIL)
    if e>.118:
        lot.c.fut(p,t,e,.874*e,tons[1],PLEIN,6)
        lot.c.fut(t,fin,.874*e,.013,tons[1],PLEIN,6)


def germe(lot,p,a,e,tons=NACRE):
    r=lot.r
    for j in range(9):
        u=radial(j*2.399)
        b=p+u*e*r.uniform(.053,.468)
        v=a+u*(.029 if j==0 else r.uniform(.172,.826))
        cristal(lot,b,v,e*(1.788 if j==0 else r.uniform(.324,1.229)),e*r.uniform(.086,.219),tons)


def druse(lot,r):
    s=lot.r
    a=P(-449.63,7.994,-354.87)
    v=P(-.781,0.,.628).normalized()
    u=Y.cross(v)
    # Ellipses emboîtées autour de la cavité. Le pied passe dans le relief.
    lignes=[]
    for j,(t,l,h) in enumerate(((-7.74,9.6,10.5),(-6.411,8.52,10.416),(-4.068,9.71,12.882),
                                (.576,9.119,12.11),(4.13,7.09,9.842),(7.13,5.118,6.821),
                                (8.114,3.257,4.44),(8.793,1.296,1.754))):
        ligne=[]
        for i in range(25):
            ang=-.43+(pi+.86)*i/24.
            b=a+v*(t+s.uniform(-.292,.253))
            q=b+u*l*cos(ang)*s.uniform(.914,1.084)+Y*h*sin(ang)*s.uniform(.935,1.093)
            ligne.append(q)
            if j in (1,2,4,5,6) and 3<=i<=21:
                m=(b-q).normalized()
                cristal(lot,q-m*.236,m+u*s.uniform(-.457,.473),s.uniform(.839,2.351),
                        s.uniform(.19,.587),s.choice((NACRE,NACRE,("69475b","b36e83","e7a5a6","fff6d2"))))
                for k in range(4):
                    f=q+v*s.uniform(-.531,.321)
                    lot.d.boule(f,(.136,.174,.127),s.choice(("84c9c1","ddd0bf")),ÉMAIL,6,3)
        if lignes:
            prec=lignes[-1]
            for i in range(24):
                col=s.choice((BASALTE[0],BASALTE[1],"684e56")) if j%2 else s.choice(("608087","7d7589","8ca5a3"))
                lot.peau([prec[i],prec[i+1],ligne[i+1],ligne[i]],col)
        lignes.append(ligne)
    # Retombée extérieure depuis le premier bord de l'abri jusqu'au plateau.
    prec=lignes[0]
    for j,(t,l,h) in enumerate(((-6.41,12.178,14.903),(-1.217,13.811,16.733),
                                (6.73,12.342,12.344),(9.816,8.936,7.93),(11.941,5.127,1.14),
                                (12.016,4.921,-2.116))):
        ligne=[]
        for i in range(25):
            ang=-.43+(pi+.86)*i/24.
            b=a+v*(t+s.uniform(-.46,.63))
            q=b+u*l*cos(ang)*s.uniform(.931,1.073)+Y*h*sin(ang)*s.uniform(.943,1.053)
            ligne.append(q)
        for i in range(24):
            lot.peau([prec[i+1],prec[i],ligne[i],ligne[i+1]],s.choice(GREVES[1:]))
        prec=ligne
    q=a+v*8.478
    lot.o.boule(q,(3.19,3.426,3.19),BASALTE[1],ROC,12,8)
    lot.c.boule(q,(3.174,3.41,3.174),BASALTE[1],PLEIN,10,7)
    for sign in (-1,1):
        for j in range(6):
            t=a+u*sign*(5.383+sin(j*.837)*.77)+v*(j*2.712-11.987)
            q=pied(r,t.x,t.z)
            e=s.uniform(.714,1.545)
            germe(lot,q-Y*.128,Y,e)
            banc(lot,q-Y*.544,e,e*.866,1.096,v,BASALTE,n=7)
            if j%2:
                lot.g.eclairer(q+Y*1.617-u*sign*.617,("69e2d4","ffad67")[int(sign>0)],5.317,1.663,.035)
    q=a+v*4.565
    q=pied(r,q.x,q.z)
    for i in range(9):
        d=radial(tau*i/9.)
        cristal(lot,q+d*.621-Y*.433,d*.458+Y,s.uniform(2.417,3.282),.452)
    cristal(lot,q-Y*.201,Y+u*.098,4.735,.929,("42416c","6569bc","aeabec","ffe2ba"))
    lot.g.eclairer(q+Y*2.53-v*2.265,"87cbee",10.828,4.898,.066)
    # Un semis médian de petites inclusions chaudes dans la pierre.
    for i in range(128):
        q=a+u*s.uniform(-6.,6.)+v*s.uniform(-7.,6.)
        q=pied(r,q.x,q.z,-.016)
        e=s.uniform(.038,.107)
        lot.d.boule(q,(e,e*.515,e*.881),s.choice(("c88c72","9187ae","f2dcbc","5eb5b6")),ÉMAIL,5,3)


def oeil(lot,r):
    s=lot.r
    for x,z,dx,dz,l,h,e in ((-408.7,-384.96,.158,.987,5.279,10.228,4.248),
                           (-422.,-357.,.735,-.676,7.114,14.811,5.876)):
        u=P(dx,0.,dz).normalized()
        v=u.cross(Y)
        p=pied(r,x,z,2.9)
        portique(lot,p,u,l,h,e,GREVES,32)
        for sign in (-1,1):
            t=p+u*(l+e*.688)*sign
            piliers(lot,r,t.x,t.z,e*.721,e*1.717,h*.811,u,GREVES,n=12,veine=True)
            for k in (-1,1):
                q=t+v*e*k*1.389
                piliers(lot,r,q.x,q.z,e*.67,e*.78,h*s.uniform(.345,.552),u,ROSES,n=9)
                f=q-u*sign*e*.827+v*k*e*.547
                a=pied(r,f.x,f.z)
                germe(lot,a-Y*.113,Y,.914)
                immortelles(lot,a+u*.82,1.,("89a6a2","c2b680","77ac97"))
        for j in range(32):
            # Cristaux sous la voûte, hors du gabarit à pied.
            t=(j-15.5)/18.
            q=p+u*.673*l*t+Y*(h*(1.12-.43*t*t))+v*s.uniform(-.47,.47)*e
            cristal(lot,q,-Y+u*s.uniform(-.143,.166),s.uniform(1.967,3.576),
                    s.uniform(.191,.44),NACRE)
    for x,z,l,e,h in ((-432.,-389.,7.,6.,11.),(-444.,-382.,5.,8.,8.45),
                       (-394.,-371.,3.533,5.16,4.267),(-403.,-373.,4.923,4.728,8.628),
                       (-418.,-347.,2.686,2.831,2.419),(-427.,-338.,5.327,5.115,4.862),
                       (-389.,-353.,3.416,3.742,2.417)):
        piliers(lot,r,x,z,l,e,h,X,ROSES,veine=True)


def construire_oeil(g,r):
    lot=Lot(g,"sel","Oeil")
    oeil(lot,r)
    druse(lot,r)
    lot.finir()
