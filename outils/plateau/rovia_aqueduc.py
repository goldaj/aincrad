"""Aqueduc des jauges. Conduite en pierre et colimaçon autour du fût est."""
from rovia_sylvain import *
from rovia_lieux import profil_aqueduc, spirale_eau
from gradins_blender import gradins, balustrade

COQUILLE="ebd8b8"
CHAUX_DORE="ccb992"
VEINE="baa078"
OCRE="a27a55"
BRIQUE="983d2f"
PEINT="317b77"
NOYER="693925"
PIEDS="8d8170"
EAUX="488880"
HAUT=30.372


def frise(o,p,u,v,w,h,r,nb):
    """Céramique à écailles entre deux filets de cuivre."""
    o.bloc(p,(w,h,.131),PEINT,ÉMAIL,(u,Y,v))
    for k in (-1,1):
        o.bloc(p+Y*k*h*.51+v*.056,(w,.055,.119),OR,LAITON,(u,Y,v))
    for j in range(nb):
        a=p+u*(w*((j+.5)/nb-.5))+v*.071
        x=u*(w*.481/nb)
        y=Y*h*.48
        o.face([a-x,a-y,a+x,a+y],r.choice(("91cec3","64ada4","fbe3ad")),ÉMAIL)
        o.face([a-x*.593+v*.006,a-y*.623+v*.006,a+x*.593+v*.006,
                a+y*.623+v*.006],VERT if j%3!=0 else VIGNE,ÉMAIL)


def joues(o,p,u,v,w,h,haut,ep,n,ton):
    """Deux tympans de hauteur variable au-dessus du cintre."""
    for k in range(n):
        def arc(j):
            a=pi*j/n
            b=p+u*(cos(a)*w)
            return b+Y*(sin(a)*h),b+Y*haut
        a,b=arc(k)
        f,e=arc(k+1)
        z=v*ep*.5
        o.face([a+z,b+z,e+z,f+z],ton,BLOC)
        o.face([a-z,f-z,e-z,b-z],ton,BLOC)


def portes(g,o,c,p,u,v,r,x,demi):
    # Le contact suit l'intrados entier. Le lit du fleuve continue sous le pont.
    f=p+u*x
    h=7.643
    r0=demi-1.42
    centre=f+Y*h
    cintre(o,centre,u,v,r0,12.28,1.412,5.86,COQUILLE,BLOC,n=37,claveaux=True,cle=.371)
    cintre(o,centre,u,v,demi-.174,13.512,.289,6.17,OCRE,BLOC,n=37)
    cintre(o,centre,u,v,r0-.117,12.173,.189,5.964,CHAUX_DORE,GRÈS,n=37)
    cintre(c,centre,u,v,r0,12.28,1.42,5.86,PIEDS,n=19)
    joues(o,centre,u,v,demi-.04,13.671,15.321,5.346,37,CHAUX_DORE)
    for s in (-1,1):
        z=v*s
        a=centre+Y*13.481+z*2.83
        o.bloc(a,(2.291,2.964,.45),COQUILLE,BLOC,(u,Y,v))
        o.bloc(a+Y*1.332,(2.653,.362,.76),VEINE,GRÈS,(u,Y,v))
        a+=z*.619
        disque(o,a,z,1.051,.34,OR,LAITON,27)
        disque(o,a+z*.177,z,.923,.092,PEINT,ÉMAIL,26)
        rosace(o,a+z*.256,u*s,Y,.691,IVOIRE,ÉMAIL,9,OR)
        for t in (-1,1):
            # Œil percé dans le tympan et cannelures latérales.
            b=centre+z*2.619+u*t*(demi-1.779)+Y*11.081
            for j,(rayon,ton) in enumerate(((1.616,VEINE),(1.428,COQUILLE),
                                             (1.185,BRUN),(.913,VERT))):
                disque(o,b+z*j*.067,z,rayon,.175,ton,GRÈS,24)
            rosace(o,b+z*.325,u*s,Y,.824,JAUNE,LAITON,7,BRIQUE)
            if x!=0 or t<0:
                for j in range(r.randint(1,4)):
                    d=b+Y*3.83+z*.468+u*(j-1)*1.689
                    ramee(g,d,angle(z),r,r.choice([0,5,6,7]),r.uniform(.59,1.26),
                          r.uniform(1.34,3.8),331)


