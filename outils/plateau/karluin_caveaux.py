"""Dix bifurcations accessibles le long des catacombes.

Les dimensions sont partagées avec le plan du sous-sol. Chaque motif répond
à un métier ou à un usage du tunnel. La largeur du seuil ne change jamais.
"""
from karluin_crypte import cierge, oculus
from karluin_sculpture import *
from karluin_galeries import lire
from karluin_tunnel import CAVEAUX, profil, caveau

VOIES=("ex_voto","faille","trappe","lanternes","pontons",
       "geodes","cadrans","atelier","sanctuaire","vigie")
TORCHES=("ffcf7e","87edc8","ffb969","ffbf67","66c4ca",
         "be94ff","ffdf96","ffca89","8eefe0","f09973")
PIED="746b76"
PLAQUE="45405b"
DEVERS="414764"
BAUXITE="96695d"
CIEL="8beccf"
ETAIN="8b9b9e"
NACRE="d8cbb2"
LIMON="63575e"
OCRE="c88849"
VELIN="eac182"


def rocaille(o,r,p,e=1.,v=Z,couleur=CENDRE):
    """Prismes incomplets et stries courtes sur un éclat libre."""
    for k in range(19):
        u=radial(k*2.39)
        taille=r.uniform(.064,.31)*e
        t=p+u*r.random()*e*.819+Y*taille*.228
        moellon(o,t,taille*1.71,taille*.817,taille,u,
                r.choice([couleur,PIERRE,SEL,PLAQUE]),taille*.153,4.114*k)


def grelot(o,p,u,v,e=1.,teinte=OR):
    """L'anse et le battant restent visibles sous la cloche."""
    o.fut(p,p+Y*.23*e,.233*e,.126*e,teinte,LAITON,10)
    o.fut(p+Y*.23*e,p+Y*.29*e,.126*e,.036*e,teinte,LAITON,10)
    anneau(o,p+Y*.311*e,u,Y,.058*e,.017*e,teinte,LAITON,9)
    disque(o,p-Y*.013*e,Y,.193*e,.024*e,PLAQUE,FER,10)
    disque(o,p-Y*.061*e,Y,.053*e,.098*e,OR,LAITON,8)


def falaises(o,p,u,v,r,ton,e=1.):
    for i in range(31):
        a,b=r.uniform(-1.41,1.41),r.uniform(-.635,.19)
        w=r.uniform(.106,.374)*e
        h=(r.uniform(.767,2.351)+1.-abs(a)*.631)*e
        t=p+(u*a+v*b)*e
        q=t+Y*h+u*(a*.446*e)-v*r.uniform(.09,.47)*e
        col=r.choice(ton)
        o.fut(t,q,w,w*.81,col,ÉMAIL,6)
        o.fut(q,q+(q-t)*.161,w*.81,.003,col,LAMPE if i%4==0 else ÉMAIL,6)
        for k in range(3):
            s=radial(k*tau/3)
            o.poutre(t+s*w*.867,q+s*w*.689,.017*e,col,LAMPE)


def suspension(g,o,a,u,h,ton,e=1.,lumiere=False):
    p=a-Y*h
    o.fut(a+Y*.084,p+Y*.212*e,.018*e,.018*e,FER_NOIR,FER,5)
    disque(o,a,Y,.137*e,.091*e,BRONZE,GRAVURE,9)
    lanterne(o,p,u,e,ton)
    if lumiere: g.eclairer(p-Y*.213,ton,5.47,1.28,.176)


