"""Travail du bois au bord du petit canal de l'atelier naval."""
from rovia_chantier import chanter
from rovia_palais import *
from rovia_negoces import fardage, etal
from rovia_pilotis import passerelle, pieu
from rovia_ramees import ramee, poterie, arbre, couleur
from rovia_calfat_plan import QUAI, PONT, ARC, RAYON, HANGAR, LOGIS
from charpente_navale import Barque

POIX="513b32"
PLANCHES=("d89458","e0a764","bc7843","c18051")
CINTRES=("824632","804330","985538")
ROUGE="93332c"
BLEU="296675"


def sur_quille(o,c,p,u,b,r):
    """Quille à l'endroit, couples terminés, bordage encore ouvert sur tribord."""
    v=u.cross(Y)
    def q(t,k=.0,s=1):
        x,y,z=b.point(t,k,s)
        return p+u*x+Y*y+v*z
    # Banc de montage en deux longrines, dés d'appui aux hauteurs de l'épure.
    for s in (-1,1):
        a=p+v*s*.38-Y*.394
        chanter(o,c,a,b.longueur*.984,.233,.251,POIX,u=u)
    lignes=b.lignes()
    o.courbe([q(t)-Y*.04 for t in lignes],.101,FONCE,BOIS,8,lisser=True)
    for t in (-1.,1.):
        a=q(t)
        o.courbe([a-Y*.132,a+Y*.321,q(t,.93)+u*.112*t,q(t,1.)+u*.181*t+Y*.263],
                 [.114,.097,.083,.061],CHENE,BOIS,8,lisser=True)
        o.poutre(a-Y*.098,q(t,1.),.147,POIX,BOIS)
        disque(o,q(t,1.)+u*.17*t+Y*.225,Y,.083,.113,OR,LAITON,10)
    for i,t in enumerate(b.sections()):
        a=q(t)
        teinte=r.choice(PLANCHES)
        if i%2==0:
            pied=p+u*(t*b.longueur*.5)-Y*.493
            o.bloc(pied,(.237,.121,1.617),FONCE,BOIS,equerre(u))
            o.poutre(pied,a-Y*.036,.237,CHENE,BOIS)
            for s in (-1,1):
                if .22<abs(t)<.71:
                    o.poutre(pied+v*.697*s,q(t,.68,s),.093,POIX,BOIS)
        for s in (-1,1):
            o.courbe([q(t,k/14,s) for k in range(15)],.058,teinte,BOIS,7,lisser=True)
            a=q(t,1.,s)
            disque(o,a+Y*.015,Y,.062,.063,"f1c281",BOIS,8)
        if i in (3,7,10,14):
            o.poutre(q(t,.92,-1),q(t,.92,1),.124,CINTRES[2],BOIS,.083)
    # Lattes bout à bout. La galerie donne sur les deux faces de la lame. La pointe de chaque virure a sa propre coupe.
    for s in (-1,1):
        n=b.virures-2 if s>0 else 3
        for k in range(n):
            col=r.choice(PLANCHES)
            for a,d in zip(lignes,lignes[1:]):
                def lame(t,j):
                    return q(t,(k+j)/b.virures,s)+v*s*.051-Y*(1.-(k+j)/b.virures)*.027
                sommets=[lame(a,.019),lame(d,.019),lame(d,.977),lame(a,.977)]
                if s<0: sommets.reverse()
                o.face(sommets,col,BOIS)
                o.face(sommets[::-1],melange(col,.858),BOIS)
            for t in b.sections():
                a=lame(t,.533)+v*(.01*s)
                disque(o,a,v,.019,.019,FONTE,FER,6)
        for k,e,col in ((1.,.073,POIX),(.82,.029,OR),(n/b.virures,.039,FONCE)):
            o.courbe([q(t,k,s)+v*.057*s for t in lignes],e,col,BOIS,7,lisser=True)
    # Une traverse provisoire maintient les couples au maître-bau.
    o.poutre(q(0.,1.,-1)+Y*.09-v*.233,q(.0,1.)+Y*.09+v*.233,.133,"d79a5b",BOIS)
    for s in (-1.,1.):
        anneau(o,q(0.,1.,s)+Y*.061,u,Y,.138,.024,CORDAGE,BOIS,12)
    # Les appuis se resserrent aux deux bouts avec la largeur du bordage.
    for a,d in zip(lignes[::2],lignes[2::2]):
        m=(a+d)*.5
        w=max(.91,abs(b.point(m,1.,1)[2])*2.+.129)
        h=q(m,1.).y-p.y+.612
        c.bloc(p+u*(m*b.longueur*.5)+Y*(h*.5-.55),(b.longueur*(d-a)*.5+.018,h,w),
               CHENE,PLEIN,equerre(u))


def aviron(o,p,axe,revers,l,teinte):
    """Manche tourné, collet de cuir et pale à nervure relevée."""
    d=axe.normalized()
    w=revers.normalized()
    n=d.cross(w).normalized()
    def f(t):
        return p+d*l*t
    o.fut(f(.0),f(.814),.034,.052,teinte,BOIS,10)
    for h,k,e,couleur in ((.0,.083,.05,POIX),(.303,.399,.058,"85412e"),(.39,.406,.062,OR)):
        o.fut(f(h),f(k),e,e,couleur,BOIS,10)
    a=None
    for h,r,e,ton in [(.721,.042,.048,teinte),(.793,.089,.056,teinte),(.926,.124,.026,teinte),
                      (.951,.127,.019,BLEU),(.982,.121,.014,teinte),(1.,.07,.009,ROUGE)]:
        b=[f(h)+w*r,f(h)+n*e,f(h)-w*r,f(h)-n*e]
        if a:
            for i in range(4):o.face([a[i-1],a[i],b[i],b[i-1]],ton,BOIS)
        a=b
    o.face(b,POIX,BOIS)


def ratelier(o,c,p,u,r,n=9):
    v=u.cross(Y)
    d=.334*(n-1)+.67
    chanter(o,c,p+Y*.093,d,.19,.696,FONCE,u=u)
    for s in (-1,1):
        a=p+u*s*(d*.5-.064)
        o.poutre(a-v*.264,a+Y*1.72+v*.061,.108,CHENE,BOIS)
        o.poutre(a+v*.277,a+Y*1.588,.082,POIX,BOIS)
    o.bloc(p+Y*1.424-v*.05,(d,.137,.116),CHENE,BOIS,equerre(u))
    for j in range(n):
        a=p+u*(j-(n-1)*.5)*.334
        aviron(o,a+Y*.166+v*.234,Y-v*.129+u*r.uniform(-.022,.022),u,
               r.uniform(2.382,2.994),r.choice(PLANCHES))
        b=a+Y*1.426
        o.poutre(b-u*.098,b+v*.198-u*.098,.029,FONTE,FER)
    c.bloc(p+Y*1.451,(d,2.93,.524),CHENE,PLEIN,equerre(u))


