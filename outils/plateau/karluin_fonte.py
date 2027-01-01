"""Les deux descentes des fondeurs sous le vieux château.

La galerie haute recoupe la chaussée de l'est sous un vrai pont. Une
seconde volée amène plus bas dans la fonderie des cloches. Les deux salles
sont des propositions distinctes du réseau de la ville à l'ouest.
"""
from karluin_vieux import *

ROUILLE_NOIRE="542f32"
ECAILLE="4c8986"
AMBRE_VERRE="f6be69"
LAQUE="7d3842"


def entree(g,o,d,c,r):
    # La trémie du terrain est exactement 5 x 25 m. La route des fouilles
    # la traverse sur les douze mètres couverts de l'extrémité nord.
    p=point(1285.,COUR,3506.)
    bloc(o,c,p-Y*.395,(5.,.79,12.),BAZAN,BLOC,X,0.)
    coutures(d,p,X,5.,12.,PAVES,r)
    for s in (-1,1):
        a=point(1285.+s*2.489,COUR,3512.011)
        b=a+Z*13.
        rambarde(o,c,a,b,1.678,FER_NOIR,1.161)
        for k,t in enumerate((a+X*s*.477,b+X*s*.477)):
            colonne(o,c,t,.467,2.073,MORTIER,n=12)
            disque(o,t+Y*2.074,Y,.587,.171,ETAIN,GRÈS,12)
            lanterne(d,t+Y*2.837,X,1.821,AMBRE_VERRE,FER_NOIR)
            g.eclairer(t+Y*2.929,AMBRE_VERRE,8.72,2.387)
    rambarde(o,c,point(1282.51,COUR,3512.),point(1287.49,COUR,3512.),1.81,ETAIN)
    # Deux piles gravées. Les pieds restent à l'extérieur de l'ouverture.
    arc(g,o,d,c,point(1285.,COUR,3526.791),X,5.86,8.391,2.832,r,lampe=1)
    for s in (-1,1):
        t=point(1285.+s*3.823,COUR+5.733,3528.534)
        flamme(d,t,X,Z,1.442,3.187,GRENAT,OR_FANE,.183)
        lierre(d,t+Y*2.521-X*s*.644,X,Z,r,3.57,1.932,brins=4)
    t=point(1285.,COUR+8.441,3526.791)
    disque(o,t+Y*.341,Y,1.08,.756,ETAIN,GRÈS,10)
    cloche(o,d,t+Y*.716,.421)


def seuil(g,o,d,c,r):
    escalier_pierre(o,d,c,DESCENTE,PAVES,r,rives=())
    a=point(*DESCENTE[0].debut)
    b=point(*DESCENTE[0].fin)
    for s in (-1,1):
        u=Z*s
        # Le parement se poursuit sous la chaussée. Le décroché
        # de l'escalier laisse plus de trois mètres au-dessus des têtes.
        t=point(1285.+s*2.913,CLEFS,3512.5)
        bloc(o,c,t+Y*5.165,(25.,11.761,.827),BAZAN,BLOC,Z,0.)
        x=t-X*s*.418
        for j in range(10):
            q=x+Z*(j-4.5)*2.5
            for i in range(9):
                if i*1.193 < 1.249*j-.577: continue
                b0=q+Y*(.634+1.191*i)
                moellon(d,b0,2.493,1.178,.115,Z,r.choice(LITS),.041,i*j)
                if i%3==0:
                    d.bloc(b0-Y*.545,(2.495,.078,.157),ETAIN,GRÈS,equerre(Z))
        for i in range(4):
            q=a.lerp(b,(i+.513)*.25)+X*s*2.359
            lanterne_des_cours(g,o,d,q+Y*2.121,u,i,.824,froid=i>1,actif=(s==1)==(i%2==0))
        rambarde(o,c,a+X*s*2.246,b+X*s*2.246,2.,OR_FANE,.994)
    # Retour à la terre sur le petit côté sud, derrière la maçonnerie.
    bloc(o,c,point(1285.,43.,3525.338),(5.014,11.971,.666),BAZAN,BLOC,X,0.)
    for z in [3501.,3506.69,3511.49]:
        t=point(1285.,48.29,z)
        o.bloc(t,(5.011,.376,.487),ETAIN,GRÈS)
        cintre(d,t-Y*1.499,X,Z,2.417,1.257,.257,.679,MORTIER,GRÈS,14,claveaux=True)
    t=point(1285.,CLEFS,3498.67)
    arc(g,o,d,c,t,X,4.387,7.331,1.788,r,lampe=1)
    tablier(o,d,c,point(1285.,CLEFS,3497.89),X,5.,10.22,r)
    for s in (-1,1):
        chassis(o,d,c,point(1285.+s*2.907,CLEFS,3496.39),Z,7.217,7.433,.811,r,meurtrieres=True)
    bloc(o,c,point(1285.,CLEFS+7.771,3496.364),(6.,.692,7.184),BAZAN,BLOC,X,0.)
    # Au-dessus du palier souterrain, fermer l'ancien vide de terrassement.
    bloc(o,c,point(1285.,CLEFS+8.878,3501.5),(5.,3.104,3.),BAZAN,BLOC,X,0.)


