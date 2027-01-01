"""Vergers, ateliers ouverts et chemins fleuris entre les marches et la mer.

Les stations sont ancrées au relief exporté. Les masses gardent leur portée
dans le lointain, les outils de travail et les inflorescences sont locaux.
"""
from math import cos, sin, tau, pi
from random import Random

from fabrique_blender import (
    BLOC, BOIS, CUIVRE, FER, FRUIT, GRÈS, LAITON, PLEIN, TERRE, VITRE,
    X,Y,Z,ÉMAIL,ÉTOFFE, anneau, cable, cintre, disque, feuille,
    pale, point, radial, rosace)
from gradins_blender import gradins
from karluin_rue import baril,caisse,gerbe,pot
from stachion_auberge import bouquet,meuble,registre,relief,tasse
from stachion_rues import socle
from voilure_blender import toile_tendue

from lexio_seuil import (
    AZUR,BRONZE,CEDRE,CRAIE,CYAN,FEU,GIVRE,LAQUE,NUIT,OR,OCRE,PÊCHE,SABLE,
    TAUPE,TUILES,colonne,flacon,fût,orienter,rosace_au_sol)
from lexio_seuil_ombrage import BANQUE,FIN,PALETTE,fleurir,lots,planter,poser
from lexio_seuil_plan import (
    HALTES,LAME,PIED,PASSAGES,DÉTOUR,Face,emprise,voies)

ZÉRO=Y*0.
MÉTIERS=("CharDesPaniers","PresseDeFerme","AbreuvoirDOpale","ChaineDeLin","RuchesDesChamps")
FLEURS=("f79a35","b687df","ffd63a","fffac8","e25548")


def char(o,d,c,p,u):
    v=u.cross(Y)
    q=p+Y*.794
    c.bloc(p+Y*.676,(2.622,1.396,1.693),LAQUE,PLEIN,(u,Y,v))
    for s in (-1,1):
        a=p+Y*.538+u*.823*s
        o.fut(a-v*.931,a+v*.931,.071,.071,BRONZE,FER,8)
        for t in (-1,1):
            b=a+v*.814*t
            anneau(o,b,u,Y,.491,.061,LAQUE,BOIS,24)
            anneau(d,b,u,Y,.544,.015,NUIT,FER,24)
            disque(o,b,v,.115,.298,CEDRE,BOIS,10)
            disque(d,b+v*t*.154,v,.064,.043,OR,LAITON,8)
            for k in range(5):
                w=(u*cos(k*pi/5)+Y*sin(k*pi/5))*.464
                o.poutre(b+w,b-w,.044,OCRE)
            relief(o,q+v*.687*t+u*1.229*s+Y*.256,(.11,.828,.115),LAQUE,BOIS,u)
        for j in range(3):
            relief(o,q+Y*(.154+j*.171)+v*.688*s,(2.56,.151,.074),CEDRE,BOIS,u)
            relief(o,q+Y*(.161+j*.171)+u*1.226*s,(.071,.151,1.248),CEDRE,BOIS,u)
    for k in range(7):
        relief(o,q+v*(k-3)*.188,(2.597,.102,.181),OCRE,BOIS,u)
    for s in (-1,1):
        a=p+u*1.161+Y*.751+v*.518*s
        b=a+u*1.361-Y*.429
        o.poutre(a,b,.095,CEDRE)
        c.poutre(a,b,.101,CEDRE)
        o.poutre(b,b-Y*.326,.063,LAQUE)
    for j in range(3):
        q=p+u*(j-1)*.753+Y*.836
        o.fut(q,q+Y*.674,.323,.368,SABLE,BOIS,11)
        for k in range(5):disque(d,q+Y*(.187+.112*k),Y,.349+.006*k,.023,OCRE,BOIS,11)
        disque(o,q+Y*.674,Y,.389,.053,LAQUE,BOIS,11)
        for k in range(24):
            b=q+Y*(.718+.087*(1.-k/24))+radial(2.4*k)*(.298*(k/24)**.5)
            d.boule(b,(.07,.07,.07),(PÊCHE,"af3931","b9cc48")[j],FRUIT,6,3)
            if k%4==0:feuille(d,b+Y*.051,u*.11+Y*.054,v*.041,"7c963b")
    for s in (-1,1):
        a=p+Y*1.381+u*1.159*s
        cintre(o,a,v,-u,.684,.96,.066,.083,CEDRE,BOIS,12)
    toile_tendue(o,p-u*1.232+Y*2.347,p+u*1.232+Y*2.347,p+u*1.232-v*.795+Y*1.572,
                 p-u*1.232-v*.795+Y*1.572,CRAIE,TUILES,(Y-v)*.237,les=7,hauteur=8,motif=2)
    for i in range(-1,2):
        o.poutre(p-u*1.22+Y*(2.344-.799*abs(i))+v*.678*i,
                 p+u*1.22+Y*(2.344-.799*abs(i))+v*.678*i,.047,CEDRE)