def hautes_arcades(g,o,c,p,u,v,r,A,B):
    axes=(u,Y,v)
    w=B-A
    nb=round(w/6.812)
    pas=w/nb
    e=pas*.42
    a=p+u*.5*(A+B)
    for y,h,d,ton,mat in [(22.748,.771,5.732,PIERRE,BLOC),
                          (23.127,.318,6.18,COQUILLE,GRÈS),
                          (23.344,.136,6.024,OCRE,GRÈS),
                          (29.153,.689,5.561,VEINE,BLOC),
                          (29.512,.271,6.042,COQUILLE,GRÈS)]:
        o.bloc(a+Y*y,(w,h,d),ton,mat,axes)
    for y in (22.773,29.28):
        c.bloc(a+Y*y,(w,.67,5.541),PIEDS,PLEIN,axes)
    for j in range(nb+1):
        b=p+u*(A+pas*j)
        for lot in o,c:
            lot.bloc(b+Y*24.654,(pas-e*2,2.593,4.876),VEINE,BLOC,axes)
        for y,h,d,ton in [(23.654,.622,5.479,CHAUX_DORE),(25.861,.361,5.263,COQUILLE)]:
            o.bloc(b+Y*y,(pas-e*2+.561,h,d),ton,GRÈS,axes)
        if j==nb:break
        b+=u*pas*.5+Y*25.951
        cintre(o,b,u,v,e,2.278,.499,5.213,COQUILLE,BLOC,n=15,claveaux=True,cle=.056)
        joues(o,b,u,v,pas*.5,2.672,3.188,4.876,15,VEINE)


def trumeau(g,o,c,p,u,v,x,base,w,r):
    a=p+u*x
    axes=equerre(u)
    # Le socle large et sa ligne d'eau rejoignent le vrai fond.
    h=22.698
    for lot in o,c:
        lot.bloc(a+Y*.5*(base+h),(w,h-base,6.471),VEINE,BLOC,axes)
    for y,d,t,l,col in ((1.,.876,7.88,.716,PIEDS),(3.41,.379,7.09,.447,VEINE),
                        (7.2,.624,7.763,1.56,COQUILLE),(7.562,.312,7.662,.841,OCRE),
                        (22.521,.899,7.511,.811,VEINE)):
        o.bloc(a+Y*y,(w+l,d,t),col,GRÈS,axes)
    for s in (-1,1):
        b=a+v*s*3.143
        f=v*s
        r0=min(w*.378,3.728)
        for lot in (c,o):
            lot.fut(b-Y*3.922,b+Y*22.832,r0,r0*.671,CHAUX_DORE,BLOC,16)
        for y,h,k in ((1.24,1.161,1.152),(1.894,.164,1.096),(6.973,.636,1.061),
                      (7.422,.313,1.114),(19.452,.232,.781),(21.881,.447,.772),(22.448,.691,.822)):
            disque(o,b+Y*y,Y,r0*k,h,COQUILLE if y>4 else PIEDS,GRÈS,18)
        for j in range(-2,3):
            ax=f*cos(j*.529)+u*sin(j*.529)
            o.fut(b+ax*r0*.864+Y*7.486,b+ax*r0*.679+Y*21.84,.262,.173,COQUILLE,GRÈS,9)
        if x!=-18.:
            dome(o,b+Y*22.741,r0*.961,5.61,r,12)
            continue
        # Le déversoir de la tour des jauges déborde au nord.
        if s<0:
            bouche=b+f*3.851+Y*20.511
            o.bloc(bouche,(4.718,2.641,3.267),COQUILLE,BLOC,axes)
            o.bloc(bouche-Y*1.159,(5.328,.612,3.815),OCRE,GRÈS,axes)
            disque(o,bouche+f*1.616,f,1.531,.381,PEINT,ÉMAIL,19)
            disque(o,bouche+f*1.841,f,1.228,.294,BRUN,GRÈS,19)
            rideau(g,bouche+f*2.032-Y*19.514,angle(f),19.535,2.115,3.827,r)
            for k in (-1,1):
                q=bouche+f*1.616+u*k*2.213
                ramee(g,q+Y*1.316,angle(f),r,5,1.194,2.212,340)
                lanterne(o,q-Y*1.468,u,.94)
        else:
            for j in range(13):
                q=b+f*(2.918-.046*j)+Y*(j*1.388+2.106)
                o.bloc(q,(2.572 if j%5==0 else .956,.136,.711),OR,LAITON,axes)
    if x==-18.:
        c.fut(a+Y*21.531,a+Y*29.964,4.291,3.782,PIEDS,PLEIN,16)
        o.fut(a+Y*22.731,a+Y*29.973,4.357,3.781,VEINE,BLOC,20)
        for j in range(13):
            m=j*tau/13.
            q=radial(m)
            disque(o,a+Y*26.427+q*4.084,q,1.029,.412,COQUILLE,GRÈS,12)
            disque(o,a+Y*26.427+q*4.341,q,.794,.211,BRUN,GRÈS,12)
        disque(o,a+Y*29.494,Y,4.817,.772,COQUILLE,GRÈS,26)