def vitrail(o,d,q,u,r,k,grand=False):
    v=u.cross(Y)
    w=3.494 if grand else 2.441
    h=6.273 if grand else 4.169
    # Une baie de sous-sol ne doit jamais invoquer le trompe-l'œil
    # domestique des vitrines de façade. Le reflet reste dans le plomb.
    baie(o,q,u,w,h,MORTIER,"22424a",ÉMAIL,.076,12)
    p=q+v*.108
    for i in range(-2,3):
        x=i*w*.147
        axe=q+v*.067+u*x
        for j in range(7):
            y=(j+.41)*h*.121
            if abs(i)==2 and j==6: continue
            t=axe+Y*y
            a,b=w*.068,h*.056
            ton=("387782","31536d","9c7353","236267","4d5974","965242")[(j*3+i*5+k)%6]
            d.face([t-u*a,t-Y*b,t+u*a,t+Y*b],ton,ÉMAIL)
            if (i+j)%3==0:
                d.face([t-u*a+v*.007,t+v*.007,t+Y*b+v*.007],OR_FANE,LAITON)
        d.poutre(axe,axe+Y*h*(.891-.038*abs(i)),.024,BRONZE,LAITON)
    for s in (-1,1):
        t=p+u*s*w*.293
        d.poutre(t,t+Y*h*.792,.067,OR_FANE,LAITON)
        t=p+u*s*w*.467
        disque(d,t+Y*h*.391,Y,.102,h*.793,ETAIN,GRÈS,9)
    for j in range(3):
        t=p+Y*h*(.193+j*.272)
        s=1 if (k+j)%2 else -1
        col=(LAQUE,ECAILLE,OR_FANE,VERDIGRIS)[(k+j)%4]
        d.face([t-u*w*.237,t-Y*h*.123,t+u*w*.237,t+Y*h*.123],col,ÉMAIL)
        disque(d,t+v*.042,v,w*.081,.066,SEL_BLEU if s==1 else AMBRE_VERRE,LAMPE,8)
        anneau(d,t+v*.069,u,Y,w*.113,.027,OR_FANE,LAITON,10)
        for i in (-1,1):
            t0=t+u*w*i*.339
            d.bloc(t0,(.119,h*.173,.076),r.choice((ECAILLE,LAQUE,OR_FANE)),ÉMAIL,equerre(u))
    assise(o,p+Y*.012,(w+.27,.181,.466),ETAIN,GRÈS,u,.031)


