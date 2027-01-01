"""Le grand escalier, la loge du couchant et l'aula à l'éclipse."""
from karluin_courtine import *
from karluin_fonte import vitrail,cloche,AMBRE_VERRE
from karluin_verger import planter
from karluin_fete import garnir, BORDURES

COQUE="283049"
JUS="74374b"
ECLIPSE=("e5994f","cc7d3f","397582","3a586f","864650","deaf71")
VITRAIL=("952b41","3d535e","537a83","be532f","28596f","724568","b16c32")


def grand_escalier(g,o,d,c,r):
    def palier(a,b,u,v,k):
        for s in (-1,1):
            t=a+u*s*5.442
            y=t.y-COUR
            colonne(o,c,t-Y*y,1.043,y+2.142,CHAINE[k],False,14)
            couronne(o,t+Y*2.166,1.089,.279,BAZAN,GRÈS)
            brasier(g,o,c,t+Y*2.342,1.343,k%2)
            m=t-Y*y
            if k:
                for h in range(1,k+1):
                    q=m+Y*(h*6.66-2.147)
                    o.fut(q,q+Y*.341,1.201,1.178,MEULE,GRÈS,14)
                flamme(o,t+u*s*1.382+Y*.519,v*s,u*s,1.892,4.667,ECUS[k],OR_FANE,.183)
            for i in range(4):
                t=a.lerp(b,(i+.5)/4.)+u*s*4.771
                d.fut(t,t+Y*1.48,.064,.043,OR_FANE,LAITON,7)
                d.boule(t+Y*1.471,(.107,.153,.104),LUMIERE,LAMPE,8,6)
    escalier_pierre(o,d,c,GRANDE,PAVES,r,rives=(1,-1),bord=.474,ornement=palier)
    # Trois arches supportent les volées. Sur la plus basse, le plein
    # de la culée reprend le revers des marches qui rejoint la cour.
    for j,tr in enumerate(GRANDE):
        a,b=point(*tr.debut),point(*tr.fin)
        p=point(1228.,COUR,a.z)
        h=a.y-COUR
        if not j:
            for objet in (o,c):
                for s in (-1,1):
                    v=X*s*4.789
                    objet.face([a+v,b+v,b+v-Y*6.67],r.choice(LITS),BLOC)
                objet.bloc(p-Z*14.443+Y*3.051,(9.61,6.303,2.06),MORTIER,BLOC)
            continue
        if j==1:
            for t in (o,c):
                t.bloc(p-Z*6.491+Y*3.141,(9.225,6.412,14.116),BAZAN,BLOC)
        else:
            q=p-Z*6.713
            voute(o,c,q,Z,10.691,h-6.623,4.834,9.12,h-.48,BAZAN,17,.683)
            for s in (-1,1):
                t=q+Z*s*6.218
                bloc(o,c,t+Y*(h-.479)*.5,(9.132,h-.479,1.811),LITS[j],BLOC)
                for k in (-1,1):
                    u=t+X*k*4.695
                    colonne(o,None,u,.547,h-6.367,ETAIN,False,12)
                    lanterne_des_cours(g,o,d,u+Y*3.417+X*k*.512,-Z*k,j,1.177,k<0)
        for obj in (o,c):
            for s in (-1,1):
                v=X*4.544*s
                obj.face([a+v-Y*.329,b+v-Y*.329,b+v-Y*6.947],LITS[j],BLOC)
            # Un appui sous le repos ne remonte jamais au-dessus des marches.
            if j<3:
                obj.bloc(b-Z*1.092-Y*3.622,(9.111,6.624,2.188),MORTIER,BLOC)
        for s in (-1,1):
            q=b+X*s*4.652
            o.poutre(q-Y*.537,a+X*s*4.652-Y*.537,.543,MEULE,GRÈS,.461)
            for i in range(4):
                t=b.lerp(a,(i+.33)/4.)+X*s*4.572
                lierre(d,t-Y*.431,-Z*s,X*s,r,1.646+(3-i)*.852,1.981,PENTES,3)