def vigie(g,o,c,p,u,v,q,r):
    a=p+u*18.
    disque(c,a+Y*15.61,Y,2.536,39.532,PIEDS,PLEIN,23)
    o.fut(a-Y*4.183,a+Y*34.77,2.526,2.387,VEINE,BLOC,24)
    for k in range(18):
        t=a+radial(k*pi/9)*2.389
        o.fut(t,t+Y*34.639,.232,.203,COQUILLE,GRÈS,8)
    for y in (1.551,8.921,17.316,25.947,30.177,31.316,33.118,34.429):
        disque(o,a+Y*y,Y,2.731,.231,OCRE if y<19. else OR,GRÈS,26)
    trajet=gradins(o,c,[point(*s) for s in spirale_eau(q)],2.55,teinte=PIERRE,
                    socle=VEINE,nez=COQUILLE,bas=None,hauteur=.156,bord=.136)
    for (b,n,t) in trajet[2::4]:
        o.poutre(b-n*1.912-Y*1.846,b+n*1.167-Y*.369,.212,OCRE,BOIS,.269)
        o.poutre(b-n*2.34-Y*.511,b+n*1.32-Y*.488,.146,BRUN,BOIS,.199)
        o.bloc(b-n*1.737-Y*1.896,(.694,.243,.631),OCRE,GRÈS,equerre(t))
    for j in range(len(trajet)-1):
        b,n,t=trajet[j]
        b1,n1,t1=trajet[j+1]
        for s in (-1,1):
            if s==1 and j<3:continue
            i=b+n*s*1.222
            k=b1+n1*s*1.222
            c.face([i-Y*.174,k-Y*.174,k+Y*1.093,i+Y*1.093],PIEDS)
            for h,rad,col in ((.172,.147,OCRE),(.362,.041,BRONZE),(.897,.04,BRONZE),
                              (1.046,.108,CHATAIGNE)):
                o.poutre(i+Y*h,k+Y*h,rad,col,BOIS if h>1. else LAITON,rad*1.256)
            if j%2==0 or j==3:
                o.fut(i-Y*.291,i+Y*1.109,.079,.064,VERT,CUIVRE,8)
                for y in (.231,.841,1.083):
                    disque(o,i+Y*y,Y,.096,.073,OR,LAITON,8)
                if j%8==0:lanterne(o,i+Y*1.59,t,.851)
            else:
                o.fut(i+Y*.206,i+Y*.971,.033,.059,BRONZE,LAITON,7)
                o.boule(i+Y*.641,(.082,.143,.082),PEINT,ÉMAIL,7,5)
    for j in range(16):
        deg=(j+.5)*pi/8
        ax=u*cos(deg)+v*sin(deg)
        bord=a+ax*6.124
        face=Y.cross(ax)
        # Laisser libres l'entrée sud de la plate-forme et le palier haut.
        rampe=5<=j<=6
        depart=11<=j<=12
        h=28.71 if rampe else 33.741
        bas=6.112 if depart else -3.974
        for lot in o,c:
            lot.fut(bord+Y*bas,bord+Y*h,.411,.283,CHAUX_DORE,BLOC,9)
        for y in (1.813,6.682,7.131,13.191,21.124,22.53,27.817,29.24,32.561,33.497):
            if bas<y<h:
                disque(o,bord+Y*y,Y,.553 if y in (1.813,7.131,22.53) else .481,.383,
                       COQUILLE if y<32. else BRONZE,GRÈS,12)
        if rampe:
            o.poutre(bord+Y*(h-.26),bord+Y*29.819-ax*.469,.493,VEINE,GRÈS)
            o.fut(bord+Y*31.726,bord+Y*34.26,.224,.342,BRONZE,LAITON,11)
        if j%2==0 and not rampe:
            drapeau(o,bord+ax*.566+Y*33.016,face,ax,1.497,4.27,VERT if j%4 else ROUGE,1)
            o.poutre(bord+Y*33.458,bord+ax*.69+Y*33.082,.12,BRONZE,LAITON)
        if j in (1,4,8,11,15):
            b=bord+ax*.472+Y*24.112
            tresse(o,b,face,r,5.97,1.73,True)
            lanterne(o,b-Y*3.732,face,1.973)
    for y,dia,h,col in ((33.663,6.67,.831,COQUILLE),(34.047,7.133,.312,BRONZE),
                        (34.439,6.982,.488,PEINT),(34.737,7.376,.267,OR)):
        disque(o,a+Y*y,Y,dia,h,col,GRÈS,32)
    dome(o,a+Y*34.754,7.602,10.031,r,24)
    c.fut(a+Y*33.548,a+Y*34.741,6.682,7.341,BRUN,PLEIN,24)
    c.fut(a+Y*34.774,a+Y*44.728,7.322,.112,BRUN,PLEIN,24)
    pennon(o,a+Y*44.758,u,v,3.664)


