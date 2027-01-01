"""Usco · les rondins du croissant, ses embarcadères et ses cuisines ouvertes."""
from fabrique_blender import *
from rovia_pilotis import *
from rovia_palais import caisse_fleurs, FLEURS
from rovia_corniches import rideau, groupe
from relief_jeu import Relief
from rovia_lieux import USCO, flotter, rives_usco, maison_usco, amarres_usco

FOIN=["f7d995","f0c983","edc37f","ecc994","f6d69d","e1b979"]
TENTURES=["ba5731","338b86","ba983d","f1d8a1","ae4445","4793a5"]
NATURE=["74943d","537f3e","87ad57","528d55","9dbc51"]
VELUM=["edddb7","eed698","f1e8c9","daada0"]
CENTRE_USCO=point(*USCO)


# Les maisons au bord du lac alternent pignon, demi-croupe et croupe longue.
# Le restaurant garde son lanternon distinct des douze foyers.
EXTREMITES=(1.,.762,.485,1.)
MURS=(3.437,3.554,3.791,3.519)


def tabatiere(p,u,h):
    return p+Y*(h-.189)+u*.797-u.cross(Y)*.143


def appui_chaume(c,p,u,w,d,h,k,e=1.):
    from chaume_blender import ossature
    v=u.cross(Y)
    f=EXTREMITES[k]
    ossature(c,p,u,w*.5,d*.5,h,f,e)
    c.bloc(p+Y*(h+.19)*e,(w*f+.74,.459*e,.468),FONCE,PLEIN,(u,Y,v))
    if k==1:
        q=tabatiere(p,u,h)+Y*((h-.189)*(e-1.))
        c.bloc(q+Y*.174*e,(1.338,1.715*e,.991),FONCE,PLEIN,(u,Y,v))
    for s in (-1,1):
        q=p+u*s*w*.5*f+Y*(h+.208)*e
        for sign in (-1,1):
            c.fut(q,q+v*sign*.649+Y*.738*e,.126,.126,TECK[1],PLEIN,6)


def ajours(o,p,u,v,d,h,r,teinte):
    """Le grenier donne sous l'avancée de la panne, au-dessus de la baie."""
    # Planches verticales, trois recoupes et une claire-voie montant en trapèze.
    for j in range(-16,17):
        x=j/16.66
        a=p+v*d*x
        t=h*(1.-abs(x))-.19*sin(pi*abs(x))
        hauteur=t-.212 if abs(j)>3 else 1.29
        if hauteur>0.:
            o.bloc(a+Y*(hauteur*.5-.061),(d*.058,.273+hauteur,.094),
                   melange(CHENE,r.uniform(.79,1.183)),BOIS,(v,Y,u))
    o.bloc(p+Y*.213+u*.098,(d*1.966,.19,.16),FONCE,TRONC,(v,Y,u))
    o.bloc(p+Y*(1.82+(h-2.95)*.43)-u*.079,(d*.449,1.24+(h-2.95)*.88,.127),"362926",BOIS,(v,Y,u))
    for i in range(-4,5):
        h0=(h-.511)-1.243-.084*abs(i)
        o.bloc(p+v*i*d*.052+u*.061+Y*(1.243+h0*.5),
               (.072,h0,.081),teinte,BOIS,(v,Y,u))
    o.bloc(p+Y*1.266+u*.094,(d*.568,.153,.207),ACAJOU,TRONC,(v,Y,u))
    for sign in (-1,1):
        a=p+v*sign*d*.873
        b=p+Y*(h-.196)
        o.poutre(a,b,.161,TECK[0],TRONC)
        o.poutre(p+v*sign*d*.231+Y*.26+u*.085,
                 p+v*sign*d*.231+Y*(h*.705)+u*.085,.132,FONCE,TRONC)
        o.poutre(a+Y*.171+u*.109,p+v*sign*d*.254+Y*1.373+u*.109,.121,ACAJOU,TRONC)


