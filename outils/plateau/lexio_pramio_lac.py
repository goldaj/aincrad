"""Les deux chemins se séparent au dernier verger, en vue de la rive basse."""
# ruff: noqa: F403,F405
from lexio_pramio_atelier import *


def aux_pieux(m,sol,p,r=.226):
    """Le fût mord le terrain au point le plus bas sous son pourtour."""
    bas=min(sol.hauteur(p.x+r*cos(tau*i/8),p.z+r*sin(tau*i/8)) for i in range(8))-.422
    a=P(p.x,bas,p.z)
    m.fut(a,p+Y*.643,r*1.17,r,CHENE,BOIS,8)
    for t in (p+Y*.419,p+Y*.612,p-Y*.341):
        disque(m.o,t,Y,r*1.151,.074,FERRE,FER,8)
    disque(m.o,p+Y*.662,Y,r,.039,MIEL,BOIS,8)


def corde(m,a,b,ecart=3.):
    o=m.o
    n=max(1,ceil((b-a).length/ecart))
    m.c.face([a,b,b+Y*1.06,a+Y*1.06],CHENE,PLEIN)
    for i in range(n):
        p,q=a.lerp(b,i/n),a.lerp(b,(i+1)/n)
        for t in (p,q) if i==n-1 else (p,):
            o.poutre(t-Y*.313,t+Y*1.146,.181,MIEL,BOIS)
            disque(o,t+Y*1.029,Y,.136,.145,FERRE,FER,8)
        for h in (.463,.972):
            pts=[p.lerp(q,j/8)+Y*(h-.171*sin(pi*j/8)) for j in range(9)]
            o.courbe(pts,[.037]*9,PAILLE,ÉTOFFE,6,lisser=True)
            for x in (p,q) if i==n-1 else (p,):
                disque(m.d,x+Y*h,Y,.132,.058,PAILLE,ÉTOFFE,9)


def plancher(m,x,z,l,e,h=PLANCHER):
    o,d=m.o,m.d
    q=P(x,h,z)
    m.c.bloc(q-Y*.13,(l,.26,e),CHENE)
    n=ceil(e/.419)
    for j in range(n):
        p=q+Z*e*((j+.5)/n-.5)
        o.bloc(p-Y*.079,(l,.158,e/n-.014),melange(MIEL,m.r.uniform(.769,1.103)),BOIS)
        for s in (-1,1):
            disque(d,p+X*s*(l*.5-.243),Y,.037,.018,FERRE,FER,6)
    for s in (-1,1):
        o.bloc(q-Y*.302+X*s*(l*.5-.212),(.348,.349,e),CHENE,BOIS)


def roue(m,p,u,r):
    """Roue à augets. L'intrados plonge de quelques centimètres dans la nappe."""
    v=u.cross(Y)
    o,d=m.o,m.d
    m.fut(p-v*3.771,p+v*1.562,.317,.321,CHENE,BOIS,12)
    disque(o,p,Y.cross(u),.668,1.902,MIEL,BOIS,12)
    for s in (-1,1):
        a=p+v*s*.888
        for e,w,c in ((1.008,.144,CHENE),(.847,.192,MIEL),(.284,.117,BRONZE)):
            anneau(o,a,u,Y,r*e,w,c,BOIS,32)
        for k in range(12):
            t=u*cos(k*tau/12)+Y*sin(k*tau/12)
            o.poutre(a+t*.264,a+t*r,.192,CHENE,BOIS)
            disque(d,a+t*r*.839+v*s*.113,v,.083,.061,OR,LAITON,7)
        corolle(o,a+v*s*.183,u*s,Y,.847,AZUR)
    for i in range(24):
        t=u*cos(tau*i/24)+Y*sin(tau*i/24)
        q=p+t*.979*r
        o.poutre(q-v*1.043,q+v*1.043,.416,MIEL,BOIS,.208)
        for s in (-1,1):
            disque(d,q+v*1.064*s,v,.143,.117,BRONZE,LAITON,8)
    for s in (-1,1):
        for k in (-1,1):
            a=p+v*s*1.436
            o.poutre(a-u*k*1.383-Y*r,a,.241,DATTE,BOIS)