def cale(g,o,c,p,u,v,r):
    from rovia_pilotis import pieu
    from rovia_negoces import fardage
    f=p+u*18.+Y*1.146
    axes=equerre(u)
    # Une cale en pente douce au ras de la ligne de flottaison.
    a=f-v*17.449
    gradins(o,c,[a-v*1.784-Y*.199,a],4.517,teinte=PIERRE,nez=VEINE,pente=.17,bord=0.)
    for x,w,z0,z1 in ((0.,5.174,-17.449,-6.483),(-1.178,2.356,-6.483,-2.899),
                      (1.381,2.762,-6.483,-5.588)):
        b=f+u*x+v*(z0+z1)*.5
        c.bloc(b-Y*.18,(w,.36,z1-z0),PIEDS,PLEIN,axes)
        n=ceil((z1-z0)/.268)
        t=(z1-z0)/n
        for j in range(n):
            pos=b+v*(j-(n-1)*.5)*t
            o.bloc(pos-Y*.082,(w,.164,t-.006),r.choice(("a76842","b9764e","c68352","b17547")),
                   BOIS,axes)
            for k in (-1,1):
                disque(o,pos+u*k*(w*.5-.264)+Y*.002,Y,.023,.009,BRUN,FER,6)
        for k in (-1,1):
            o.bloc(b+u*k*(w*.5-.147)-Y*.228,(.187,.176,z1-z0),FONCE,BOIS,axes)
    for i in range(5):
        for k in (-1,1):
            b=f+v*(-17.261+2.598*i)+u*k*2.485
            pieu(o,b,1.032 if i in (0,4) else .471,.155,prof=4.41)
            if i==0:lanterne(o,b+Y*1.446,u,.776)
            if i==3:fardage(g,c,b-u*k*.761+v*.211,angle(u)+k*.619,1 if k==1 else 3,.774)
    g.pose("gondoles","Ardoise",f-u*3.832-v*13.861-Y*.147,angle(u)+pi*.061,1.)
    for k in (-1,1):
        cable(o,f-u*2.41-v*(12.124 if k==1 else 16.996),
              f-u*3.717-v*(13.861-k*1.611)+Y*.233,.298,.028)