def serre_joint(o,q,u):
    v=u.cross(Y)
    o.poutre(q-u*.232,q+u*.273,.047,FONTE,FER)
    for s in (-1,1):
        a=q+u*.181*s
        o.poutre(a,a-Y*.288,.069,FONTE,FER)
        o.bloc(a-Y*.247-u*.063*s,(.067,.109,.094),CHENE,BOIS,equerre(u))
    o.fut(q+u*.066-Y*.237,q+u*.353-Y*.237,.021,.021,OR,LAITON,8)
    o.poutre(q+u*.342-Y*.237-v*.107,q+u*.342-Y*.237+v*.107,.032,FONTE,FER)


def banc(o,c,p,u,r):
    v=u.cross(Y)
    chanter(o,c,p+Y*.874,4.418,.149,1.241,"97613f",u=u)
    for s in (-1,1):
        a=p+u*1.794*s
        for t in (-1,1):
            chanter(o,c,a+v*.473*t+Y*.421,.136,.842,.183,POIX,u=u)
        o.poutre(a+v*.486+Y*.232,a-v*.486+Y*.232,.078,FONCE,BOIS)
    for i in range(4):
        o.bloc(p+Y*(.992+.077*i)+u*(.24+i*.148)+v*.294,(2.387,.07,.29),r.choice(PLANCHES),BOIS,equerre(u))
    for a in (-.717,1.011):
        serre_joint(o,p+Y*1.273+u*(.584+a)+v*.354,v)
    for i in range(3):
        q=p+Y*.993+v*(.068-i*.223)-u*1.856
        o.poutre(q,q+u*.328,.061,r.choice(PLANCHES),BOIS)
        o.bloc(q+u*.542,(.474,.031,.072+.019*i),FONTE,FER,equerre(u))
    q=p+Y*1.008-u*.582-v*.24
    o.poutre(q-u*.37,q+u*.174,.06,CHENE,BOIS)
    o.fut(q+u*.153-v*.163,q+u*.153+v*.163,.085,.081,POIX,BOIS,8)
    # Trois fers à calfat, maillet, pelote d'étoupe et pot à brai.
    for j in range(7):
        anneau(o,p+u*1.751-v*.348+Y*(.971+.033*j),u,v,.132+.011*j,.022,ECRU,ÉTOFFE,17)
    q=p-u*1.808+v*.347+Y*.947
    o.fut(q,q+Y*.263,.132,.157,POIX,FER,15)
    disque(o,q+Y*.269,Y,.14,.012,"242625",ÉMAIL,17)
    o.poutre(q+Y*.271,q+Y*.468+u*.12,.027,CHENE,BOIS)


def palan(o,a,u):
    v=u.cross(Y)
    # Deux poulies fixes et une chape mobile. La ligne remonte au réa
    # opposé avant de gagner l'anneau serré sur la traverse.
    for j in (0,1):
        p=a-Y*(.316+1.348*j)
        disque(o,p,v,.207,.116,CHENE,BOIS,14)
        anneau(o,p,u,Y,.199,.037,POIX,BOIS,18)
        for s in (-1,1):
            t=p+v*s*.084
            o.taille_douce(t,(.164,.618,.074),FONTE,FER,equerre(u),coupe=.016)
            disque(o,t+v*s*.054,v,.064,.043,OR,LAITON,10)
    for s in (-1,1):
        p=a+u*.211*s-Y*.317
        o.fut(p,p-Y*1.347,.021,.021,CORDAGE,BOIS,7)
    anneau(o,a-Y*2.034,u,Y,.127,.027,OR,LAITON,14)
    b=a-Y*2.158
    crochet=[b+u*x*.136-Y*.117*(1.-cos(pi*x)) for x in (0.,.39,1.,1.61,1.87)]
    o.courbe(crochet,.029,FONTE,FER,7,lisser=True)


def machinerie(g,o,c,p,r):
    """Deux séchoirs à garants et les volets levés devant la quille."""
    from voilure_blender import toile_tendue
    for s in (-1,1):
        q=p+X*(1.865*s)+Z*5.143
        a=q+Y*3.247
        u=X*1.72
        bord=a+Z*2.091-Y*.456
        for t in (-1,1):
            o.poutre(a+u*t,bord+u*t,.064,POIX,BOIS)
            o.poutre(q+u*t+Y*2.19,bord+u*t-Z*.23,.078,CHENE,BOIS)
        toile_tendue(o,a-u,a+u,bord+u,bord-u,"ebc578",ROUGE,-Y*.143,motif=2)
        o.poutre(bord-u,bord+u,.101,POIX,BOIS)
        b=q+X*3.73*s+Z*.26
        for y in (.238,2.214):
            o.poutre(b-X*1.784+Y*y,b+X*1.784+Y*y,.113,POIX,BOIS)
        for t in (-1.,1.):
            a=b+X*t*1.631
            o.poutre(a-Y*.01,a+Y*2.456,.117,CHENE,BOIS)
        for j in range(5):
            a=b+X*((j-2)*.617)+Y*2.222+Z*.081
            o.fut(a-Z*.177,a+Z*.237,.034,.034,FONTE,FER)
            h=r.uniform(.347,.63)
            for i in range(4):
                t=a+Z*.046*i-Y*h
                o.courbe([t+Y*cos(k*pi/13)*h+X*(.162+i*.009)*sin(k*pi/13)
                          for k in range(27)],.024,CORDAGE,BOIS,6,lisser=True)
            o.fut(a-Y*(.46*h)+Z*.051,a-Y*(.61*h)+Z*.051,.103,.096,ROUGE if j%2 else BLEU,ÉTOFFE,8)
        fardage(g,c,b-X*.718*s+Z*.821,.0,1 if s==1 else 4)
        poterie(g,c,b+X*1.063*s+Z*.67,.0,r,1.271,1)
        m=b+Y*4.651+Z*.363
        ramee(g,m,.0,r,k=6,largeur=1.311,chute=.91)
    for h in (.336,1.79,3.953):
        o.bloc(p+Z*5.143+Y*h,(.418,.139,.418),OR,LAITON)
    a=p+Z*5.14+Y*4.299
    o.poutre(a,a+Z*1.117,.133,POIX,BOIS)
    o.fut(a+Z*.911,a+Z*.911-Y*.441,.034,.034,FONTE,FER)
    lanterne(o,a+Z*.911-Y*.826,X,1.436,"ffd2a8")
    g.eclairer(a+Z*1.211-Y*1.028,"ffd193",5.711,1.388)
    # Patères et modèles de demi-coques à portée des fers, au mur nord.
    p=p-Z*4.99-X*1.445
    o.bloc(p+Y*1.826,(4.411,1.37,.104),POIX,BOIS)
    o.bloc(p+Y*1.826+Z*.063,(4.271,1.241,.077),"b7814c",BOIS)
    for j in range(3):
        q=p+X*(j-1)*1.417+Y*1.844+Z*.139
        b=Barque(1.134,.326,.168,.042*(1+j),7,4)
        for t0,t1 in zip(b.lignes(),b.lignes()[1:]):
            for k in range(4):
                v=[q+point(*b.point(t,h*.25,1)) for t,h in [(t0,k),(t1,k),(t1,k+1),(t0,k+1)]]
                o.face(v,(BLEU,ROUGE,FONCE)[j] if k!=3 else LIN,BOIS)
        o.poutre(q-X*.391-Y*.153,q+X*.391-Y*.153,.029,OR,LAITON)
        for k in (-1,1):
            t=q+X*k*.457-Y*.374
            o.fut(t,t+Z*.113,.032,.028,FONTE,FER)
            o.poutre(t+Z*.104-Y*.218,t+Z*.104+Y*.037,.041,POIX,BOIS)
            o.poutre(t+Z*.104+Y*.045-X*.096,t+Z*.104+Y*.045+X*.106,.064,FONTE,FER)


