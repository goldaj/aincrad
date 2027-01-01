"""Une salle d'alidade dans la cavité latérale du conduit du 004."""
from rovia_voute import *
from gradins_blender import gradins, balustrade

# Les graduations sont des repères graphiques. Cette sphère ne donne
# ni l'heure du lieu ni une direction de navigation dans les récits.
AMBRE="ffc269"
BRUN="785039"
BLEU="2a536d"
VERT="43837d"
CUIVRE_ROUGE="b76244"
SABLE="c8b992"
JAUNE="e6b866"


def sphère(g):
    cle="alidade"
    o=g.lot(cle,"CercleDesMarees","Régulateur",True)
    p=point(0.,0.,0.)
    # Un grand cercle en laiton denté, avec son limbe d'émail gravé.
    for rayon,r,e,t in [(3.961,.079,.0,OR),(3.771,.054,.084,CUIVRE_ROUGE),(3.622,.073,.06,AMBRE)]:
        anneau(o,p-Z*e,X,Y,rayon,r,t,LAITON,112)
    for k in range(120):
        a,b=k*tau/120.,(k+1)*tau/120.
        u,v=X*cos(a)+Y*sin(a),X*cos(b)+Y*sin(b)
        w=-X*sin(a)+Y*cos(a)
        o.face([u*3.989,u*3.58,v*3.58,v*3.989],BLEU if (k//10)%2 else VERT,ÉMAIL)
        h=.31 if k%10==0 else .222 if k%5==0 else .119
        o.bloc(u*(3.92-h*.5)-Z*.064,(h,.039,.036),LAIT,GRÈS,(u,w,Z))
        o.taille_douce(u*4.029,(.232,.119,.172),OR,LAITON,(u,w,Z),k=2,coupe=.024)
        if k%10==0:
            t=u*3.436-Z*.094
            disque(o,t,Z,.242,.067,BRUN,CUIVRE,13)
            disque(o,t-Z*.063,Z,.189,.119,AMBRE,LAMPE,13)
            disque(o,t-Z*.126+w*(.196*cos(a)),Z,.127,.013,BLEU,ÉMAIL,13)
        if k%15==0:
            o.poutre(p,-Z*.014+u*3.771,.061,OR,LAITON,.126)
            o.courbe([u*1.17,u*1.577+w*.394,u*2.7+w*.646,u*3.767+w*.283],
                     [.086,.061,.04,.021],CUIVRE_ROUGE,CUIVRE,7)
            o.boule(u*2.56-Z*.081,(.171,.17,.184),LAIT,GRÈS,9,5)
    disque(o,p,Z,.759,.47,BLEU,ÉMAIL,21)
    for k in range(16):
        a=tau*k/16
        u,w=X*cos(a)+Y*sin(a),-X*sin(a)+Y*cos(a)
        t=u*(1.834 if k%2==0 else 1.316)-Z*.361
        q=u*.89-Z*.334
        for s in (-1,1):
            o.face([q+u*.16,t,q+w*s*.174],OR if s==1 else AMBRE,LAITON)
        o.poutre(u*.43-Z*.27,t,.067,OR,LAITON)
    anneau(o,-Z*.239,X,Y,.773,.123,OR,LAITON,32)
    o.boule(-Z*.279,(.663,.663,.504),"ffba55",LAMPE,30,17)
    anneau(o,-Z*.642,X,Y,.499,.033,LAIT,GRÈS,32)
    for a in (.28,-.35):
        b=Y*cos(a)+Z*sin(a)
        anneau(o,p,X,b,3.396,.061,JAUNE,LAITON,76)
        q=X*cos(.58)*3.396+b*sin(.58)*3.396
        o.boule(q,(.196,.196,.196),VERT,ÉMAIL,13,7)
    g.ajouter(cle,o)


def araignee(o,p,u,v):
    """Chaînes fines, bobèches et lames d'ardoise sous les feux."""
    disque(o,p,Y,.914,.063,BLEU,FER,18)
    disque(o,p-Y*.086,Y,.731,.136,CUIVRE_ROUGE,CUIVRE,18)
    anneau(o,p+Y*.037,u,v,.924,.071,OR,LAITON,27)
    for i in range(8):
        d=u*cos(i*tau/8)+v*sin(i*tau/8)
        q=p+d*.926
        o.fut(q+Y*.043,q+Y*.39,.104,.047,LAIT,GRÈS,7)
        o.boule(q+Y*.431,(.063,.139,.063),AMBRE,LAMPE,7,5)
        if i%2==0:
            t=p+Y*1.551
            for k in range(10):
                a=d if k%2==0 else Y.cross(d)
                centre=q.lerp(t,(k+.5)/10)
                anneau(o,centre,a,(t-q).normalized(),.049,.011,BRUN,FER,7,rayon_v=.102)
    o.fut(p+Y*1.48,p+Y*5.1,.041,.046,BRUN,FER,7)
    lanterne(o,p-Y*.52,u,1.64,"ffd35d")


def colonne(o,c,q,u,v,e=1.,h=12.78):
    axes=equerre(u)
    c.bloc(q+Y*(.5*h-1.),(e*1.129,h+2.,e*1.129),MUR,PLEIN,axes)
    for y,r,t,teinte in [(-.42,1.01,2.4,BLEU),(.82,1.,.276,SABLE),(1.051,.912,.148,JAUNE),
                          (1.398,.841,.55,LAPIS),(1.771,.758,.154,OR),(1.991,.681,.394,LAIT),
                          (2.247,.728,.107,OR),(h-1.11,.782,.161,OR),(h-.731,.851,.557,SABLE),
                          (h-.48,.95,.117,JAUNE),(h-.226,1.077,.29,BLEU)]:
        disque(o,q+Y*y,Y,r*e,t,teinte,GRÈS if teinte!=OR else LAITON,12)
    o.fut(q+Y*1.77,q+Y*(h-.851),e*.644,e*.565,LAPIS,GRÈS,14)
    for k in range(12):
        n=u*cos(k*tau/12)+v*sin(k*tau/12)
        i=Y.cross(n)
        o.fut(q+n*.607*e+Y*1.985,q+n*.53*e+Y*(h-.85),e*.094,e*.071,VERT,GRÈS,7)
        t=q+n*.66*e+Y*(h-1.339)
        o.courbe([t-Y*.372,t,t+n*.331,t+Y*.278+n*.34,t+Y*.272+n*.13,t+Y*.201+n*.124],
                 .084,JAUNE,CUIVRE,7)
        o.boule(t+n*.114-Y*.246,(.113,.119,.119),OR,LAITON,6,4)
        if k%3==0:
            rosace(o,q+Y*1.38+n*.848*e,-i,Y,.26,LAIT,nb=8)


def palier(o,c,p,u,v,w,l,*,rive_aval=True):
    axes=equerre(u)
    c.bloc(p-Y*1.985,(w,3.97,l),SABLE,PLEIN,axes)
    o.bloc(p-Y*2.241,(w,4.413,l),BLEU,BLOC,axes)
    nb=max(1,round(w/1.531))
    n=max(1,round(l/1.612))
    for k in range(nb):
        for j in range(n):
            t=p+u*((k+.5)/nb-.5)*w+v*((j+.5)/n-.5)*l
            chaux=melange(SABLE if (k+j)%2==0 else LAIT,.79+.137*sin(k*7.3401+j*2.843))
            o.bloc(t-Y*.087,(w/nb-.009,.174,l/n-.009),chaux,GRÈS,axes)
    for s in (-1,1):
        for a,b,x,z in [(u,v,w,l),(v,u,l,w)]:
            q=p+a*(x*.5)*s
            # La traverse aval habille déjà les deux raccords sur toute sa largeur.
            if rive_aval or a is u or s<0:
                for y,e,k in [(-.12,.143,LAIT),(-.27,.093,OR),(-.43,.249,VERT),(-.617,.091,BLEU)]:
                    o.poutre(q-b*z*.5+Y*y,q+b*z*.5+Y*y,e,k,GRÈS,.087)
            for k,ton in [(.179,BLEU),(.238,OR),(.304,VERT)]:
                t=q-a*(k*s)+Y*.004
                o.poutre(t-b*(z*.5-k),t+b*(z*.5-k),.021,ton,ÉMAIL,.054)


def rose(o,p,u,v):
    """Le huit des vents au débouché du grand degré."""
    for k in range(48):
        a,b=k*tau/48.,(k+1)*tau/48.
        x,z=u*cos(a)+v*sin(a),u*cos(b)+v*sin(b)
        o.face([p,p+z*2.079,p+x*2.079],BLEU if (k//3)%2 else VERT,ÉMAIL)
        o.face([p+z*2.056,p+z*2.284,p+x*2.284,p+x*2.056],OR if k%2 else BLEU,GRÈS)
    for k in range(16):
        a=k*tau/16.
        x,z=u*cos(a)+v*sin(a),-u*sin(a)+v*cos(a)
        t=p+Y*.021
        r=t+x*(1.934 if k%2==0 else 1.262)
        for s in (-1,1):
            q=t+x*.536+z*s*.236
            o.face([t,r,q] if s<0 else [t,q,r],LAIT if s==1 else JAUNE,ÉMAIL)
    for rayon,ton in [(.47,JAUNE),(2.064,LAIT),(2.25,OR)]:
        anneau(o,p+Y*.018,u,v,rayon,.034,ton,LAITON,48)

def marees(sortie):
    g=Fabrique("Marees004","rovia",sortie)
    r=g.r
    b=Bief(Relief(sortie),11)
    cle="sous_greve_astrolabe"
    o=g.lot(cle,"CadranDesMarees")
    c=g.contact(cle,"Marees")
    m=g.lot(cle,"CristauxDuBassin")
    p,avant,diagonale=axe(b,1560.)
    u,v=-avant,diagonale
    axes=equerre(u)
    def pt(x,y,z):
        return p+u*x+Y*(y-1.)+v*z
    # Débarcadère pour une proue au ras du premier ressaut.
    ligne=[pt(0,y,z) for z,y in [(5.62,1.14),(7.81,1.29),(9.,1.29),
                                 (12.52,2.411),(13.91,2.411),(17.2,3.376)]]
    marches=gradins(o,c,ligne,5.47,teinte=SABLE,socle=BLEU,nez=LAIT,bas=-2.73)
    palier(o,c,pt(0,3.376,20.7),u,v,24.3,7.)
    rose(o,pt(0,3.384,20.733),u,v)
    for s in (-1,1):
        balustrade(o,c,marches[1:],s*2.613,pierre=VERT,main=AMBRE)
        palier(o,c,pt(9.341*s,3.376,31.12),u,v,5.618,13.84,rive_aval=False)
        t=pt(2.789*s,1.18,6.531)
        o.fut(t-Y*1.04,t+Y*1.119,.243,.212,VERT,GRÈS,9)
        c.fut(t-Y*.39,t+Y*1.09,.224,.19,FONCE,PLEIN,9)
        for h in (.18,.272,.871,1.084):
            disque(o,t+Y*h,Y,.291,.083,OR,LAITON,10)
        cable(o,t+Y*1.117,pt(2.61*s,2.39,7.82),.24,.027,CORDAGE,11,2)
        for j in range(3):
            y=(1.571,2.38,3.37)[j]
            z=(7.11,12.822,16.889)[j]
            pied=pt(s*3.51,y,z)
            disque(o,pied-Y*1.873,Y,1.072,3.868,BLEU,GRÈS,11)
            c.fut(pied-Y*2.417,pied+Y*.321,1.031,1.058,MUR,PLEIN,10)
            disque(o,pied+Y*.127,Y,1.117,.174,OR,LAITON,11)
            disque(o,pied+Y*.271,Y,.948,.121,SABLE,GRÈS,11)
            druse(m,pied+Y*.202,Y,r,1.46 if j==2 else .93,BLEUES,11)
            g.eclairer(pied+Y*1.267,"71e5fc",5.861,1.74,.346)
        # Les galeries latérales encadrent la sphère jusqu'au retour.
        for j in range(5):
            z=13.+6.*j
            q=pt(13.71*s,1.02,z)
            colonne(o,c,q,u,v,.961,12.992)
            if j<4:
                cintre(o,q+v*3.+Y*9.671,v,-u,2.519,2.893,.533,1.072,LAIT,GRÈS,19,claveaux=True)
                cintre(o,q+v*3.+Y*9.671,v,-u,2.379,2.773,.186,1.237,JAUNE,LAITON,18)
                o.bloc(q+v*3.+Y*13.127,(1.846,.396,6.2),BLEU,BLOC,axes)
                o.bloc(q+v*3.+Y*13.369,(1.973,.238,6.2),OR,LAITON,axes)
                araignee(o,q+v*3.+Y*7.37,u,v)
                g.eclairer(q+v*3.+Y*6.86-u*s,"ffad51",11.861,3.87,.31)
            if j in (1,3):
                a=pt(11.13*s,3.376,z)
                for hauteur,rayon,ton in [(.161,.64,BLEU),(.432,.48,SABLE),(.831,.293,VERT),
                                           (1.273,.497,OR),(1.389,.761,BLEU)]:
                    disque(o,a+Y*hauteur,Y,rayon,.226 if hauteur!=.831 else .784,ton,GRÈS,11)
                c.fut(a,a+Y*1.693,.677,.664,MUR,PLEIN,8)
                druse(m,a+Y*1.358,Y,r,.911,DORÉES,13)
        for k in range(7):
            a=pt(s*9.64,.114,k*4.221+5.23)
            if k>2: a+=u*s*7.679
            h=r.uniform(2.346,8.398)
            o.fut(a-Y*1.31,a+Y*.96,1.61,1.46,VERT,ROC,9)
            druse(m,a,Y-u*s*.183,r,h,r.choice((BLEUES,VIOLETTES)),r.randint(7,12))
            c.fut(a,a+Y*h*.72,1.696,.714,MUR,PLEIN,8)
        q=pt(s*6.317,1.,29.78)
        colonne(o,c,q,u,v,.867,13.81)
        for j in range(4):
            q0=pt(s*(3.92+j*1.98),3.431,24.146)
            o.fut(q0,q0+Y*.84,.14,.12,VERT,GRÈS,9)
            disque(o,q0+Y*.767,Y,.163,.088,JAUNE,LAITON,10)
            o.boule(q0+Y*.92,(.177,.179,.172),OR,LAITON,9,6)
            if j>0: cable(o,q0+Y*.738,q0-u*(s*1.98)+Y*.738,.368,.019,JAUNE,n=9)
    palier(o,c,pt(0,3.376,39.161),u,v,24.3,2.242)
    # Bassin demi-circulaire à balustres. Le disque ne porte pas le joueur.
    cadran=pt(.0,9.538,29.78)
    h=cadran-Y*8.46
    for rayon,ton in [(5.87,BLEU),(5.65,OR),(4.4,VERT),(3.46,AMBRE),(2.47,LAIT)]:
        anneau(o,h,u,v,rayon,.189,ton,LAITON,56)
    cintre(o,cadran,u,v,5.51,4.78,.778,1.34,SABLE,GRÈS,35,cle=.37,claveaux=True)
    cintre(o,cadran,u,v,5.413,4.716,.226,1.596,VERT,ÉMAIL,39)
    for j in range(15):
        a=(j+.5)*pi/15.
        t=cadran+u*(5.842*cos(a))+Y*(5.161*sin(a))-v*.764
        disque(o,t,v,.224,.233,BLEU,ÉMAIL,10)
        rosace(o,t-v*.132,-u,Y,.194,AMBRE,LAITON,8)
    o.fut(cadran-u*6.11,cadran+u*6.11,.149,.149,OR,LAITON,12)
    anneau(o,cadran,u,v*.967+Y*.255,4.97,.111,CUIVRE_ROUGE,CUIVRE,72)
    for k in range(16):
        a=tau*k/16.
        t=cadran+u*cos(a)*4.97+(v*.967+Y*.255)*sin(a)*4.97
        o.boule(t,(.152,.152,.152),LAPIS if k%2 else AMBRE,ÉMAIL if k%2 else LAMPE,9,6)
    g.eclairer(cadran-v*2.4,"ffca67",16.293,15.416,.27)
    g.eclairer(pt(0.,6.37,14.4),"ffd699",13.616,4.619)
    g.eclairer(pt(-3.886,4.32,27.258),"53ebff",12.859,11.46,.17)
    g.eclairer(pt(4.392,4.31,28.432),"63cdff",15.446,12.664,.19)
    g.eclairer(pt(0.,14.1,30.398),"ffc069",12.872,6.191)
    g.ajouter(cle,o,c,m)
    sphère(g)
    g.finir(tuple(cadran),36.,roues={cle:["alidade","CercleDesMarees",*cadran,angle(u),.07854]})