def loggia(g,o,d,c,r):
    p=point(1228.,LOGE,3464.)
    tablier(o,d,c,p,X,35.6,22.,r)
    # Les piles intégrées, puis la coursive sous la loge. Le passage
    # transversal sous l'escalier reste accessible depuis la cour.
    for k in range(4):
        t=p+X*(k-1.5)*9.19
        a=t-Y*(LOGE-COUR)
        for s in (-1,1):
            q=a+Z*s*8.637
            colonne(o,c,q,1.689,20.791,LITS[k],False,14)
            bloc(o,c,q+Y*22.943,(3.936,5.721,3.947),MORTIER,BLOC)
            lanterne_des_cours(g,o,d,q-Z*s*1.466+Y*4.258,-X*s,k,1.371,k%2)
            b=t+Z*s*8.641
            colonne(o,c,b,.853,9.629,CHAINE[k],False,14,True)
            couronne(o,b+Y*9.683,1.219,.625,MORTIER,GRÈS)
            couronne(o,b+Y*10.127,1.31,.334,ETAIN,GRÈS)
            if k<3:
                voute(o,None,b+X*4.595,X,9.19,9.81,3.561,1.786,14.523,BAZAN,17,.484)
                q=t+X*4.595+Z*s*8.614+Y*7.327
                baladeuse(g,o,d,q,X,1.971,"ffc77a",6.13,12.499,3.137)
                if s<0 or k!=1:
                    merlons(o,None,b+X*4.589+Z*s*1.851,X,9.178,1.712,.813,r.choice(LITS),4,r=r,pertes=.127)
                    if s<0:
                        lierre(d,b+X*4.676-Z*2.124+Y*1.11,-X,-Z,r,4.551,8.314,brins=8)
        voute(o,c,a,Z,16.914,17.356,7.104,3.748,25.82,BAZAN,15,.479)
    for s in (-1,1):
        a=p+X*13.787*s
        voute(o,None,a,Z,17.297,9.748,3.669,1.961,14.522,BAZAN,n=17)
        t=p+X*s*17.572
        rambarde(o,c,t-Z*10.802,t+Z*10.802,1.69,BRONZE,1.164)
        q=p+X*s*10.483+Z*10.734
        rambarde(o,c,q-X*5.756,q+X*5.756,1.83,MEULE,1.261)
        t=p+X*s*14.694+Z*10.026
        planter(g,2 if s>0 else 0,t,.397,.658,4)
        lierre(d,t+Z*1.257+Y*.73,X,Z,r,6.681,4.677,brins=6)
        for i in range(5):
            q=p+Y*13.681+X*s*(5.613+i*2.104)+Z*9.761
            flamme(o,q,X,Z,1.894,3.617+.891*cos(i*1.276),ECUS[i%4],OR_FANE,.247)
    q=p-Z*10.679
    rambarde(o,c,q-X*17.516,q+X*17.516,1.7,FER_BRUNI,1.14)
    # Le toit à caissons garde une large baie ouverte au soleil de l'ouest.
    q=p+Y*14.413
    bloc(o,c,q,(30.061,.771,19.746),COQUE,BLOC)
    for k in (-1,0,1):
        t=q+X*k*9.19
        for y,w,ton in [(.459,4.733,LITS[4]),(.571,4.231,ETAIN),(.921,3.891,VERDIGRIS)]:
            couronne(o,t+Y*y,w,.412,ton,CUIVRE)
        coupole(o,t+Y*1.144,3.97,4.084,VERDIGRIS,16,5)
        for a,w in [(3.94,.127),(3.511,.071),(1.927,.143)]:
            anneau(o,t-Y*.453,X,Z,a,w,BRONZE,LAITON,28)
        chaine(d,t-Y*.48,t-Y*6.46,.142)
        cloche(o,d,t-Y*9.511,.871)
        g.eclairer(t-Y*10.107,AMBRE_VERRE,12.716,3.794)

    # Trois anneaux au sol reprennent le plan des cloches. Les bancs
    # laissent un itinéraire horizontal derrière les trois suspensions.
    for j in (-1,0,1):
        a=p+X*(9.19*j)+Y*.061
        for yin,w,m in [(0.,3.794,OR_FANE),(.003,3.519,VERDIGRIS),(.016,2.966,OR_FANE)]:
            anneau(o,a+Y*yin,X,Z,w,.043,m,LAITON,28)
        for i in range(12):
            t=radial(i*tau/12.)
            b=Y.cross(t)
            q=a+t*3.122
            d.face([q+t*.364,q+b*.31,q-t*1.562,q-b*.31],ECUS[(i+j)%4],ÉMAIL)
        disque(d,a,Y,.843,.041,BRONZE,LAITON,18)
        rosace(d,a+Y*.036,X,-Z,.638,VERDIGRIS,ÉMAIL,7,OR_FANE)
        t=p+X*(j*9.19)-Z*7.228
        garnir(g,t,X,8+j)
        for s in (-1,1):
            q=t+X*s*2.731
            garnir(g,q,X,12+int(s*j>0),1.12)
            q0=t+X*s*4.137
            chaine(d,q0+Y*12.677,q0+Y*3.423,.109)
            for k in (3.219,3.598,4.039):
                anneau(d,q0+Y*k,X,Y,.267,.041,OR_FANE,LAITON,15)
            d.boule(q0+Y*3.081,(.173,.327,.172),LUMIERE,LAMPE,8,6)
    for s in (-1,1):
        q=p+X*s*15.889
        garnir(g,q+Z*5.042,Z*s,3 if s>0 else 6,.886)
        garnir(g,q-Z*4.923,Z*s,2,1.193,True)
        for k in (-1,1):
            q0=p+X*s*4.6+Z*k*8.637
            lierre(d,q0+Y*9.717-X*s*.816,Z*s,-X*s,r,5.833,1.546,PENTES)
            lanterne_des_cours(g,o,d,q0+Y*3.033-X*s*.768,Z*s,2,1.376,False)