def croupe(o,p,u,w,d,h,r,k=0):
    from chaume_blender import faisceaux
    v=u.cross(Y)
    haut=p+Y*h
    w*=.5
    d*=.5
    hip=EXTREMITES[k]
    teinte=FOIN[k%len(FOIN)]
    def rampant(t,a,s):
        return p+v*s*d*t+u*w*a*(hip+(1.-hip)*t)+Y*(h*(1.-t)+.156*a*a+.019*sin(5.*a)-.19*sin(t*pi))
    faisceaux(o,p,u,w,d,h,hip,Random(9431+k*74+round(w*17)),FOIN[k:]+FOIN[:k])
    for s in (-1,1):
        # Comme sur un séchoir à poisson, le pignon garde des ajours.
        # L'arêtier reçoit un toron de roseaux plus épais.
        if hip==1.:
            ajours(o,p+u*s*4.137,u*s,v*s,d,h,r,teinte)
        for sign in (-1,1):
            arete=[rampant(j/12,s,sign) for j in range(13)]
            o.courbe([t-Y*.213 for t in arete],.123,FONCE,BOIS,9)
            o.courbe([t+Y*.068 for t in arete],.179,teinte,CHAUME,11)
            for i in range(9 if hip==1. else 4):
                x=r.uniform(-.121,.121)
                a=r.uniform(.01,.109)
                verts=[t+u*s*(x+.097)+Y*(a+.092)+v*sign*r.uniform(-.019,.019) for t in arete]
                o.courbe(verts,r.uniform(.018,.034),r.choice(FOIN),CHAUME,5)
            if hip==1.:
                for j in range(100):
                    a=r.uniform(.014,1.)
                    q=rampant(a,s,sign)
                    t=q+u*s*r.uniform(.13,.25)-Y*r.uniform(.093,.413)
                    z=q+u*s*.093+Y*.223
                    q1=q-u*.228*s+Y*.111
                    e=v*sign*r.uniform(.019,.059)
                    o.face([q1-e,q1+e,z+e,z-e],r.choice(FOIN),CHAUME)
                    o.face([z-e,z+e,t+e*.29,t-e*.19],r.choice(FOIN),CHAUME)
        for g in range(9):
            a=g*.25-1.
            b=rampant(.0,a,s)-Y*.372
            m=rampant(.51,a,s)-Y*.334
            c=rampant(1.,a,s)-Y*.337
            o.courbe([b,m,c],.082,ACAJOU,TRONC,8)
            rondin(o,c,(c-m).normalized(),.186,.097,ACAJOU,g%2==0)
        rondin(o,rampant(1.,.0,s)-Y*.267,u,w*2.114,.133,ACAJOU)
        for j in range(9):
            y=rampant(.98,-.929+.241*j,s)+v*.098*s
            o.courbe([y-Y*.248,y+Y*.201,y-v*s*.63+Y*.561],.031,CORDAGE,BOIS,5)
    rondin(o,haut+Y*.214,u,2*w*hip+.874,.241,ACAJOU)
    for i in (-1,1):
        q=haut+u*w*hip*i+Y*.208
        for j in (-1,1):
            b=q+v*j*.649+Y*.738
            a=q-v*j*1.926-Y*1.638
            rondin(o,(b+a)*.5,(b-a).normalized(),(b-a).length,.126,TECK[k%9])
        # Les deux chevrons partagent une seule ligature au faîte.
        for t in range(5): anneau(o,q+u*i*(.054*t-.121),v,Y,.263,.029,CORDAGE,BOIS,10)
    if k%3==1:
        # Rivet de la petite lucarne de fumée.
        h=tabatiere(p,u,h)
        o.bloc(h,(1.27,1.377,.913),FONCE,TRONC,(u,Y,v))
        for j in range(5):
            o.bloc(h+Y*(.379+.081*j)+v*.447,(1.015,.043,.091),CIRE,BOIS,(u,Y,v))
        o.bloc(h+Y*.818,(1.632,.26,1.328),teinte,CHAUME,(u,Y,v))


