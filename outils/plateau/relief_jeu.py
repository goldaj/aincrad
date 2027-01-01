"""Relire le relief de jeu sans SciPy, notamment depuis Blender.

L'index de proximité est reconstruit uniquement pour les secteurs touchés.
Les sommets et les diagonales sont ceux lus par le personnage. Le résultat
s'applique au lit de la rivière, avant ajout d'eau, de quais ou de marches.
"""
from functools import lru_cache
import json
import struct
import zlib


class Relief:
    def __init__(self,source,nom="rovia"):
        base=source/"jeu"/"monde"
        self.plan=json.loads((base/(nom+".json")).read_text(encoding="utf-8"))
        self.nom=base/(nom+".bin")
        self._repere()

    @classmethod
    def depuis_disque(cls, fichier, plan):
        """Lire le fichier de secteurs avant la publication du plan associé."""
        r = cls.__new__(cls)
        r.nom, r.plan = fichier, plan
        r._repere()
        return r

    def sondes_trajets(self, marge=1.15, *, tabliers=None):
        """Commencer la marche au-dessus de la chaussée, sous les surplombs.

        Les ponts et quais peuvent se superposer au lit du cours d'eau.
        tabliers associe leurs départs à l'altitude de la surface praticable.
        """
        tabliers = {} if tabliers is None else tabliers
        if marge <= 0:
            raise ValueError("Sonde sous le sol")
        d = {}
        for cle, prefixe in (("voies", ""), ("annexes", "rue_")):
            for i, voie in enumerate(self.plan.get(cle, ())):
                if not voie:
                    continue
                x, z = voie[0]
                nom = prefixe+str(i)
                sol = self.hauteur(x, z)
                d[nom] = round(max(sol, tabliers.get(nom, sol))+marge, 3)
        if set(tabliers).difference(d):
            raise ValueError("Départ d’ouvrage absent du plan")
        return d

    def _repere(self):
        self.cote=self.plan["cote"]
        self.pas=self.plan["taille"]
        self.decalage=self.cote*self.pas*.5

    @lru_cache(maxsize=20)
    def secteur(self,k):
        fiche=self.plan["secteurs"].get(str(k))
        if not fiche: raise ValueError(f"Secteur hors plateau · {k}")
        adresse,taille,brut,n,nindices=fiche[:5]
        with self.nom.open("rb") as f:
            f.seek(adresse)
            bloc=zlib.decompress(f.read(taille))
        if len(bloc)!=brut: raise ValueError(f"Secteur altéré · {k}")
        p=list(struct.iter_unpack("<fff",bloc[:n*12]))
        cellules={}
        for i,j,h in struct.iter_unpack("<III",bloc[n*20:n*20+4*nindices]):
            a,b,c=p[i],p[j],p[h]
            for x in range(int(min(a[0],b[0],c[0])//8),int(max(a[0],b[0],c[0])//8)+1):
                for z in range(int(min(a[2],b[2],c[2])//8),int(max(a[2],b[2],c[2])//8)+1):
                    cellules.setdefault((x,z),[]).append((a,b,c))
        return cellules

    def hauteur(self,x,z):
        k=int((x+self.decalage)//self.pas)+self.cote*int((z+self.decalage)//self.pas)
        t=self.secteur(k)
        for a,b,c in t.get((int(x//8),int(z//8)),()):
            den=(b[2]-c[2])*(a[0]-c[0])+(c[0]-b[0])*(a[2]-c[2])
            if abs(den)<1.e-10: continue
            u=((b[2]-c[2])*(x-c[0])+(c[0]-b[0])*(z-c[2]))/den
            v=((c[2]-a[2])*(x-c[0])+(a[0]-c[0])*(z-c[2]))/den
            if min(u,v)>=-1.e-6 and u+v<=1.000001:
                return a[1]*u+b[1]*v+c[1]*(1.-u-v)
        raise ValueError(f"Appui manquant · {x:.2f} {z:.2f}")

    def rive(self,x,z,dx,dz,maxi=1000.,cote=1.,debut=.0):
        """Premier croisement du plan d'eau avec le sol dans la direction fournie."""
        d=(dx*dx+dz*dz)**.5
        dx/=d
        dz/=d
        bas=self.hauteur(x+debut*dx,z+debut*dz)<cote
        l=debut
        while l<maxi:
            t=l+1.5
            if (self.hauteur(x+t*dx,z+t*dz)<cote)!=bas:
                for _ in range(13):
                    m=(t+l)*.5
                    if (self.hauteur(x+m*dx,z+m*dz)<cote)==bas: l=m
                    else: t=m
                return x+t*dx,z+t*dz,t
            l=t
        return None
