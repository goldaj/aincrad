"""Contrôles des sentiers, bassins et ouvrages, après fabrication Blender."""
import json
from pathlib import Path
import sys
import numpy as np
from relief_jeu import Relief
from stachion_place_controle import RACINE,scene_assets
from stachion_auberge_controle import rencontre
from lexio_bourgs_controle import visée
from galeries_controle import Chemins
from surfaces import surfaces,verifier_surfaces
from degagements_quartiers import instances
import lexio_salines_plan as p


def triangles(jeu,nom):
    dossier=jeu/"art/lexio"
    fiche=json.loads((jeu/"monde/quartiers_lexio.json").read_text(encoding="utf-8-sig"))["chantiers"][nom]
    if nom=="SalinesLexio":
        noms=sorted(set(fiche["lots"])|set(fiche["instances"]))
        scene_assets.audit(dossier,{"schema":"scene-3d/1","glb":[cle+".glb" for cle in noms],
                           "attributes":["POSITION","NORMAL","TEXCOORD_0","TEXCOORD_1","COLOR_0"]})
    for cle,boîte in fiche["lots"].items():
        if nom=="VoluptaLexio" and boîte[3]<3790.:continue
        glb=dossier/(cle+".glb")
        verifier_surfaces(glb)
        for obj,pts,idx,_ in surfaces(glb):yield obj,obj.startswith("Appuis"),pts[idx]
    for obj,contact,f in instances(jeu,"lexio",nom):
        if nom=="VoluptaLexio" and f[0,0,2]<3750.:continue
        yield obj,contact,f


class Sols:
    """Ligne en pente, appui lu sur la hauteur réelle à la jointure de deux mailles obliques."""
    def __init__(self,lots):
        self.f=np.concatenate(lots)
        self.mini,self.maxi=self.f.min(1),self.f.max(1)

    def voisins(self,a,b):
        return self.f[((self.mini<=np.maximum(a,b)+[1.,2.723,1.])&
                       (self.maxi>=np.minimum(a,b)-[1.,.562,1.])).all(1)]

    def passage(self,ligne,largeur=.764,sol=None,pas=.181):
        prises=0
        maxi=0.
        for a,b in zip(np.array(ligne),np.array(ligne)[1:]):
            f=self.voisins(a,b)
            x,y,z=b-a
            l=np.hypot(x,z)
            m=np.array([[x/l,0.,z/l],[0.,1.,0.],[-z/l,0.,x/l]])
            m[1]-=m[0]*(y/l)
            v=(f-a)@m.T
            h=.156 if sol else .078
            r=largeur*.5
            assert not rencontre(v,np.array([0.,h,-r]),np.array([l,1.962,r])),(a,b,"gabarit")
            if sol:
                prises+=3
                continue
            # Projeter les faces des deux côtés du joint. Le sol de l'étage est exclu.
            q=v[(v[:,:,1].min(axis=1)<=h)&(v[:,:,1].max(axis=1)>=-h)]
            if not len(q):raise ValueError((a,b,"appui absent"))
            o,j,k=q.transpose(1,0,2)
            u,w=j-o,k-o
            det=u[:,0]*w[:,2]-u[:,2]*w[:,0]
            m=np.abs(det)>1.e-9
            u,w,o,det=u[m],w[m],o[m],det[m]
            axe=np.linspace(0.,l,int(np.ceil(l/pas))+1)
            for lat in (-.81*r,0.,.81*r):
                x,z=axe[:,None]-o[:,0],lat-o[:,2]
                i=(x*w[:,2]-z*w[:,0])/det
                j=(u[:,0]*z-u[:,2]*x)/det
                h=o[:,1]+i*u[:,1]+j*w[:,1]
                ok=(i>=-.00027)&(j>=-.00027)&(i+j<=1.00027)
                écart=np.where(ok,np.abs(h),np.inf).min(axis=1,initial=np.inf)
                if écart.max()>.045:raise ValueError((a,b,lat,axe[écart.argmax()],écart.max()))
                maxi=max(maxi,float(écart.max()))
                prises+=len(axe)
        return prises,maxi


def rive(sol):
    a=p.Parcours({"trace":list(p.GRÈVE)})
    t=sorted(set(a.longueurs+list(np.arange(.517,a.distance,.517))))
    return [p.point(sol,*a.xy(i)) for i in t]


def verifier(racine,disque):
    sol=Relief.depuis_disque(disque/"lexio.bin",json.loads((disque/"lexio.json").read_text(encoding="utf-8-sig")))
    voie=p.pistes(sol)
    sentier=Chemins([("voie 10",[p.point(sol,*q) for q in voie.trace],sol.plan["largeurs"][10],2.038)])
    angles=[visée((565.,sol.hauteur(*p.AXE)+1.66,3885.),(770.,.55,4280.)),
            visée((777.538,p.ÉPAULE+1.66,3852.287),(770.,.55,4280.)),
            visée((325.,3.06,3950.),(375.,1.22,4050.))]
    sels=[]
    sable=[]
    for chantier,source in (("SalinesLexio",racine),("VoluptaLexio",RACINE)):
        for n,contact,f in triangles(source/"jeu",chantier):
            a,b=f.min((0,1)),f.max((0,1))
            if chantier=="SalinesLexio":
                if a[2]<3251.:sentier.examiner(n,contact,f)
                if a[2]<3890. and b[0]>547. and a[0]<583.:
                    assert not rencontre(f,np.array([547.,-.62,3210.]),np.array([583.,56.,3890.])),(n,"axe méridional")
                if contact:sels.append(f)
            if a[0]<820. and b[2]>3800.:
                if contact:sable.append(f)
                for _,voir in angles:voir(n,f,a,b)
    c=Sols(sels)
    a=Sols(sable)
    plage=rive(sol)
    a.passage(plage,1.23,sol)
    assert min(y for _,y,_ in plage)>p.EAU
    pente=max(abs(y/np.hypot(x,z)) for x,y,z in np.diff(plage,axis=0))
    assert pente<.346,pente
    print(f"Voie 10 · {voie.distance:.2f} m · grève {len(plage)} stations sèches · pente {pente:.3f}")
    print("Visées",*[round(l,2) for l,_ in angles])
    chem=p.saumure(sol)
    for nom,pts in (("salines",p.sel(sol)),("boucle",p.boucle()),("fanal",p.visite()),("saumure",chem),
                    ("digue",p.digue(sol)),("balcon",p.BELVÉDÈRE),("est",p.départ(sol))):
        n,écart=c.passage(pts)
        print(f"{nom} · {np.linalg.norm(np.diff(pts,axis=0),axis=1).sum():.2f} m · {n} appuis · {écart:.4f} m")
    essais=0
    for i,_,_,pts in p.étals(sol):
        essais+=c.passage(pts)[0]
    for i,(x,y,z),s in p.terrasses(chem):
        essais+=c.passage([(x-s*6.643,y-.037,z),(x-s*4.581,y-.037,z),(x-s*4.433,y,z),(x-s*.947,y,z)])[0]
    for i,x in enumerate(p.OUVERTURES):
        z=p.z_digue(sol,x)
        essais+=c.passage([(x,p.DIGUE,z),(x,p.DIGUE,z+2.202),(x,p.DIGUE+.026,z+2.344),
                           (x,p.DIGUE+.026,z+6.342)])[0]
    print(f"18 accès latéraux · {essais} appuis")


if __name__=="__main__":
    base=Path(sys.argv[1]).resolve() if len(sys.argv)>1 else RACINE
    disque=Path(sys.argv[2]).resolve() if len(sys.argv)>2 else base/"jeu/monde"
    verifier(base,disque)