def avancee(g,o,d,c,p,u,v,l,k):
    # Le couloir se dirige vers +v. Les élévations latérales sont au nu de
    # l'échancrure du tunnel. Ni l'intrados ni le seuil ne mordent sur celui-ci.
    r=g.r
    t=p+v*(l*.5)
    bloc(o,c,t-Y*.198,(2.756,.396,l),PIED,GRÈS,u,.0)
    bloc(o,c,t+Y*2.643,(2.989,.446,l),DEVERS,BLOC,u,.0)
    for s in (-1,1):
        a=t+u*1.537*s
        bloc(o,c,a+Y*1.21,(.32,2.42,l),LIMON,BLOC,u,.0)
        assise(d,a-u*s*.129+Y*.114,(.256,.239,l),PIERRE,GRÈS,u,.026)
        for j in range(1,ceil(l/2.68)):
            q=p+v*(j*l/ceil(l/2.68))+u*s*1.297
            d.bloc(q+Y*1.179,(.187,2.446,.223),PONCE,GRÈS,equerre(u))
            disque(d,q+Y*2.183,Y,.22,.21,BRONZE,GRAVURE,7)
    for i in range(ceil(l/4.5)+1):
        q=p+v*(i*l/ceil(l/4.5))
        cintre(d,q+Y*1.917,u,v,1.239,.422,.218,.36,PONCE,n=11,claveaux=True)
        for s in (-1,1):
            d.bloc(q+u*s*1.343+Y*.967,(.238,1.932,.369),PIERRE,GRÈS,equerre(u))
        if i<ceil(l/4.5):
            q0=q+v*1.86
            s=(-1)**i
            a=q0+u*s*1.267+Y*1.624
            lumiere_mur(d,a,v*s,.781,TORCHES[k])
            g.eclairer(a-u*s*.463,TORCHES[k],4.967,1.439,.2)
    for s in [-1,1]:
        t=p+u*1.614*s-v*.079
        colonne(d,None,t,.197,2.273,PIERRE,n=10,socle=False)
        disque(d,t+Y*2.249,v,.191,.157,BRONZE,LAITON,10)
        disque(d,t+Y*2.249-v*.086,v,.124,.063,TORCHES[k],LAMPE,9)
    if k==1:
        for i in range(5): rocaille(d,r,p+v*(2.43+i*2.221)+u*((-1.)**i)*1.113,.49)
    elif k==7:
        for i in range(8):
            assise(d,p+v*(3.174+i*.436)-u*1.188+Y*.416,(.29,.818,.348),PONCE,GRÈS,u)


def chambre(g,o,d,c,t,u,v,w,e,k):
    r=g.r
    ton=TORCHES[k]
    y=4.043+.119*w
    if k in [3,8]: y+=1.322
    z=t+v*(e*.5)
    bloc(o,c,z-Y*.311,(2.*w+.188,.622,e),LIMON,GRÈS,u,0.)
    bloc(o,c,z+Y*(y+.123),(2.*w+.47,.246,e+.317),DEVERS,BLOC,u,0.)
    for s in [-1,1]:
        a=z+u*(w+.203)*s
        bloc(o,c,a+Y*(y*.5),(.406,y+.031,e+.034),PIED,BLOC,u,.0)
        a=t+u*((w+1.377)*.5)*s-v*.179
        bloc(o,c,a+Y*(y*.5),(w-1.377,y+.04,.358),PIED,BLOC,u,.0)
    bloc(o,c,t+Y*(y*.5+1.21)-v*.132,(2.754,y-2.42,.264),PIED,BLOC,u,.0)
    if k!=1:
        bloc(o,c,t+v*(e+.207)+Y*(y*.5),(2.*w+.416,y,.414),PLAQUE,BLOC,u,.0)
    for s in (-1,1):
        a=z+u*s*w
        for h,ep,b,teinte in [(.228,.456,.317,CENDRE),(.513,.126,.389,BRONZE),
                               (y-.231,.462,.582,PIERRE),(y-.527,.151,.414,PONCE)]:
            o.bloc(a+Y*h,(b,ep,e),teinte,GRÈS,equerre(u))
        for j in range(3):
            p=t+v*e*((j+.5)/3.)+u*s*(w-.084)
            rayon=min(1.627,e/7.6)
            centre=p+Y*1.739
            pale(d,centre-u*s*.068,v*s,Y,rayon*1.976,2.251,"2b263d",ÉMAIL)
            cintre(o,p+Y*2.815,v*s,-u*s,rayon,.814,.234,.549,PONCE,GRÈS,11,claveaux=True)
            a=p-u*s*.168
            if (j+k)%2==0:
                oculus(d,a+Y*1.923,v*s,.784,ton,ÉMAIL,10)
            else:
                q=a+Y*3.11
                flamme(d,q-u*s*.097,v*s,-u*s,rayon*.99,1.869,
                       MAUVE if k%2 else BLEU,entailles=.153)
            if j==1:
                g.eclairer(p-u*s*1.133+Y*2.444,ton,6.369,1.013,.16)
        for j in range(4):
            q=t+v*(.456+(e-.912)*j/3.)+u*s*(w-.483)
            colonne(o,c,q,.346,y-.354,PIERRE,j==1 and k in [4,7] and s==1,n=10)
        # Deux bandes de mosaïque qui se prolongent devant l'autel.
        for j in range(17):
            q=t+u*s*1.176+v*(e*(.5+j)/17.)+Y*.006
            d.bloc(q,(.207,.011,e/17.-.02),[BAUXITE,BRONZE,ETAIN][j%3],GRAVURE,equerre(u))
    for j in range(4):
        q=t+v*(.456+(e-.912)*j/3.)
        o.bloc(q+Y*(y-.199),(2*w-.368,.393,.403),CENDRE,GRÈS,equerre(u))
        cintre(o,q+Y*(y-1.617),u,v,w-.807,1.287,.337,.48,PONCE,n=15,claveaux=True)
        for s in [-1,1]:
            d.bloc(q+Y*(y-1.656)+u*s*(w-.709),(.91,.238,.641),BRONZE,GRAVURE,equerre(u))
    entree=z-v*e*.194
    if k not in [3,8]:
        suspension(g,d,entree+Y*(y-.071),u,y-3.1,ton,1.39,True)
    g.eclairer(z+v*e*.177+Y*2.342,ton,8.231,2.013,.061)
    for s in (-1,1):
        if k not in [1,8]:
            q=z+u*s*(w-1.353)+v*e*.333
            rocaille(d,r,q,.807)
        if k in [3,6,8]:
            q=z+u*s*(w-1.6)-v*e*.223
            brasier(g,d,c,q,.823,k==8)
    return y


