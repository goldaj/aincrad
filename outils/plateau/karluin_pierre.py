"""Maçonnerie, ornements et patine des ruines du cinquième plateau.

Les éléments porteurs sont cotés sur le nu de la pierre. La moulure
et l'usure de l'arête n'avancent pas la face du contact.
"""
from math import floor, hypot
from fabrique_blender import *
from fabrique_blender import rosace as ornement
from relief_jeu import Relief
from fabrique_blender import Fabrique as FabriqueCommune
from garde_lots import reserver as reserver_sorties


class Fabrique(FabriqueCommune):
    """Réserver chaque GLB avant que Blender écrive la scène et ses modèles."""
    def finir(self,centre,distance=31.,**annexes):
        sorties=reserver_sorties(self.cible,self.plateau,self.nom,self.lots,modeles=self.banques)
        super().finir(centre,distance,exports=sorties,**annexes)

BASALTE="485168"
SOMBRE="343947"
SCHISTE="59617a"
ARDOISE_BLEUE="586989"
FUMEE="786f73"
PIERRE="9895a0"
PÂLE="c6bdab"
CALCAIRE="dccbad"
MARBRE="efe2cc"
VERT="357573"
BLEU="2f5577"
BLEU_NUIT="20374e"
BRONZE="b98445"
LAIT="ffdf98"
ROUGE="b83b43"
ROUILLE="b44726"
MAUVE="754464"
MOUSSES=("586c3a","747c39","5b733c","839448","91a45b")
DORURES=("e3b363","b9783f","f8ce81","cd984c")


def rosace(o,p,u,v,rayon,ton,mat=ÉMAIL,nb=6,bouton=OR):
    # La rosace de la fabrique commune réserve le marqueur 15 aux pétales.
    # Sur la gravure et la toile, le shader y lit l'amplitude du vent.
    if mat in (ÉTOFFE,GRAVURE,TOILE):
        raise ValueError("Émail ou métal pour une rosace rigide")
    ornement(o,p,u,v,rayon,ton,mat,nb,bouton)


def paire(g,cle,nom):
    return g.lot(cle,nom),g.contact(cle,nom)


def axe(a,b):
    v=(b-a).normalized()
    return v.cross(Y).normalized(),v


def assise(o,p,taille,ton=PIERRE,mat=GRÈS,u=X,coupe=.035):
    o.taille_douce(p,taille,ton,mat,equerre(u),1,coupe)


def bloc(o,c,p,taille,ton=PIERRE,mat=GRÈS,u=X,coupe=.04):
    if coupe: assise(o,p,taille,ton,mat,u,coupe)
    else: o.bloc(p,taille,ton,mat,equerre(u))
    if c: c.bloc(p,taille,BLANC_CONTACT,PLEIN,equerre(u))


BLANC_CONTACT="e2e4ce"


def moellon(o,p,l,h,e,u,ton,grain=.05,graine=0.,mat=GRÈS):
    """Pierre à lits francs et arêtes ébréchées, avec dessus éclairci."""
    v=u.cross(Y)
    w=l*.5
    b=e*.5
    d=min(grain,w*.47,b*.48,h*.32)
    coins=[(w-d,b),(-w+d,b),(-w,b-d),(-w,-b+d),(-w+d,-b),(w-d,-b),(w,-b+d),(w,b-d)]
    haut=[]
    bas=[]
    for i,(x,z) in enumerate(coins):
        arris=d*(.37+.29*sin(7.21*graine+5.643*i)+.105*cos(4.29*i+graine))
        q=u*x+v*z
        bas.append(p+q-Y*(h*.5))
        haut.append(p+q*(1.-arris/max(w,b))+Y*(h*.5-.33*arris))
    for j in range(8):
        a,b0=(j-1)%8,j
        o.face([bas[a],haut[a],haut[b0],bas[b0]],melange(ton,1.12 if j%2==0 else .96),mat)
    o.face(haut[::-1],melange(ton,1.07),mat)
    o.face(bas,melange(ton,.62),mat)


