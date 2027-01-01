"""Répartir des modèles réutilisés en tenant compte des voisins visibles."""
from math import floor, hypot, isfinite


def repartition(points, familles, rayon):
    """Espace chaque variante et ses traits communs dans le plan XZ.

    Les tuples de familles donnent d’abord la silhouette, puis les détails
    que l'on peut reconnaître de loin. Les coordonnées et le catalogue suffisent
    à départager les ex æquo. Le retour suit l’ordre des points fournis.
    Le rayon est un objectif en mètres. Si tous les modèles sont déjà
    présents, choisir celui dont le voisin identique est le plus loin.
    """
    points=[(x,z) for x,z in points]
    if not isfinite(rayon) or rayon<=0:
        raise ValueError("Rayon de voisinage invalide")
    if not familles or len({len(f) for f in familles})!=1:
        raise ValueError("Catalogue vide ou descriptions inégales")
    if len(set(points))!=len(points) or any(not isfinite(x) or not isfinite(z) for x,z in points):
        raise ValueError("Centres indéfinis ou superposés")
    cases={}
    usage=[0]*len(familles)
    choix=[None]*len(points)
    for i in sorted(range(len(points)),key=points.__getitem__):
        x,z=points[i]
        cx,cz=floor(x/rayon),floor(z/rayon)
        distances=[(hypot(x-a,z-b),n)
                   for u in range(cx-1,cx+2) for v in range(cz-1,cz+2)
                   for a,b,n in cases.get((u,v),()) if (x-a)**2+(z-b)**2<rayon**2]

        def note(k):
            # Priorité aux doublons proches, puis à la variété à vue de rue.
            meme=min((d for d,n in distances if k==n),default=float("inf"))
            cout=sum(sum((1./(j+1)) for j,(a,b) in enumerate(zip(familles[k],familles[n])) if a==b)
                     *(1.-d/rayon)**2 for d,n in distances)
            return (meme,-cout-.13*usage[k],-usage[k],-k)

        k=max(range(len(familles)),key=note)
        choix[i]=k
        cases.setdefault((cx,cz),[]).append((x,z,k))
        usage[k]+=1
    return choix