def voile(o,p,u,w,d,ton,r):
    v=u.cross(Y)
    # Toile enroulée sur deux perches avec un creux sous le poids propre.
    def point_toile(s,t):
        return p+u*s*w*.5+v*t*d-Y*(.46*t+.338*(1.-s*s)*t+.142*sin(t*pi))+Y*.032*sin(s*24.)
    for i in range(19):
        for j in range(6):
            o.face([point_toile((i+a)*2./19-1.,(j+b)/6.) for a,b in [(0,0),(1,0),(1,1),(0,1)]],
                   ton,TOILE,vent=.021)
        a,b=[point_toile((i+s)*2./19.-1.,1.) for s in (0,1)]
        h=Y*r.uniform(.128,.206)-v*.061
        o.face([a,b,b-h,a-h],ton,TOILE,vent=.035)
        o.poutre(a,b,.038,SABLE,TRONC)
    for s in (-1.,1.):
        a,b=point_toile(s,.0),point_toile(s,1.067)
        rondin(o,a.lerp(b,.5),(b-a).normalized(),(b-a).length+.228,.067,FONCE,False)
        o.fut(b-Y*2.869,b+Y*.123,.065,.052,ACAJOU,TRONC,7)
        for i in range(3): anneau(o,b-Y*.039*i,X,Z,.088,.022,CORDAGE,BOIS,9)


def huis(o,p,u,r,ton,porte=False,store=True):
    v=u.cross(Y)
    h=2.354 if porte else 1.231
    w=1.414 if porte else 1.683
    o.bloc(p+Y*(h*.5),(w,h,.148),"423329",BOIS,(u,Y,v))
    for s in (1.,-1.):
        q=p+u*w*.5*s
        o.bloc(q+Y*h*.5+v*.083,(.141,h+.227,.131),CIRE,BOIS,(u,Y,v))
        if store and not porte:
            # Persiennes en claire-voie et volets suspendus aux bouts du linteau.
            z=q+u*.318*s+v*.076
            for k in range(8):
                o.bloc(z+Y*(.136+.143*k),(.469,.137,.061),ton,BOIS,(u,Y,v))
            for k in (.163,h-.132):
                o.bloc(z+Y*k+v*.061,(.511,.058,.046),CHENE,BOIS,(u,Y,v))
        t=p+Y*(.0 if s==1 else h)+v*.12
        o.bloc(t,(w+.39,.149,.246),ACAJOU,BOIS,(u,Y,v))
    if porte:
        for i in range(9):
            o.bloc(p+Y*h*.5+u*.141*(i-4)+v*.091,(.133,h-.105,.047),melange(ton,r.uniform(.79,1.019)),BOIS,(u,Y,v))
        for y in (.202,1.623): o.bloc(p+Y*y+v*.132,(1.266,.091,.065),CIRE,BOIS,(u,Y,v))
        q=p+Y*.971+u*.478+v*.171
        disque(o,q,v,.089,.073,OR,LAITON)
        anneau(o,q-Y*.075+v*.063,u,Y,.096,.018,FER_NOIR,FER,10)
        o.bloc(p+Y*1.92+v*.152,(.836,.376,.064),"4c7887",VITRE,(u,Y,v))
        for j in range(4): o.bloc(p+Y*1.914+u*(j-1.5)*.208+v*.213,(.081,.392,.048),ACAJOU,BOIS,(u,Y,v))
    else:
        o.bloc(p+Y*h*.5+v*.086,(w-.136,h-.13,.036),"3f7985",VITRE,(u,Y,v))
        for j in [-1,0,1]:
            o.bloc(p+Y*h*.5+u*.341*j+v*.132,(.073,h,.064),CIRE,BOIS,(u,Y,v))
            if j: o.bloc(p+Y*(h*(.5+.196*j))+v*.13,(w,.061,.061),CHENE,BOIS,(u,Y,v))