def galerie(g,o,d,c,r):
    p=point(1271.,CLEFS,3489.77)
    salle(o,d,c,p,X,36.,6.02,7.46,PAVES,r)
    chassis(o,d,c,p-Z*3.374,X,36.169,7.471,.723,r)
    chassis(o,d,c,p+Z*3.374,X,22.966,7.471,.723,r)
    for s in (-1,1):
        chassis(o,d,c,p+X*s*18.287,Z,6.044,7.47,.585,r)
        chassis(o,d,c,p+X*s*17.249+Z*3.372,X,1.553,7.471,.723,r)
        t=p+X*s*17.963
        # La salle s'achève sur une porte de placard à chaque bout.
        vantail(o,t+Y*1.21,s*Z,3.784,3.574,ECORCE,OR_FANE,10,True,True)
        assise(o,t-X*s*.197+Y*1.216,(4.4,.136,.631),ETAIN,GRÈS,s*Z)
        for j in (-1,1):
            q=t+Z*2.029*j-X*s*.132
            d.bloc(q+Y*3.111,(.134,3.706,.179),OR_FANE,LAITON)
            rosace(d,q+Y*3.01-X*s*.113,s*Z,Y,.156,ETAIN,ÉMAIL,5)
        assise(o,t-X*s*.182+Y*4.947,(4.4,.22,.52),ETAIN,GRÈS,s*Z)
    for k in range(6):
        q=p+X*((k-2.5)*5.373)
        t=q-Z*3.003
        vitrail(o,d,t+Y*1.143,X,r,k)
        if k not in (0,5):
            vitrail(o,d,q+Z*3.003+Y*1.134,-X,r,k)
        if k%2:
            baladeuse(g,o,d,q+Y*3.871,Z,1.507,AMBRE_VERRE,3.589,9.37,2.963)
        else:
            g.eclairer(t+Y*2.73+Z*.883,SEL_BLEU,7.118,1.694)
    for j in range(5):
        t=p+X*((j-2.)*5.374)
        voute(o,None,t,Z,5.63,4.614,2.431,.837,7.437,BAZAN,15,.213)
        for s in (-1,1):
            q=t+Z*s*2.714
            colonne(o,c,q,.352,4.681,r.choice(CHAINE),False,12,True)
            f=q+Y*4.673-Z*s*.316
            disque(o,f,Z,.356,.169,OR_FANE,LAITON,10)
            d.bloc(f+Y*.448-Z*s*.133,(.123,1.384,.137),OR,LAITON)
            for x,h in ((.111,.731),(.097,.527),(.083,.32)):
                d.bloc(f+X*x+Y*h-Z*s*.14,(.289,.091,.149),OR,LAITON)
        for s in (-1,1):
            q=t+Y*.017+X*s*.135
            d.bloc(q,(.062,.018,5.66),OR_FANE,LAITON)

def degre(g,o,d,c,r):
    # La seconde descente passe sous la cour. Une lacune dans la corniche
    # donne une première vue sur le chevalet et la grande cloche.
    a=point(1257.,CLEFS,3494.39)
    tablier(o,d,c,a,X,5.87,3.22,r)
    bloc(o,c,a+Y*7.616,(6.37,.428,3.22),SUIE,BLOC,X,0.)
    escalier_pierre(o,d,c,ROTONDE,PAVES,r,bord=.277)
    for s in (-1,1):
        p=point(1257.+s*3.393,CLOCHE,3504.89)
        bloc(o,c,p+Y*8.371,(24.22,17.114,.923),BAZAN,BLOC,Z,0.)
    for j,tr in enumerate(ROTONDE):
        a,b=point(*tr.debut),point(*tr.fin)
        for t in (o,c): t.poutre(a+Y*7.726,b+Y*7.726,.736,SUIE,BLOC,6.122)
        for k in range(3):
            p=a.lerp(b,(k+.5)/3.)
            voute(o,None,p,X,5.723,4.264,1.98,.557,7.669,MORTIER,n=11,bande=.297)
            for s in (-1,1):
                q=p+X*2.813*s
                colonne(o,None,q,.226,4.373,ETAIN,n=10)
                t=q-X*s*.104
                if (k+j)%2==(s==1):
                    lanterne_des_cours(g,o,d,t+Y*2.519,Z*s,k,1.151,j==1)
                else:
                    disque(o,q+Y*2.821-X*s*.111,X,.349,.314,OR_FANE,LAITON,10)
            if k==1:
                chaine(d,p+Y*7.561,p+Y*4.273,.069)
                d.boule(p+Y*4.094,(.294,.532,.294),AMBRE_VERRE,FEU,9,7)
                anneau(d,p+Y*4.114,X,Y,.522,.047,OR_FANE,LAITON,17)
                g.eclairer(p+Y*3.851,AMBRE_VERRE,9.221,3.177)
    t=point(*ROTONDE[0].fin)
    bloc(o,c,t+Z*.78+Y*7.636,(6.131,.626,1.872),BAZAN,BLOC,X,0.)
    # Un tympan opaque ferme le vide au-dessus de la porte.
    p=point(1257.,CLOCHE,3517.356)
    bloc(o,c,p+Y*12.01,(7.61,9.982,.87),BAZAN,BLOC,X,0.)
    arc(g,o,d,c,p,X,5.67,7.66,1.103,r,lampe=1)


