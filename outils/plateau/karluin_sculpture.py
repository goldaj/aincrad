"""Sculpture de pierre et feux d'angle du cimetière urbain.

Les deux statues funéraires sont des créations de l'atelier. Le socle
porte le poids des ailes. La pierre reste mate sous les éclats de bronze.
"""
from karluin_rue import *


def premier_montant(lot,p,modele,*dimensions):
    """Un seul montant à la jonction de deux lisses du même maillage.

    Coordonnées exactes, sans arrondi qui réunirait des départs voisins.
    La lame de contact et les traverses restent propres à chaque travée.
    """
    if not hasattr(lot,"_montants"):
        lot._montants=set()
    cle=(modele,tuple(p),dimensions)
    if cle in lot._montants:
        return False
    lot._montants.add(cle)
    return True

SEL="d8cdbb"
CENDRE="9d9398"
POUSSIERE="baa99a"
GAZE="b7c1bc"
PLIS=("b8aa9b","d1c5af","c6b8a8","c3c0b7","beb1a0","c9c4b5")


def profil(o,p,u,v,coupes,ton,mat=GRÈS,n=20,plis=0):
    """Section elliptique éventuellement cannelée et déportée."""
    def cercle(k):
        x,y,z,a,b=coupes[k]
        anneau=[]
        for j in range(n):
            angle=tau*j/n
            r=1.+(.071*sin(plis*angle+k*.314)+.032*sin(angle*5.321+k*.631))*(1. if plis else 0.)
            anneau.append(p+u*(x+r*a*cos(angle))+v*(z+r*b*sin(angle))+Y*y)
        return anneau
    inverse=u.cross(Y).dot(v)<0.
    bas=cercle(0)
    o.face(bas[::-1] if inverse else bas,melange(ton,.67),mat)
    for k in range(1,len(coupes)):
        haut=cercle(k)
        for j in range(n):
            t=melange(ton,.949+.078*cos(j*2.774+k*.414))
            face=[bas[j-1],haut[j-1],haut[j],bas[j]]
            o.face(face[::-1] if inverse else face,t,mat)
        bas=haut
    o.face(bas if inverse else bas[::-1],ton,mat)


def plume(o,p,d,u,w,e,ton):
    """Rachis bombé, tranchant aux deux bords, extrémité non symétrique."""
    v=u.cross(d.normalized()).normalized()
    inverse=v.z>=0
    if v.z<0: v=-v
    bas=None
    for j,(f,t) in enumerate([(0.,.267),(.19,.736),(.52,1.),(.777,.743),(.935,.35),(1.,.026)]):
        a=p+d*f+v*(.391*e*sin(pi*f))+u*w*(.24*f*f+.122*sin(f*pi))
        anneau=[a-u*w*t*.913,a+v*e*t,a+u*w*t,a-v*e*t*.67]
        if bas:
            for i in range(4):
                face=[bas[i-1],anneau[i-1],anneau[i],bas[i]]
                o.face(face[::-1] if inverse else face,
                       melange(ton,[.953,1.161,.867,.757][i]),GRÈS)
        bas=anneau


def aile(o,p,s,r,taille=1.,brisee=False):
    u=X*s
    # Plumes longues soutenues par un dos continu, puis deux lits plus courts.
    for j in range(3):
        n=14-j*2
        for i in range(n):
            t=i/(n-1)
            a=u*(.4+.236*j+.878*t)+Y*(.566*t-.54*j)+Z*(.211*j-.393*t)
            b=u*(1.78+1.525*t-.283*j)+Y*(-1.64+4.18*t+.814*t*t-.628*j)+Z*(-.19-t*.65+j*.309)
            if brisee and (i>=n-2 or j==0 and i in (0,1,7)):
                b=a.lerp(b,r.uniform(.22,.793))
            d=b-a
            cote=(u*d.y-Y*d.dot(u)).normalized()
            plume(o,p+a*taille,d*taille,cote,(.287-.018*j)*taille,
                  (.134+.017*j)*taille,melange(r.choice(PLIS),.84+j*.081))
    os=[p+(u*t+Y*h+Z*z)*taille for t,h,z in
        [(.0,.0,.0),(1.095,.581,-.21),(1.72,.922,-.473),(2.588,1.736,-.706),(3.1,2.973,-.8)]]
    if brisee: os=os[:3]
    o.courbe(os,[x*taille for x in [.381,.344,.284,.15,.076][:len(os)]],POUSSIERE,GRÈS,9)