def offrandes(g,o,d,c,p,u,v,w,e,y):
    # Le mur central alterne les récipients ouverts et les niches bouchées.
    r=g.r
    t=p+v*(e-.53)
    bloc(o,c,t+Y*1.593,(w*1.41,3.25,.857),DEVERS,BLOC,u,.04)
    for k in range(4):
        q=t-v*.437+Y*(.314+.766*k)
        assise(o,q,(w*1.447,.146,.748),PIERRE,GRÈS,u,.031)
        for j in range(9):
            a=q+u*.653*(j-4)-v*.119+Y*.073
            if (k+j*3)%7==0:
                d.bloc(a+Y*.274,(.573,.569,.348),PONCE,GRÈS,equerre(u))
                rosace(d,a+Y*.279-v*.193,-u,Y,.174,OR,LAITON,5)
            else:
                col=r.choice([NACRE,SEL,ETAIN,OCRE,BAUXITE])
                pot(d,a,r.uniform(.127,.206),r.uniform(.226,.538),col,(j+k)%3==0,9)
                if j%2==0: cierge(d,a+u*.226-v*.092,r,.87)
    for k in range(3):
        q=t+u*1.847*(k-1)-v*1.812
        bloc(o,c,q+Y*.404,(1.714,.812,.779),LIMON,BLOC,u)
        assise(d,q+Y*.799,(1.827,.149,.813),CENDRE,GRÈS,u)
        for j in range(6):
            a=q+u*(j-2.5)*.216+Y*.878
            cierge(d,a,r,1.321,j%4!=3)
        g.eclairer(q+Y*1.384-v*.296,TORCHES[0],3.143,1.27,.271)
    for h in range(7):
        grelot(d,t+u*(h-3)*.769+Y*3.514,u,v,1.196,BRONZE)


