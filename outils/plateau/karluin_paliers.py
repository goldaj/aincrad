"""Des paliers de coupe aux blocs de pierre et à leurs garde-corps.

Les dimensions sont tirées du même profil que le plan et le contrôle de
marche. Les jeux de matériaux et les décors des limons restent locaux.
"""
from karluin_mecanique import *


def escalier_pierre(o,d,c,volees,tons,r,*,rives=(1,-1),bord=.31,ornement=None):
    """Appuis inclinés, sous-face de pierre, palier à plat, joints et limons."""
    fin=None
    volees=list(volees)
    for numero,tr in enumerate(volees):
        a,b=point(*tr.debut),point(*tr.fin)
        v=b-a
        v.y=0.
        v.normalize()
        u=Y.cross(v)
        l=tr.largeur
        if fin is not None and (a-fin).length>.0001:
            t=(fin+a)*.5
            if abs(a.y-fin.y)>.0001: raise ValueError("Palier incliné")
            e=(a-fin).length
            bloc(o,c,t-Y*.216,(l,.432,e),tons[0],BLOC,u,0.)
            coutures(d,t,u,l,e,tons,r)
            for s in rives:
                remblais(o,d,c,fin+u*s*(l-bord)*.5,a+u*s*(l-bord)*.5,
                          u,bord,tons,r,poteau_fin=False)
        volée(o,c,a,b,l,tr.marches,r.choice(tons))
        # La pièce suivante pose son premier montant. Garder le dernier
        # de cette volée quand le limon change de largeur ou de direction.
        fin_rive=True
        if numero+1<len(volees):
            suite=volees[numero+1]
            axe=point(*suite.fin)-point(*suite.debut)
            prochain=Y.cross(axe).normalized()*(suite.largeur-bord)*.5
            fin_rive=(prochain-u*(l-bord)*.5).length>.001
        for s in rives:
            m=u*s*(l-bord)*.5
            remblais(o,d,c,a+m,b+m,u,bord,tons,r,poteau_fin=fin_rive)
        for j in range(tr.marches):
            t=a.lerp(b,(j+.5)/tr.marches)+Y*abs(b.y-a.y)*.5/tr.marches
            for s in (-1,1):
                q=t+u*s*(l*.5-bord-.198)
                d.bloc(q+Y*.006,(.197,.016,(b-a).dot(v)/tr.marches-.062),tons[-1],GRÈS,equerre(u))
        # Un soffite abrite le dessous, y compris au pied de la volée.
        for objet in (o,c):
            objet.poutre(a-Y*.278,b-Y*.278,.463,tons[0],BLOC,l)
        if ornement: ornement(a,b,u,v,numero)
        fin=b


def remblais(o,d,c,a,b,u,ep,tons,r,*,poteau_fin):
    delta=b-a
    l=delta.length
    o.poutre(a+Y*.098,b+Y*.098,.691,tons[1],BLOC,ep)
    o.poutre(a+Y*.452,b+Y*.452,.094,tons[2],GRÈS,ep+.048)
    n=max(1,round(l/1.49))
    for j in range(n):
        t=a.lerp(b,j/n)
        q=a.lerp(b,(j+1)/n)
        # Compenser la pente dans les joints. Le contact suit les lisses.
        d.poutre(t+Y*.311,q+Y*.311,.184,r.choice(tons),GRÈS,ep+.059)
    c.poutre(a+Y*.051,b+Y*.051,.78,PIERRE,PLEIN,ep)
    rambarde(o,c,a+Y*.396,b+Y*.396,1.916,couleur=FER_BRUNI,h=.703,poteau_fin=poteau_fin)


def coutures(d,p,u,l,e,tons,r,pas=1.611):
    """Pose de dalles sur une assise plane, sans doubler le contact."""
    n,m=max(1,round(l/pas)),max(1,round(e/(.73*pas)))
    v=u.cross(Y)
    for i in range(n):
        for j in range(m):
            q=p+u*l*((i+.5)/n-.5)+v*e*((j+.5)/m-.5)
            moellon(d,q-Y*.061,l/n-.014,.149,e/m-.011,u,r.choice(tons),.036,i*5+j)


def salle(o,d,c,p,u,l,e,h,tons,r,*,paver=True):
    """Sol et plafond d'une chambre. Les côtés restent à composer au lieu."""
    bloc(o,c,p-Y*.347,(l,.694,e),tons[0],BLOC,u,0.)
    bloc(o,c,p+Y*(h+.266),(l,.532,e),tons[0],BLOC,u,0.)
    if paver: coutures(d,p,u,l,e,tons,r)