def cloche(o,d,p,e):
    # Lèvre retournée, faux cerveau, anse et battant. Le même profil à
    # petite échelle apparaît sur le couronnement de la cage d'escalier.
    courbe=[(0.,2.34),(.129,2.411),(.344,2.33),(.573,2.084),(.682,1.972),
            (1.143,1.764),(1.884,1.537),(2.916,1.397),(3.139,1.288),
            (3.341,.933),(3.382,.511),(3.474,.461)]
    if e<.334:
        # Petites pièces des tablettes. La même silhouette est tournée
        # sur dix pans sans les vingt-quatre anses de la grande cloche.
        forme=[(.0,2.411),(.471,2.267),(1.149,1.729),(2.883,1.401),(3.321,.87)]
        profil(d,p,X,Z,[(.0,y*e,.0,w*e,w*e) for y,w in forme],ECAILLE,CUIVRE,10)
        couronne(d,p+Y*.146*e,2.462*e,.154*e,OR_FANE,LAITON,10)
        anneau(d,p+Y*3.632*e,X,Y,.421*e,.124*e,BRONZE,LAITON,8)
        return
    profil(o,p,X,Z,[(.0,y*e,.0,w*e,w*e) for y,w in courbe],ECAILLE,CUIVRE,36)
    for y,w,h,ton in [(.073,2.403,.077,OR_FANE),(.203,2.406,.066,BRONZE),
            (.576,2.123,.067,OR),(.677,2.038,.052,OR_FANE),(1.793,1.596,.058,BRONZE),
            (2.749,1.464,.066,BRONZE),(2.863,1.452,.047,OR),(3.171,1.312,.091,OR_FANE)]:
        couronne(o,p+Y*y*e,w*e,h*e,ton,LAITON,40)
    for j in range(24):
        u=radial(j*tau/24.)
        v=u.cross(Y)
        t=p+(Y*2.297+v*1.464)*e
        o.fut(t-v*.099*e,t+v*.148*e,.139*e,.117*e,BRONZE,LAITON,8)
        disque(d,t+v*.141*e,v,.077*e,.037*e,SEL_BLEU if j%3==0 else LAQUE,
               LAMPE if j%3==0 else ÉMAIL,8)
        for s in (-1,1):
            t0=p+(v*1.811+Y*1.067)*e
            d.poutre(t0-u*s*.193*e,t0+Y*.354*e-v*.097*e,.044*e,OR_FANE,LAITON)
    for s in (-1,1):
        anneau(o,p+(X*.313*s+Y*3.567)*e,X,Y,.372*e,.098*e,OR_FANE,LAITON,18)
    disque(o,p-Y*.411*e,Y,.144*e,1.221*e,FER_NOIR,FER,10)
    o.boule(p-Y*1.021*e,(.326*e,.361*e,.326*e),BRONZE,LAITON,12,8)


