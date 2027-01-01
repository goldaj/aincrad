"""Massifs sur les rives réelles du 006, sans dépendance à Blender.

Le semis reçoit le même lecteur de secteurs et les mêmes Boites que la lande.
Les sujets supplémentaires restent riches à pied sans répéter la silhouette
lointaine des saules. Les ouvertures des galeries restent sans plantations.
"""
from pathlib import Path
import zlib

import numpy as np
from scipy.spatial import cKDTree

from pepinieres import Pepiniere
from secteurs_plan import decouper,lire
from stachion_marais_plan import SITES,position,balises


def massifs(rng,centres,rayon,n):
    """Un centre par souche et n pousses regroupées en ellipses orientées."""
    if not len(centres):
        return centres
    a=rng.uniform(-np.pi,np.pi,len(centres))
    t=np.column_stack([np.cos(a),np.sin(a)])
    v=t[:,::-1]*[-1.,1.]
    grappe=rng.normal(0.,1.,(n,len(t),2)).clip(-2.2,2.2)
    q=centres+rayon*(grappe[:,:,:1]*t+.497*grappe[:,:,1:]*v)
    return np.vstack((centres,q.reshape(-1,2)))


def rivage(f,fiche,niveau):
    """Bords mouillés exacts. Renvoyer les segments XZ des triangles coupés."""
    adresse,taille,brut,n,indices=fiche[:5]
    f.seek(adresse)
    b=zlib.decompress(f.read(taille))
    if len(b)!=brut:
        raise ValueError(f"Secteur humide tronqué à {adresse}")
    xyz=np.frombuffer(b,"<f4",n*3).reshape(-1,3)
    faces=np.frombuffer(b,"<i4",indices,20*n).reshape(-1,3)
    y=xyz[faces,1]
    ids=faces[(y.min(1)<=niveau)&(y.max(1)>niveau)]
    debut=xyz[ids].astype(float)
    fin=np.roll(debut,-1,axis=1)
    ok=(debut[:,:,1]>niveau)!=(fin[:,:,1]>niveau)
    a,v=debut[ok],fin[ok]-debut[ok]
    q=a[:,::2]+v[:,::2]*((niveau-a[:,1])/v[:,1])[:,None]
    return q.reshape(-1,2,2)


def ouvrages(voies):
    """Lignes de réservation échantillonnées tous les 45 cm au plus."""
    emprises=[]
    for repere,terrasses,chemins,_ in SITES.values():
        for x,t,z,u,_ in terrasses:
            # La ligne médiane épaissie englobe les angles de la plateforme.
            emprises.append((.5*np.hypot(t-x,u-z)+.43,
                             np.array([position(repere,(x+t)*.5,(z+u)*.5)])))
        for largeur,points in chemins:
            emprises.append((largeur*.5+.64,decouper([position(repere,x,z) for x,y,z in points],.45)))
    for (x,z,_),k in balises(voies):
        emprises.append((2.3,np.array([[x,z]])))
    return [(e,cKDTree(q)) for e,q in emprises]


def distances(q,emprises):
    # Une seule boîte peut contenir plusieurs rayons de réservation différents.
    d=np.full(len(q),35.)
    for e,arbre in emprises:
        if np.any(arbre.maxes+e+12.<q.min(0)) or np.any(arbre.mins-e-12.>q.max(0)):
            continue
        d=np.minimum(d,arbre.query(q,distance_upper_bound=e+12.)[0]-e)
    return d


def bords(voies,rng):
    groupes=[]
    for i,largeur in ((4,2.5),(15,1.5)):
        axe=decouper(voies[i],1.26)
        normal=np.gradient(axe,axis=0)[:,::-1]*[-1.,1.]
        normal/=np.linalg.norm(normal,axis=1)[:,None]
        for s in (-1,1):
            for r,de,part in ((1.281,.492,.795),(3.441,.807,.566),(6.72,1.54,.411),
                              (13.81,3.46,.337),(28.13,8.69,.184)):
                q=axe+s*normal*(largeur+rng.normal(r,de,(len(axe),1)))+rng.normal(0.,.327,axe.shape)
                x,z=q.T
                masque=rng.random(len(q))<part+.213*np.sin(.048*x+.113*z)+.129*np.cos(.181*x-.156*z)
                groupes.append(q[masque])
                if r<6.:
                    groupes.append(massifs(rng,q[masque][::4],.541,2)[len(q[masque][::4]):])
    # Franges plus serrées sous les escaliers et au revers des observatoires.
    for repere,terrasses,chemins,_ in SITES.values():
        for largeur,pts in chemins:
            axe=decouper([position(repere,x,z) for x,y,z in pts],1.051)
            normal=np.gradient(axe,axis=0)[:,::-1]*[-1.,1.]
            normal/=np.linalg.norm(normal,axis=1)[:,None]
            for s in (-1,1):
                q=axe+normal*s*(.5*largeur+rng.uniform(1.6,6.,(len(axe),1)))
                groupes.append(massifs(rng,q,.981,2))
        for x,t,z,u,_ in terrasses:
            a=np.arange(0.,6.28,.071)
            e=np.hypot(t-x,u-z)*.5
            q=np.array(position(repere,.5*(x+t),.5*(z+u)))
            groupes.append(q+np.stack([np.cos(a),np.sin(a)],axis=1)*rng.uniform(e+1.6,e+6.9,(len(a),1)))
    return np.vstack(groupes)


