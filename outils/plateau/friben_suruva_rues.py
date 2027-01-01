"""Jardins du domaine intérieur et chemins de Suruva."""
# ruff: noqa: F403,F405
from friben_suruva_atelier import *
from friben_suruva_toits import logis

FEUILLES=("508355","68974a","3c724d","5c9848")
FLEURS=("f7d363","ee7756","a887cf","ffe7c0")


def bouquet(o,d,p,h,k,c=9):
    disque(o,p+Y*h*.141,Y,h*.392,h*.318,LIERRE,LIMBE,7)
    for i in range(c):
        u=radial(tau*i/c)
        q=p+Y*h*.273+u*.181*h
        e=(.568+.249*cos(4.7*i))*h
        feuille(d,q,u*e+Y*(.186 if i%2 else .577)*h,Y.cross(u)*h*.188,FEUILLES[(i+k)%4])
        t=q+Y*e*.806+u*e*.381
        if i%2:
            d.poutre(q,t,.023*h,IF,TRONC)
            d.boule(t,(.119*h,.131*h,.119*h),FLEURS[k%4],PETALE,5,3)


def arbre(m,k,grand):
    o,d,r=m.o,m.d,m.r
    p=P(0.,-.241,0.)
    h=(8.711 if grand else 6.963)+.809*k
    if not grand:
        m.fut(p,p+Y*.671,1.243,1.127,BASALTE,GRÈS,10)
        disque(o,p+Y*.692,Y,1.253,.181,MIEL,GRÈS,10)
        disque(o,p+Y*.778,Y,1.111,.087,IF,TERRE,10)
    bout=p+Y*h*.81+X*.171
    m.fut(p,p+Y*h*.613,.458 if grand else .322,.232,NOIX,TRONC,8)
    o.fut(p+Y*h*.556,bout,.242,.077,VEINE,TRONC,6)
    if grand:
        for i in range(6):
            v=radial(tau*i/6.)
            o.fut(p+Y*1.472,p+v*1.072,.243,.107,NOIX,TRONC,6)
            bouquet(o,d,p+v*1.127+Y*.223,.813,k+i,6)
    for j in range(8 if grand else 6):
        v=radial(j*2.4)
        e=.349+.061*j
        a=p+Y*h*e
        b=a+v*(r.uniform(1.636,2.536) if grand else r.uniform(.411,.874))+Y*h*.153
        o.fut(a,b,.163,.076,VEINE,TRONC,6)
        c=((k+j//3)%4 if grand else k)
        couleur=FEUILLES[c] if grand or k!=2 else ("b65a3e" if j<3 else "dd9248")
        rayon=(1.649 if grand else .917)*(1.+.129*sin(j*1.738))
        o.boule(b,(rayon,rayon*(1.31 if not grand else 1.029),rayon),couleur,LIMBE,7,5)
        for i in range(5):
            n=radial(i*2.4+1.384*j)
            q=b+n*rayon*.83+Y*r.uniform(-.478,.531)*rayon
            d.boule(q,(rayon*.413,rayon*.508,rayon*.434),melange(couleur,r.uniform(.81,1.31)),LIMBE,5,3)
            feuille(d,q+n*rayon*.351,n*rayon*.331-Y*.452,Y.cross(n)*rayon*.226,FEUILLES[(k+j)%4])
    o.boule(bout+Y*.903,(1.092 if grand else .741,1.431,1.098 if grand else .758),
            FEUILLES[(k+1)%4] if grand or k!=2 else "c28145",LIMBE,7,5)


def ombriere(m,k,w,l):
    o,d=m.o,m.d
    q=P(0.,0.,0.)
    m.bloc(q-Y*.086,(w,.272,l),LIN)
    h=3.616 if w>5. else 2.864
    for s in (-1,1):
        for f in (-1,1):
            p=P((w*.5-.272)*s,0.,(l*.5-.311)*f)
            m.bloc(p+Y*h*.5,(.247,h,.247),NOIX,BOIS)
            for t in (p+Y*.22,p+Y*(h-.26)):
                o.bloc(t,(.341,.251,.324),OR,LAITON)
            for v in (-s*X,-f*Z):
                d.poutre(p+Y*(h-.912),p+v*.913+Y*h,.119,MIEL,BOIS)
        for v,r,e in ((X,w,l),(Z,l,w)):
            u=Y.cross(v)
            p=q+v*(r*.5-.292)*s+Y*h
            o.poutre(p-u*e*.5,p+u*e*.5,.204,VEINE,BOIS)
    couleur=COMBLES[k%6]
    couverture(o,None,q+Y*h,X,w+.569,l+.628,1.43 if w>5. else .835,couleur,min(w*.411,l*.436))
    for s in (-1,1):
        b=q+X*s*(w*.5-.62)
        m.bloc(b+Y*.492,(.651,.131,l-.869),MIEL,BOIS)
        for r in (-1,1):
            p=b+Z*(l*.5-.708)*r
            o.bloc(p+Y*.246,(.578,.391,.198),NOIX,BOIS)
        m.c.bloc(b+Y*.212,(.586,.473,l-.937),NOIX,PLEIN)
    if w<5.:return
    for i in range(-2,3):
        q0=q+Y*(h-.661)+X*i*1.114
        d.poutre(q0,q0+Y*.712,.048,NOIX,FER)
        lanterne(d,q0,X,.893,CHAUD,BASALTE)
    for s in (-1,1):
        p=P(3.147*s,0.,0.)
        m.bloc(p+Y*.561,(1.017,1.105,3.966),VEINE,BOIS)
        o.bloc(p+Y*1.171,(1.122,.145,4.118),MIEL,BOIS)
        for i in range(-2,3):
            b=p+Y*1.249+Z*i*.742
            if (s+k)%3:
                disque(d,b+Y*.061,Y,.264,.141,ROUILLE,ÉMAIL,7)
                bouquet(o,d,b+Y*.146,.613,k+i,7)
            else:
                for j in range(3):
                    d.bloc(b+Y*(.071+.132*j),(.491,.126,.408),COMBLES[(i+j+k)%6],TOILE,
                           equerre(radial(.16*sin(i+j))))
    for s in (-1,1):
        for i in range(-2,3):
            p=P(3.579*s,2.807,1.241*i)
            u=-Z*s
            pan(d,p,u,Y,.947,1.422,(LIN,ROUILLE,IF,SAFRAN)[(i+k)%4],ÉTOFFE)
            bourgeon(d,p+X*s*.012,Y,u,.822)


def modele(g,nom,k):
    m=Motif(g,nom+str(k))
    p=P(0.,-.028,0.)
    o,d=m.o,m.d
    if nom in ("Arbre","Aulne"):
        arbre(m,k,nom=="Arbre")
    elif nom in ("Kiosque","Marquise"):
        w,l=(8.107,8.107) if nom=="Kiosque" else (4.202,2.698)
        ombriere(m,k,w,l)
    elif nom=="Fanal":
        m.fut(p,p+Y*3.613,.133,.084,BASALTE,FER,7)
        o.fut(p,p+Y*.713,.289,.199,LIN,GRÈS,8)
        for y in (.711,2.187,3.336):
            disque(o,p+Y*y,Y,.163,.105,OR,LAITON,8)
        a=p+Y*3.244
        o.poutre(a-Z*.39,a+Z*.482,.098,VEINE,BOIS)
        o.fut(a+Z*.394-Y*.577,a+Z*.394,.173,.216,CHAUD,LAMPE,6)
        disque(o,a+Z*.394-Y*.617,Y,.198,.064,NOIX,FER,6)
        for i in range(6):
            t=radial(tau*i/6.)
            d.poutre(a+Z*.394+t*.216,a+Z*.394+t*.173-Y*.594,.041,BASALTE,FER)
        for s in (-1,1):
            bourgeon(d,p+Y*1.779+Z*s*.149,Y,X*s,.631,COMBLES[(k+2)%6])
    elif nom=="Julienne":
        m.bloc(p+Y*.383,(3.252,.844,.999),BASALTE,GRÈS)
        o.bloc(p+Y*.849,(3.387,.153,1.115),LIN,GRÈS)
        for i in (-1,0,1):
            bouquet(o,d,p+Y*.933+X*i*1.139,.961,k+i,8)
    elif nom=="Vasque":
        m.fut(p,p+Y*.816,.369,.543,COMBLES[k],ÉMAIL,9)
        disque(o,p+Y*.842,Y,.579,.091,OR,LAITON,9)
        bouquet(o,d,p+Y*.873,1.014,k,11)
    else:
        raise KeyError(nom)
    return m.enregistrer()


def poser(g,carte,emp):
    logis_par_type=[logis(g,k) for k in range(N_MAISONS)]
    reserve={}
    def fabriquer(n,k):
        cle=(n,k)
        if cle not in reserve:reserve[cle]=modele(g,n,k)
        return reserve[cle]
    for t,k,f in adresses(emp):
        q=P(t.x,SOL,t.z)
        if t.sorte=="toit":
            logis_par_type[k].poser(q,t.angle,(t.largeur/16.,f,t.epaisseur/10.),79)
        elif t.sorte=="arbre":
            fabriquer("Arbre",k).poser(q,t.angle,t.largeur/10.)
        else:
            fabriquer("Kiosque",k).poser(q,t.angle,t.largeur/9.571,61)
    for n,x,z,a,k in bords_place(carte):
        fabriquer(n,k).poser(P(x,PARVIS,z),a,.717 if n=="Arbre" else 1.,54)
    for n,x,z,a,k in mobilier(carte,emp):
        q=P(x,SOL,z)
        if n=="Arbre":
            e=.547
        else:e=1.
        fabriquer(n,k).poser(q,a,e,54)
        if n=="Fanal" and abs(x)<9.36:
            g.eclairer(q+Y*2.841,CHAUD,6.197,1.162)