def beffroi(g,o,d,c,eau,r):
    p=point(1257.,CLOCHE,3537.)
    # Les quatre culées plongent dans la cuve froide. Les deux carrés
    # concentriques laissent le chemin des fondeurs tourner autour du bain.
    assise(o,p+Y*.113,(15.94,.274,15.934),SUIE,GRÈS,X,.043)
    pale(eau,p+Y*.407,X,-Z,15.68,15.68,"468690")
    g.source(p+Y*.46,5.24,-17.29)
    for j in range(4):
        u=radial(j*pi*.5)
        v=u.cross(Y)
        t=p+v*7.912
        bloc(o,c,t+Y*.277,(16.522,.617,.718),MORTIER,BLOC,u,.034)
        assise(o,t+Y*.614,(16.576,.14,.814),MEULE,GRÈS,u,.025)
        for i in range(-4,5):
            q=t+u*i*1.697+v*.377+Y*.313
            disque(d,q,v,.164,.094,VERDIGRIS,ÉMAIL,9)
            disque(d,q+v*.052,v,.084,.093,OR_FANE,LAITON,6)
        rambarde(o,c,t+Y*.611-u*7.93,t+Y*.611+u*7.93,2.64,BRONZE,.737)
        a=p+v*5.271+u*5.271
        colonne(o,None,a,1.141,10.869,MORTIER,False,16,True)
        assise(o,a+Y*10.911,(3.264,.991,3.264),MEULE,GRÈS,X)
        assise(o,p+v*5.271+Y*11.917,(12.917,1.339,1.651),ECORCE,BOIS,u,.052)
        t=a+Y*11.014
        o.poutre(t+Y, p+Y*13.143,.873,CHOCOLAT,BOIS)
        # Deux aisseliers par montant, chacun rejoint son propre
        # sommier. Aucun bras ne s'élance au-delà de la pile d'angle.
        for axe in (u,v):
            q=a+Y*7.161
            o.poutre(q,q-axe*3.431+Y*4.434,.361,OR_FANE,LAITON)
            o.poutre(q+Y*.427,q-axe*3.333+Y*4.684,.351,ECORCE,BOIS)
        for h in (2.137,7.143,10.36):
            couronne(o,a+Y*h,1.278,.273,BRONZE,LAITON,16)
        disque(o,a+v*1.214+Y*2.176,v,.503,.163,FER_BRUNI,FER,10)
        chaine(d,a+Y*11.215,p+u*1.318+v*1.318+Y*10.837,.137)
        d.boule(a+Y*2.176+v*1.239,(.287,.367,.278),SEL_BLEU,FEU,10,7)
        g.eclairer(a+Y*2.561+v*1.923,SEL_BLEU,11.616,3.41)
    q=p+Y*3.281
    cloche(o,d,q,1.853)
    o.bloc(p+Y*10.117,(4.051,1.129,1.847),CHOCOLAT,BOIS)
    o.bloc(p+Y*12.881,(2.177,1.034,11.331),ECORCE,BOIS)
    o.poutre(p+Y*12.903-X*5.48,p+Y*12.903+X*5.48,.802,ECORCE,BOIS,1.607)
    for s in (-1,1):
        disque(o,p+Y*11.674+Z*5.271*s,Z,.549,2.533,BRONZE,LAITON,14)
    for i in (-1,1):
        o.poutre(p+X*i*1.505+Y*10.03,p+X*i*1.505+Y*12.913,.363,BRONZE,LAITON)
        roue(o,p+Z*i*5.941+Y*11.524,X,Y,1.921,12,0,True)
        g.eclairer(p+Z*i*5.348+Y*5.914,AMBRE_VERRE,11.736,4.812)
    for h,l in [(.441,4.932),(.456,3.916),(.447,2.462)]:
        anneau(o,p+Y*h,X,Z,l,.031,SEL_BLEU,LAMPE,42)