def canal(g,o,c,eaux,p,u,v,r):
    # La conduite contourne le puits de l'escalier par l'amont.
    axe=p+u*18.-v*1.381+Y*HAUT
    def boucle(j):
        a=pi*(1.+j/26.)
        b=u*cos(a)+v*sin(a)
        return axe+b*7.936,b
    ligne=[(axe-u*111.,-v)]+[boucle(j) for j in range(27)]+[(axe+u*77.,-v)]
    for j,((a,t),(b,s)) in enumerate(zip(ligne,ligne[1:])):
        def section(h,borne,fin):
            return [a+t*borne+Y*h,b+s*borne+Y*h,b+s*fin+Y*h,a+t*fin+Y*h]
        eaux.face(section(.309,-1.548,1.548),ECRU,PLEIN)
        o.face(section(-.363,-1.677,1.677),"477067",BLOC)
        o.face(section(-.961,1.979,-1.979),VEINE,GRÈS)
        for k in (-1,1):
            bord=a+t*k*1.719
            bout=b+s*k*1.719
            c.face([bord-Y*.97,bout-Y*.97,bout+Y*.721,bord+Y*.721],PIEDS)
            o.poutre(bord-Y*.183,bout-Y*.183,1.671,PIERRE,BLOC,.498)
            o.poutre(bord+Y*.553,bout+Y*.553,.237,VEINE,GRÈS,.567)
            o.poutre(bord+Y*.716,bout+Y*.716,.149,COQUILLE,GRÈS,.629)
            o.poutre(bord+Y*.451,bout+Y*.451,.037,OR,LAITON,.624)
            if j%3==0 and 0<j<len(ligne)-2 and k==1:
                b0=a+t*1.96
                poterie(g,None,b0+Y*.791,angle(t),r,1.04,3)
                ramee(g,b0+t*.251+Y*.76,angle(t),r,4,.913,1.237,267)
    # Arcades à joints décalés et gradations des couleurs sur la conduite.
    for j,(A,B) in enumerate(((-82.,9.935),(26.,85.474))):
        for s in (-1,1):
            largeur=B-A
            milieu=p+u*(A+B)*.5-v*1.381+Y*HAUT+v*1.988*s
            frise(o,milieu+Y*.321,u*s,v*s,largeur,.199,r,ceil(largeur/.352))
            if s==-1:
                for k in range(ceil(largeur/2.486)):
                    if r.random()<.529:continue
                    a=p+u*(A+k*2.486)+Y*(HAUT+.719)-v*3.371
                    ramee(g,a,angle(-v),r,r.choice([5,6,6,7]),r.uniform(.814,1.482),r.uniform(1.47,2.911),305)


def garde(o,c,a,b,epais=False):
    t=(b-a).normalized()
    return balustrade(o,c,[(p,Y.cross(t),t) for p in (a,b)],0.,
                      pierre=CHAUX_DORE,metal=PEINT,main=COQUILLE,rythme=2.57 if epais else 3.654,
                      colonnes=epais)