def cabane(g,k):
    r=Random(81+k*743)
    nom="ToitUsco%d"%k
    o=g.lot("roseaux",nom,"Sur les grumes",True)
    p=X*0.
    h=MURS[k]
    teinte=TENTURES[k]
    bois=TECK[(k*2)%9]
    # Les façades et leurs montants sont centrés sur le bord du soubassement.
    for j in range(4):
        u=radial(j*pi*.5)
        v=u.cross(Y)
        w,l=(8.242,5.842) if j%2==0 else (5.842,8.242)
        q=p+v*l*.5
        a=u,Y,v
        o.bloc(q+Y*(h-.11)*.5,(w,h-.081,.138),[FONCE,"634839","695245","694a29"][k],BOIS,a)
        for i in range(14):
            z=q+Y*(.5+i)*(h-.041)/14+v*.083
            col=melange(bois,r.uniform(.812,1.119)) if k%2 else melange(VELUM[k],r.uniform(.89,1.058))
            if k%2==0 and i>3:
                if i%2: o.bloc(z-Y*.126,(w,.496,.046),col,CHAUX,a)
            else:
                o.bloc(z,(w,(h-.114)/14,.058),col,BOIS,a)
        for s in (-1.,1.):
            a0=q+u*s*(w*.5-.021)
            if s==1:
                o.fut(a0,a0+Y*(h+.17),.182,.153,FONCE,TRONC,10)
                for y in (.22,.934,2.788):
                    for i in range(3):
                        anneau(o,a0+Y*(y+.038*i),X,Z,.187,.021,CORDAGE,BOIS,10)
            o.bloc(q+u*s*w*.198+Y*h*.5+v*.167,(.157,h,.107),ACAJOU,TRONC,a)
            o.poutre(a0+v*.174+Y*1.832,a0+v*.154-u*s*1.286+Y*h,.133,ACAJOU,TRONC)
            o.bloc(q+Y*(.137 if s==1 else h-.284)+v*.193,(w+.287,.205,.168),FONCE,TRONC,a)
        if j==0:
            huis(o,q+v*.226,u,r,teinte,True)
            for s in (-1.,1.):
                b=q+v*.171+u*s*2.661
                huis(o,b+Y*1.157,u,r,teinte)
                caisse_fleurs(o,b+Y*1.15+v*.236,u,r.choice(FLEURS),r,10,1.54)
            voile(o,q+Y*3.437+v*.18,u,4.582 if k%2 else 4.183,1.573,VELUM[k],r)
            a0=q+u*1.337+v*.311+Y*2.447
            lanterne(o,a0+v*.183,u,1.12)
            o.poutre(a0+Y*.354,a0+Y*.354+v*.423,.063,FONCE,TRONC)
            o.bloc(q+u*1.747+v*.346+Y*1.472,(.231,.533,.072),SABLE,GRÈS,a)
            rosace(o,q+u*1.76+v*.387+Y*1.593,u,Y,.096,JADE,ÉMAIL,6)
        elif j==2:
            for s in (-1.,1.):
                huis(o,q+v*.147+u*s*2.699+Y*1.043,u,r,teinte,False,k%2==1)
            if k in [0,3]:
                huis(o,q+v*.144+Y*1.039,u,r,teinte,False,False)
            else:
                # Affaires de pêche pendues à la façade.
                for s in (-1.,1.):
                    a0=q+u*s*.68+v*.347
                    o.poutre(a0+Y*.31,a0+Y*2.677+u*.512,.069,CIRE,BOIS)
                    o.poutre(a0+Y*.126,a0+Y*.771+u*.129,.166,CHENE,BOIS,.101)
                anneau(o,q+v*.519+Y*1.661,u,Y,.433,.051,CORDAGE,BOIS,29)
        else:
            huis(o,q+v*.143+Y*.992,u,r,teinte)
            caisse_fleurs(o,q+v*.396+Y*.97,u,FLEURS[(j+k)%6],r,6,1.49)
    croupe(o,p+Y*h,X,10.521,8.748,2.947+.189*k,r,k)
    g.ajouter("roseaux",o)


def tonnelet(o,p,h,t):
    e=h/.976
    for a,b,w,q in [(0.,.122,.327,.344),(.122,.516,.344,.377),(.516,.854,.377,.342),(.854,.976,.342,.312)]:
        o.fut(p+Y*e*a,p+Y*e*b,e*w,e*q,t,BOIS,15)
    for y,k in [(.106,.347),(.335,.374),(.746,.361),(.912,.336)]:
        disque(o,p+Y*e*y,Y,e*k,.059*e,FER_NOIR,FER,15)
    disque(o,p+Y*h,Y,.291*e,.017,CIRE,BOIS,15)
    disque(o,p+Y*(h+.016)+X*.134*e,Y,.046*e,.024,FONCE,TRONC,10)


