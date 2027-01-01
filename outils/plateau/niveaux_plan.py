"""Coupes horizontales de bâtiments accessibles, dans le repère des contacts.

Les dalles et les meubles restent dans le bon plan quand un logement
communique avec l'extérieur sans changement de scène.
"""
import json

import numpy as np
import shapely as sh


def section(tri,y):
    # Deux arêtes coupées par triangle. L'intervalle de droite est ouvert
    # pour que la coupe passant par un sommet ne produise pas deux segments.
    hauts=tri[:,:,1]>y
    t=tri[hauts.any(axis=1)&~hauts.all(axis=1)]
    if not len(t): return sh.GeometryCollection()
    haut=t[:,:,1]>y
    paire=haut!=np.roll(haut,-1,axis=1)
    a=t[paire]
    b=np.roll(t,-1,axis=1)[paire]
    q=a+(b-a)*((y-a[:,1])/(b[:,1]-a[:,1]))[:,None]
    lignes=q[:,[0,2]].reshape(-1,2,2)
    # Les murs ont des plans jointifs. Ne pas remplir le vide d'une
    # chambre qui serait entourée de lignes fermées. Compter les entrées
    # et sorties par la normale de la face au lieu d'alterner plein et vide
    # à chaque arête, car les piliers et les murs peuvent se recouvrir.
    lignes=lignes.round(3)
    traits=sh.linestrings(lignes)
    regions=sh.get_parts(sh.polygonize(sh.get_parts(sh.node(sh.multilinestrings(traits)))))
    normales=np.cross(t[:,1]-t[:,0],t[:,2]-t[:,0])[:,0]
    x,z=lignes[:,0].T
    dx,dz=(lignes[:,1]-lignes[:,0]).T
    pente=np.divide(dx,dz,out=np.zeros_like(dx),where=dz!=0.)
    pleins=[]
    for f,(xx,zz) in zip(regions,sh.get_coordinates(sh.point_on_surface(regions))):
        croise=((z>zz)!=(lignes[:,1,1]>zz)) & (x+(zz-z)*pente>xx)
        if np.sign(normales[croise]).sum():pleins.append(f)
    return sh.union_all(pleins,grid_size=.003)


def passages(tri,y):
    # Les appuis sont à la cote physique des pieds. Écarter le revers
    # sous les encorbellements et les murs d'un niveau supérieur.
    bonnes=tri[np.max(np.abs(tri[:,:,1]-y),axis=1)<.083]
    if not len(bonnes): return sh.GeometryCollection()
    pol=sh.polygons(bonnes[:,:,[0,2]])
    return sh.union_all(pol[sh.area(pol)>.001],grid_size=.003)


def tranches(coupe,limites):
    if coupe.is_empty:return []
    res=[]
    elements=sh.get_parts(coupe)
    surfaces=elements[sh.get_dimensions(elements)==2]
    for p in sh.get_parts(sh.intersection(surfaces,limites,grid_size=.006)):
        if p.geom_type!="Polygon" or p.area<.016: continue
        p=sh.simplify(p,.018,preserve_topology=True)
        res.append([sh.get_coordinates(ligne).round(3).ravel().tolist()
                    for ligne in [p.exterior,*p.interiors] if sh.Polygon(ligne).area>.014])
    return [s for s in res if s]


