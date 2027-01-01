"""Tours de métier, galeries traversantes et logis resserrés sur les rues en courbe."""
# ruff: noqa: F403,F405
from friben_suruva_atelier import *


TEINTES_BAC=(IF,ROUILLE,VERTDEGRIS)


def chanfrein(d,p,u,l,teinte):
    """Section triangulaire ancrée dans la maçonnerie, extrémités fermées."""
    v=u.cross(Y)
    a=p-v*.118+Y*.093
    b=p-v*.118-Y*.068
    c=p+v*.112+Y*.024
    w=u*(l*.5)
    d.face([b-w,b+w,c+w,c-w],teinte,GRÈS)
    d.face([c-w,c+w,a+w,a-w],melange(teinte,1.083),GRÈS)
    d.face([b-w,c-w,a-w],teinte,GRÈS)
    d.face([b+w,a+w,c+w],teinte,GRÈS)


def croix(m,p,u,w,h,t,volet):
    """Le verre et son tableau restent lisibles de loin. Les croisillons et gonds sont proches."""
    v=u.cross(Y)
    d=m.d
    pan(m.o,p+v*.013,u,Y,w+.307,h+.349,NOIX,BOIS)
    pan(m.o,p+v*.028,u,Y,w,h,t,VITRE if t!=CHAUD else LAMPE)
    for s in (-1,1):
        a=p+Y*(h+.16)*.5*s+v*.091
        chanfrein(d,a,u,w+.477,LIN if s<0 else VEINE)
        if volet:
            q=p+u*s*(w*.5+.351)+v*.057
            pan(m.o,q,u,Y,.439,h+.136,volet,BOIS)
            for y in (-.26,.26):
                pan(d,q+Y*y*h+v*.026,u,Y,.45,.075,NOIX,FER)
    pan(d,p+v*.047,u,Y,w,.076,MIEL,BOIS)
    for i in (-1,1):
        pan(d,p+u*w*.177*i+v*.048,u,Y,.053,h,MIEL,BOIS)


def echoppe(m,k):
    o,d=m.o,m.d
    t=(VERTDEGRIS,CHARDON,PRUNE,SAFRAN,IF,ROUILLE)[k%6]
    for s in (-1,1):
        q=P(4.611*s,0.,4.588)
        croix(m,q+Y*1.656,X,3.376,1.694,"658d98" if (k+s)%4 else CHAUD,0)
        # Store tendu entre deux chevilles. La toile reste dans le retrait de la devanture.
        if (k+s)%3:
            a=q+Y*3.068
            for i in range(-3,4):
                p=a+X*(.614*i)
                col=t if i%2 else LIN
                b=p+Z*.751-Y*.273
                o.face([p-X*.308,p+X*.308,b+X*.308,b-X*.308][::-1],col,TOILE)
                o.face([b-X*.307,b-X*.307-Y*.128,b-Y*.219,b+X*.307-Y*.128,b+X*.307],col,TOILE)
            for n in (-1,1):
                p=a+X*1.923*n
                d.poutre(p-Y*.728,p+Z*.729-Y*.247,.061,MIEL,BOIS)
        for i in range(-3,4):
            q0=q+X*.449*i+Y*.481
            pan(d,q0+Z*.066,X,Y,.417,.542,t,BOIS)
            if s==1 and i%2:
                p=q+X*.423*i+Y*.935+Z*.146
                d.fut(p,p+Y*.313,.079,.114,m.r.choice((ROUILLE,VERTDEGRIS,LIN,OR)),ÉMAIL,5)
        if s==1:
            d.bloc(q+Y*.837+Z*.181,(3.488,.143,.375),MIEL,BOIS)
    if k not in PORCHES:
        q=P(0.,1.363,4.637)
        o.bloc(q,(2.081,2.799,.171),NOIX,BOIS)
        o.bloc(q+Z*.092,(1.774,2.554,.073),t,BOIS)
        for s in (-1,1):
            for t0 in (-1,1):
                b=q+X*.416*s+Z*.164
                pan(d,b+X*.317*t0,X,Y,.072,2.341,MIEL,BOIS)
                pan(d,b+Y*1.133*t0,X,Y,.573,.072,MIEL,BOIS)
            disque(d,q+X*.211*s+Z*.196-Y*.213,Z,.067,.095,OR,LAITON,7)
        bourgeon(d,q+Z*.222+Y*.471,Y,X,.782)
        p=q+Y*1.487
        d.bloc(p,(2.497,.198,.427),MIEL,BOIS)
        for s in (-1,1):
            d.poutre(p+X*s*1.032-Y*.416,p+X*s*1.032+Z*.207,.074,VEINE,BOIS)
        if k%2:
            p=q+X*1.568-Y*1.367+Z*.294
            d.fut(p,p+Y*.558,.132,.264,TEINTES_BAC[k%3],TERRE,6)
            for i in range(7):
                u=radial(tau*i/7.)
                feuille(d,p+Y*.481,u*.366+Y*(.409+.178*sin(i*3.)),Y.cross(u)*.094,
                        LIERRE if i%2 else POMME)
    else:
        for s in (-1,1):
            p=P(1.587*s,0.,4.445)
            d.bloc(p+Y*1.636,(.176,3.291,.204),VEINE,BOIS)
            d.poutre(p+Y*2.52,p-X*.5*s+Y*3.207,.128,NOIX,BOIS)
        for i in range(-2,3):
            d.bloc(P(0.,3.31,i*1.88),(3.119,.177,.176),NOIX,BOIS)
    p=P(-2.127,2.914,4.702)
    d.poutre(p,p+Z*.617,.103,NOIX,FER)
    disque(d,p+Z*.552-Y*.394,X,.366,.123,t,ÉMAIL,10)
    for s in (-1,1):
        bourgeon(d,p+Z*.552-Y*.403+X*s*.074,Y,-Z*s,.479)