def eclipse(o,d,p,u,r,rayon):
    # Des secteurs de verre en écailles puis le disque en cuivre qui
    # mord sur le soleil. On doit pouvoir lire la conjonction depuis la cour.
    v=u.cross(Y)
    R=rayon
    disque(o,p,v,R*1.127,.582,BAZAN,GRÈS,40)
    p=p+v*.334
    def a(b,t):
        return p+(u*cos(t)+Y*sin(t))*R*b
    for i in range(24):
        t=tau*i/24.
        h=tau/24.
        c=ECLIPSE[i%len(ECLIPSE)]
        l=VITRAIL[(i//2+2)%len(VITRAIL)]
        w=a(.796,t+h*.5)
        for j,(A,B) in enumerate(((.412,.6),(.6,.81),(.81,.985))):
            points=[a(A,t),a(B,t),a(B,t+h),a(A,t+h)]
            o.face(points,c if j==0 else l if j==1 else ETAIN,ÉMAIL)
        o.face([a(.581,t+h*.5)+v*.059,a(.781,t)+v*.059,a(.912,t+h*.5)+v*.059,
                a(.781,t+h)+v*.059],AMBRE_VERRE if i%2 else SEL_BLEU,LAMPE)
        o.poutre(a(.319,t)+v*.117,a(1.038,t)+v*.117,.027*R,OR_FANE,LAITON)
        if i%2:
            q=w+v*.124
            d.boule(q,(.193,.197,.193),r.choice(VERRE),LAMPE,9,6)
            anneau(d,q,u,Y,.268,.044,OR,LAITON,10)
        else:
            q=a(1.078,t)+v*.018
            disque(o,q,v,R*.058,R*.132,ETAIN,GRÈS,8)
            rosace(d,q+v*R*.079,u,Y,.241,OR_FANE,LAITON,5)
    disque(o,p+v*.131,v,R*.431,.199,"ffac4f",LAMPE,32)
    disque(o,p+v*.28+u*R*.084+Y*R*.041,v,R*.339,.193,SUIE,FER,32)
    for k,ray,ep,col in [(0,1.116,.043,ETAIN),(1,1.012,.037,OR_FANE),
                         (2,.954,.016,BRONZE),(3,.478,.019,MORTIER),(4,.441,.037,OR_FANE)]:
        anneau(o,p+v*.178,u,Y,ray*R,ep*R,col,LAITON if k%3 else GRÈS,40)
    for k in range(14):
        s=-1 if k%2 else 1
        q=p+u*s*(R*1.154+k//2*.845)+Y*R*(.221+k//2*.061)
        o.poutre(q,q+u*s*.733+Y*.621,.863,ETAIN if k%3 else MEULE,GRÈS,.49)
        o.poutre(q-Y*.131,q-Y*(3.401-.399*(k//2))-u*s*.707,.477,OR_FANE,LAITON,.374)


def aula(g,o,d,c,r):
    p=point(1267.,COUR,3477.)
    arc(g,o,d,c,p,X,16.8,24.81,4.3,r,lampe=2,large=True)
    chassis(o,d,c,p+Y*24.81,X,25.016,16.414,4.227,r)
    dessus=p+Y*32.539
    for s in (-1,1):
        eclipse(o,d,dessus+Z*s*2.174,X*s,r,6.214)
        t=p+X*s*16.241
        chassis(o,d,c,t,X,7.738,41.224,4.354,r)
        ronde(g,o,d,c,t+Z*1.747,4.442,43.68 if s==1 else 39.928,r,6+s)
        w=p+X*s*18.935-Z*21.239
        chassis(o,d,c,w,Z,40.86,40.829,2.894,r)
        t=p+X*s*18.884-Z*41.
        ronde(g,o,d,c,t,7.489,41.924 if s<0 else 31.7,r,2+s,toit=s<0)
        if s<0:
            chassis(o,d,c,t-X*8.367,X,17.332,24.776,3.239,r,baies=True)
        for j in range(4):
            q=w+Z*(j-1.5)*9.062
            b=q-X*s*1.482
            for k in (0,1,2):
                vitrail(o,d,b+Y*(1.696+7.86*k),Z*s,r,j+k,True)
            f=b+Y*25.343
            baie(o,f,Z*s,3.621,10.64,MEULE,r.choice(VERRE),LAMPE,.238,12)
            for i in (-1,1):
                a=f-Z*i*2.891-X*s*.35+Y*7.998
                flamme(o,a,Z*s,-X*s,1.527,19.41-2*j,ECUS[(j+i)%4],AILE,.192)
            col=q+X*s*1.547
            for t in (2.861,12.722,24.617):
                baie(o,col+Y*t,-Z*s,2.43,7.913,ETAIN,r.choice(VERRE),LAMPE,.271,9)
            if j<3:
                b=q+Z*4.531-X*s*4.281
                colonne(o,c,b,.992,25.771,LITS[4-j],False,14,True)
                for k in (3.794,9.24,17.686,24.851):
                    couronne(o,b+Y*k,1.184,.294,OR_FANE,LAITON)
                lanterne_des_cours(g,o,d,b+Y*4.116-X*s*.941,Z*s,j,1.821,j==1)
                if j==1:
                    b=q+Z*4.531+X*s*2.
                    o.poutre(b,b+Y*34.8,.913,BAZAN,BLOC,1.374)
    for j in (-1,0,1):
        q=p-Z*(21.239+j*9.062)
        voute(o,None,q,X,29.3,25.76,11.154,1.364,40.567,BAZAN,24,1.126)
        q+=Y*24.76
        for s in (-1,1):
            t=q+X*s*9.116
            baladeuse(g,o,d,t-Y*(19.913-.739*j),X,2.198,SEL_BLEU if j==0 else AMBRE_VERRE,
                      28.711,13.438,4.163)
    t=p-Z*41.
    chassis(o,d,c,t,X,37.87,41.313,2.978,r)
    eclipse(o,d,t+Z*1.509+Y*19.156,X,r,8.079)
    g.eclairer(t+Z*5.601+Y*15.927,AMBRE_VERRE,21.64,7.111)
    for s in (-1,1):
        for j in (0,1):
            q=t+Z*1.62+X*s*(4.669+j*5.922)
            vitrail(o,d,q+Y*2.236,X,r,j,True)
            brasier(g,o,c,q+Z*2.41,1.797,j)
    # Trois poutres maîtresses portent la partie de toiture épargnée
    # par l'effondrement. L'oculus central laisse tomber le jour sur
    # l'anneau au centre de la grand-salle.
    p-=Z*20.5
    for s in (-1,1):
        q=p+Y*40.583
        for a,b,w,e in [(0.,16.024,40.13,10.131),(15.423,0.,9.48,22.017)]:
            bloc(o,c,q+X*a*s+Z*b*s,(w,1.683,e),SUIE,BLOC)
        q+=Z*s*18.749
        merlons(o,None,q+Y*.683,X,37.284,2.938,2.49,LITS[3],12,r=r,pertes=.164)
        q=p+X*s*10.689+Y*41.571
        merlons(o,None,q,Z,22.231,1.174,1.114,LITS[3],6,r=r,pertes=.221)
    tablier(o,d,c,p+Y*.021,X,34.861,38.472,r)
    q=p+Y*.062
    for j in range(18):
        t=tau*j/18.
        a=radial(t)
        b=radial(t+pi/18.)
        n=radial(t+tau/18.)
        o.face([q+a*5.017,q+b*9.623,q+n*5.017,q+b*3.144],ECLIPSE[j%6],ÉMAIL)
        d.poutre(q+a*5.074,q+b*9.624,.029,OR_FANE,LAITON,.066)
        d.poutre(q+n*5.074,q+b*9.624,.029,OR_FANE,LAITON,.066)
    for rayon in (3.126,3.43,9.672,10.06):
        anneau(o,q,X,Z,rayon,.048,OR_FANE,LAITON,48)
    o.fut(q-Y*.039,q,3.042,3.042,OR,LAITON,32)
    o.fut(q+X*.597,q+X*.597+Y*.012,2.327,2.327,SUIE,FER,32)


def construire(racine,nom):
    g=Fabrique(nom,"karluin",racine)
    r=Random(550641)
    cle="grand_degre"
    o,c=paire(g,cle,"MonteeDuGuet")
    d=g.lot(cle,"ProcheLoge")
    grand_escalier(g,o,d,c,r)
    loggia(g,o,d,c,r)
    g.ajouter(cle,o,d,c)
    cle="donjon"
    o,c=paire(g,cle,"Aula")
    d=g.lot(cle,"ProcheAula")
    aula(g,o,d,c,r)
    g.ajouter(cle,o,d,c)
    g.finir(point(1251.,68.,3466.),69.,appuis=["futaie","plantations",BORDURES])