def mur(o,c,p,u,l,h,e,ton=PIERRE,assises=0,debut=0.,r=None):
    """La base p est au milieu de l'assise inférieure, hors fondation."""
    q=p+Y*((h-debut)*.5)
    if c: c.bloc(q,(l,h+debut,e),BLANC_CONTACT,PLEIN,equerre(u))
    if not assises:
        assise(o,q,(l,h+debut,e),ton,BLOC,u,.064)
        return
    o.bloc(q,(l-.074,h+debut-.036,e-.076),melange(ton,.46),GRÈS,equerre(u))
    dh=(h+debut)/assises
    for j in range(assises):
        n=max(1,round(l/(1.94*dh)))
        coupes=[(-l*.5)]
        for k in range(1,n):
            v=(k+(-.24 if j%2 else .24)+.12*sin(j*1.6+k*2.7))*l/n-l*.5
            coupes.append(v)
        coupes.append(l*.5)
        for k,(a,b) in enumerate(zip(coupes,coupes[1:])):
            lumiere=.97+.15*sin(k*2.333+j*5.237+p.x*.18+p.z*.551)
            if j==0: lumiere*=.77
            moellon(o,p+Y*((j+.5)*dh-debut)+u*((a+b)*.5),b-a-.012,dh-.011,
                    e+(.009 if not r else r.uniform(-.014,.016)),u,melange(ton,lumiere),
                    .042,j+k*.124)


def frise(o,p,u,v,longueur,h,ton=OR,fond=BLEU,n=0):
    """Deux tons d'émail dans une grecque rabattue sur le nu d'un bandeau."""
    n=n or max(2,round(longueur/(h*1.76)))
    a=longueur/n
    pale(o,p,u,Y,longueur,h,fond,ÉMAIL)
    for s in (-1,1):
        o.poutre(p-u*(longueur*.5)+Y*(h*.47*s),p+u*(longueur*.5)+Y*(h*.47*s),
                 h*.073,ton,LAITON)
    for i in range(n):
        q=p+u*((i+.5-n*.5)*a)+v*.008
        ab=[q-u*a*.48-Y*h*.28,q-u*a*.22+Y*h*.28,q+u*a*.22+Y*h*.28,q+u*a*.48-Y*h*.28]
        for x,y in zip(ab,ab[1:]): ruban(o,x,y,Y,h*.113,ton,LAITON)
        o.face([q-Y*h*.25,q+u*h*.158,q+Y*h*.16,q-u*h*.158],CALCAIRE if i%2 else ton,ÉMAIL)


def couronne(o,p,r,h,ton,mat=GRÈS,n=16):
    disque(o,p,Y,r,h,ton,mat,n)


def colonne(o,c,p,r,h,ton=PÂLE,brisee=False,n=16,flutes=False,socle=True):
    """Fût à tambours, double tore, collerette de feuilles ou lit de rupture."""
    e=min(r,h*.31)
    if c:
        if socle: c.bloc(p+Y*e*.19,(2.86*r,.55*e,2.86*r),PIERRE)
        c.fut(p-Y*.08,p+Y*h,r*1.07,r*.88,PIERRE,PLEIN,10)
    if socle:
        assise(o,p+Y*e*.082,(r*3.06,e*.38,r*3.06),melange(ton,.79),BLOC,coupe=.11*e)
        assise(o,p+Y*e*.361,(r*2.83,e*.204,r*2.83),ton,GRÈS,coupe=.084*e)
    for niveau,largeur,ep,col,mat in [
        (.513,1.37,.122,ton,GRÈS),(.623,1.238,.11,CALCAIRE,GRÈS),
        (.734,1.13,.14,melange(ton,.66),BLOC),(.843,1.196,.08,ton,GRÈS),
        (.906,1.042,.057,BRONZE,LAITON)]:
        couronne(o,p+Y*(niveau*e),r*largeur,e*ep,col,mat,n)
    pied=.923*e
    fin=h if brisee else h-.994*e
    blocs=max(1,ceil((fin-pied)/(1.46*r)))
    for i in range(blocs):
        diff=(fin-pied)/blocs
        a=p+Y*(pied+diff*i)
        b=a+Y*diff
        col=melange(ton,.918+.122*cos(i*4.131+p.x*.16))
        r0=r*(1.-.142*i/blocs)
        r1=r*(1.-.142*(i+1)/blocs)
        if i+1==blocs and brisee:
            arrets=[]
            for j in range(n):
                u=radial(j*tau/n)
                arrets.append(b+u*r1+Y*e*(.09*sin(32.4*j)+.32*sin(j*tau/n+1.4)-.33))
            for j in range(n):
                x=a+radial((j-1)*tau/n)*r0
                z=a+radial(j*tau/n)*r0
                o.face([x,arrets[j-1],arrets[j],z],col,GRÈS)
                o.face([arrets[j],arrets[j-1],b-Y*.36*e],melange(ton,.86+.13*cos(j*2.8)),ROC)
        else:
            o.fut(a,b-Y*.006,r0,r1,col,GRÈS,n,nuance=.046)
            if flutes:
                for j in range(n):
                    u=radial((j+.5)*tau/n)
                    v=u.cross(Y)
                    w=r*.092
                    q=a+u*(r0*cos(pi/n)+.006)+Y*(e*.041)
                    t=b+u*(r1*cos(pi/n)+.006)-Y*(e*.051)
                    o.face([q-v*w,t-v*w,t+v*w,q+v*w],melange(col,.69),GRÈS)
                    o.poutre(q-v*w,t-v*w,.033*r,melange(col,1.22),GRÈS)
    if brisee: return
    ch=p+Y*h
    for y,rayon,ep,col,mat in [(-.99,.984,.115,ton,GRÈS),(-.895,.933,.074,OR,LAITON),
                              (-.742,.955,.24,BLEU,ÉMAIL),(-.427,1.25,.126,CALCAIRE,GRÈS),
                              (-.332,1.38,.096,ton,GRÈS),(-.243,1.434,.068,BRONZE,LAITON)]:
        couronne(o,ch+Y*(y*e),rayon*r,ep*e,col,mat,n)
    o.fut(ch-Y*.64*e,ch-Y*.444*e,1.05*r,1.24*r,ton,GRÈS,n)
    for i in range(n):
        u=radial((i+.5)*tau/n)
        v=u.cross(Y)
        q=ch+u*r*.956-Y*.737*e
        o.face([q-Y*.129*e,q+v*.097*r,q+Y*.23*e+u*.247*r,q-v*.097*r],OR,LAITON)
    assise(o,ch-Y*.108*e,(r*2.94,e*.218,r*2.94),ton,GRÈS,coupe=e*.072)