def fonderie(g,o,d,c,eau,r):
    p=point(1257.,CLOCHE,3537.)
    salle(o,d,c,p,X,40.,40.,16.917,PAVES,r,paver=False)
    beffroi(g,o,d,c,eau,r)
    for k in range(4):
        u=radial(k*pi*.5)
        v=u.cross(Y)
        t=p+v*20.319
        if k==2:
            for s in (-1,1):
                chassis(o,d,c,t+u*s*11.407,u,17.044,16.917,.694,r)
        else:
            chassis(o,d,c,t,u,40.641,16.917,.694,r)
        tablier(o,d,c,p+v*14.004,u,16.11 if k%2 else 39.9,11.947,r,PAVES,False)
        for j in range(5):
            n=(j-2.)*7.67
            q=t+u*n-v*.392
            if k!=2 or j!=2:
                vitrail(o,d,q+Y*6.418,-u,r,k+j,True)
                if j%2==0:
                    g.eclairer(q+Y*7.751-v*2.613,SEL_BLEU,12.12,2.658)
            if j in (1,3):
                # Râteliers de petits modèles de cloches. Les fonds de
                # chaque travée alternent bois sombre et cuivre poli.
                stand(o,d,c,q-v*.911,u,r,k+j)
            if j==2 and k!=2:
                vantail(o,q,-u,4.412,5.755,CHOCOLAT,BRONZE,12,True,True)
            if j<4:
                t0=t+u*(n+3.835)-v*6.176
                colonne(o,c,t0,1.139,12.14,r.choice(LITS),n=14,flutes=True)
                colonne(o,None,t0+v*5.389,.712,10.38,r.choice(CHAINE),n=10)
                voute(o,None,t0+v*2.739,v,5.349,9.82,2.37,1.53,16.921,BAZAN,11,.342)
                a=t0-v*1.287+Y*3.68
                lanterne_des_cours(g,o,d,a,-u,k,1.384,False)
                flamme(o,t0-v*1.149+Y*11.821,-u,-v,1.717,5.674,
                       LAQUE if j%2 else VERDIGRIS,OR_FANE,.183)
                voute(o,None,t0+u*3.835,u,7.67,11.41,3.813,1.781,16.904,BAZAN,13,.439)
        coin=p+u*13.987+v*13.987
        colonne(o,c,coin,1.37,12.331,ETAIN,n=12)
        # Ressaut de l'anneau central et caissons, sans ouverture sur
        # la couche de terrain au-dessus de la chambre.
        C=p+Y*16.646
        o.bloc(C+v*14.16,(28.42,1.414,2.777),MORTIER,BLOC,equerre(u))
        for j in (-1,1):
            # Les côtés opposés partagent la même poutre traversante.
            if k<2:
                t0=C+v*14.16+u*j*7.377
                o.poutre(t0,C-v*14.16+u*j*7.377,.984,MORTIER,BLOC,.867)
            caisse(d,t-X*.01-v*3.34+u*j*16.277,(1.917,1.391,1.732),u)
            c.bloc(t-X*.01-v*3.34+u*j*16.277+Y*.684,(1.917,1.39,1.732),PIERRE,PLEIN,equerre(u))
        q=p+u*10.331+v*10.331
        for s in (-1,1):
            t0=q+v*1.147*s
            d.bloc(t0+Y*.027,(.196,.037,3.738),OR_FANE,LAITON,equerre((u+v).normalized()))
    for r0 in (3.62,5.712,6.108):
        anneau(o,p+Y*16.15,X,Z,r0,.112,BRONZE,LAITON,36)
    couronne(o,p+Y*16.074,3.746,.74,SUIE,GRÈS,24)


def stand(o,d,c,p,u,r,k):
    v=u.cross(Y)
    for s in (-1,1):
        a=p+u*2.771*s
        axe_bois(o,d,a,u,4.551,.277,ECORCE)
    bloc(o,c,p+Y*1.944,(5.714,3.887,1.412),ECORCE,BOIS,u,.031)
    # Trois retours étroits appuyés sur le fond du dressoir.
    for j in range(3):
        q=p+Y*(.527+j*1.423)-v*.883
        assise(o,q,(5.859,.186,1.217),CHENE,BOIS,u,.034)
        c.bloc(q,(5.868,.209,1.28),PIERRE,PLEIN,equerre(u))
        for i in range(-2,3):
            t=q+u*i*1.138+Y*.108
            if (i+j+k)%3==0:
                pot(d,t,.323,.723,r.choice(ARGILES),True,9)
            else:
                e=.211 if i*j%2 else .162
                cloche(o,d,t,e)
    assise(o,p+Y*4.227-v*.331,(6.311,.41,2.089),ECORCE,BOIS,u,.067)


def construire(racine,nom):
    g=Fabrique(nom,"karluin",racine)
    r=Random(550613)
    for cle,objet,fonctions in (("fondeurs","EntreeFondeurs",[entree]),
                               ("clefs","ClefsDeVoute",[seuil,galerie,degre])):
        o,c=paire(g,cle,objet)
        d=g.lot(cle,"Proche"+objet)
        for dessiner in fonctions: dessiner(g,o,d,c,r)
        g.ajouter(cle,o,d,c)
    cle="creuset"
    o,c=paire(g,cle,"Fonderie")
    d=g.lot(cle,"ProcheFonderie")
    eau=g.lot(cle,"NappeCreuset")
    fonderie(g,o,d,c,eau,r)
    g.ajouter(cle,o,d,c,eau)
    g.finir(point(1257.,37.,3522.),35.,enterrés=["clefs","creuset"])