def presse(o,d,c,p,u):
    v=u.cross(Y)
    socle(o,c,p+Y*.367,(2.831,.748,1.365),OCRE,BLOC,u)
    relief(o,p+Y*.752,(2.904,.132,1.461),SABLE,GRÈS,u)
    disque(o,p+Y*.882,Y,.716,.137,BRONZE,CUIVRE,20)
    baril(o,p+Y*.939,.828,.599,16,True)
    disque(o,p+Y*1.729,Y,.468,.157,LAQUE,BOIS)
    o.fut(p+Y*1.78,p+Y*3.018,.142,.144,BRONZE,LAITON,12)
    d.courbe([p+Y*(1.807+j*.01)+radial(j*.597)*.145 for j in range(111)],.024,OR,LAITON,5)
    relief(o,p+Y*2.276,(2.644,.254,.268),CEDRE,BOIS,u)
    for s in (-1,1):
        a=p+u*s*1.107
        socle(o,c,a+Y*1.652,(.237,1.81,.241),LAQUE,BOIS,u)
        disque(d,a+Y*2.257+v*.141,v,.069,.069,OR,LAITON,8)
        o.poutre(a+Y*1.827,p+u*s*.664+Y*2.151,.116,LAQUE)
    q=p+Y*2.814
    anneau(o,q,u,v,.716,.061,CEDRE,BOIS,18)
    for j in range(3):
        a=(u*cos(j*pi/3)+v*sin(j*pi/3))*.714
        o.poutre(q-a,q+a,.062,OCRE)
    o.fut(p+Y*.892+v*.677,p+Y*.841+v*1.021,.067,.041,BRONZE,LAITON,8)
    pot(d,p+v*1.004,.306,.581,CYAN,True,12)
    disque(c,p+v*1.004+Y*.279,Y,.287,.572,CYAN,PLEIN,8)
    caisse(o,p+u*1.957,(.836,.71,.769),u)
    c.bloc(p+u*1.957+Y*.362,(.836,.754,.77),CEDRE,PLEIN,(u,Y,v))
    for j in range(3):flacon(d,p+u*(1.684+j*.276)+Y*.716,.403+j*.033,(CYAN,TUILES,GIVRE)[j])


