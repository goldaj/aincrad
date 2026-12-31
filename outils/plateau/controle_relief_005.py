"""Relire le disque du 005 sans réutiliser la construction des triangles.

Les contrôles portent sur le fichier réellement destiné à Godot. Ni le
déplacement de la capsule ni le dégagement des ouvrages ne s'en déduisent.
"""
from collections import Counter
import json
from pathlib import Path
import struct
import zlib

import numpy as np

from karluin_plan import N, PAS, DEMI, RAYON, VIDES, RACINE, cellule
from secteurs_plan import decouper


def verifier(dossier):
    plan=json.loads((dossier/"karluin.json").read_text(encoding="utf-8"))
    assert plan["format"]=="aincrad.karluin/1"
    assert plan["ouvertures"]=={k:list(v) for k,v in VIDES.items()}
    assert len(plan["voies"])==11 and len(plan["annexes"])==50
    assert len(plan["stations"])>=27 and len(plan["batiments"])==840
    assert len(plan["secteurs"])==788
    profils={}
    par_secteur={}
    for i,voie in enumerate(plan["voies"]):
        if i==2: continue
        if i==10: voie=voie[:147]
        p=decouper(voie,.69)
        hauteurs=np.full(len(p),np.nan)
        profils[i]=(p,hauteurs)
        cles=np.array([cellule(x,z) for x,z in p])
        for k in np.unique(cles):
            par_secteur.setdefault(k,[]).append((i,np.flatnonzero(cles==k)))
    temoins={}
    doubles=0
    aires=Counter()
    sommets=triangles=0
    with (dossier/"karluin.bin").open("rb") as f:
        assert struct.unpack("<4sIII",f.read(16))==(b"KR5N",PAS,N,RAYON)
        for cle,fiche in plan["secteurs"].items():
            debut,taille,brut,n,m,*_=fiche
            assert debut==f.tell() and m%3==0
            bloc=zlib.decompress(f.read(taille))
            assert len(bloc)==brut==n*32+m*4
            xyz=np.frombuffer(bloc,"<f4",count=n*3).reshape(-1,3)
            uv=np.frombuffer(bloc,"<f4",offset=n*12,count=n*2).reshape(-1,2)
            faces=np.frombuffer(bloc,"<i4",offset=n*20,count=m).reshape(-1,3)
            normales=np.frombuffer(bloc,"<f4",offset=n*20+m*4).reshape(-1,3)
            assert np.isfinite(xyz).all() and np.isfinite(uv).all()
            assert faces.min()>=0 and faces.max()<n and np.unique(faces).size==n
            assert (normales[:,1]>0.).all()
            assert np.max(abs(np.linalg.norm(normales,axis=1)-1.))<.001
            sommets+=n
            triangles+=m//3
            k=int(cle)
            bas=np.array([(k%N)*PAS-DEMI,(k//N)*PAS-DEMI])
            q=xyz[:,::2].astype(float)
            assert (q>=bas).all() and (q<=bas+PAS).all()
            for j in np.flatnonzero(np.any((q+DEMI)%PAS==0,axis=1)):
                point=tuple(q[j])
                signature=tuple((xyz[j,1],*uv[j],*normales[j]))
                if point in temoins:
                    assert temoins[point]==signature,("Joint de secteurs",point,cle)
                    doubles+=1
                else: temoins[point]=signature
            a,b,c=np.moveaxis(q[faces],1,0)
            det=(b[:,0]-a[:,0])*(c[:,1]-a[:,1])-(c[:,0]-a[:,0])*(b[:,1]-a[:,1])
            assert det.min()>0.
            vides=0.
            for nom,(x,z,u,v) in VIDES.items():
                lo=np.maximum([x,z],bas)
                hi=np.minimum([u,v],bas+PAS)
                if (hi>lo).all():
                    vide=float(np.prod(hi-lo))
                    vides+=vide
                    aires[nom]+=vide
                    centres=(a+b+c)/3
                    assert not np.any(np.all((centres>lo)&(centres<hi),axis=1)),(nom,cle)
            assert abs(det.sum()*.5+vides-PAS*PAS)<.001,("Surface",cle)
            if k not in par_secteur: continue
            # Retrouver les vrais triangles par leur boîte. Une seconde
            # triangulation de Delaunay risquerait de changer les diagonales.
            index={}
            for num,tri in enumerate(q[faces]-bas):
                x0,z0=(tri.min(axis=0)//8).astype(int)
                x1,z1=(tri.max(axis=0)//8).astype(int)
                for x in range(x0,x1+1):
                    for z in range(z0,z1+1): index.setdefault((x,z),[]).append(num)
            y=xyz[faces,1]
            for i,ids in par_secteur[k]:
                points,h=profils[i]
                for no in ids:
                    x,z=points[no]
                    for j in index.get(tuple(((points[no]-bas)//8).astype(int)),()):
                        r=((x-a[j,0])*(c[j,1]-a[j,1])-(z-a[j,1])*(c[j,0]-a[j,0]))/det[j]
                        s=((b[j,0]-a[j,0])*(z-a[j,1])-(b[j,1]-a[j,1])*(x-a[j,0]))/det[j]
                        if min(r,s,1.-r-s)>=-1.e-6:
                            h[no]=(1-r-s)*y[j,0]+r*y[j,1]+s*y[j,2]
                            break
        assert f.read(1)==b""
    print(sommets,"sommets",triangles,"triangles",doubles,"appuis communs")
    print("Vides (m²)",dict(aires))
    for nom,(x,z,u,v) in VIDES.items(): assert aires[nom]==(u-x)*(v-z)
    total=0
    for i,(p,h) in profils.items():
        absent=np.isnan(h)
        dans=np.zeros(len(p),bool)
        for x,z,u,v in VIDES.values(): dans|=np.all((p>=[x,z])&(p<=[u,v]),axis=1)
        assert not np.any(absent&~dans),(i,p[absent&~dans][:3])
        pente=abs(np.diff(h))/np.linalg.norm(np.diff(p,axis=0),axis=1)
        j=np.nanargmax(pente)
        print(plan["titres"][i],len(p)-absent.sum(),"appuis",int(absent.sum()),"sur ouvrage",
              f"pente max. {100*pente[j]:.2f} %",p[j].round(1))
        assert pente[j]<.5,(i,j)
        total+=len(p)
    print(total,"sondes sur les axes de surface")


if __name__=="__main__":
    verifier(RACINE/"jeu/monde")