def faille(g,o,d,c,p,u,v,w,e,y):
    # Un filet de lumière dans une fracture scellée, distincte du chemin
    # praticable sous le logis. Le grand axe reste accessible debout.
    r=g.r
    t=p+v*e
    demi=.137
    for s in [-1,1]:
        a=t+u*((w+demi)*.5)*s+v*.226
        bloc(o,c,a+Y*(y*.5),(w-demi,y,.452),DEVERS,ROC,u,.0)
        for j in range(8):
            q=t+u*s*(.274+r.uniform(.062,.134))+Y*(.245+j*.551)-v*.103
            moellon(d,q,.443,r.uniform(.457,.578),.551,u,r.choice([CENDRE,PIERRE,PLAQUE]),.074,j)
        for k in range(4):
            q=t+u*s*(1.057+k*.969)
            h=r.uniform(1.47,3.86)
            a=q+Y*(h*.5)-v*.263
            moellon(o,a,.949,h,.638,u,ETAIN,.114,k+28.,ROC)
            c.bloc(a,(.923,h*.993,.622),PLAQUE,PLEIN,equerre(u))
        # Une vue dérobée à travers la roche. Les deux colonnes lumineuses
        # donnent à lire la profondeur derrière les deux ouvertures.
        bloc(o,None,t+u*(demi+.377)*s+v*1.65+Y*1.064,
             (.754,2.18,3.307),PLAQUE,ROC,u,.0)
        bloc(o,None,t+u*(demi+.377)*s+v*4.4+Y*.322,
             (.754,.657,2.206),LIMON,ROC,u,.0)
        for j in range(3):
            q=t+u*s*(2.44+j*.836)-v*1.143
            rocaille(d,r,q,.746)
            if j%2==0:
                falaises(d,q,u,v,r,["73d8de","3c878c","386692"],.513)
    bloc(o,c,t+Y*(1.035+y*.5)+v*.196,(.307,y-2.07,.399),PLAQUE,BLOC,u,.0)
    bloc(o,None,t+Y*2.381+v*1.647,(1.423,.622,3.295),PLAQUE,ROC,u,.0)
    bloc(o,None,t+Y*1.532+v*4.377,(1.521,1.844,2.254),LIMON,ROC,u,.0)
    bloc(o,None,t-Y*.17+v*2.75,(1.094,.34,5.51),ETAIN,GRÈS,u,.0)
    bloc(o,None,t+v*5.511+Y*.691,(.694,1.432,.193),CIEL,LAMPE,u,.0)
    g.eclairer(t+v*.711+Y*.71,"59effd",5.2,2.23)
    g.eclairer(t+v*4.536+Y*.259,"a3fddc",3.41,1.991)


def trappe(g,o,d,c,p,u,v,w,e,y):
    # Les barres et le cadre étroit protègent le vide. L'intérieur du cadre
    # porte son propre fond sombre et les deux extrémités de chaîne.
    r=g.r
    t=p+v*(e-2.174)
    bloc(o,c,t+Y*.137,(3.727,.272,3.268),PLAQUE,FER,u)
    q=t+Y*.276
    pale(d,q,u,-v,3.321,2.882,"141824",ÉMAIL)
    for s in [-1,1]:
        d.bloc(q+u*s*1.69,(.174,.193,3.24),BRONZE,GRAVURE,equerre(u))
        d.bloc(q+v*s*1.473,(3.476,.198,.176),BRONZE,GRAVURE,equerre(u))
        for j in range(9):
            disque(d,q+u*s*1.688+v*(j-4)*.337+Y*.108,Y,.042,.034,OR,LAITON,8)
        m=q+u*s*1.541+v*.823
        for j in range(ceil((y-.241)/.174)):
            anneau(d,m+Y*.174*j,u if j%2 else v,Y,.088,.023,ETAIN,FER,9,rayon_v=.136)
        o.bloc(t+u*s*1.614+Y*(y-.271),(1.2,.621,.914),FONCE,BOIS,equerre(u))
    for j in range(8):
        d.bloc(q+u*(j-3.5)*.419+Y*.012,(.063,.118,2.865),LIMON,FER,equerre(u))
    for j in range(12):
        t0=q+u*(j-5.5)*.273+v*1.417
        o.bloc(t0+Y*1.199+v*.13,(.262,2.483,.153),CHENE,BOIS,equerre(u))
    for yy in [.163,1.272,2.288]:
        d.bloc(q+v*1.42+Y*yy,(3.313,.192,.119),ETAIN,FER,equerre(u))
        for j in range(8):
            disque(d,q+v*1.341+Y*yy+u*(j-3.5)*.413,v,.042,.037,OR,LAITON,7)
    oculus(d,q+v*1.323+Y*1.293,-u,.863,OCRE,ÉMAIL,8)
    for j in range(12):
        t0=q+v*r.uniform(-1.28,1.18)+u*r.uniform(-1.46,1.46)-Y*.063
        d.boule(t0,(.063,.072,.077),CIEL,LAMPE,8,4)
    for s in [-1,1]:
        a=p+v*(e-.713)+u*2.724*s
        baril(d,a,1.381,.515,12,True)
        c.fut(a,a+Y*1.37,.464,.464,PIERRE,PLEIN,9)
        rocaille(d,r,a-u*s*.241-v*.468,.451)