def abreuvoir(o,d,c,p,u):
    v=u.cross(Y)
    socle(o,c,p+Y*.391,(3.14,.795,1.617),SABLE,GRÈS,u)
    relief(o,p+Y*.812,(3.253,.124,1.712),CRAIE,GRÈS,u)
    relief(o,p+Y*.873,(2.976,.037,1.441),"57a89b",VITRE,u)
    socle(o,c,p+Y*1.472-v*.671,(3.134,1.437,.339),OCRE,BLOC,u)
    for t in (-1,1):
        colonne(o,d,None,p+u*t*1.441-v*.473,2.369,.782)
        anneau(d,p+u*.787*t+Y*.391+v*.821,u,Y,.221,.024,CYAN,ÉMAIL,15)
        rosace(d,p+u*.787*t+Y*.391+v*.835,u,Y,.208,OR,ÉMAIL,7)
    a=p+Y*2.163-v*.686
    cintre(o,a,u,v,1.18,.92,.261,.386,CRAIE,GRÈS,n=13,claveaux=True)
    for i in range(-1,2):
        b=p+u*.783*i+Y*1.702-v*.479
        disque(o,b,v,.324,.127,AZUR,ÉMAIL,14)
        rosace(d,b+v*.071,u,Y,.292,FEU,ÉMAIL,7)
        o.fut(b,b+v*.262,.071,.058,BRONZE,LAITON)
        d.courbe([b+v*(.253+j*.045)-Y*.0081*j*j for j in range(11)],.023,"9fdfd8",VITRE,6)
        anneau(d,b+v*.703-Y*.807,u,v,.168,.006,"def3dc",ÉMAIL,13)
    for i in (-1,1):
        q=p+u*i*2.283
        pot(o,q,.417,.908,CYAN,True)
        disque(c,q+Y*.437,Y,.387,.861,CYAN,PLEIN,8)
        gerbe(d,q+Y*.833,Random(80+i),1.807,True,n=17)


def métier(o,d,c,p,u):
    v=u.cross(Y)
    socle(o,c,p+Y*.755,(3.104,1.576,.332),LAQUE,BOIS,u)
    for s in (-1,1):
        a=p+u*s*1.517
        socle(o,c,a+Y*1.274,(.169,2.573,.462),CEDRE,BOIS,u)
        o.poutre(a+v*.731,a+Y*1.112,.082,TAUPE)
        relief(o,a+Y*.057,(.291,.147,1.791),LAQUE,BOIS,u)
        c.bloc(a+Y*.128,(.279,.262,1.679),TAUPE,PLEIN,(u,Y,v))
        anneau(d,a+u*s*.217+Y*1.031,v,Y,.31,.033,BRONZE,LAITON,15)
        o.fut(a+Y*1.04,a+u*s*.233+Y*1.04,.061,.061,CEDRE,BOIS,9)
        for j in range(3):
            b=(v*cos(j*pi/3)+Y*sin(j*pi/3))*.301
            o.poutre(a+u*s*.208+b+Y*1.031,a+u*s*.208-b+Y*1.031,.037,OCRE)
    for h in (.552,1.517,2.398):
        q=p+Y*h+v*.239
        o.fut(q-u*1.739,q+u*1.739,.089,.089,OCRE,BOIS,11)
        if h>2:continue
        for j in range(-19,20):
            a=q+u*.068*j
            d.fut(a+v*.082,a+Y*.879+v*.082,.011,.011,OR if j%3 else PÊCHE,ÉTOFFE,4)
    q=p+Y*2.39+v*.321
    toile_tendue(o,q-u*1.298,q+u*1.298,q+u*1.298-Y*1.345,q-u*1.298-Y*1.345,
                 CYAN,CRAIE,v*.125,.021,les=9,hauteur=13,motif=1)
    for j in range(-8,9):
        a=q+u*.152*j-Y*1.345
        d.face([a-u*.057,a+u*.057,a-Y*(.137+.053*(j%2))],FEU,ÉTOFFE,
               [(0.,1.),(1.,1.),(.5,.0)],vent=[0.,0.,.062])
    for i in range(5):
        a=p+Y*.129+u*(i-2)*.389+v*.698
        o.fut(a-u*.161,a+u*.161,.106,.106,(TUILES,AZUR,SABLE,CYAN,OCRE)[i],ÉTOFFE,10)
        for s in (-1,1):disque(d,a+u*s*.156,u,.134,.043,OCRE,BOIS,10)