def hangar(g,o,c,p,r):
    """Les fermes portent les deux palans. On peut entrer sur les deux pignons."""
    toit(o,o,p+Y*4.947,Z,10.718,15.148,2.973,r,"994a35",True,"e4bf89",contact=c)
    for i in range(-2,3):
        q=p+X*(3.73*i)
        t=q+Y*4.661
        o.poutre(t-Z*5.673,t+Z*5.673,.303,POIX,BOIS,.329)
        o.poutre(t-Y*.091,t+Y*3.07,.196,CHENE,BOIS)
        for s in (-1,1):
            a=q+Z*5.143*s
            chanter(o,c,a+Y*.326,.491,.652,.543,"ae9a83",BLOC)
            chanter(o,c,a+Y*2.629,.34,4.287,.34,r.choice(CINTRES))
            for y in (.673,3.376,4.452):
                o.bloc(a+Y*y,(.397,.131,.397),FONTE,FER)
                for w in (X,-X,Z,-Z):
                    disque(o,a+Y*y+w*.209,w,.031,.023,OR,LAITON,7)
            o.poutre(a+Y*3.147,a+Y*4.636-Z*1.248*s,.193,FONCE,BOIS)
            if i!=0:
                o.poutre(a+Y*3.391,a+Y*4.669-X*1.154*(1 if i>0 else -1),.213,CHENE,BOIS)
            o.poutre(t+Z*5.767*s+Y*.12,t+Y*3.019,.203,FONCE,BOIS)
            o.poutre(t+Z*3.65*s,t+Y*1.97,.131,CHENE,BOIS)
            if i%2==0:
                b=t+Z*s*3.053
                o.fut(b,b-Y*.641,.024,.024,FONTE,FER,7)
                lanterne(o,b-Y*1.023,Z,1.351,"ffe0a2")
        if abs(i)==1:
            palan(o,t-Y*.132,X)
            g.eclairer(t-Y*1.627,"ffcf93",6.117,1.792)
    for s in (-1,1):
        t=p+Z*5.143*s
        o.poutre(t-X*7.958+Y*4.718,t+X*7.958+Y*4.718,.301,FONCE,BOIS)
        for i in range(10):
            a=t+Y*(.171+i*.284)
            ton=r.choice(CINTRES)
            if s<0:
                chanter(o,c,a,14.95,.275,.124,ton)
            else:
                # Deux baies libres jusqu'au pavé sous le linteau côté pont.
                for sens in (-1,1):
                    chanter(o,c,a+X*5.606*sens,3.737,.275,.124,ton)
        for i in range(4):
            q=t+X*(i-1.5)*3.73+Y*2.942
            for j in range(11):
                a=q+X*.289*(j-5)
                o.poutre(a,a+Y*1.628,.051,CHENE,BOIS)
            o.poutre(q-X*1.841,q+X*1.841,.19,POIX,BOIS)
            o.poutre(q-X*1.814+Y,q+X*1.814+Y,.096,CHENE,BOIS)
        # Chevrons brunis sous le débord, et linteau de bordage scié.
        q=p+X*7.576*s
        for i in range(-15,16):
            h=2.84-abs(i)*.163
            if abs(i)<3:continue
            a=q+Z*i*.336+Y*4.891
            o.poutre(a,a+Y*h,.307,r.choice(CINTRES),BOIS,.107)
        o.bloc(q+Y*4.937,(.251,.412,10.894),POIX,BOIS)
        for j in (-1,1):
            q1=q+X*s*.252+Y*4.954+Z*3.673*j
            aviron(o,q1,-Z*j+Y*.165,Y,2.741,"f7d29a")
    machinerie(g,o,c,p,Random(41899))
    sur_quille(o,c,p+Y*.558,X,Barque(9.8,2.4,1.083,.412,17,8),r)
    banc(o,c,p-Z*4.237-X*1.472,X,r)
    ratelier(o,c,p+Z*4.541-X*4.856,-X,r)
    fardage(g,c,p-Z*4.357-X*5.338,0.,5)
    fardage(g,c,p+Z*4.387+X*5.611,pi,0)
    # Le bois attend sur une pile ajourée, classé par longueur.
    for j in range(4):
        a=p+Z*4.127+X*1.216+Y*(.036+j*.218)
        for d in (-1,1):
            o.poutre(a+X*d*1.71+Z*.81,a+X*d*1.71-Z*.81,.076,POIX,BOIS)
        for k in range(4):
            o.bloc(a+Z*(k-1.5)*.371+Y*.105+X*r.uniform(-.234,.233),
                   (r.uniform(4.44,5.97),.133,.347),r.choice(PLANCHES),BOIS)
    c.bloc(p+Z*4.127+X*1.216+Y*.411,(5.97,.822,1.516),CHENE,PLEIN)