def sculpture(o,p,r,s=1,e=1.,brisee=False,ailes=True):
    """Capuchon au visage érodé, robe taillée d'un seul bloc et lampe votive."""
    u=X*s
    def q(x,y,z=.0): return p+(u*x+Y*y+Z*z)*e
    def volume(seq,t,n=22,plis=0):
        profil(o,p,u,Z,[[k*e for k in rang] for rang in seq],t,n=n,plis=plis)
    volume([(0,0,0,1.27,.889),(.061,.347,.0,1.227,.846),(-.097,1.046,.0,1.114,.799),
           (-.176,1.978,.01,.887,.693),(-.08,2.314,.09,.812,.638),(.017,3.396,.039,.717,.53),
           (.021,3.762,.06,.653,.516),(.0,4.441,.072,.881,.568),(.0,4.721,.024,.986,.552),
           (.0,4.944,.038,.439,.467)],POUSSIERE,40,9)
    for j in range(9):
        x=(j-4)*.261
        suite=[q(x, .051,.76-.184*x*x),q(x*.88-.079,1.581,.714-.237*x*x),
               q(x*.68-.096,2.318,.658-.217*x*x),q(x*.54,3.34,.566-.156*x*x)]
        o.courbe(suite,[.062*e,.089*e,.084*e,.041*e],r.choice(PLIS),GRÈS,5)
    volume([(0,3.273,.04,.777,.567),(0,3.388,.071,.795,.577),(0,3.469,.067,.719,.542)],CENDRE)
    for t in [-.47,.47]:
        a=q(t,4.59,.131)
        b=q(t*2.287,3.765,.38)
        c=q(t*.564,3.883,.918)
        o.courbe([a,b,c],[.474*e,.361*e,.293*e],SEL,GRÈS,9)
        o.boule(c,(.249*e,.178*e,.217*e),POUSSIERE,GRÈS,10,6)
    if ailes:
        for i in [-1,1]: aile(o,q(.0,4.461,-.304),i,r,e,brisee or i*s==1 and s<0)
    if brisee:
        moellon(o,q(.021,4.96),.751*e,.323*e,.763*e,u,CENDRE,.116*e,1)
        return
    volume([(0.,4.761,.0,.774,.493),(.014,5.021,-.141,.713,.667),
           (.0,5.636,-.044,.673,.764),(-.042,5.987,.012,.486,.513),(-.047,6.182,.0,.148,.23)],SEL)
    o.boule(q(-.041,5.304,.624),(.427*e,.542*e,.328*e),"80787a",GRÈS,12,8)
    for t in (-1,1):
        a=q(-.035,5.82,.853)
        b=q(.481*t,5.561,.824)
        c=q(.586*t,5.113,.729)
        d=q(.734*t,4.843,.612)
        o.courbe([a,b,c,d],[.114*e,.153*e,.173*e,.116*e],POUSSIERE,GRÈS,8)
    a=q(.0,4.218,1.052)
    anneau(o,a,X,Y,.522*e,.076*e,POUSSIERE,GRÈS,18)
    disque(o,a-Z*.061*e,Z,.329*e,.196*e,BRONZE,GRAVURE,12)
    disque(o,a+Z*.056*e,Z,.221*e,.063*e,"ffb65c",LAMPE,16)
    rosace(o,a+Z*.113*e,X,Y,.307*e,OR,LAITON,8)
    anneau(o,q(.0,5.28,-.721),X,Y,1.009*e,.099*e,BRONZE,GRAVURE,24)


def brasier(g,o,c,p,e=1.,froid=False,actif=True):
    """Trépied de fonte, grille et langues incandescentes."""
    r=g.r
    a=p+Y*1.214*e
    for j in range(3):
        v=radial(tau*j/3)
        q=p+v*.422*e
        o.boule(q+Y*.116*e,(.11*e,.123*e,.129*e),BRONZE,GRAVURE,9,4)
        o.courbe([q,q+Y*.175*e,q+Y*.39*e-v*.138*e,
                  p+Y*.78*e+v*.281*e,a+v*.633*e-Y*.08*e],
                 [t*e for t in [.071,.092,.063,.071,.091]],FERRON,FER,6)
    for y,k,t in [(.342,.34,BRONZE),(.734,.29,FERS[0]),(1.179,.703,BRONZE)]:
        couronne(o,p+Y*y*e,k*e,.063*e,t,LAITON,14)
    o.fut(a-Y*.427*e,a,.273*e,.656*e,SOMBRE,FER,16)
    for j in range(16):
        v=radial(j*tau/16)
        o.poutre(a-Y*.426*e+v*.255*e,a+v*.684*e,.037*e,BRONZE,FER)
        q=a+v*.324*e
        o.poutre(q-X*.16*e,q+X*.149*e,.153*e,"49343b",TRONC)
    if c: c.fut(p,a+Y*.224*e,.411*e,.612*e,PIERRE,PLEIN,9)
    if not actif: return
    tons=["84ecde","48bbeb","278cce"] if froid else ["ffe674","ff9e38","ff6122"]
    for j in range(17):
        v=radial(j*2.39)
        q=a+v*((j/17.)*.426*e)
        haut=e*(1.021-.499*j/17)*r.uniform(.43,1.33)
        pts=[q,q+Y*haut*.374-v*.087*e,q+Y*haut*.696+v*.081*e,q+Y*haut-v*.11*e]
        o.courbe(pts,[.127*e,.138*e,.093*e,.006],tons[j//6],FEU,6,vent=0.)
    g.eclairer(a+Y*e*.69,"63d9fa" if froid else "ffad57",8.6*e,2.833,1.731)