def ruches(o,d,c,p,u):
    v=u.cross(Y)
    for j in range(-1,2):
        a=meuble(o,c,p+u*j*1.52-v*(.239 if j else 0.),u,1.253,.619,.858,OCRE)
        for i,col in enumerate((CEDRE,(TUILES,AZUR,CYAN)[j],CRAIE)):
            relief(o,a+Y*(.156+i*.312),(1.136,.302,.769),col,BOIS,u)
            relief(d,a+Y*(.124+i*.312)+v*.395,(.644,.043,.076),NUIT,FER,u)
            if i==0:relief(o,a+Y*.061+v*.483,(.824,.039,.249),OCRE,BOIS,u)
            for s in (-1,1):
                disque(d,a+u*s*.471+v*.396+Y*(.16+i*.312),v,.025,.021,OR,LAITON,7)
        for s in (-1,1):
            b=a+Y*.962+u*s*.674
            t=a+Y*1.262
            pale(o,b.lerp(t,.5),(b-t).normalized(),v,(b-t).length,1.014,TUILES,TERRE)
            for z in (-.494,.494):
                o.poutre(b+v*z,t+v*z,.086,LAQUE)
                o.face([b+v*z,t+v*z,a+v*z+Y*.962],SABLE,BOIS)
        for s in range(-2,3):disque(d,a+v*.416+u*.144*s+Y*.773,v,.059,.071,BRONZE,LAITON,6)
        c.bloc(a+Y*.576,(1.131,1.219,.78),OCRE,PLEIN,(u,Y,v))
    a=meuble(o,c,p-u*2.863+v*.996,v,1.122,.814,.642,LAQUE)
    for j in (-1,0,1):pot(d,a+v*j*.318,.146,.219,(OCRE,SABLE,TUILES)[j],True,8)


def coteau(g):
    r=Random(70847)
    for k,f in enumerate((char,presse,abreuvoir,métier,ruches)):
        o,d,c=lots(g,MÉTIERS[k])
        f(o,d,c,ZÉRO,X)
        g.ajouter(BANQUE,o,c)
        g.ajouter(FIN,d)
    o,d,c=lots(g,"VoileDuSud")
    for s in (-1,1):
        a=X*s*3.189
        for t in (-1,1):
            z=a+Z*t*2.244
            fût(o,d,c,z,3.825-.604*t,TUILES)
            o.poutre(z+Y*(3.092-.604*t),z+Y*(3.843-.604*t)-X*s*.954,.087,LAQUE)
            o.poutre(z+Y*(3.091-.604*t),z+Y*(3.711-.604*t)-Z*t*.622,.098,LAQUE)
        o.poutre(a+Z*2.246+Y*3.231,a-Z*2.246+Y*4.449,.134,LAQUE)
        b=Y*(3.825-.604*s)+Z*s*2.244
        o.poutre(b-X*3.211,b+X*3.211,.172,CEDRE)
        for i in range(15):
            q=b+X*((i-7)*.414)
            d.face([q-X*.141,q+X*.141,q-Y*(.377+.165*sin(i*.671))],
                   (CYAN,FEU,CRAIE)[i%3],ÉTOFFE,[(0.,1.),(1.,1.),(.5,0.)],vent=[0.,0.,.082])
    a,b=Y*4.48-Z*2.266,Y*3.231+Z*2.251
    toile_tendue(o,a-X*3.278,a+X*3.278,b+X*3.278,b-X*3.278,
                 "ed9d46",CRAIE,Y*.526,les=9,hauteur=14,motif=1)
    g.ajouter(BANQUE,o,c)
    g.ajouter(FIN,d)
    for variant,ton in enumerate((TUILES,CYAN,"a35567")):
        o,d,c=lots(g,"JalonDuVent"+str(variant))
        o.fut(-Y*.694,Y*.738,.267,.217,SABLE,BLOC,8)
        o.fut(Y*.708,Y*1.837,.121,.092,CEDRE,BOIS,8)
        c.fut(-Y*.65,Y*1.948,.244,.106,SABLE,PLEIN,6)
        for h,l,t,col in ((.629,.257,.152,OCRE),(.742,.231,.046,CRAIE),(1.334,.134,.262,ton),(1.813,.126,.117,OR)):
            disque(o,Y*h,Y,l,t,col,ÉMAIL,8)
        disque(o,Y*1.69,Z,.268,.141,ton,ÉMAIL,12)
        for s in (-1,1):
            rosace(d,Y*1.69+Z*.077*s,X*s,Y,.211,CRAIE,ÉMAIL,7)
        for k in range(variant+1):
            disque(d,Y*(.309+k*.11),Y,.251-k*.008,.038,ton,ÉMAIL,8)
        g.ajouter(BANQUE,o,c)
        g.ajouter(FIN,d)
    for k in range(4):
        o=g.lot(BANQUE,"BouquetPiste"+str(k),modele=True)
        d=g.lot(FIN,"BouquetPiste"+str(k)+"Fin",modele=True)
        for j in range(22):
            u=radial(j*2.399+k)
            v=u.cross(Y)
            a=u*r.uniform(.047,.838)-Y*.117
            t=a+Y*r.uniform(.332,.712)+u*r.uniform(.011,.331)
            col=r.choice(PALETTE)
            o.face([a-v*.047,a+v*.047,t],col,FRUIT)
            if j%2==0:
                q=t+Y*(.049 if k!=2 else .184)
                d.face([a-v*.009,a+v*.009,q],col,FRUIT)
                if k==2:
                    o.face([t-v*.019,t+v*.021,q+v*.012,q-v*.016],"e3bc67",FRUIT)
                    d.face([t-u*.02,t+u*.02,q+u*.013,q-u*.017],"f9d689",FRUIT)
                else:
                    ton=r.choice((FLEURS[k],FLEURS[k],FLEURS[k+1]))
                    w=(u-Y*.31).normalized()
                    for i in range(5):
                        a0=i*tau/5
                        b=(w*cos(a0)+v*sin(a0))*.088
                        m=(-w*sin(a0)+v*cos(a0))*.032
                        o.face([q-Y*.027,q+b*.561-m,q+b,q+b*.561+m],ton,FRUIT)
                    disque(d,q-Y*.008,w.cross(v),.029,.026,FEU,FRUIT,5)
            if j%3==0:feuille(d,a,t-a,v*.066,col)
        g.ajouter(BANQUE,o)
        g.ajouter(FIN,d)