def coursive(g,o,c,p,u,l,r,index):
    """Le plancher se retourne devant les trois portes du premier étage."""
    v=u.cross(Y)
    h=1.47 if index==0 else 1.218
    a=p+v*h
    chanter(o,c,p+v*h*.495-Y*.118,l,.221,h,POIX,u=u)
    for k in range(7):
        x=(k-3)*(l-.318)/6.
        q=a+u*x
        t=q-v*h
        o.poutre(t-Y*.988,q-Y*.137-v*.248,.159,FONCE,BOIS)
        o.poutre(t-Y*.296,q-Y*.296+v*.148,.175,CHENE,BOIS)
        o.bloc(q+Y*.582,(.137,1.493,.158),POIX,BOIS,equerre(u))
        o.taille_douce(q+Y*1.229,(.217,.161,.218),CHENE,BOIS,coupe=.032)
        if k in (0,6):
            o.poutre(q+Y*1.132,t+Y*1.132,.109,POIX,BOIS)
            for i in range(1,6):
                b=q.lerp(t,i/6.)
                o.poutre(b,b+Y*1.114,.07,FONCE,BOIS)
        if k%2!=index%2:
            caisse_fleurs(o,q+Y*1.022+v*.208,u,FLEURS[(k+index*3)%6],r,11,1.372)
            ramee(g,q+Y*.987+v*.314,atan2(u.z,u.x),r,k=(index+k)%6,largeur=.644,chute=.674)
    for y,ton in ((.151,CHENE),(1.091,POIX)):
        o.poutre(a-u*l*.5+Y*y,a+u*l*.5+Y*y,.121,ton,BOIS)
    c.bloc(a+Y*.513,(l,1.042,.157),POIX,PLEIN,equerre(u))
    for j in range(6):
        b=a+u*(j-2.5)*(l-.318)/6.
        for i in range(-3,4):
            q=b+u*i*(l-.318)/48.
            o.poutre(q+Y*.199,q+Y*1.076,.071,CHENE,BOIS)
            o.bloc(q+Y*.419,(.128,.247,.097),CINTRES[j%3],BOIS,equerre(u))
        disque(o,b+v*.089+Y*.713,v,.111,.046,OR,LAITON,8)


def maison_du_rio(g,o,c,i,lot,r):
    x,z,s,w,d,n,ocre,teinte,pignon=lot
    u=Z*s
    v=u.cross(Y)
    p=point(x,QUAI,z)
    h=3.991+3.263*(n-1)
    chanter(o,c,p+Y*h*.5,w,h,d,ocre,CHAUX,u)
    # Pieds de briques, chaînage de calcaire, partie haute en bois de mélèze.
    chanter(o,c,p+Y*.443,w+.071,.882,d+.071,"b27757",BLOC,u)
    for y,ep,t in ((.161,.28,PLINTHE),(.871,.143,"e0cba9"),(3.712,.326,"dfc49f"),
                   (3.913,.141,POIX),(h-.181,.164,POIX)):
        o.bloc(p+Y*y,(w+.387,ep,d+.394),t,GRÈS if y<3.86 else BOIS,equerre(u))
    for f in range(4):
        t=(u,v,-u,-v)[f]
        b=t.cross(Y)
        l,prof=(w,d) if f%2==0 else (d,w)
        a=p+b*prof*.5
        for e in (-1,1):
            q=a+t*e*(l*.5-.164)
            for j in range(8):
                o.bloc(q+Y*(.241+.442*j),(.673 if j%2==0 else .449,.433,.192),
                       PIERRES[(j+i)%6],BLOC,equerre(t))
            o.poutre(q+Y*3.871,q+Y*h,.207,POIX,BOIS)
        if f==0 or (i==1 and f==2):
            for j in range(14):
                o.bloc(a+Y*(3.996+(j+.5)*.216)+b*.052,(l,.206,.143),r.choice(CINTRES),BOIS,equerre(t))
        for niv in range(n):
            y=.0 if niv==0 else 4.002+(niv-1)*3.263
            for j in (-1,0,1):
                q=a+Y*y+t*j*(l*.306)
                if niv==0 and j==0 and f in (0,2):
                    portail(o,o,q,t,2.184,3.257,teinte,r)
                    continue
                cours=(f==0 and niv==1)
                rdc=(niv==0)
                pied=.116 if cours else (.995 if rdc else .763)
                q+=Y*pied+b*(.137 if niv==1 and f in (0,2) else .042)
                lucarne(o,q,t,1.387,2.369 if cours else 1.977,teinte,r,
                        3 if cours else (2 if niv>0 and i==1 else (0 if niv else 1)),o,
                        ("416671","6b8181","466475","547789")[(j+niv+i+f)%4])
                if not cours and (i+f-j+niv)%4==1:
                    caisse_fleurs(o,q+b*.331-Y*.104,t,FLEURS[(j+f+i)%6],r,n=8,w=1.292)
                if not niv and f==0:
                    for m in (-1.,1.):
                        o.poutre(q+t*.217*m+b*.156,q+t*.217*m+b*.156+Y*1.737,.024,FONTE,FER)
            if niv:
                o.poutre(a-t*l*.5+Y*y,a+t*l*.5+Y*y,.187,POIX,BOIS)
        if f==0:
            coursive(g,o,c,a+Y*3.977,t,l-.234,r,i)
            for e in (-1,1):
                q=a+t*1.649*e+Y*3.588+b*.762
                o.fut(q,q-Y*.356,.021,.021,FONTE,FER)
                lanterne(o,q-Y*.596,t,1.018,"ffe1a3")
            g.eclairer(a+Y*2.824+b*1.033,"ffca7a",4.841,1.147)
        if f==2:
            stores(o,a+Y*3.584,t,4.822,1.837,teinte,r)
        if i==1 and f==1:
            # Du pont, on aperçoit le dernier passage du vernis au soleil.
            b=a+t*.377
            stores(o,b+Y*3.59,t,6.531,1.594,"bd7149",r,.476)
            from rovia_chantier import etablis
            etablis(o,c,b+Z*.85,t,r)
            for s in (-1,1):
                q=a+t*(l*.306*s)
                volet=q+Y*4.204
                balconnet(o,o,volet,t,2.894,r,0)
                ramee(g,volet+Y*.989+Z*.974,.0,r,2 if s==1 else 0,1.271,1.439)
                h1=q+Y*3.404+Z*.926
                o.poutre(h1,h1-Z*.966,.091,POIX,BOIS)
                lanterne(o,h1-Y*.32,t,1.123)
                poterie(g,c,q+Z*.942,.0,r,1.276,3 if s>0 else 2)
            # Les échantillons sèchent suspendus à deux pinces au-dessus du verre.
            for j in range(6):
                q=b+t*(j-2.5)*.564+Y*2.444+Z*.534
                o.poutre(q,q-Z*.571,.031,FONTE,FER)
                o.poutre(q,q-Y*.175,.026,FONTE,FER)
                o.taille_douce(q-Y*.389,(.282,.447,.038),
                               ("975831","7a3822","a76d2d","55312a","d7a85d","d99255")[j],
                               BOIS,coupe=.012)
    toit(o,o,p+Y*h,u,w,d,2.378+.341*i,r,COUVERTS[(i*3+1)%8],pignon,ocre,contact=c)