def nasse(o,p,u,r):
    v=u.cross(Y)
    # Osier et porte évasée, de diamètre différent à chaque extrémité.
    for i in range(10):
        t=i/9.
        b=p+v*t*1.215+Y*.426
        anneau(o,b,u,Y,.293+.126*sin(t*3.446)+.02*t,.017,CORDAGE,BOIS,14)
    for i in range(14):
        a=u*cos(i*tau/14)+Y*sin(i*tau/14)
        o.courbe([p+v*1.215*t+Y*.426+a*(.293+.126*sin(t*3.446)+.02*t) for t in (0.,.235,.473,.697,1.)],
                 .018,CIRE,BOIS,4)
        o.poutre(p+a*.279+Y*.427+v*1.215,p+a*.151+Y*.425+v*.99,.019,CORDAGE,BOIS)


def reserves(g):
    for k in range(4):
        r=Random(461+k*521)
        o=g.lot("amarres","SurLesPlanches%d"%k,"Rives d'Usco",True)
        p=X*0
        if k==0:
            for x,z,h in [(-.451,-.286,.983),(.384,-.192,.935),(.0,.435,.693)]:
                tonnelet(o,p+X*x+Z*z,h,r.choice(TECK))
            for j in range(6):
                anneau(o,p-X*.419+Z*(-.263+j*.011)+Y*(.996+.033*j),X,Z,.247-.007*j,
                       .019,CORDAGE,BOIS,21)
        if k==1:
            for s in (1.,-1.): nasse(o,p+X*s*.418-Z*.622,X,r)
            for j in range(4):
                o.poutre(X*((j-2)*.092)-Z*.946+Y*.042,X*(j*.091)+Z*.684+Y*1.148,
                         .036,TECK[j],BOIS)
        if k==2:
            # Jardinière suspendue et feuillage aux fines tiges.
            for s in (-1.,1.):
                q=p+X*s*.648
                pieu(o,q,1.037,.091,prof=.151)
            o.bloc(p+Y*.854,(1.478,.124,.139),CIRE,BOIS)
            caisse_fleurs(o,p+Z*.192+Y*.892,X,FLEURS[2],r,16,1.411)
            for i in range(42):
                q=p+X*r.uniform(-.661,.643)+Y*.873+Z*.184
                b=radial(r.uniform(.0,tau))
                feuille(o,q,b*.286+Y*r.uniform(.213,.501),b.cross(Y)*.061,r.choice(NATURE))
            for s in (-1.,1.):
                q=p+X*s*.471-Z*.463
                o.fut(q,q+Y*.547,.189,.317,"ab573c",TERRE,13)
                anneau(o,q+Y*.561,X,Z,.314,.039,"d98752",TERRE,14)
                for i in range(26):
                    b=radial(i*2.4)
                    feuille(o,q+Y*.551,b*.386+Y*r.uniform(.213,.584),b.cross(Y)*.089,r.choice(NATURE))
        if k==3:
            # Bâti à sécher les filets. Ralingue chargée de flotteurs.
            for s in (-1.,1.): pieu(o,p+X*.877*s,2.163,.085,prof=.231)
            o.poutre(p-X*1.028+Y*2.011,p+X*1.028+Y*2.011,.092,CHENE,BOIS)
            for i in range(18):
                t=i/17.
                a=p+X*(t-.5)*1.631+Y*2.091
                b=a-Y*r.uniform(1.43,1.72)+Z*(.152*sin(t*tau))
                o.courbe([a,a.lerp(b,.441)+Z*.074,b],.009,CORDAGE,BOIS,4)
                if i%2==1:
                    o.boule(b,(.071,.102,.072),SABLE,BOIS,6,4)
            for j in range(16):
                y=1.927-j*.087
                o.courbe([p+X*(i/10.-.5)*1.633+Y*(y-.039*sin(i*pi/10))+
                          Z*(.153*sin(tau*i/10.)*(1.-y*.41)+.078) for i in range(11)],
                         .008,CORDAGE,BOIS,4)
        g.ajouter("amarres",o)


def charge(g,c,q,t,k):
    g.pose("amarres","SurLesPlanches%d"%k,q,t,1.,151)
    c.bloc(q+Y*.424,(1.728,.838,1.296 if k!=3 else .328),ACAJOU,PLEIN,equerre(radial(t)))