def axe(u):
    return point(u[0],0.,u[1])


def halte(g,rel,route,fiche):
    rep,l,h,y=emprise(rel,route,fiche)
    s,t,métier,couverture=fiche
    u,v=axe(rep.u),axe(rep.v)
    q=point(*rep.point(0.,h,0.))
    cle=f"halte_lexio_{int(s)}"
    o=g.lot(cle,"HalteSolaire"+str(int(s)))
    d=g.lot(cle,"ProcheHalte"+str(int(s)))
    c=g.contact(cle,"Halte"+str(int(s)))
    socle(o,c,q-Y*.548,(l*2.,1.096,LAME*2.),SABLE,BLOC,u)
    gradins(o,c,[point(*rep.point(0.,y,PIED)),q+v*LAME],2.804,
            bas=h-1.11,teinte=CRAIE,socle=OCRE,nez=OR,bord=.147,pente=.029)
    for signe in (-1,1):
        a=q+u*signe*(l-.114)
        relief(o,a-Y*.113,(.289,.187,LAME*2+.181),OCRE,GRÈS,u)
        b=q+v*LAME+u*signe*(l+1.462)*.5
        relief(o,b-Y*.111,(l-1.461,.182,.194),OCRE,GRÈS,u)
        for j in range(5):
            n=q+v*LAME+u*signe*(1.591+j*(l-1.76)/4)
            disque(d,n-Y*.115+v*.112,v,.067,.039,CYAN,ÉMAIL,7)
        a=q+u*signe*(l-.612)+v*2.761
        if signe==t or couverture!=1:
            orienter(g,"JarresDesMarches",a,u,.811+.141*(métier%2),114)
        else:
            orienter(g,"FeuDesPergolas",a,u*signe,.94)
        for z in (-2.82,-.671):
            n=q+u*signe*(l-.183)+v*z
            relief(o,n+Y*.172,(.323,.397,.296),OCRE,BLOC,u)
            relief(o,n+Y*.382,(.369,.093,.351),CRAIE,GRÈS,u)
        rosace_au_sol(d,q+u*signe*(l-.997)+v*.816+Y*.011,u,.605,7)
    if couverture:orienter(g,"TenteDuVent0" if couverture==1 else "VoileDuSud",q,u)
    orienter(g,MÉTIERS[métier],q-v*(1.227 if métier<4 else 1.014),u)
    orienter(g,"AssiseDuBord",q+u*(l-.47)+v*.831,v,.791,172)
    orienter(g,"EtabliDeRoute"+str(métier),q-u*2.013+v*1.102,u,.96,147)
    if not couverture or métier in (0,1,3):
        orienter(g,"ClaieDesChamps",q-v*2.818,u,.97,172)
    for k in range(13):
        r=Random(70801+int(s)*13+k)
        x=r.choice((-1,1))*(l+r.uniform(.674,2.93))
        z=r.uniform(-3.381,2.893)
        a,b=rep.xy(x,z)
        p=point(a,rel.hauteur(a,b),b)
        if k%4==0:fleurir(g,(k+métier)%4,p,x,.932)
        else:poser(g,"BouquetPiste"+str((métier+k)%4),p,x,r.uniform(.748,1.128),91,58)
    rosace_au_sol(o,q+v*1.84+Y*.009,u,1.138,7)
    if couverture==1:g.eclairer(q+u*1.887+Y*2.551,"ffdb99",4.97,.863)
    g.ajouter(cle,o,d,c)