def passerelle_rouge(g,o,c,r):
    a=point(963.-RAYON,QUAI,PONT)
    b=a+X*(2.*RAYON)
    passerelle(o,c,a,b,2.978,r,arche=ARC,pas=2.1,piquets=False,ton=PLANCHES)
    for s in (-1,1):
        def bord(t):
            return a.lerp(b,t)+Z*s*1.404+Y*(ARC*sin(t*pi))
        for j in range(9):
            q=bord(j/8)
            o.bloc(q+Y*.431,(.157,1.486,.157),ROUGE,BOIS)
            c.bloc(q+Y*.507,(.161,1.196,.161),ROUGE,PLEIN)
            for y in (.231,1.153):
                o.bloc(q+Y*y,(.212,.1,.212),OR,LAITON)
            if j in (0,8):
                o.fut(q+Y*1.147,q+Y*2.311,.092,.057,BLEU,FER,10)
                lanterne(o,q+Y*2.693,X,1.327,"ffda92")
                g.eclairer(q+Y*2.649,"ffbf75",5.,1.)
            else:
                o.boule(q+Y*1.221,(.103,.144,.103),OR,LAITON,10,5)
            if j==8:continue
            t=bord((j+1)/8)
            o.poutre(q+Y*1.059,t+Y*1.059,.124,ROUGE,BOIS)
            o.poutre(q+Y*.227,t+Y*.227,.112,BLEU,BOIS)
            c.poutre(q+Y*.644,t+Y*.644,.731,POIX,PLEIN,.114)
            o.poutre(q+Y*.293,t+Y*1.022,.069,ROUGE,BOIS)
            o.poutre(q+Y*1.022,t+Y*.293,.069,ROUGE,BOIS)
            disque(o,q.lerp(t,.5)+Y*.658+Z*s*.049,Z,.104,.052,OR,LAITON,12)
            if j in (1,5,6):
                m=q.lerp(t,.5)+Y*.901+Z*s*.213
                caisse_fleurs(o,m,X*s,FLEURS[(7+j+s)%6],r,n=14,w=1.647)
                ramee(g,m,.0 if s==1 else pi,r,k=(1+j)%5,largeur=.692,chute=.693)
        for k in (-1,1):
            # Les pieux mordent dans la pierre. La traverse centrale
            # enjambe toute la passe utile au-dessous des deux décharges.
            t=bord(.5+k*2.788/(2.*RAYON))-Z*.182*s
            q=t-Y*1.348
            o.poutre(q,t,.232,FONCE,BOIS)
            o.poutre(q,t-X*1.65*k-Y*.206,.196,CHENE,BOIS)
            o.poutre(q,t+X*1.864*k-Y*.622,.197,FONCE,BOIS)
            o.bloc(q+Y*.099,(.354,.353,.38),PLINTHE,GRÈS)
            c.bloc(q+Y*.642,(.284,1.296,.274),POIX,PLEIN)
        q=bord(.5)-Z*.183*s-Y*.423
        o.poutre(q-X*3.108,q+X*3.108,.254,POIX,BOIS)
        c.poutre(q-X*3.108,q+X*3.108,.259,POIX,PLEIN)


def lessive(o,r,a,b,n):
    from voilure_blender import toile_tendue
    u=(b-a).normalized()
    v=u.cross(Y).normalized()
    cable(o,a,b,.754,.024,CORDAGE,28)
    def a_la_corde(t):
        return a.lerp(b,t)-Y*3.016*t*(1.-t)
    for i in range(n):
        if i%7==5:continue
        d=r.uniform(.58,.896)
        q=a_la_corde((i+.5-.5*d)/n)
        t=a_la_corde((i+.5+.5*d)/n)
        m=-Y*r.uniform(.641,1.284)+v*r.uniform(.125,.496)
        col=r.choice(["e3dbc6","fef2de","efe8e0","e4e6ed","d8aa6c",BLEU])
        toile_tendue(o,q,t,t+m+u*.068,q+m-u*.035,col,LIN if i%3==0 else col,
                     v*.117,vent=.173,les=3,hauteur=5,ralingue=.0,motif=3 if i%3==0 else 0)
        for p in (q,t):o.poutre(p-Y*.058,p+Y*.037,.031,CHENE,BOIS)