def galerie(g,o,c,p,u,v,r):
    def h(x,z): return p+Y*HAUT+u*x+v*z
    # Le dernier tronçon surplombe la volée précédente de plus de six mètres.
    axes=equerre(u)
    for x0,x1,z0,z1 in ((-76.,11.451,-3.,5.679),(11.451,18.,2.938,5.483),
                        (-23.463,-12.531,5.679,10.842),(24.372,86.378,-2.841,4.478)):
        w,d=x1-x0,z1-z0
        q=h(.5*(x0+x1),.5*(z0+z1))
        pavage(o,c,q,w,d,VEINE,angle(u),.721)
        nb,ng=ceil(w/1.315),ceil(d/1.355)
        for j in range(nb):
            for k in range(ng):
                b=h(x0+w*(j+.5)/nb,z0+d*(k+.5)/ng)
                o.bloc(b,(w/nb-.013,.051,d/ng-.013),r.choice(CAILLOUX),BLOC,axes)
        for z in (z0+.086,z1-.086):
            o.bloc(h(.5*(x1+x0),z)-Y*.518,(w,.296,.612),COQUILLE,GRÈS,axes)
    for z,col,k in [(2.897,OR,.042),(2.939,PEINT,.06),(3.021,OR,.044),(5.329,BRIQUE,.081)]:
        o.bloc(h(-29.391,z)+Y*.026,(82.481,.017,k),col,ÉMAIL,axes)
    # Une assise, puis des consoles en éventail sous le belvédère.
    for x in (-22.328,-20.199,-18.,-15.801,-13.667):
        a=h(x,6.773)
        cintre(o,a-v*2.316-Y*5.412,v,-u,5.692,4.023,.848,.752,COQUILLE,
               BLOC,n=14,depart=.0,fin=pi*.5,claveaux=True)
        o.poutre(a-Y*1.298-v*3.671,a-Y*1.298+v*3.817,.721,PIERRE,GRÈS)
        o.poutre(a-Y*4.838-v*4.71,a-Y*1.361+v*1.99,.642,VEINE,BLOC)
    for x0,z0,x1,z1 in ((-71.,5.545,-23.321,5.545),(-23.321,5.545,-23.321,10.714),
                        (-23.321,10.714,-12.667,10.714),(-12.667,10.714,-12.667,5.545),
                        (-12.667,5.545,11.38,5.545),(11.38,5.416,17.989,5.416),
                        (11.321,2.913,17.718,2.913),(24.631,4.269,78.,4.269)):
        poses=garde(o,c,h(x0,z0),h(x1,z1),abs(x0)<29.)
        for j,(b,t) in enumerate(poses or []):
            if j%2==0:
                lanterne(o,b+Y*1.633,t,1.057)
                if z0==5.545 or z0==10.714:
                    ramee(g,b+v*.241+Y*.974,angle(v),r,r.choice([0,5,6]),1.129,1.098,260)
    # Arc de la citerne, charpente à faux entraits et verres suspendus.
    for x in (-25.431,-9.769,6.361):
        b=h(x,2.94)
        for s in (-1,1):
            a=b+v*2.472*s
            for lot in o,c:
                lot.fut(a,a+Y*3.394,.273,.197,COQUILLE,GRÈS,12)
            for y,rayon,col in ((.213,.412,VEINE),(.463,.361,OR),(2.811,.254,BRONZE),
                               (3.027,.287,PEINT),(3.264,.437,VEINE)):
                disque(o,a+Y*y,Y,rayon,.167,col,GRÈS,12)
            q=a+v*.132*s
            ramee(g,q+Y*4.77,angle(v)*s,r,6,1.411,1.179,285)
            poterie(g,c,a+u*.512,angle(u),r,1.046,0 if s==1 else 2)
        cintre(o,b+Y*3.312,v,-u,2.259,1.743,.439,.751,COQUILLE,BLOC,n=21,claveaux=True,cle=.197)
        cintre(o,b+Y*3.312,v,-u,2.669,2.145,.133,.843,PEINT,ÉMAIL,n=21)
        lanterne(o,b+Y*4.049,u,1.746)
        cable(o,b+Y*4.461,b+Y*5.17,0.,.041,BRONZE)
        for s in (-1,1):
            q=b+Y*4.738+u*s*.438
            disque(o,q,u,.61,.388,OCRE,BLOC,18)
            rosace(o,q+u*s*.218,v*-s,Y,.513,PEINT,ÉMAIL,6)
    for j in range(8):
        x=-69.+j*5.067
        a=h(x,5.343)
        if j%2==0:
            poterie(g,c,a-u*.473,angle(u),r,1.741,1)
        else:
            ramee(g,a+v*.231+Y*.713,angle(v),r,4,1.634,2.929)
    # Une règle de lecture indique les prises d'eau à différentes hauteurs.
    centre=h(-21.142,8.29)
    for lot in o,c:
        disque(lot,centre+Y*.31,Y,.929,.612,PIERRE,GRÈS,24)
    disque(o,centre+Y*.717,Y,.841,.291,PEINT,ÉMAIL,24)
    disque(o,centre+Y*.938,Y,1.036,.208,OR,LAITON,34)
    for j in range(32):
        a=radial(j*pi/16)
        t=centre+Y*1.056
        o.poutre(t+a*.563,t+a*(.842 if j%4 else .994),.019,BRUN,FER,.039)
    cadran=centre+Y*1.252
    for s in range(3):
        q=cadran+Y*(.089*s)
        t=radial(s*.429)
        cintre(o,q,t,Y.cross(t),.724,.724,.046,.062,BRONZE,LAITON,n=33,fin=pi)
    disque(o,cadran+Y*.426,Y,.061,1.414,OR,LAITON,10)
    o.boule(cadran+Y*.761,(.139,.139,.139),VERT,ÉMAIL,12,8)