def marais(p,carte,f,lots):
    """Ajouter uniquement les plantes de la troisième région et rendre leur décompte."""
    from stachion_bois import appuis
    sol=carte["niveau_eau"]
    pas,n,rayon=carte["taille"],carte["cote"],carte["rayon"]
    demi=pas*n*.5
    rng=np.random.default_rng(600413)
    pep=Pepiniere(lire(Path(__file__).with_name("stachion_marais.json")),lots,rng)
    emprises=ouvrages(carte["voies"])
    # À la fourche, le nœud le plus proche peut appartenir au sentier étroit.
    # Respecter les deux largeurs indépendamment jusqu'au bout du dédoublement.
    voies=[(carte["largeurs"][i]*.5,cKDTree(decouper(carte["voies"][i],.52))) for i in (4,15)]
    bord=bords(carte["voies"],rng)
    tuiles=((bord+demi)//pas).astype(int)
    cle=tuiles[:,0]+n*tuiles[:,1]
    grille=np.indices((12,12)).reshape(2,-1).T
    # Une séparation par seaux spatiaux évite les troncs et souches emboîtés.
    troncs=set()
    for index,fiche in carte["secteurs"].items():
        j,i=divmod(int(index),n)
        bas=np.array([i*pas-demi,j*pas-demi])
        if bas[0]>-1200 or bas[1]>2470 or bas[1]+pas<-1110:
            continue
        pieds=bas+(grille+rng.uniform(.069,.931,grille.shape))*pas/12.
        x,z=pieds.T
        d=.551+.232*np.sin(.021*x+.024*z)+.174*np.cos(.017*x-.011*z)
        d+=.248*np.exp(-((x+3820.)/744.)**2-((z-490.)/1390.)**2)
        pieds=pieds[rng.random(len(pieds))<d]
        libres=massifs(rng,pieds,3.126,1)
        groupes=[libres,bord[cle==int(index)]]
        berges=None
        if index in carte["nappes"]:
            segments=rivage(f,fiche,sol)
            if len(segments):
                a,b=segments[:,0],segments[:,1]
                tailles=np.linalg.norm(b-a,axis=1)
                if tailles.sum()>1.:
                    nb=np.maximum(1,np.ceil(tailles/.39).astype(int))
                    cumul=nb.cumsum()-nb
                    t=(np.arange(nb.sum())-np.repeat(cumul,nb))/np.repeat(nb,nb)
                    berges=cKDTree(np.repeat(a,nb,axis=0)+np.repeat(b-a,nb,axis=0)*t[:,None])
                    indices=rng.choice(len(a),round(tailles.sum()/.987),p=tailles/tailles.sum())
                    q=a[indices]+(b-a)[indices]*rng.random((len(indices),1))
                    x,z=q.T
                    humide=.598+.347*np.sin(.083*x+.128*z)+.226*np.cos(.032*x-.15*z)
                    centres=q[rng.random(len(q))<humide]
                    groupes.extend((massifs(rng,centres,2.184,2),massifs(rng,centres[::4],6.324,2)))
        q=np.vstack(groupes)
        # Hors plateau, autres secteurs, abords immédiats des deux galeries.
        x,z=q.T
        garde=(x>bas[0])&(x<bas[0]+pas)&(z>bas[1])&(z<bas[1]+pas)
        garde&=(z>.314*x-143.)&(z<-1.304*x-181.)&(np.hypot(x,z)<rayon-26.)
        garde&=(np.hypot(x+3610,z+1040)>71.)&(np.hypot(x+2420,z-2570)>71.)
        garde&=(p.distance(p.galeries,q)>26.)
        fond=np.flatnonzero(garde)<len(libres)
        q=q[garde]
        if not len(q):continue
        x,z=q.T
        y=appuis(f,fiche,bas,q)
        d_voirie=p.distance(p.voirie,q)-.386
        for r,axe in voies:
            d_voirie=np.minimum(d_voirie,axe.query(q,distance_upper_bound=14.)[0]-r-.4)
        d_ouvrage=distances(q,emprises)
        libre=np.minimum(d_voirie,d_ouvrage)
        eligibles=(y>=-.28)&(y<28.)&(libre>.276)&np.isfinite(y)
        tirage=rng.random(len(q))
        eau_libre=np.zeros(len(q),dtype=bool)
        if berges is not None:
            humide=(y<sol-.21)&(tirage<.228)&(np.minimum(q-bas,bas+pas-q).min(1)>1.64)
            eau_libre[humide]=berges.query(q[humide])[0]>1.69
        for k in np.flatnonzero(eligibles):
            a,b,h,d,t=x[k],z[k],y[k],libre[k],tirage[k]
            if eau_libre[k]:
                famille,ancre="Lotus",0.
                h=sol
            elif h<=sol+.096:
                famille,ancre="Roseau",.043
            elif d>4.99 and t<(.336 if fond[k] else .109) and h>sol+.104:
                famille,ancre="Saule",.183
            elif d>2.21 and t<.236:
                famille,ancre="Flot",.142
            elif h<sol+1.549 or t<.412+.194*np.cos(.118*a-.22*b):
                famille,ancre="Roseau",.074
            elif t<.597+.118*np.sin(.187*a+.264*b):
                famille,ancre="Iris",.033
            else:
                famille,ancre="Laiche",.036
            e=rng.uniform(.686,1.267)
            if famille in ("Saule","Flot"):
                cellule=(int(a//4.),int(b//4.))
                if cellule in troncs:continue
                if famille=="Saule":e*=.949
            elif d<1.17:
                e*=.685
            if pep.placer(famille,a,h,b,echelle=e,degagement=d,ancrage=ancre):
                if famille in ("Saule","Flot"):
                    troncs.add(cellule)
    return pep.compte