def lampes(g,o,d,c,p,u,v,w,e,y):
    r=g.r
    t=p+v*(e*.5)
    for j in range(5):
        a=t+v*((j-2)*2.113)+Y*(y-.442)
        o.bloc(a,(w*1.663,.226,.221),FONCE,BOIS,equerre(u))
        for k in range(9):
            q=a+u*(k-4)*1.242
            h=r.uniform(.931,2.131)+.982*abs(k-4)/4.
            col=r.choice(["ed8a56",VELIN,"ffc261","d46239","ffe897","8bd7d1"])
            suspension(g,d,q,u,h,col,r.uniform(.69,1.64),(k==2 or k==6) and j%2==0)
            for s in (-1,1):
                q0=q+u*.16*s
                d.bloc(q0,(.054,.256,.242),BRONZE,GRAVURE,equerre(u))
    for i in [1,2,3]:
        q=t+v*(e*.312)
        r0=1.38*i
        for j in range(i*16):
            a=q+radial(tau*j/(i*16))*r0
            if (a-q).dot(v)<-1.11: continue
            cierge(d,a,r,r.uniform(.746,1.77),r.random()<.923)
    oculus(d,p+v*(e-.207)+Y*2.861,-u,2.246,VELIN,LAMPE,16)
    g.eclairer(p+v*(e-.93)+Y*1.373,"fa9535",6.187,2.447,.192)


def pontons(g,o,d,c,p,u,v,w,e,y):
    r=g.r
    for s in [-1,1]:
        q=p+u*(s*3.181)+v*(e*.469)
        for i in range(29):
            a=q+v*(i-14)*.39
            if r.random()>.17:
                d.bloc(a+Y*.157,(1.471,.139,.361),r.choice([CHENE,FONCE,OCRE]),BOIS,equerre(u))
        c.bloc(q+Y*.114,(1.446,.227,11.311),PIERRE,PLEIN,equerre(u))
        for i in range(7):
            a=q+v*(i-3)*1.801+u*.778*s
            h=1.462 if i%2 else .853
            o.fut(a,a+Y*h,.166,.152,CHENE,BOIS,10)
            c.fut(a,a+Y*h,.141,.15,PIERRE,PLEIN,8)
            for j in range(3): disque(d,a+Y*(h-.059-.043*j),Y,.169,.034,BRONZE,GRAVURE,9)
            if i%2: lanterne(d,a+Y*(h+.321),u,.973,"8cdbb5")
        t=p+v*(e-.451)+u*(s*1.667)
        colonne(o,c,t,.516,4.632,PIERRE,n=12)
        brasier(g,d,c,t-v*1.353,.823,True)
        for j in range(5):
            q=p+u*(w-.224)*s+v*(1.712+2.945*j)
            o.bloc(q+Y*1.834,(.873,.164,2.729),ETAIN,GRÈS,equerre(u))
            d.poutre(q+Y*.976,q+Y*1.751-u*s*.674,.147,BRONZE,GRAVURE)
    t=p+v*(e-.163)+Y*2.192
    cintre(o,t,-u,-v,1.792,1.871,.347,.442,PIERRE,n=16,claveaux=True)
    for j in range(8):
        q=t+u*(j-3.5)*.394-Y*2.19
        d.poutre(q,q+Y*(4.029-abs(j-3.5)*.247),.069,FER_NOIR,FER)
    rocaille(d,r,p+v*(e-1.14),1.334)


def geodes(g,o,d,c,p,u,v,w,e,y):
    r=g.r
    teintes=["6744ac","563b8a","9c63cc","acaddf","76a6b0"]
    for s in (-1,0,1):
        a=p+v*(e-1.189-.697*abs(s))+u*s*2.186
        rocaille(d,r,a,1.359)
        falaises(o,a,u,v,r,teintes,1.528-.479*abs(s))
        bloc(d,c,a+Y*.326,(2.793,.746,1.659),PLAQUE,ROC,u,.156)
        g.eclairer(a+Y*1.651-v*.937,"ab94f8",4.99,1.136,.16)
        for k in range(13):
            q=a+v*r.uniform(-1.144,-.51)+u*r.uniform(-1.1,1.079)
            moellon(d,q+Y*.224,.376,.377,.411,u,r.choice(teintes),.07,k,ÉMAIL)
    for sign in (-1,1):
        a=p+u*(w-1.413)*sign+v*e*.46
        falaises(d,a,v,-u*sign,r,teintes,.871)
        bloc(d,c,a+Y*.331,(1.076,.69,2.127),LIMON,ROC,u,.156)
        for j in range(12):
            q=p+u*(w-.94)*sign+v*r.uniform(1.34,e-1.31)
            ronce(d,q+Y*(y-.07),v,-u*sign,r.uniform(.748,2.131),r,.019,
                  ("419078","487751","3e655f","609978"))