def moulin(g,sol):
    m=Fixe(g,"ponton","Débarcadère")
    o,d=m.o,m.d
    plancher(m,-2350.,3052.,4.794,48.)
    plancher(m,-2355.824,3071.,6.854,5.298)
    plancher(m,-2365.242,3071.,11.982,11.816)
    # Poteaux et garde-corps préservent les deux embranchements.
    for s in (-1,1):
        x=-2350.+s*2.281
        for i in range(13):
            z=3028.622+i*3.896
            if s<0 and i==11:
                continue
            p=P(x,PLANCHER,z)
            aux_pieux(m,sol,p)
            if i in (0,4,8,12):
                o.poutre(p,p+Y*2.683,.133,CHENE,BOIS)
                lanterne(o,p+Y*2.716,X,.893,AMBRE,FERRE)
        for a,b in ([(3028.322,3068.329),(3073.714,3075.894)] if s<0 else [(3028.322,3075.894)]):
            corde(m,P(x,PLANCHER,a),P(x,PLANCHER,b),3.959)
        for z in (3068.464,3073.537):
            if s>0:
                corde(m,P(-2352.407,PLANCHER,z),P(-2359.182,PLANCHER,z))
        z=3071.+s*5.849
        corde(m,P(-2371.106,PLANCHER,z),P(-2359.357,PLANCHER,z))
        for a,b in ((3065.21,3068.366),(3073.621,3076.739)):
            if s>0:
                corde(m,P(-2359.316,PLANCHER,a),P(-2359.316,PLANCHER,b))
        for x in (-2370.633,-2365.217,-2359.788):
            aux_pieux(m,sol,P(x,PLANCHER,z))
    corde(m,P(-2352.249,PLANCHER,3075.916),P(-2347.754,PLANCHER,3075.916))
    corde(m,P(-2371.124,PLANCHER,3065.191),P(-2371.124,PLANCHER,3076.753))
    q=P(-2365.287,PLANCHER,3071.)
    roue(m,q+Y*2.976+Z*7.577,X,4.228)
    for s in (-1,1):
        for t in (-1,1):
            p=q+X*s*4.953+Z*t*4.75
            m.bloc(p+Y*2.472,(.376,5.022,.376),DATTE,BOIS)
            for u in (-X*s,-Z*t):
                o.poutre(p+Y*3.351,p+u*1.649+Y*4.887,.212,MIEL,BOIS)
            disque(o,p+Y*.411,Y,.358,.822,TUF,GRÈS,8)
            disque(o,p+Y*.886,Y,.338,.129,BRONZE,LAITON,8)
            lanterne(o,p+Y*2.941-Z*t*.492,X,.941,AMBRE,FERRE)
        for u in (X*s,Z*s):
            a=q+u.cross(Y)*4.829
            o.bloc(a+Y*4.819,(10.884,.269,.327),CHENE,BOIS,equerre(u))
        banne(o,q+Y*4.718+X*s*5.071,-Z*s,8.723,1.477,.809,AZUR,11)
    toit(o,d,m.c,q+Y*5.036,X,11.487,11.183,3.966,ROUILLE,2.095)
    # Lanternon traversant et pignons à roue dentée, visibles depuis le versant.
    h=q+Y*8.331
    m.bloc(h,(5.926,1.161,2.973),CREME,GRÈS)
    for s in (-1,1):
        for i in range(-2,3):
            p=h+X*i*1.039+Z*s*1.541
            o.bloc(p,(.791,.737,.146),FERRE,BOIS)
            for k in range(3):
                d.bloc(p+Z*.094*s+Y*.194*(k-1),(.727,.057,.126),MIEL,BOIS)
        for t in (-1,1):
            p=h+X*2.74*s+Z*1.391*t
            o.bloc(p,(.216,1.966,.202),CHENE,BOIS)
        p=h+X*s*3.012
        corolle(o,p,Y.cross(X*s),Y,.521,AZUR)
        p=q+X*s*4.881
        o.bloc(p+Y*4.395,(.302,.406,9.491),TUF,GRÈS)
        for t in (-1,1):
            z=p+Z*t*4.693
            a=z-Z*t*.989+Y*1.036
            pot(o,a,.353,.511,AZUR,True,9)
            touffe(d,a+Y*.474,m.r,.934,ROSE)
            o.poutre(a-Y*.046,z+Y*.981,.194,CHENE,BOIS,.884)
            o.poutre(a-Y*.057,z+Y*.268,.106,MIEL,BOIS)
    toit(o,d,m.c,h+Y*.566,X,6.657,3.719,1.974,AZUR,1.596)
    p=h+Y*2.425
    disque(o,p+Y*1.628,Y,.074,3.596,BRONZE,LAITON,8)
    o.boule(p+Y*3.452,(.222,)*3,OR,LAITON,10,5)
    for y,l,c in ((3.241,4.015,PAILLE),(2.671,3.172,ROUILLE),(2.082,2.417,LAIT)):
        a=p+Y*y
        b=a+X*l*.491+Z*l*.096-Y*.249
        e=b+X*l*.513-Z*l*.147+Y*.329
        o.face([a,b,b-Y*.466,a-Y*.446],c,TOILE)
        o.face([b,e,b-Y*.466],c,TOILE)
    for i in range(3):
        a=q+X*(3.174-i*2.961)
        o.poutre(a+Y*4.237+Z*4.842,a+Y*4.237-Z*4.842,.234,MIEL,BOIS)
        p=a-Z*2.966
        baril(o,p,1.299,.531,12,ouvert=True)
        m.c.fut(p,p+Y*1.287,.531,.535,MIEL,PLEIN,10)
        m.g.eclairer(a+Y*2.937,FEUX[1],5.638,1.027)
    a=q+Z*3.537
    m.fut(a,a+Y*.724,.723,.707,TUF,GRÈS,16)
    disque(o,a+Y*.716,Y,1.076,.233,"72695f",ROC,24)
    disque(o,a+Y*.867,Y,.891,.081,PAILLE,TERRE,24)
    o.poutre(a+Y*.89,a+Y*3.156,.264,MIEL,BOIS)
    disque(o,a+Y*2.625,Y,.958,.252,CHENE,BOIS,16)
    for i in range(18):
        u=radial(tau*i/18)
        o.poutre(a+Y*2.669+u*.863,a+Y*2.961+u*.944,.154,MIEL,BOIS)
    for s in (-1,1):
        b=a+X*3.186*s
        caisse(o,b,(1.107,.826,1.036),X,True)
        m.c.bloc(b+Y*.417,(1.107,.826,1.036),CHENE)
        assise(m,q+X*2.981*s+Z*1.972,-X,OLIVE,1.008,2.511)
    m.ajouter()