def bastingage(g,o,c,p,u,l,r,h=1.036,liens=True):
    n=max(1,int(round(l/2.43)))
    for k in range(n+1):
        a=p+u*l*(k/n-.5)
        pieu(o,a,h,.129,ACAJOU,.771)
        c.fut(a,a+Y*h,.144,.139,FONCE,PLEIN,8)
        if k:
            b=a-u*(l/n)
            if liens:
                cable(o,b+Y*(h-.234),a+Y*(h-.234),r.uniform(.134,.367),.033,CORDAGE,12)
            else:
                for y in (.437,.863):
                    o.poutre(a+Y*y,b+Y*y,.121,ACAJOU,BOIS)
            c.poutre(a+Y*.653,b+Y*.653,.286,ACAJOU,PLEIN,.072)


def festin(o,p,u,r):
    v=u.cross(Y)
    axe=u,Y,v
    for s in (-1,1):
        for d in (-1,1):
            o.bloc(p+u*.88*s+v*.39*d+Y*.37,(.146,.74,.134),ACAJOU,BOIS,axe)
        q=p+v*s*.971
        for j in (-1.,1.):
            o.bloc(q+u*.773*j+Y*.183,(.135,.425,.322),ACAJOU,BOIS,axe)
        o.bloc(q+Y*.423,(2.27,.118,.415),CIRE,BOIS,axe)
    for j in range(6):
        o.bloc(p+v*.193*(j-2.5)+Y*.787,(2.437,.121,.189),r.choice(TECK),BOIS,axe)
    o.bloc(p+Y*.854,(.668,.017,1.187),r.choice(TENTURES),TOILE,axe)
    for s in (-1,1):
        o.bloc(p+Y*.677+v*s*.593,(.668,.35,.024),SABLE,TOILE,axe)
        for k in (-1,1):
            q=p+u*.722*k+v*s*.287+Y*.85
            disque(o,q+Y*.025,Y,.177,.043,IVOIRE,ÉMAIL,17)
            anneau(o,q+Y*.045,X,Z,.166,.019,JADE,ÉMAIL,17)
            ton=r.choice(["df9b4e","c7863a","d7a353"])
            o.boule(q+Y*.107,(.134,.071,.087),ton,FRUIT,8,5)
            t=q+u*.263*k
            o.fut(t,t+Y*.167,.073,.085,"a7573b",TERRE,10)
            anneau(o,t+Y*.17,X,Z,.074,.012,IVOIRE,ÉMAIL,10)
            disque(o,t+Y*.172,Y,.061,.012,"914126",ÉMAIL,10)
    q=p+Y*.865
    o.fut(q,q+Y*.227,.083,.167,MER,ÉMAIL,10)
    o.fut(q+Y*.227,q+Y*.358,.167,.061,MER,ÉMAIL,10)
    for i in range(8):
        a=radial(tau*i/8)
        b=q+a*r.uniform(.09,.217)+Y*r.uniform(.535,.724)
        o.poutre(q+Y*.321,b,.009,"5e7339",TRONC)
        rosace(o,b,Y.cross(a),Y+a*.31,.07,r.choice(FLEURS),PETALE,5)


