"""Une pêche au carrelet. Même nappe quadrillée, même axe du treuil aux deux extrémités."""
from rovia_pecherie import *
from rovia_lieux import claie
from rovia_usco import charge


def ouvrage(i):
    u=radial(pi/2.+i*pi/6.)
    v=u.cross(Y)
    q=point(*claie(i,0.,-17.473))
    return q,u,v



def sechoir(g,o,c,q,u,v,r):
    """Le séchoir latéral laisse de côté la perche et le carré de levage."""
    p=q+v*3.546+u*7.874+Y*1.532
    passerelle(o,c,q+u*3.177+v*3.546,p-u*1.734,2.573,r,profond=6.718)
    a=p-v*3.201
    planches(o,c,a,u,3.546,10.05,r)
    for s in (-1,1):
        for j in (-1,0,1):
            t=a+u*s*1.615+v*j*4.77
            pieu(o,t,-.096,.182,NOIX,6.771,False)
            for k in (-1,1):
                o.poutre(t-Y*1.094,t-Y*.271+v*k*1.56,.177,PIN,BOIS)
        bastingage(g,o,c,a+v*s*4.844,u,3.194,r)
    bastingage(g,o,c,a+u*1.619,v,9.592,r)
    bastingage(g,o,c,a-u*1.627-v*1.455,v,6.674,r,.872)
    for j in (0,1):
        p=a+u*1.418-v*4.441+v*j*4.238
        b=p+v*4.238
        for t in ((p,b) if j==0 else (b,)):
            o.poutre(t,t+Y*3.08,.126,NOIX,BOIS)
            c.poutre(t,t+Y*3.08,.136,NOIX,PLEIN)
            disque(o,t+Y*2.961,Y,.094,.084,OR,LAITON,10)
        o.poutre(p+Y*2.823,b+Y*2.823,.096,PIN,BOIS)
        if j:corde(o,p+Y*2.823,v,u,14,4.173,1.959)
        else:
            for n in range(13):
                t=p+v*((n+.5)*.326)
                axe=r.uniform(.351,1.118)
                o.poutre(t+Y*2.803,t+Y*(2.803-axe),.024,CORDAGE,BOIS)
                h=t+Y*(2.788-axe)
                o.boule(h,(.104,.219,.104),r.choice([JADE,CRAIE,CINABRE]),ÉMAIL,9,7)
                disque(o,h,Y,.111,.048,OR,LAITON,10)
    p=a-u*1.023-v*4.746
    balise(g,o,c,p,u,v,LAGON,3.412)
    poterie(g,c,a+u*.779-v*4.265,.08,r,.893)


def avancée(g,o,c,i,r):
    q,u,v=ouvrage(i)
    axe=pi/2.+i*pi/6.
    # Platelage au-dessus des traverses, de la cabane à la potence.
    a=point(*claie(i,.0,-5.796))
    b=q+v*5.038
    passerelle(o,c,a,b,3.396,r,arche=.323,pas=2.026,profond=5.725)
    planches(o,c,q+v*2.091,u,6.449,5.984,r)
    for s in (-1,1):
        p=q+u*3.052*s
        if i==7 and s==1:
            bastingage(g,o,c,p+v*.705,v,2.851,r)
            sechoir(g,o,c,q,u,v,r)
        else:bastingage(g,o,c,p+v*2.088,v,5.694,r)
        for t in (-.726,2.1,4.872):pieu(o,p+v*t,-.076,.204,NOIX,5.736,False)
        bastingage(g,o,c,q+u*s*1.551-v*.736,u,3.081,r,liens=False)
    charge(g,c,q+v*3.583-u*1.763,axe+.146,1)
    if i!=7:charge(g,c,q+v*3.892+u*2.159,axe-.019,0)
    # Poteaux de la fourche. Les deux jambages portent une perche légèrement
    # déversée. La poulie de retour sur la tête du mât est dans l'axe du filet.
    t=q-v*5.8
    t.y=7.966
    for s in (-1,1):
        base=q+u*s*2.657-v*.284
        m=q+u*s*.813+Y*4.226
        o.fut(base,m,.182,.111,NOIX,TRONC,10)
        o.fut(base+v*2.28,m-Y*.342,.124,.089,PIN,BOIS,9)
        c.fut(base,m,.189,.137,NOIX,PLEIN,9)
        c.fut(base+v*2.28,m-Y*.342,.124,.096,NOIX,PLEIN,9)
        disque(o,base+Y*.101,Y,.257,.242,OR,LAITON,10)
        o.poutre(m+u*s*.141,t+u*s*.087,.161,PIN,BOIS)
        # Hauban extérieur, strié de petits fanions.
        if s==1:drisse(o,m,t,r,[CRAIE,CINABRE,LAGON],.298,11)
        cable(o,m,t,.087,.021,NOIX,11)
        o.poutre(m,q+v*1.067+u*s*.179+Y*4.836,.131,NOIX,BOIS)
    o.poutre(q+Y*4.216-u*1.17,q+Y*4.216+u*1.17,.291,PIN,BOIS)
    o.poutre(t-u*.473,t+u*.473,.112,NOIX,BOIS)
    disque(o,t+v*.144,u,.169,.158,FER_NOIR,FER,16)
    disque(o,t+v*.144,u,.12,.199,OR,LAITON,16)
    for s in (-1,1):
        disque(o,t+u*s*.382,u,.122,.144,OR,LAITON,10)
    pivot=q+Y*1.054-u*.587
    o.poutre(t+v*.144+Y*.156,q+Y*4.254+v*.028,.032,CORDAGE,BOIS)
    o.poutre(q+Y*4.254+v*.028,pivot+v*.328+u*.341,.044,CORDAGE,BOIS)
    disque(o,q+Y*4.116,u,.169,.118,OR,LAITON,13)
    for s in (-1,1):
        aa=pivot+u*s*.538
        o.poutre(aa-Y*1.054,aa+Y*.117,.224,NOIX,BOIS)
        disque(o,aa,u,.155,.244,OR,LAITON,11)
    c.bloc(pivot-Y*.289,(2.083,1.779,1.721),NOIX,PLEIN,equerre(u))
    # Ceinture de flotteurs qui délimite l'aire de levage sur les trois côtés d'eau.
    for j in range(4):
        p=point(*claie(i,4.43*(1 if j in (0,1) else -1),-23.273+(4.34 if j in (0,3) else -4.34),1.091))
        b=point(*claie(i,4.43*(1 if (j+1)%4 in (0,1) else -1),-23.273+(4.34 if (j+1)%4 in (0,3) else -4.34),1.091))
        pieu(o,p,.671,.119,prof=4.852,dore=True)
        c.fut(p-Y*.152,p+Y*.698,.139,.118,NOIX,PLEIN,8)
        cable(o,p+Y*.257,b+Y*.257,.221,.039,NOIX,14)
        c.poutre(p+Y*.165,b+Y*.165,.355,NOIX,PLEIN,.066)
        for k in range(7):
            x=(k+.5)/7.
            a=p.lerp(b,x)+Y*(.257-.884*x*(1.-x))
            o.boule(a,(.144,.164,.144),CINABRE if k%2 else CRAIE,ÉMAIL,8,6)
            disque(o,a,Y,.149,.051,OR,LAITON,10)