def barque(g):
    """Petit canot à clins amarré. Le bord extérieur ferme l'accès à la coque."""
    m=Fixe(g,"canot","Canot")
    o,d=m.o,m.d
    q=P(-2345.351,.558,3054.86)
    for s in (-1,1):
        for i in range(14):
            def virure(j,h):
                t=(j-7)/7.
                return q+Z*4.251*t+X*s*((1.-t*t)*(.93+h*.152)+.026)+Y*(h+.469*t*t)
            for y,t in ((-.36,ARGILE),(-.097,LAIT),(.166,AZUR),(.429,OCRE)):
                a,b,c,e=virure(i,y),virure(i+1,y),virure(i+1,y+.267),virure(i,y+.267)
                o.face([a,b,c,e],t,BOIS)
                o.poutre(c,e,.071,CHENE,BOIS)
    # Une amarre par extrémité, commune aux deux flancs du canot.
    for t in (1.,-1.):
        a=q+Z*4.241*t+Y*1.087
        o.poutre(a,a-Y*1.017,.157,CHENE,BOIS)
        b=P(-2347.731,2.214,3054.86+t*5.593)
        o.courbe([a,(a+b)*.5-Y*.244,b],(.033,)*3,PAILLE,ÉTOFFE,6)
    for j in (-1,0,1):
        t=q+Z*j*1.759
        o.bloc(t+Y*.36,(1.853-.247*abs(j),.13,.584),MIEL,BOIS)
    o.bloc(q+Y*.057,(1.657,.081,4.046),CHENE,BOIS)
    for s in (-1,1):
        a=q+X*.418*s+Y*.539
        d.poutre(a+Z*2.414,a-Z*1.821,.081,MIEL,BOIS)
        d.bloc(a-Z*2.189,(.191,.094,.81),OCRE,BOIS)
    m.ajouter()