def signaux(g,rel,route,s,i):
    a=Face(rel,route,s,1,0.)
    v,u=axe(a.u),-axe(a.v)
    cle=f"ailes_lexio_{int(s)}"
    o=g.lot(cle,"PavesDuVent"+str(int(s)))
    d=g.lot(cle,"ProcheAiles"+str(int(s)))
    c=g.contact(cle,"Ailes"+str(int(s)))
    attaches=[]
    ton=(TUILES,AZUR,CYAN,"b95170")[i%4]
    for t in (-1,1):
        l=5.768+t*.317
        p=point(*a.point(0.,a.h(0.,l*t),l*t))
        h=4.942+.676*(1.+cos(i*1.7+t))
        fût(o,d,c,p,h,ton)
        b=p+Y*h
        z=b+u*t*.731
        o.poutre(b-u*t*.518,z,.149,LAQUE)
        o.poutre(b-Y*.569,z-u*t*.054,.063,BRONZE)
        attaches.append(z)
        o.fut(b,b+Y*.973,.136,.029,OR,LAITON,8)
        m=b-Y*1.513
        disque(o,m,v,.512,.24,ton,ÉMAIL,12)
        for r in (-1,1):
            rosace(d,m+v*r*.129,u*r,Y,.436,FEU,ÉMAIL,7,OR)
        p0=b-u*t*.519
        p1=b-u*t*.165
        toile_tendue(o,p0,p1,p1-Y*.992,p0-Y*.812,CRAIE,ton,v*.099,.122,les=3,hauteur=8)
    a,b=attaches
    câble=.717+.248*(i%3)
    cable(o,a,b,câble,.029,CEDRE,n=29)
    def fil(t):return a.lerp(b,t)-Y*(4.*t*(1.-t)*câble)
    for k in range(19):
        q=fil((k+.5)/19)
        h=.242+.301*abs(sin((k+1)*pi*(i%3+1)/7.))
        if (k+i)%3:
            o.face([fil((k+.098)/19),fil((k+.901)/19),q-Y*h],ton if k%2 else PÊCHE,
                   ÉTOFFE,[(0.,1.),(1.,1.),(.5,.0)],vent=[0.,0.,.162])
        else:
            d.fut(q,q-Y*h,.012,.014,OR,LAITON,4)
            anneau(o,q-Y*h,u,Y,.111,.022,OR,LAITON,11)
    g.ajouter(cle,o,d,c)