def logis(g,k):
    m=Motif(g,f"Logis{k:02}",FACADES)
    o,d=m.o,m.d
    col=CHAUX_BOURG[(2*k+k//4)%6]
    toit=COMBLES[k%6]
    t=(NOIX,VEINE,IF,BASALTE)[k%4]
    etages=(2,2,1,1,2,3,2,2,1,2,3,2,1,2,2,1,2,1)[k]
    h=3.486+etages*2.819
    if k in PORCHES:
        for s in (-1,1):
            m.bloc(P(4.471*s,1.617,0.),(5.888,3.694,9.157),col,CHAUX)
        m.bloc(P(0.,3.416,0.),(3.096,.164,9.157),NOIX,BOIS)
        m.bloc(P(0.,-.109,0.),(3.102,.282,9.177),LIN,GRÈS)
    else:
        m.bloc(P(0.,1.634,0.),(14.842,3.701,9.157),col,CHAUX)
    echoppe(m,k)
    # Le seuil suit le porche. Les pavés s'arrêtent aux murs traversants.
    for s in (-1,1):
        a=P(0.,.047,s*5.647)
        pan(o,a,X,-Z,16.591,2.104,"ad9476" if k%2 else "b2a287",GRÈS)
        pan(o,a+Z*.839*s+Y*.006,X,-Z,16.597,.186,LIN,GRÈS)
        a=P(7.823*s,.047,0.)
        pan(o,a,X,-Z,.941,9.201,"a5917b",GRÈS)
        for j in range(-6,7):
            p=P(1.216*j,.052,s*5.353)
            pan(d,p,X,-Z,1.148,1.301,"bdab90" if j%2 else "b39f86",GRÈS)
        if (k+s)%3:
            a=P(7.68*s,0.,s*1.711)
            o.bloc(a+Y*.47,(.537,.897,2.612),BASALTE,GRÈS)
            o.bloc(a+Y*.953,(.618,.121,2.716),LIN,GRÈS)
            for i in (-1,0,1):
                b=a+Y*1.091+Z*i*.816
                d.boule(b,(.383,.371,.449),LIERRE,LIMBE,4,3)
                for r in (-1,1):
                    feuille(d,b,X*s*.326-Y*.386+Z*r*.257,Z*.128,POMME if r>0 else LIERRE)
        if k%4==1:
            p=P(7.658*s,2.849,0.)
            o.poutre(p,p+Z*s*.747-X*s*.049,.072,VEINE,BOIS)
            pan(o,p-Y*.847+X*s*.071,-Z*s,Y,1.186,1.779,PRUNE if s==1 else IF,ÉTOFFE)
            bourgeon(d,p-Y*.783+X*s*.089,Y,-Z*s,.97,OR)
    m.bloc(P(0.,(h+3.46)*.5,0.),(15.317,h-3.46,9.538),col if k%3 else LIN,CHAUX)
    o.bloc(P(0.,3.493,0.),(15.549,.283,9.721),NOIX,BOIS)
    for s in (-1,1):
        q=P(0.,0.,4.789*s)
        u=X*s
        for x in (-7.371,-2.066,2.066,7.371):
            a=q+u*x
            pan(o,a+Y*.5*(h+3.436),u,Y,.204,h-3.436,t,BOIS)
            d.bloc(a+Y*1.738-Z*s*.133,(.171,3.626,.292),t,BOIS)
            d.poutre(a+Y*2.905-Z*s*.217,a+Y*3.395+Z*s*.077,.147,VEINE,BOIS)
        for j in range(etages):
            y=4.977+2.819*j
            if j:
                pan(o,q+Y*(y-1.383)+Z*s*.034,u,Y,15.256,.139,t,BOIS)
            for x in (-4.741,0.,4.741):
                teinte=CHAUD if (int(x)+k+j+int(s))%7==3 else "60858b" if k%2 else "365d6d"
                croix(m,q+u*x+Y*y,u,1.731 if x else 1.974,1.558,teinte,t if (k+j)%3 and x else 0)
            if j==0 and s==1 and k%3:
                # Petit balcon d'observation à l'aplomb du porche.
                p=q+Y*3.863+Z*.286
                o.bloc(p,(3.245,.19,.838),VEINE,BOIS)
                o.bloc(p+Y*.888+Z*.41,(3.215,.105,.127),t,BOIS)
                for i in range(-5,6):
                    b=p+X*.304*i+Z*.4+Y*.446
                    if i%5:
                        pan(d,b,X,Y,.057,.877,t,FER)
                        pan(d,b,Z,Y,.059,.877,t,FER)
                    else:
                        d.bloc(b,(.073,.889,.073),t,FER)
                for n in (-1,1):
                    d.poutre(p+Y*.885+X*1.554*n,p+Y*.885+X*1.554*n+Z*.427,.084,t,BOIS)
                    d.bloc(p+Y*.274+X*n+Z*.149,(.717,.398,.424),ROUILLE,TERRE)
                    for i in (-1,0,1):
                        feuille(d,p+Y*.423+X*(n+i*.204)+Z*.318,Z*.375-Y*.32+X*i*.151,X*.149,LIERRE)
        a=P(7.673*s,0.,0.)
        u=-Z*s
        for j in range(etages+1):
            h0=1.84+3.018*j
            b=a+Y*h0
            if not j:b-=X*s*.238
            for r in (-1,1):
                croix(m,b+u*r*2.139,u,1.286,1.373,"597678",0)
        if k not in PORCHES and s<0:
            pan(o,P(0.,1.419,-4.592),-X,Y,2.094,2.841,t,BOIS)
            for r in (-1,1):
                croix(m,q-X*r*4.573+Y*1.824+Z*.201,-X,1.743,1.779,"517786",t)
    direction=X if k%4 else Z
    w,l=(16.26,10.695) if k%4 else (10.731,16.319)
    couverture(o,m.c,P(0.,h,0.),direction,w,l,(2.653,3.683,4.539)[k%3],toit,
                0. if k%3==0 else 1.377+.448*(k%5))
    p=P((1 if k%2 else -1)*4.081,h+1.653,-1.948)
    o.bloc(p,(.913,3.822,.817),ROUILLE,GRÈS)
    o.bloc(p+Y*1.829,(1.174,.267,1.058),LIN,GRÈS)
    if k in (1,5,9,13):
        b=P(4.957,h-.473,3.351)
        o.fut(b,b+Y*2.639,1.589,1.583,LIN,CHAUX,8)
        fleche(o,b+Y*2.578,1.859,4.288,toit)
        for i in range(8):
            v=radial(tau*(i+.5)/8)
            pan(o,b+v*1.478+Y*1.692,Y.cross(v),Y,.657,1.113,IF,VITRE)
    elif k%4:
        b=P(0.,h+.646,3.789)
        o.bloc(b,(2.935,1.836,2.431),LIN,CHAUX)
        couverture(o,None,b+Y*.913,Z,3.013,3.299,1.328,toit)
        croix(m,b+Z*1.234+Y*.186,X,1.328,1.132,"6791a4",0)
    return m.enregistrer()