def ronce(o,p,u,v,longueur,r,ep=.016,teintes=MOUSSES):
    """Le dernier bouquet suspendu part d'un nœud du brin et suit la gravité."""
    n=max(3,round(longueur/.159))
    a=r.random()*tau
    pts=[p+u*(.058*sin(a+8*i/n))+(v*(.029+.028*cos(a+11*i/n)))-Y*(i/n*longueur)
         for i in range(n+1)]
    o.courbe(pts,[ep*(1.-.91*k/n) for k in range(n+1)],"594626",BOIS,4)
    for i in range(1,n+1):
        taille=r.uniform(.09,.255)*(1.-.46*i/n)
        s=1 if i%2 else -1
        axe=u*(s*taille)+v*r.uniform(.047,.14)-Y*r.uniform(.075,.21)
        perp=(u+Y*.86*s).normalized()
        feuille(o,pts[i],axe,perp*taille*.42,r.choice(teintes),14.)
        if i%3==0:
            feuille(o,pts[i],v*.36*taille-u*s*.45*taille-Y*.81*taille,u*.46*taille,
                    r.choice(teintes),14.)


def volée(o,c,a,b,largeur,n,teinte=PÂLE,limon=.0):
    """Marches visibles, nez affleurants et plan de contact sans ressauts."""
    v=b-a
    delta=v.y
    v.y=0.
    l=v.length
    v.normalize()
    u=v.cross(Y)
    pas=l/n
    for j in range(n):
        haut=delta*((j+1) if delta>0. else j)/n
        ep=abs(delta/n)+.062
        q=a+v*((j+.5)*pas)+Y*(haut-ep*.5)
        o.bloc(q,(largeur,ep,pas+.008),melange(teinte,.95+.095*cos(2.94*j)),GRÈS,equerre(u))
        pos=q+Y*(ep*.5-.017)-v*(pas*.5*(1. if delta>0 else -1.))
        o.bloc(pos,(largeur+.018,.035,.057),CALCAIRE,GRÈS,equerre(u))
    s=u*(largeur*.5)
    c.face([a+s,b+s,b-s,a-s],PIERRE)
    if limon:
        for i in (-1,1):
            t=(s+u*limon*.5)*i
            for obj in (o,c): obj.poutre(a+t,b+t,limon,PIERRE,GRÈS,limon)


def dangler(g,o,p,u=X,rayon=5.,energie=.88,taille=1.,couleur=LAIT):
    lanterne(o,p,u,taille,couleur)
    g.eclairer(p,couleur,rayon,energie,.043)


def lecture(racine):
    return Relief(racine,"karluin")