def plate_bande(g,rel,route,i,début,fin):
    """Laisser respirer les vues en prairie et concentrer l'ombre sur les haltes."""
    r=Random(70827+i*878)
    def réservé(a,t):
        if i and (abs(a-1969.)<46. or abs(a-3362.)<37. or abs(a-DÉTOUR)<34.):return True
        return (any(abs(a-j)<4.36 for j in PASSAGES[i]) or
                any(t==signe and abs(a-m)<8.704 for m,signe,_,_ in HALTES[i]))
    def position(a,b):
        x,z=route.xy(a,b)
        return point(x,rel.hauteur(x,z),z)
    for t in (-1,1):
        s=début+2.581
        libre=début-10.
        while s<fin:
            forêt=(not i or (i and 2280.<s<3174.))
            if not réservé(s,t) and s>libre:
                if forêt or r.random()<.258 or any(abs(s-m)<21. and t==sg for m,sg,_,_ in HALTES[i]):
                    x=r.uniform(8.452,13.191)
                    k=(0,1,2,1,0)[r.randrange(5)] if forêt else r.choice((0,2,2))
                    q=position(s,t*x)
                    planter(g,k,q,r.uniform(0.,tau),r.uniform(.826,1.058))
                    libre=s+(7.816 if k<2 else 4.984)
                    for j in range(3):
                        h=s+r.uniform(-1.672,1.837)
                        p=position(h,t*(x+r.uniform(.836,2.447)))
                        if p.y>q.y-.313:fleurir(g,(k+j)%4,p,r.uniform(0.,tau),r.uniform(.713,1.09))
            s+=r.uniform(5.383,9.606) if forêt else r.uniform(9.46,15.66)
        s=début+1.22+r.uniform(.447,3.407)
        while s<fin-1.801:
            if not réservé(s,t):
                k=round(11.+s*.017+t*.417)%4
                x=r.uniform(5.827,10.312)
                for j in range(r.randrange(2,5)):
                    a=r.uniform(-2.218,2.174)+s
                    if réservé(a,t):continue
                    p=position(a,t*(x+r.uniform(-.476,2.914)))
                    angle=r.uniform(0.,tau)
                    e=r.uniform(.714,1.419)
                    if abs(p.y-position(a,t*(x+1.)).y)>.388:e*=.733
                    if j==0 and k!=2:fleurir(g,k,p,angle,e*.814)
                    else:poser(g,"BouquetPiste"+str(k),p,angle,e,119,63)
            s+=r.uniform(4.137,9.411)
        s=début+7.+(23.3 if t<0 else 0.)
        j=0
        while s<fin-1.:
            if not réservé(s,t):
                u=axe(route.repère(s)[2])*t
                q=position(s,t*(5.603 if j%4 else 6.046))
                if (not i and j%2==0) or (i and j%6==0):
                    orienter(g,"FeuDesPergolas",q,u)
                    if j%6==0:g.eclairer(q+Y*3.06+u.cross(Y)*.873,"ffcf78",5.61,1.161)
                else:
                    orienter(g,"JalonDuVent"+str((j+i)%3),q,u)
            s+=r.uniform(34.56,55.67)
            j+=1


def bords(g,relief):
    coteau(g)
    échoppes(g)
    for i,(route,début,fin) in enumerate(voies(relief)):
        for f in HALTES[i]:halte(g,relief,route,f)
        for j,s in enumerate(PASSAGES[i]):signaux(g,relief,route,s,i*3+j)
        plate_bande(g,relief,route,i,début,fin)