def phases(g,o,d,c,p,u,v,w,e,y):
    t=p+v*(e-.327)+Y*2.514
    for s in [-1,0,1]:
        rayon=2.094-.677*abs(s)
        a=t+u*4.009*s
        oculus(d,a,-u,rayon,"ffdf88" if s==0 else "67d4dd",ÉMAIL,16)
        for j in range(36):
            b=-u*cos(j*tau/36)+Y*sin(j*tau/36)
            q=a+b*(rayon*1.112)-v*.119
            d.bloc(q,(.159,.176,.186),BRONZE,GRAVURE,equerre(u))
        # Un disque noir décentré entame la surface lumineuse, du croissant
        # de gauche à celui de droite. Le cabochon reste apparent au centre.
        disque(d,a-v*.304,v,rayon*.53,.123,"d5af74",LAMPE,30)
        if s:
            disque(d,a-v*.403+u*.284*s,v,rayon*.491,.082,PLAQUE,ÉMAIL,30)
        disque(d,a-v*.482,v,.098,.126,BRONZE,LAITON,10)
        g.eclairer(a-v*.813,"f4c078",4.119,1.417,.07)
    q=p+v*e*.701
    for j in [-1,0,1]:
        a=q+u*1.881*j
        for k,(ray,h,col) in enumerate([(1.,.186,PIERRE),(.787,.143,DEVERS),(.71,.079,BRONZE)]):
            disque(o,a+Y*(.109+.14*k),Y,ray,h,col,GRÈS if k<2 else GRAVURE,18)
        c.fut(a,a+Y*.411,.947,.76,PIERRE,PLEIN,13)
        rosace(d,a+Y*.447,u,-v,.574,ETAIN,LAITON,9)


def carriers(g,o,d,c,p,u,v,w,e,y):
    r=g.r
    for i in range(-3,4):
        t=p+u*1.247*i+v*(e-r.uniform(.73,1.363))
        h=r.uniform(1.662,3.567)
        bloc(o,c,t+Y*h*.5,(1.13,h,.539),PIERRE,GRÈS,u,.065)
        assise(d,t+Y*.221,(1.249,.431,.824),CENDRE,GRÈS,u)
        for s in [-1,1]:
            q=t+u*s*.461-v*.278
            d.bloc(q+Y*(h*.5),(.068,h-.212,.117),NACRE,GRÈS,equerre(u))
        for j in range(7):
            a=t-v*.283+Y*(.56+.144*j)+u*r.uniform(-.089,.091)
            pale(d,a,-u,Y,r.uniform(.27,.691),.018,LIMON,GRÈS)
        if i%2==0:
            rosace(d,t+Y*(h-.392)-v*.297,-u,Y,.251,PONCE,ÉMAIL,6)
        rocaille(d,r,t-v*.643,.63)
    for s in [-1,1]:
        t=p+u*s*2.667+v*e*.363
        caisse(d,t,(1.263,.822,2.014),u,False,FONCE)
        c.bloc(t+Y*.404,(1.263,.818,2.014),PIERRE,PLEIN,equerre(u))
        q=t+Y*.862
        assise(d,q,(1.376,.123,2.157),CENDRE,GRÈS,u)
        for j in range(9):
            b=q+Y*.083+v*(j-4)*.154
            d.poutre(b-u*.293,b+u*r.uniform(.047,.366),.044,ETAIN,FER)
            d.poutre(b-u*.439,b-u*.183,.061,r.choice([CHENE,FONCE,OCRE]),BOIS)
        for j in range(4): cierge(d,q+v*.921+u*(j-1.5)*.216+Y*.061,r,.872)
        g.eclairer(q+Y*.559+v*.769,"ffb65c",3.361,1.046,.36)