def cuisines(g,o,c,p):
    r=g.r
    radeau(o,p,X,25.32,20.72,r,True)
    bassin(c,p,X,25.32,20.72)
    # Poteaux sur les rives du plan de seize mètres sur dix. Les tables
    # laissent une travée complète dans les deux directions.
    for s in (-1.,1.):
        # Le passage des deux pontons reste sous une ferme, entre les poteaux.
        for i,x in enumerate((-7.82,-3.91,-1.759,1.759,3.91,7.82)):
            q=p+X*x+Z*s*4.876
            pieu(o,q,4.472,.178,ACAJOU,.541)
            c.fut(q,q+Y*4.472,.217,.217,ACAJOU,PLEIN,8)
            for k in (-1.,1.):
                o.poutre(q+Y*2.684,q+X*1.356*k+Y*4.218,.116,FONCE,TRONC)
            o.poutre(q+Y*2.87,q-Z*1.319*s+Y*4.171,.157,ACAJOU,TRONC)
            o.poutre(q+Y*4.125,p+X*x+Y*4.125,.224,ACAJOU,TRONC)
            if i%2==1:
                b=q-Z*s*1.109+Y*3.018
                o.fut(b,b+Y*1.137,.023,.023,FER_NOIR,FER,6)
                lanterne(o,b,X,1.524,"ffd37e",FONCE)
                g.eclairer(b,"ffbc69",7.931,1.428,.122)
        for j in (-1,1):
            a=p+Y*4.181+X*j*7.82+Z*s*4.876
            o.poutre(a,a-X*j*7.83,.263,FONCE,TRONC)
            # Panne de toiture et petites tentures aux quatre coins.
            for i in range(8):
                t=a-X*j*(.132+.389*i)-Y*1.11+Z*s*.113
                o.face([t,t-X*j*.384,t-X*j*.384+Y,t+Y],VELUM[i%2],ÉTOFFE,vent=.017)
                rosace(o,t-X*j*.19+Z*s*.03+Y*.437,X,Y,.111,TENTURES[1],ÉMAIL,5)
        for k in (-1,1):
            q=p+Z*2.517*k+X*s*3.723
            festin(o,q,X,r)
            c.bloc(q+Y*.401,(2.43,.812,2.214),TECK[0])
            g.pose("amarres","SurLesPlanches2",p+Z*k*5.287+X*s*5.821,pi*.5*(1.-k),1.,182)
        for x in (-5.53,5.53):
            bastingage(g,o,c,p+X*x+Z*10.331*s,X,5.351,r,liens=False)
            charge(g,c,p+X*(x*1.421)+Z*8.926*s,.0,2)
        for z in (-6.721,6.721):
            bastingage(g,o,c,p+X*12.531*s+Z*z,Z,5.81,r)
            charge(g,c,p+X*11.454*s+Z*z,pi*.5,1 if z<0 else 0)
    # Faîtage recourbé et deux petites ailes de travail sur les côtés.
    croupe(o,p+Y*4.409,X,18.42,12.181,4.531,r,1)
    appui_chaume(c,p+Y*4.409,X,18.42,12.181,4.531,1)
    for s in (-1.,1.):
        q=p+X*s*6.721-Z*3.113
        for y in (.924,1.773,2.327):
            a=q+Y*y
            o.bloc(a,(1.753,.094,.793),CIRE,BOIS)
            for j in range(6):
                t=a+Y*.054+X*(j-2.5)*.251
                col=r.choice(["546750",IVOIRE,JADE,"96553d",ACAJOU])
                o.fut(t,t+Y*.244,.086,.091,col,ÉMAIL,8)
                o.fut(t+Y*.235,t+Y*.317,.082,.043,col,ÉMAIL,8)
                disque(o,t+Y*.337,Y,.044,.067,col,ÉMAIL,8)
        for j in (-1,1):
            o.bloc(q+X*.843*j+Y*1.21,(.087,2.42,.817),FONCE,BOIS)
        c.bloc(q+Y*1.193,(1.767,2.404,.77),FONCE)
        charge(g,c,p+X*s*6.841+Z*2.79,pi,0)
    # Enseigne aux poissons affrontés. Carnet de cuisine, bols et marmite.
    for s in (-1.,1.):
        t=p+Y*3.192+Z*s*5.087
        o.bloc(t,(2.383,.714,.168),FONCE,BOIS)
        for i in (-1.,1.):
            o.poutre(t+X*i*.846,t+X*i*.846+Y*.988,.036,FER_NOIR,FER)
            q=t+Z*s*.112+X*i*.412
            o.boule(q,(.349,.158,.046),SABLE,LAITON,10)
            o.face([q+X*i*.251,q+X*i*.513+Y*.197,q+X*i*.498-Y*.191],SABLE,LAITON)
            disque(o,q-X*i*.198+Y*.032+Z*.056*s,Z,.027,.039,FONCE,BOIS,8)