def échoppes(g):
    """Les objets au bord de l'estrade se lisent à hauteur des mains."""
    for k in range(5):
        o,d,c=lots(g,"EtabliDeRoute"+str(k))
        col=(TUILES,AZUR,CYAN,"855891","cf9232")[k]
        q=meuble(o,c,ZÉRO,Z,1.428,.819,.697,CEDRE)
        for t in (-1,1):
            p=Z*t*.642-X*.255
            o.poutre(p,p+Y*2.176,.062,LAQUE)
            relief(o,p+Y*1.472,(.143,.041,.146),OR,LAITON)
        for h in (1.324,1.937,2.073):
            relief(o,Y*h-X*.22,(.228,.063,1.417),CEDRE)
        for i in range(-2,3):
            p=Y*1.355+Z*i*.234-X*.219
            if k in (0,1):
                flacon(d,p,.297+.077*((k+i)%2),col if i%2 else GIVRE)
            elif k==2:tasse(d,p,CRAIE if i%2 else CYAN)
            elif k==3:
                d.fut(p,p+Y*.354,.082,.082,(TUILES,OR,col,CYAN,"8ca754")[i],ÉTOFFE,9)
                for y in (.026,.339):disque(d,p+Y*y,Y,.104,.037,OCRE,BOIS,8)
            else:pot(d,p,.105,.169,col,True,8)
        p=Y*2.038-X*.218
        disque(o,p,X,.274,.129,col,ÉMAIL,14)
        disque(d,p+X*.077,X,.213,.041,BRONZE,LAITON,14)
        rosace(d,p+X*.106,-Z,Y,.188,FEU,ÉMAIL,7)
        if k==1:
            registre(d,q,Z)
        elif k==3:
            for i in range(-2,3):
                a=q+Z*i*.239+Y*.095
                d.fut(a-X*.183,a+X*.183,.089,.089,(TUILES,OR,col,CYAN,"8ca754")[i],ÉTOFFE,10)
                for t in (-1,1):disque(d,a+X*t*.231,X,.036,.152,CEDRE,BOIS,6)
        elif k==2:
            bouquet(o,d,q+Z*.382,1.133)
            for i in range(2):tasse(d,q-Z*(i+.433)*.28,(AZUR,OCRE)[i])
        else:
            for i in range(-1,2):
                a=q+Z*i*.424
                if k==4:
                    pot(d,a,.171,.264,col,True)
                    disque(d,a+Y*.267,Y,.14,.037,LAQUE,BOIS,8)
                else:
                    disque(o,a+Y*.036,Y,.206,.081,OCRE,TERRE,9)
                    for n in range(9):
                        b=a+radial(n*2.399)*(.047*n**.5)+Y*(.171-n*.006)
                        d.boule(b,(.061,.058,.061),PÊCHE if i else TUILES,FRUIT,6,3)
        relief(o,Y*.461+X*.281,(.052,.586,1.173),col,BOIS)
        for i in range(-2,3):
            a=Y*.464+X*.318+Z*.228*i
            rosace(d,a,-Z,Y,.081,CRAIE,ÉMAIL,7)
        g.ajouter(BANQUE,o,c)
        g.ajouter(FIN,d)
    o,d,c=lots(g,"ClaieDesChamps")
    c.bloc(Y*1.011,(4.227,2.088,.221),TAUPE,PLEIN)
    for t in (-1,1):
        a=X*t*2.127
        socle(o,c,a+Y*1.041,(.126,2.146,.21),CEDRE,BOIS)
        disque(o,a+Y*2.141,Y,.106,.106,BRONZE,LAITON,9)
    for h in (.327,1.638,2.031):relief(o,Y*h,(4.411,.143,.138),LAQUE)
    for i in range(-10,11):
        a=X*(.193*i)
        o.poutre(a+Y*.293,a+Y*2.076,.042,OCRE)
        if i%4==0:
            pot(o,a,.282,.471,AZUR if i%3 else OCRE,True,n=9)
            gerbe(d,a+Y*.414,Random(766+i),1.661,n=9)
    for t in (-1,1):
        p=Y*1.621+Z*.089*t
        for i in range(-4,5):
            a=p+X*(i*.414)
            o.face([a+X*.201,a-X*.201,a-Y*(.531+.144*sin(i))],(FEU,PÊCHE,CYAN)[i%3],
                   ÉTOFFE,[(0.,1.),(1.,1.),(.5,0.)],vent=[0,0,.076])
    g.ajouter(BANQUE,o,c)
    g.ajouter(FIN,d)