def front_de_cale(g,o,c,r):
    """Les guides du vantail restent à l'extérieur des 4,60 m d'eau."""
    a=point(963.,3.,-2708.22)
    for s in (-1,1):
        p=a+X*2.661*s
        chanter(o,c,p+Y*2.076,.429,4.187,.411,FONCE)
        for k in range(6):
            q=p+Y*(.269+k*.74)
            o.bloc(q,(.483,.136,.477),FONTE,FER)
            disque(o,q-Z*.249,Z,.046,.054,OR,LAITON,10)
        o.poutre(p+Y*3.987-Z*.179,p+Y*2.591-Z*.179+X*1.721*s,.184,CHENE,BOIS)
        b=p+X*s*1.869+Y*3.673-Z*.463
        o.poutre(b,b+Z*.679,.127,FONCE,BOIS)
        o.fut(b,b-Y*.238,.021,.021,FONTE,FER)
        lanterne(o,b-Y*.61,X,1.311,"ffcb53" if s<0 else "ff947a")
        g.eclairer(b-Y*.772,"ffc175",4.491,.989)
        # Parement humide de part et d'autre du canal.
        for j in range(4):
            q=a+X*s*(3.681+j*2.547)+Y*.479+Z*.096
            o.bloc(q,(2.541,.968,.193),"a98566",BLOC)
            o.bloc(q+Y*.542,(2.521,.142,.298),"e6d5bd",GRÈS)
        for j in range(12):
            q=point(963.+s*2.281,1.237,-2708.296-j*.664)
            o.bloc(q,(.096,.588,.656),r.choice(("6b7862","66786f","778272")),BLOC)
            if j%4==0:
                t=q+Y*1.721
                o.bloc(t,(.372,.198,.703),PIERRES[j%6],GRÈS)
        b=point(963.+s*2.683,5.48,-2715.518)
        # Les fanions pendent depuis les poteaux de la cale, en retrait
        # de l'axe des palans et du pont.
        pied=point(b.x,QUAI,b.z)
        for lot in o,c:
            lot.fut(pied-Y*.017,b+Y*.867,.081,.053,CHENE,BOIS,9)
            disque(lot,pied+Y*.09,Y,.197,.18,FONTE,FER,10)
        for h in (.199,.231,.674,2.994):
            disque(o,pied+Y*h,Y,.102,.049,OR,LAITON,10)
        disque(o,b+Y*.878,Y,.104,.129,OR,LAITON,12)
        from voilure_blender import toile_tendue
        m=b+Y*.751
        n=m+X*1.187*s
        o.poutre(m,n,.05,POIX,BOIS)
        toile_tendue(o,m,n,n-Y*1.626,m-Y*1.626,BLEU if s==1 else ROUGE,LIN,
                     -Z*.197,vent=.16,motif=3,hauteur=12,les=8)
    o.bloc(a+Y*4.039,(6.846,.308,.461),POIX,BOIS)
    o.bloc(a+Y*3.968-Z*.227,(5.721,.053,.065),OR,LAITON)
    # Adresse de l'atelier depuis la barque. Deux avirons et un gouvernail.
    q=a+Y*2.973-Z*.141
    for s in (-1.,1.):aviron(o,q-X*1.941*s-Y*.573,X*s+Y*.328,Y,4.144,"eabc79")
    disque(o,q-Z*.102,Z,.568,.091,BLEU,ÉMAIL,17)
    anneau(o,q-Z*.15,X,Y,.533,.048,OR,LAITON,18)
    for i in range(8):
        v=X*cos(i*pi/4)+Y*sin(i*pi/4)
        o.poutre(q-Z*.153,q-Z*.153+v*.621,.048,ECRU,BOIS)
    disque(o,q-Z*.206,Z,.133,.097,OR,LAITON,12)


def eau(g,o,c,r):
    from rovia_squares import frise
    passerelle_rouge(g,o,c,r)
    front_de_cale(g,o,c,Random(9127))
    for x,s in ((960.422,-1),(965.578,1)):
        for j,z in enumerate((-2758.27,-2752.74,-2746.9,-2739.761,-2733.148,-2726.82,-2715.817,-2710.31)):
            q=point(x,QUAI,z)
            h=1.347 if j in (0,5) else .684
            pieu(o,q,h,.131,prof=2.791,lien=True,dore=True)
            c.fut(q,q+Y*h,.154,.139,POIX,PLEIN,9)
            if j in (0,5):
                lanterne(o,q+Y*(h+.469),X,1.289,"ffcf7e")
            elif j in (2,4,6):
                for i in range(6):
                    anneau(o,q+Y*(.153+i*.051),X,Z,.168,.029,CORDAGE,BOIS,13)
        frise(o,point(x+.399*s,QUAI,-2759.4),point(x+.399*s,QUAI,-2722.24),.321,BLEU,LIN)
    lessive(o,r,point(958.717,8.093,-2749.85),point(967.481,8.236,-2744.94),11)
    lessive(o,r,point(957.53,9.811,-2733.64),point(967.96,7.903,-2736.613),8)
    # La ligne la plus basse unit les coins des deux coursives, à
    # distance du tablier. Un fanal jaune répond à celui de la porte.
    a=point(958.862,8.154,-2728.42)
    b=point(968.035,7.893,-2726.476)
    cable(o,a,b,.756,.029,CORDAGE,25)
    for j in range(1,8):
        t=j/8
        q=a.lerp(b,t)-Y*(3.024*t*(1.-t))
        o.fut(q,q-Y*.176,.023,.023,FONTE,FER)
        lanterne(o,q-Y*.477,Z,1.087,"ffd35d" if j%2==0 else "ff947a")
    g.eclairer((a+b)*.5-Y*1.527,"ffa05b",6.,1.372)
    # Au seuil, rames et provisions au pied des murs bas.
    for s in (-1,1):
        for j in range(3):
            p=point(963.+s*(4.483+j*3.724),QUAI,-2708.95)
            fardage(g,c,p,0. if s<0 else pi,((3,1,5) if s<0 else (0,5,2))[j])
            if j==1:
                ratelier(o,c,p-Z*.978,-X,r,7)
                poterie(g,c,p-Z*1.112+X*1.992,1.,r,1.223,2)
            else:
                ramee(g,p+Y*4.144+Z*.711,pi,r,k=3 if j==0 else 6,largeur=1.327,chute=1.21)


