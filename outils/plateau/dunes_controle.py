"""Tester les axes d'une tour sur ses vrais GLB, appuis et détails de la banque."""
from argparse import ArgumentParser
from itertools import pairwise
from math import ceil, cos, dist, sin
from pathlib import Path
import json

import numpy as np
from surfaces import surfaces, verifier_surfaces
from bati_geometrie import portion, distance2
from dunes_plan import plans

RACINE=Path(__file__).resolve().parents[2]


def triangles(source,plan,parures):
    """Réassembler un seul niveau avec la même transformation locale que le moteur."""
    glb=source/(plan["cle"]+".glb")
    verifier_surfaces(glb)
    for nom,pts,indices,_ in surfaces(glb):
        yield nom,pts[indices]
    for nom,poses in plan["motifs"].items():
        pts,indices=parures[nom]
        for x,y,z,a,l,h,p in poses:
            co,si=cos(a),sin(a)
            m=[[l*co,0,l*si],[0,h,0],[-p*si,0,p*co]]
            yield nom,(pts@m+[x,y,z])[indices]


def echantillons(axe,cotes,pas=.123):
    """Inclure les deux bouts de la ligne et chaque marche du plan."""
    ligne=np.column_stack(([q[0] for q in axe],cotes,[q[1] for q in axe]))
    debut=[]
    for a,b in pairwise(ligne):
        n=max(1,ceil(dist(a,b)/pas))
        debut.extend(np.linspace(a,b,n,endpoint=False))
    return np.vstack([debut,ligne[-1]])


def appuis(t,q):
    """Comparer la hauteur du contact à celle de la carte, même sous une autre spire."""
    a,b,c=t.transpose(1,0,2)
    u,v=b-a,c-a
    det=u[:,0]*v[:,2]-u[:,2]*v[:,0]
    ok=np.abs(det)>1.e-11
    a,u,v,det=a[ok],u[ok],v[ok],det[ok]
    j=((q[0]-a[:,0])*v[:,2]-(q[2]-a[:,2])*v[:,0])/det
    k=((q[2]-a[:,2])*u[:,0]-(q[0]-a[:,0])*u[:,2])/det
    y=a[:,1]+j*u[:,1]+k*v[:,1]
    dedans=(j>=-.00005)&(k>=-.00005)&(j+k<=1.00005)
    return y[dedans]


def pied_arrondi(q,t,r):
    """Appui latéral du pied de capsule sur une rampe en dévers.

    Le point de tangence peut être décalé par rapport à la verticale de l'axe.
    Échantillonner le bas de la sphère donne une borne inférieure du relèvement.
    Seules les pentes franchissables, à moins d'un pas, portent le pied.
    """
    u=np.cross(t[:,1]-t[:,0],t[:,2]-t[:,0])
    t=t[abs(u[:,1])>np.linalg.norm(u,axis=1)*cos(np.radians(48.))]
    h=0.
    for a in np.arange(24)*np.pi/12:
        for d in (.33,.53,.667,.812,.929):
            p=q+np.array([cos(a)*r*d,0.,sin(a)*r*d])
            sol=appuis(t,p)-q[1]-r*(1.-(1.-d*d)**.5)
            h=max(h,sol[sol<=.244].max(initial=0.))
    return h