def ilot_usco(g,o,c,i):
    x,h,z,a=maison_usco(i)
    p=point(x,h,z)
    u=radial(a)
    v=u.cross(Y)
    r=Random(3117+853*i)
    k=[2,0,3,1,0,1,2,3,0,2,3,1][i]
    e=.97+r.random()*.158
    if i!=9:
        g.pose("roseaux","ToitUsco%d"%k,p,a,(1.,e,1.))
        hauteur=MURS[k]*e
        c.bloc(p+Y*hauteur*.5,(8.54,hauteur,6.188),ACAJOU,PLEIN,(u,Y,v))
        appui_chaume(c,p+Y*hauteur,u,10.521,8.748,2.947+.189*k,k,e)
        g.eclairer(p+Y*(2.482*e)+v*3.57+u*1.337,"ffce89",6.522,1.247,.097)
    radeau(o,p,u,14.116,14.521,r)
    bassin(c,p,u,14.116,14.521)
    for s in (-1.,1.):
        if i!=11 or s<0.:
            bastingage(g,o,c,p+u*s*(4.013 if i==9 else 3.621)-v*7.024,u,5.041 if i==9 else 5.837,r)
            charge(g,c,p+u*s*2.867-v*5.874,a+pi,(i+int(s)+1)%4)
        bastingage(g,o,c,p+u*s*6.792-v*2.561,v,7.424,r)
        if i!=11 or s<0.:
            charge(g,c,p+u*s*5.991-v*2.236,a+pi*.5*s,(i+int(s))%4)
        charge(g,c,p+u*s*3.232+v*4.267,a,2 if (s>0 or i%3==0) else (i+1)%3)
        if (i+s)%3!=0:
            b=p+u*s*6.541+v*6.517
            pieu(o,b,2.497,.099,ACAJOU,.698)
            c.fut(b,b+Y*2.483,.117,.117,FONCE,PLEIN,7)
            o.poutre(b+Y*2.386,b-u*s*.554+Y*2.386,.09,CIRE,BOIS)
            lanterne(o,b-u*s*.456+Y*2.054,u,1.172,r.choice(["ffc06c","d6eefa","f9c384"]))
    if i not in (0,3,6,9,11):
        bastingage(g,o,c,p+v*7.069,u,8.822,r)
    # À la proue de chaque maison un câble épais disparaît sous la surface.
    for s in (-1.,1.):
        if i==11 and s>0.: continue
        q=p+u*s*6.931-v*6.894+Y*.714
        cable(o,q,q+u*s*1.42-v*6.431-Y*3.713,.571,.069,CORDAGE,16)
    if i%3==1:
        q=p-v*8.764-u*.703-Y*.581
        g.pose("gondoles",("Nacre" if i==4 else "Ardoise"),q,a+pi*.5,1.,386)
        c.bloc(q+Y*.14,(5.676,.746,1.011),FONCE,PLEIN,equerre(u))
        cable(o,q-u*2.667+Y*.69,p-u*6.93-v*6.894+Y*.754,.374,.046)


from rovia_croissant import cascade_usco


def usco(sortie,controle=None):
    g=Fabrique("Usco","rovia",sortie)
    for i in range(4): cabane(g,i)
    reserves(g)
    for j in range(3):
        cle="usco_%d"%j
        o=g.lot(cle,"Hameau%d"%j)
        c=g.contact(cle,"Hameau%d"%j)
        for i in range(j*4,j*4+4):
            ilot_usco(g,o,c,i)
            a,b=rives_usco(i)
            passerelle(o,c,point(*a),point(*b),1.81,g.r,.179 if i%2 else .294,True)
        g.ajouter(cle,o,c)
    o=g.lot("usco","Restaurant")
    c=g.contact("usco","Restaurant")
    cuisines(g,o,c,CENTRE_USCO)
    for a,b in amarres_usco():
        passerelle(o,c,point(*a),point(*b),2.528,g.r,.644,True)
    a=point(*flotter(11,5.364,-13.471,1.123))
    b=point(*flotter(11,5.364,-7.172))
    passerelle(o,c,a,b,2.241,g.r,.0,False,piquets=False)
    g.ajouter("usco",o,c)
    from rovia_potagers import graineterie,roseliere,ILE
    cle="graineterie"
    o=g.lot(cle,"MaisonDesSemences")
    c=g.contact(cle,"Semences")
    graineterie(g,o,c,ILE,Random(140687))
    g.ajouter(cle,o,c)
    roseliere(g)
    cascade_usco(g)
    if controle is not None:
        controle(g)
        return
    g.finir(CENTRE_USCO,106.)