def parterre(g,o,c,p,r):
    """Le platane du plan est déjà en place. Le banc se cintre autour de lui."""
    from rovia_squares import marqueterie
    marqueterie(o,p,3.717,.562,41,[LIN,"c9966c"],BLEU,1)
    disque(o,p+Y*.133,Y,2.926,.296,"ccb08a",BLOC,36)
    disque(o,p+Y*.278,Y,2.818,.096,"62733a",MOUSSE,36)
    c.fut(p,p+Y*.313,2.978,2.964,POIX,PLEIN,25)
    for k in range(24):
        u,v,w=radial(k*pi/12),radial((k+.49)*pi/12),radial((k+.976)*pi/12)
        a=p+Y*.447
        for t in (2.736,2.973):
            o.poutre(a+u*t,a+w*t,.113,FONCE if k%4 else CHENE,BOIS,.208)
        o.poutre(p+u*2.841,a+u*2.841,.162,PLINTHE,GRÈS)
        if k%2==0:
            couleur(g,p+v*1.711+Y*.307,atan2(v.z,v.x),r,r.uniform(.849,1.176),k//2%6)
        g.pose("frondes","CanopTapis%d"%(k%4),p+v*2.118+Y*.281,k*.411,.845,96)
    for i in range(3):
        q=p+X*(6.074+i*2.571)+Z*2.51
        poterie(g,c,q,.79,r,1.318-i*.136,3+i%2)
    # Quatre mâts pour les toiles de la buvette. Les cordes rejoignent les
    # ferrures des mâts et les deux fanaux éclairent les bancs.
    from voilure_blender import toile_tendue
    from rovia_rues import table
    a=p+Z*6.811+X*3.247
    for j in range(4):
        t=a+X*(j%2)*6.676+Z*(j//2)*5.714
        h=3.651 if j in (0,3) else 4.231
        o.fut(t,t+Y*(h+.183),.089,.066,CHENE,BOIS,10)
        o.taille_douce(t+Y*.278,(.361,.559,.36),PLINTHE,GRÈS)
        c.fut(t,t+Y*h,.176,.129,POIX,PLEIN,9)
        disque(o,t+Y*(h+.184),Y,.117,.126,OR,LAITON,10)
        for k in range(4):
            anneau(o,t+Y*(h-.083+.038*k),X,Z,.091,.022,CORDAGE,BOIS,11)
        poterie(g,c,t+X*(.537 if j%2 else -.537),j,r,.927,3)
    toile_tendue(o,a+Y*3.624,a+X*6.676+Y*4.204,a+X*6.676+Z*5.714+Y*3.624,
                 a+Z*5.714+Y*4.204,"efdca1",BLEU,-Y*.723,vent=.214,motif=3,hauteur=12)
    for i in range(2):
        t=a+X*(2.013+2.356*i)+Z*2.861
        table(g,o,c,t+Z*(i-.5)*2.617)
        o.fut(t+Y*3.34,t+Y*2.898,.014,.014,FONTE,FER)
        lanterne(o,t+Y*2.65,X,.914)
    g.eclairer(a+X*3.3+Z*2.85+Y*2.311,"ffcb81",6.,1.287)


def port_des_agrumes(g,o,c,r):
    from rovia_ponts import cale
    from rovia_quais import navire
    from rovia_rues import lampes, banc_fleuri
    from rovia_squares import frise, massif
    # La cale plonge vers la barque et garde l'axe du canal transversal libre.
    p=point(935.21,QUAI,-2761.)
    cale(o,c,p,-X)
    navire(g,o,c,point(930.534,1.,-2764.01),Z,"Cinabre",pi*.5,r)
    for x in (920.38,942.73,955.61):
        q=point(x,QUAI,-2760.5)
        lampes(g,c,q)
        fardage(g,c,q+X*2.+Z*1.186,.0,4)
        ratelier(o,c,q-X*1.712+Z*.971,-X,r,6)
    for j in range(2):
        q=point(933.32+j*4.63,QUAI,-2753.69)
        etal(g,c,q,pi,2+j)
        fardage(g,c,q+X*2.,pi*.5,2+j,.708)
    frise(o,point(918.,QUAI,-2757.86),point(944.,QUAI,-2757.86),.377,ROUGE)
    massif(g,o,c,point(924.43,QUAI,-2756.42),.0,7.573,2.564,4,1.379,.396,2)
    banc_fleuri(g,c,point(934.611,QUAI,-2735.941),.0)
    # Au dos de la boutique, les claies de bois frais s'interrompent
    # au tournant de la venelle et reprennent après la vigne.
    for i in (0,1):
        p=point(944.935,QUAI,-2737.488-6.49*i)
        for k in range(2):
            q=p+Z*k*2.697
            t=q+Y*(.293+1.316*k)
            fardage(g,c,q,pi*.5,5 if k==1 else 1,.79)
            if k!=1:
                ramee(g,t+Y*3.586,pi*.5,r,k=6,largeur=1.2,chute=1.632)


def cours(g,o,c,r):
    from rovia_rues import pergola, banc_fleuri, table, lampes
    from rovia_squares import massif, marqueterie, frise, ombrelle
    # Une rose des vents en pierre, en face de la maison. Les deux
    # venelles sont alignées sur la descente et la rive ouest.
    parterre(g,o,c,point(930.16,QUAI,-2663.57),Random(9227))
    port_des_agrumes(g,o,c,Random(2847))
    place=point(963.,QUAI,-2656.84)
    for rayon,largeur,n,forme in [(1.74,.412,16,1),(4.822,.441,48,2),(6.819,.244,64,0)]:
        marqueterie(o,place,rayon,largeur,n,[LIN,"cdb899"],BLEU,forme)
    for j in range(16):
        t=j*pi/8.
        u,v=radial(t),radial(t+pi*.5)
        l=[4.681,2.573,3.546,2.573][j%4]
        q=place+Y*.034
        for s in (-1,1):
            o.face([q,q+u*.881+v*s*.349,q+u*l],BLEU if s==1 else LIN,GRÈS)
    disque(o,place+Y*.045,Y,.414,.02,OR,LAITON,18)
    for s in (-1,1):
        a=place+X*6.612*s
        frise(o,a+Z*6.73,a+Z*16.531,.542,BLEU,LIN)
        a=place+X*9.618*s+Z*4.727
        massif(g,o,c,a,pi*.5,9.341,3.78,1 if s==1 else 4,1.63,.387,2)
        banc_fleuri(g,c,a-X*s*2.589,-s*pi*.5)
        p=point(963.+s*5.61,QUAI,-2672.86)
        ratelier(o,c,p,X,r,8)
        fardage(g,c,p+X*s*3.189,.0,1)
        poterie(g,c,p-X*s*1.812,.121,r,1.497,4)
        lampes(g,c,p+Z*2.04+X*6.113*s)
    # Petit café sous les glycines à l'ouest, avec deux tables en dehors
    # de la treille. Le beau côté regarde le grand arbre de la placette.
    pergola(g,o,c,point(934.732,QUAI,-2686.744),Z,5)
    for j in range(4):
        q=point(930.041,QUAI,-2695.313+5.33*j)
        table(g,o,c,q)
        ombrelle(o,c,q+X*1.019,r,BLEU if j%2 else ROUGE)
    massif(g,o,c,point(923.654,QUAI,-2687.014),pi*.5,19.293,4.914,5,1.739,.367,3)
    # À l'est, le bois précieux arrive par caisses. Les étals
    # embrassent le coude entre le grand hangar et les maisons blanches.
    for i in range(3):
        q=point(989.791+5.236*i,QUAI,-2749.488)
        etal(g,c,q,.0,i)
        fardage(g,c,q+Z*.922+X*1.946,pi*.5,2+i)
    massif(g,o,c,point(993.168,QUAI,-2736.031),.0,12.773,4.216,3,1.547,.351,2)
    for p,w,k in [(point(936.034,QUAI,-2728.074),8.7,2),
                 (point(985.143,QUAI,-2709.633),9.78,1),
                 (point(985.288,QUAI,-2688.195),8.907,3),
                 (point(951.314,QUAI,-2643.075),6.294,5)]:
        massif(g,o,c,p,0.,w,3.92,k,1.611,.368,1)
    for s in (-1,1):
        x=963.+s*15.54
        frise(o,point(x,QUAI,-2716.),point(x,QUAI,-2674.039),.377,"a6754c",LIN)
        for j in range(5):
            q=point(963.+s*13.868,QUAI,-2705.384+j*5.843)
            if j%2: fardage(g,c,q,s*pi*.5,(j+2)//2,.933)
            else: poterie(g,c,q,s*pi*.5,r,1.318,j)
            if j==2: lampes(g,c,q+Z*1.892)
    for p in (point(926.789,QUAI,-2727.15),point(970.,QUAI,-2664.24),point(950.,QUAI,-2654.419)):
        lampes(g,c,p)


def abords(g,o,c,sortie):
    """La trame des petites boutiques se règle sur les baies déjà présentes."""
    from rovia_calfat_plan import pignons
    def lire(prefixe):
        return json.loads((sortie/"jeu/monde"/(prefixe+"rovia.json")).read_text(encoding="utf-8"))
    for i,k,centre,a,(w,h,d) in pignons(lire(""),lire("quartiers_"),(185,187,198,199)):
        r=Random(17041+i)
        # 185 et 187 offrent leur flanc nu dans l'axe du pont.
        # Les deux immeubles du fond portent leurs loggias au revers.
        v=radial(a)
        if i==185:v=-v
        if i in (198,199):v=Y.cross(v)
        u=Y.cross(v)
        t=atan2(u.z,u.x)
        p=point(*centre)+v*(5.5*w if i in (185,187) else 6.*d)
        if i in (198,199):
            for j in range(3):
                q=p+u*(j-1)*3.289*w
                b=q+Y*(7.921 if i==198 else 7.044)*h
                balconnet(o,o,b,u,2.925,r,k if i==198 else 0)
                ramee(g,b+Y*.971+v*.981,t,r,(i+2*j)%6,1.321,1.217)
            if i==199:
                stores(o,p+Y*3.743,u,6.182,1.961,BLEU,r,.618)
                for s in (-1,1):
                    poterie(g,c,p+v*1.231+u*3.644*s,t,r,1.728,0)
            else:
                g.pose("treilles","Glycine1",p+v*.423+Y*4.974,t,1.426,172)
            continue
        # Balcon de pierre et loges de fer forgé à hauteurs alternées.
        for j in range(4):
            q=p+u*(j-1.5)*2.597*d
            b=q+Y*(3.948+.208)*h
            if i==185 or j in (0,3):
                balconnet(o,o,b,u,2.346,r,0)
                caisse_fleurs(o,b+v*.927+Y*1.135,u,FLEURS[(i+j)%5],r,7,1.526)
                ramee(g,b+v*.991+Y*1.054,t,r,5 if i==185 else 4,.854,.979,181)
            b=q+Y*(6.988+.51)*h
            if j in (1,2) and i==187:
                caisse_fleurs(o,b+v*.295,u,FLEURS[j+2],r,8)
            if (j%3==0 and i==187) or (i==185 and j%2==0):
                g.pose("treilles","Glycine%d"%((i+j)%5),b+Y*1.861+v*.204,t,1.144,190)
        if i==187:
            # Sous la toile bleue se vendent les ferrures. La distance au mur
            # laisse la traverse de sortie du hangar entièrement praticable.
            stores(o,p+Y*3.483,u,10.719,1.914,BLEU,r,.643)
            for s in (-1,1):
                q=p+u*5.436*s
                poterie(g,c,q+v*(.526 if s<0 else .749),t,r,1.096 if s<0 else 1.483,2 if s<0 else 0)
                fardage(g,c,p+v*.746+u*s*3.344,t,1 if s==1 else 3,.887)
                b=p+u*1.657*s+v*.597
                o.poutre(b+Y*2.634,b+Y*2.634-v*.617,.073,FONTE,FER)
                lanterne(o,b+Y*2.321,u,1.127,"ffc877")
            # L’enseigne de cuivre reprend le profil des dames de nage.
            b=p+v*.756+Y*5.636*h
            for s in (-1,1):
                o.poutre(b+u*s*.691,b+u*s*.691-v*.837,.112,CHENE,BOIS)
            disque(o,b,v,.987,.226,POIX,BOIS,23)
            disque(o,b+v*.126,v,.887,.061,BLEU,ÉMAIL,26)
            anneau(o,b+v*.173,u,Y,.832,.047,OR,LAITON,30)
            m=b+v*.218+Y*.169
            o.courbe([m-u*.392+Y*.269,m-u*.297-Y*.251,m-Y*.336,
                      m+u*.297-Y*.251,m+u*.402+Y*.274],.076,OR,LAITON,9,lisser=True)
            o.poutre(m-Y*.32,m-Y*.728,.128,OR,LAITON)
        else:
            stores(o,p+Y*3.792+u*2.041,u,6.298,1.645,ROUGE,r,.44)
            ratelier(o,c,p+v*.893+u*2.847,u,r,7)
            fardage(g,c,p+v*.919-u*.118,t,4,.86)
            poterie(g,c,p+v*.768-u*3.412,t,r,1.78,2)


def calfat(sortie,controle=None):
    g=Fabrique("Calfat004","rovia",sortie)
    for cle,nom in [("cour_des_calfats","Placette"),("chenal_des_rames","Rames"),
                    ("sous_les_fermes","Quille")]:
        o=g.lot(cle,nom)
        c=g.contact(cle,nom)
        if nom=="Placette":
            cours(g,o,c,Random(413961))
            abords(g,o,c,sortie)
        elif nom=="Rames":
            for i,lot in enumerate(LOGIS):
                maison_du_rio(g,o,c,i,lot,Random(421213+17*i))
            eau(g,o,c,Random(43457))
        else:
            hangar(g,o,c,point(*HANGAR),Random(421307))
        g.ajouter(cle,o,c)
    if controle is not None:
        controle(g)
        return
    g.finir((963.,QUAI,-2715.),119.)