def gabarit(lots,axes,rayon=.315,pied=.257,tete=1.81):
    """Vérifier le pied et le passage d'un cylindre, sans boîte englobant un escalier."""
    noms,indices,faces=[],[],[]
    for nom,t in lots:
        if nom not in noms:
            noms.append(nom)
        indices.append(np.full(len(t),noms.index(nom),np.int16))
        faces.append(t)
    tri=np.concatenate(faces)
    idf=np.concatenate(indices)
    contact=np.array([s.startswith(("Appuis","Relief")) for s in noms])[idf]
    mini,maxi=tri.min(axis=1),tri.max(axis=1)
    nombre=0
    pertes=[]
    obstacles=[]
    surplomb=0.
    for ligne in axes:
        for i in range(0,len(ligne),24):
            bloc=ligne[i:i+24]
            bas=bloc.min(axis=0)-[rayon,.012,rayon]
            haut=bloc.max(axis=0)+[rayon,tete+.244,rayon]
            s=(mini[:,0]<=haut[0])&(maxi[:,0]>=bas[0])&(mini[:,2]<=haut[2])&(maxi[:,2]>=bas[2])
            jj=np.flatnonzero(s & (maxi[:,1]>=bas[1]) & (mini[:,1]<=haut[1]))
            mn,mx=mini[jj],maxi[jj]
            for q in bloc:
                nombre+=1
                x,y,z=q
                poss=(mn[:,0]<=x+rayon)&(mx[:,0]>=x-rayon)&(mn[:,2]<=z+rayon)&(mx[:,2]>=z-rayon)
                d=jj[poss&contact[jj]&(mn[:,1]<y+.25)&(mx[:,1]>y-.01)]
                niveaux=appuis(tri[d],q)
                if not np.any(abs(niveaux-y)<.001):
                    pertes.append(q)
                surplomb=max(surplomb,max((k-y for k in niveaux if k<y+.5),default=0.))
                candidats=jj[poss&(mx[:,1]>=y+pied)&(mn[:,1]<=y+tete)]
                if not len(candidats):
                    continue
                formes,source=[],[]
                for j in candidats:
                    for forme in portion(tri[j],y+pied,y+tete):
                        formes.append(forme)
                        source.append(j)
                if formes:
                    carre=distance2(np.tile([x,z],(len(formes),1)),np.asarray(formes))
                    k=np.argmin(carre)
                    if carre[k]<rayon*rayon:
                        # Une volée abordée de biais peut soulever le pied avant
                        # le nez de marche. Refaire le test à la hauteur portée.
                        rel=pied_arrondi(q,tri[d],.31)
                        if rel>.001:
                            surplomb=max(surplomb,rel)
                            candidats=jj[poss&(mx[:,1]>=y+rel+pied)&(mn[:,1]<=y+rel+tete)]
                            f=[p for j in candidats for p in portion(tri[j],y+rel+pied,y+rel+tete)]
                            if not f or distance2(np.tile([x,z],(len(f),1)),np.asarray(f)).min()>=rayon**2:
                                continue
                        obstacles.append((q,noms[idf[source[k]]],float(carre[k]**.5)))
    if pertes or obstacles:
        raise ValueError(f"{len(pertes)} appuis manquants {pertes[:2]} · {len(obstacles)} obstacles {obstacles[:2]}")
    return nombre,surplomb