def ecrins(g,o,c,p,u,v,r):
    """Les branches fécondes retombent hors des arcs. Les parois côté
    montagne protègent deux rangs de jardins alimentés par la conduite."""
    for x in [-43.,-32.,-24.764,-10.414,7.931,9.614,26.83,39.792,47.486,59.547]:
        b=p+u*x-v*3.262+Y*23.377
        o.bloc(b-Y*.141,(3.661,.724,1.486),CHAUX_DORE,BLOC,equerre(u))
        for i in range(-2,3):
            a=b+u*i*.814+Y*.213
            couleur(g,a,angle(-v),r,1.291+i*.131,1 if x<0 else 3)
            ramee(g,a-v*.661,angle(-v),r,r.choice([0,5,6,6]),.694,1.428+.467*cos(2*i+5*x),266)
    for k in range(16):
        d=u*cos(k*pi/8)+v*sin(k*pi/8)
        f=p+u*18.+d*6.124
        if k not in (4,5,6,12):
            q=f+d*.388+Y*(22.858+1.663*sin(k*1.572))
            o.fut(q-Y*.881,q,.192,.511,PEINT,ÉMAIL,11)
            disque(o,q,Y,.533,.111,COQUILLE,GRÈS,11)
            o.poutre(q-d*.676-Y*.469,q-Y*.672,.176,OCRE,BOIS)
            couleur(g,q,angle(d),r,1.511,k%5)
            ramee(g,q+d*.391,angle(d),r,0 if k%2 else 4,1.263,1.782,265)
    for s in (-1,1):
        for j in range(8):
            x=s*(41.551+j*6.937)
            q=p+u*x-v*(9.676+sin(j*3.37))
            h=10.871+3.717*j
            if j<3:h-=1.113
            q.y=h
            banquette(g,q,-v,10.333,h+6.475,8.558,r,True)
            calotte(g,q,-v,8.746,4.573,r,1.337,True,334)
            if j not in (2,4):arbre(g,c,q+v*1.741-Y*.429,angle(-v),1.317+r.random()*.621,j%2,1.164,False,396)
            for i in range(4):
                t=q+u*(i-1.5)*1.833+v*.097
                ramee(g,t,angle(-v),r,r.choice([4,5,6,7]),r.uniform(.611,1.279),r.uniform(.57,2.973),292)
        # Entourage de la tête du déversoir, en avant du pilier occidental.
        a=p-u*(18.+s*2.715)-v*6.108
        for j in range(3):
            q=a+u*(s*.63*j)-v*.328*j+Y*(2.15+.876*j)
            g.pose("pierres","Falaise%d"%r.randrange(3),q-Y*4.211,angle(v)+j,(3.286,4.264,3.187))
            touffe(g,q,r,1.47,angle(-v),True)
            ramee(g,q-v*1.118,angle(-v),r,5,1.139,1.62,195)
    # Les fleurs poussent aux deux pieds de la volée, hors de l'accostage.
    for i in range(4):
        a=p+u*(18.+6.763*cos(i*.572))+v*(6.763*sin(i*.572))+Y*2.682
        g.pose("pierres","Falaise%d"%i,a-Y*5.442,1.+i,(3.181,5.51,3.264))
        touffe(g,a,r,1.269,angle(u),True)
        couleur(g,a,angle(u),r,1.846,i)


def aqueduc(sortie):
    g=Fabrique("Aqueduc004","rovia",sortie)
    t=Relief(sortie)
    q=profil_aqueduc(t.plan)
    p=point(*q(0.,0.,0.))
    u=(point(*q(44.,0.,0.))-p).normalized()
    v=u.cross(Y)
    cle="jauges_du_fleuve"
    o=g.lot(cle,"ArchesDesJauges")
    c=g.contact(cle,"ConduiteHaute")
    r=g.r
    for x,w in [(-52.,9.726),(-18.,11.381),(52.,9.726)]:
        trumeau(g,o,c,p,u,v,x,-4.237,w,r)
    for x in (-68.394,-35.,0.,35.,68.394):
        d=12.074 if x==0. else 11.244
        portes(g,o,c,p,u,v,r,x,d)
    hautes_arcades(g,o,c,p,u,v,r,-84.,11.94)
    hautes_arcades(g,o,c,p,u,v,r,24.043,85.931)
    eaux=g.lot(cle,"EauxDuBief")
    canal(g,o,c,eaux,p,u,v,r)
    galerie(g,o,c,p,u,v,r)
    ecrins(g,o,c,p,u,v,Random(1645))
    g.ajouter(cle,o,eaux,c)
    cle="colimacon_des_jauges"
    o=g.lot(cle,"FanalDuCanal")
    c=g.contact(cle,"RampeDuCanal")
    vigie(g,o,c,p,u,v,q,r)
    cale(g,o,c,p,u,v,r)
    g.ajouter(cle,o,c)
    g.finir(tuple(p+Y*22.),113.)