def couronnes(g,o,d,c,p,u,v,w,e,y):
    r=g.r
    q=p+v*e*.673
    for s in [-1,1]:
        t=q+u*s*2.912
        colonne(o,c,t,.769,y-.169,PIERRE,False,16,True)
        a=t+Y*(3.069+.428*s)
        for h,ray,ep,col in [(.0,1.78,.084,BRONZE),(.104,1.711,.053,CIEL),(.313,1.756,.079,ETAIN)]:
            anneau(o,a+Y*h,u,v,ray,ep,col,LAMPE if col==CIEL else LAITON,26)
        for k in range(16):
            z=radial(k*pi/8)
            b=a+z*1.77
            if k%4==0:
                d.fut(b,t+Y*(y-.472),.021,.021,BRONZE,GRAVURE,6)
            d.poutre(b,b+Y*.51,.061,BRONZE,GRAVURE)
            d.fut(b+Y*.456,b+Y*(.942-.247*(k%2)),.099,.003,CIEL if k%2 else NACRE,LAMPE,6)
            grelot(d,b-Y*.364,Y.cross(z),z,.993)
        for j in range(24):
            b=t+radial(j*pi/12)*1.391
            cierge(d,b,r,r.uniform(.647,1.634))
        g.eclairer(t-v*.912+Y*3.727,"6affdb",6.454,1.947)
        t0=t-v*2.294
        disque(o,t0+Y*.071,Y,.768,.144,ETAIN,GRÈS,14)
        oculus(d,p+v*(e-.241)+u*4.761*s+Y*2.426,-u,1.436,"82c6dc",ÉMAIL,12)
    a=p+v*(e-.296)+Y*3.004
    oculus(o,a,-u,2.61,CIEL,LAMPE,16)
    for j in range(8):
        t=p+v*(e-1.63)+u*(j-3.5)*.623
        assise(d,t+Y*.142,(.639,.287,1.006),CENDRE,GRÈS,u,.054)
        pot(d,t+Y*.286,.193,.48,r.choice([SEL,ETAIN,BRONZE]),True,10)


def vigie(g,o,d,c,p,u,v,w,e,y):
    r=g.r
    for s in (-1,0,1):
        q=p+v*(e-1.061)+u*s*2.107
        h=3.733-.536*abs(s)
        bloc(o,c,q+Y*h*.5,(1.358,h,.817),PLAQUE,BLOC,u)
        col=["ed6426","ffcb53","5cf3b6"][s+1]
        for j in range(4):
            t=q+Y*(.573+j*.624)-v*.454
            disque(d,t,v,.299,.113,BRONZE,GRAVURE,14)
            disque(d,t-v*.071,v,.221,.112,col,LAMPE,14)
            rosace(d,t-v*.143,-u,Y,.224,OR,LAITON,6)
        a=q+Y*(h+.353)
        grelot(d,a,u,v,1.57,BRONZE)
        d.fut(a+Y*.5,q+Y*y,.034,.034,FER_NOIR,FER,6)
        g.eclairer(q-v*1.196+Y*2.16,col,3.386,1.447,.066)
    for s in [-1,1]:
        a=p+u*2.726*s+v*e*.481
        for j in [-1,0,1]:
            t=a+v*.846*j
            baril(d,t,1.024,.379,11,j==0)
            c.fut(t,t+Y*1.021,.362,.362,PIERRE,PLEIN,9)
            if j: lanterne(d,t+Y*1.369,u,.977,TORCHES[9])


ACTIVITES=(offrandes,faille,trappe,lampes,pontons,geodes,phases,carriers,couronnes,vigie)


def construire(racine,nom):
    g=Fabrique(nom,"karluin",racine)
    points=lire(racine)
    for k,i in enumerate(CAVEAUX):
        origine,axe,l,w,e,genre=caveau(points,i)
        assert VOIES[k]==genre
        v=point(*axe)
        u=Y.cross(v)
        p=point(*origine)+v*profil(i)[0]
        t=p+v*l
        cle="caveau%02d"%k
        o,c=paire(g,cle,"Caveau%02d"%k)
        d=g.lot(cle,"ProcheNiche%02d"%k)
        avancee(g,o,d,c,p,u,v,l,k)
        y=chambre(g,o,d,c,t,u,v,w,e,k)
        ACTIVITES[k](g,o,d,c,t,u,v,w,e,y)
        g.ajouter(cle,o,d,c)
    g.finir(t,14.,enterrés=list(g.limites))