def approche(jeu,carte,plan,terrain):
    """Tester les deux côtés du seuil dans les unités du plateau."""
    from degagements_quartiers import instances,profil
    from shapely import LineString,polygons,intersects
    from zlib import decompress

    carte_atlas=json.loads((carte/"donnees/traces.json").read_text(encoding="utf-8-sig"))
    chemin,=[q for q in carte_atlas["voies"] if q["titre"]=="Le chemin de la tour"]
    x,y,z=plan["centre"]
    seuil=[x+plan["bas"][0],z+plan["bas"][1]]
    parvis=[3340.35,2705.4]
    approche=chemin["trace"][-8:-4]+[parvis]
    axe=LineString(approche).buffer(chemin["largeur"]/2,cap_style=2)
    pas=LineString([parvis,seuil]).buffer(.315)
    contacts=[]
    rayon=0.
    for nom,appui,t in instances(jeu,"stachion","TourDesDunes"):
        rayon=max(rayon,np.linalg.norm(t[:,:,::2]-[x,z],axis=2).max())
        if rayon>26.301 or t[:,:,1].max()>113.001:
            raise ValueError(f"{nom} · hors de l'enveloppe")
        if appui:
            contacts.append(t)
        candidats=t[(t[:,:,1].min(axis=1)<=y+2.36)&(t[:,:,1].max(axis=1)>=y+.063)]
        faces=[p for tri in candidats for p in portion(tri,y+.063,y+2.36)]
        if faces:
            empreintes=polygons(faces)
            if intersects(axe,empreintes).any() or intersects(pas,empreintes).any():
                raise ValueError(f"{nom} · obstacle sur le chemin ou le pas de porte")
    sommet=profil(np.concatenate(contacts),[(x,z)],-999.,114.)[0]
    if abs(sommet-113.)>.001 or abs(rayon-26.3)>.001:
        raise ValueError(f"Enveloppe incorrecte · rayon {rayon} m · sommet {sommet} m")
    print(f"Fût de {2*rayon:.2f} m · sommet {sommet:.3f} m · chemin de {chemin['largeur']} m libre au parvis")
    if terrain is None:
        return
    # Relire uniquement les cases traversées par les derniers mètres du chemin.
    monde=terrain/"monde"
    registre=json.loads((monde/"stachion.json").read_text(encoding="utf-8"))
    portion_voie=echantillons(approche+[seuil],[y]*(len(approche)+1))[:,::2]
    borne=portion_voie.min(axis=0),portion_voie.max(axis=0)
    tris=[]
    with (monde/"stachion.bin").open("rb") as f:
        for index,valeur in registre["secteurs"].items():
            j,i=divmod(int(index),registre["cote"])
            debut=(np.array([i,j])-registre["cote"]*.5)*registre["taille"]
            if np.any(debut+registre["taille"]<borne[0]) or np.any(debut>borne[1]):
                continue
            adresse,taille,_,n,ni=valeur[:5]
            f.seek(adresse)
            contenu=decompress(f.read(taille))
            sommets=np.frombuffer(contenu,"<f4",n*3).reshape(-1,3)
            idx=np.frombuffer(contenu,"<i4",ni,20*n).reshape(-1,3)
            t=sommets[idx]
            t=t[(t[:,:,::2].max(axis=1)>=borne[0]).all(axis=1)&(t[:,:,::2].min(axis=1)<=borne[1]).all(axis=1)]
            tris.append(t)
    h=profil(np.concatenate(tris),portion_voie,-999.,999.)
    if np.max(abs(h-y))>.005:
        raise ValueError(f"Raccord au sol · Y {min(h):.3f} à {max(h):.3f} m")
    print(f"{len(h)} contrôles de terrain sur l'approche à Y {y:.2f} m")


def verifier(jeu,carte,parvis,terrain):
    source=jeu/"art/dunes"
    d=json.loads((jeu/"monde/dunes.json").read_text(encoding="utf-8"))
    attendus=plans(carte,parvis)
    if d["format"]!="aincrad.dunes/1" or len(d["niveaux"])!=len(attendus):
        raise ValueError("Format ou nombre de plans incorrect")
    banque=source/"dunes_parures.glb"
    verifier_surfaces(banque)
    parures={n:(p,i) for n,p,i,_ in surfaces(banque)}
    total,montee=0,0.
    for attendu in attendus:
        plan=d["niveaux"][str(attendu["numero"])]
        for k,v in attendu.items():
            if k not in ("motifs","lumieres") and plan[k]!=v:
                raise ValueError(f"{plan['cle']} · champ modifié {k}")
        axes=[echantillons(plan["axe"],plan["cotes"])]
        axes.extend(echantillons(a,[0.]*len(a)) for a in plan["annexes"])
        try:
            n,m=gabarit(triangles(source,plan,parures),axes)
        except ValueError as exc:
            raise ValueError(f"{plan['cle']} · {exc}") from exc
        total+=n
        montee=max(montee,m)
    approche(jeu,carte,attendus[0],terrain)
    print(f"{len(attendus)} niveaux et {total} appuis · surélévation locale {montee:.3f} m")


if __name__=="__main__":
    parser=ArgumentParser(description=__doc__)
    parser.add_argument("--jeu",type=Path,default=RACINE/"jeu")
    parser.add_argument("--carte",type=Path,default=RACINE/"docs/cartes/006-v1")
    parser.add_argument("--parvis",type=int,default=707)
    parser.add_argument("--terrain",type=Path,help="Dossier jeu contenant le relief du 006")
    args=parser.parse_args()
    verifier(args.jeu,args.carte,args.parvis,args.terrain)