def mecanisme(g,i):
    q,u,v=ouvrage(i)
    cle="balance_%02d"%i
    o=g.lot(cle,"NappeCarrelet%02d"%i)
    f=g.lot(cle,"CordeTreuil%02d"%i)
    t=g.lot(cle,"Tambour%02d"%i)
    centre=q-v*5.8
    centre.y=.862
    def noeud(x,z):
        rayon=(x*x+z*z)*.5
        return centre+(u*x+v*z)*2.726-Y*(.617*(1.-rayon)+.048*sin(2.*pi*x)*sin(2.*pi*z))
    # Les deux cerceaux s'élèvent au-dessus des quatre oreilles cousues au filet.
    arceau=centre+Y*2.013
    for s in (-1,1):
        for d in (-1,1):
            a=noeud(d,d*s)
            o.courbe([a.lerp(arceau,k/12.)+Y*.64*sin(pi*k/12.) for k in range(13)],
                     [.029+k*.0047 for k in range(13)],SABLE,BOIS,8)
            disque(o,a,Y,.079,.151,OR,LAITON,10)
            o.poutre(a,a.lerp(arceau,.71)+Y*.319,.022,NOIX,BOIS)
    for k in range(27):
        a=k/13.-1.
        largeur=.042 if k in (0,26) else (.022 if k%4==1 else .014)
        for axe in (0,1):
            points=[noeud(b/13.-1.,a) if axe else noeud(a,b/13.-1.) for b in range(27)]
            o.courbe(points,largeur,NOIX if largeur>.023 else CORDAGE,BOIS,4)
    disque(o,arceau+Y*.084,Y,.136,.219,PIN,BOIS,11)
    anneau(o,arceau+Y*.281,u,Y,.136,.039,OR,LAITON,13)
    # La corde se raccourcit exclusivement par l'extrémité basse. La poulie reste fixe.
    f.fut(arceau+Y*.364,arceau+Y*(7.966-arceau.y),.035,.035,CORDAGE,BOIS,10)
    pivot=q+Y*1.054-u*.587
    disque(t,pivot,u,.276,.738,LIE,BOIS,18)
    for j in range(16):
        anneau(t,pivot+u*((j-7.5)*.043),v,Y,.301,.029,CORDAGE,BOIS,16)
    for s in (-1,1):
        disque(t,pivot+u*.396*s,u,.399,.093,NOIX,BOIS,18)
        disque(t,pivot+u*.856*s,u,.154,.382,FER_DORE,LAITON,14)
        a=pivot+u*.961*s
        anneau(t,a,v,Y,.616,.059,CINABRE,BOIS,32)
        for j in range(8):
            b=v*cos(tau*j/8.)+Y*sin(tau*j/8.)
            t.fut(a,a+b*.786,.047,.039,NOIX,BOIS,8)
            disque(t,a+b*.716,b,.061,.118,OR,LAITON,9)
            t.boule(a+b*.816,(.065,.065,.065),CRAIE,BOIS,8,6)
    g.ajouter(cle,o,f,t)