def batiment(lire,cles,limites,etages,volees,*,emprise=None):
    """Prendre les hauteurs aux plans de coupe, et chaque volée à ses deux bouts."""
    tri=np.vstack([t for nom in cles for t in lire(nom)])
    if emprise is None:
        cadre=sh.box(*limites)
    else:
        x,z,w,d,a=emprise
        if not (w>0. and d>0. and np.isfinite(emprise).all()):
            raise ValueError("Cadre orienté invalide")
        dx=np.array([np.cos(a),np.sin(a)])*w*.5
        dz=np.array([-np.sin(a),np.cos(a)])*d*.5
        centre=np.array([x,z])
        cadre=sh.Polygon([centre+k*dx+j*dz for k,j in [(-1,-1),(1,-1),(1,1),(-1,1)]])
        limites=list(cadre.bounds)
    plan=[]
    for h,titre in etages:
        sol=passages(tri,h)
        murs=section(tri,h+1.423)
        tables=section(tri,h+.477)
        # Ajouter les plateaux de table même sans caisson fermé.
        dessus=section(tri,h+.81)
        meubles=sh.difference(sh.union_all([tables,dessus]),murs,grid_size=.008)
        monte=[v for v in volees if v[0]-.01<=h<=v[1]+.01]
        formes=[tranches(v,cadre) for v in (sol,meubles,murs)]
        if not all(formes[i] for i in (0,2)) or (len(etages)>1 and not monte):
            raise ValueError(f"{titre} · marche ou contour manquant")
        plan.append(dict(hauteur=h,titre=titre,formes=formes,escaliers=monte))
    fiche=dict(cadre=limites,coupes=plan)
    if emprise is not None:fiche["emprise"]=emprise
    return fiche


def coupes(lire,plan):
    def rampe(n,i,j,largeur):
        # Conserver les mêmes coordonnées que pour le trajet joué.
        nom=list(plan["detours"])[n-len(plan["voies"])]
        c=plan["cotes_marche"][str(n)]
        voie=plan["detours"][nom]
        if c[str(j)]<=c[str(i)]: raise ValueError(f"{n} · sens de l'escalier")
        return [c[str(i)],c[str(j)],*voie[i],*voie[j],largeur]
    niveaux=[
        batiment(lire,["logis_nord","hall_du_lac","boiseries_du_hall","quatre_volees",
                       "triforium","bureau_du_lac","galerie_des_livres"],
                 [2592.,2623.92,2628.,2686.03],
                 [(18.448,"Yofel   ·   Hall"),(33.708,"Yofel   ·   Galerie")],
                 [rampe(48,3,11,8.04)]),
        batiment(lire,["aile_ouest","office_de_la_table","salle_du_couvert"],
                 [2542.41,2652.16,2563.552,2724.234],
                 [(10.14,"Ouest   ·   Vestibule"),(14.572,"Ouest   ·   Salle à manger")],
                 [rampe(52,10,11,4.)]),
        batiment(lire,["aile_est","degres_du_levant","trois_pieces"],
                 [2656.448,2652.16,2677.59,2724.234],
                 [(10.14,"Est   ·   Vestibule"),(14.572,"Est   ·   Premier palier"),
                  (19.004,"Est   ·   Second palier"),(23.436,"Est   ·   Séjour et chambres")],
                 [rampe(53,i,i+1,4.) for i in [10,14,18]]),
        batiment(lire,["auberge_des_viviers"], [3498.69,-1129.651,3521.31,-1110.349],
                 [(1.36,"Viviers   ·   Table commune"),(5.478,"Viviers   ·   Tribune")],
                 [rampe(66,2,3,2.053)])]
    import rovia_voiles_plan as sud
    for i,(_,titre,*_) in zip(sud.OUVERTS,sud.vues(plan),strict=True):
        niveaux.append(batiment(lire,[sud.coque(i),"metier_des_voiles_%d"%i],
                                None,[(sud.PLANCHER,titre)],[],
                                emprise=sud.adresse(plan,i)))
    if "cadran" in plan["detours"]:
        from rovia_cadran_plan import palier
        niveaux.append(palier(plan,batiment,lire,rampe))
    if "usco_semences" in plan["detours"]:
        from rovia_semences_plan import coupe
        niveaux.append(coupe(batiment,lire))
    print(sum(len(b["coupes"]) for b in niveaux),"coupes intérieures sur les appuis")
    return (json.dumps(niveaux,ensure_ascii=False,separators=(",",":"))+"\n").encode()
