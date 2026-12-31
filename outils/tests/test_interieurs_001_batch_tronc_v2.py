def main():
    """Synthetic reproductions of narrow-shell constraints; no addresses or GLB exports."""
    import sys,os,math
    from pathlib import Path
    p=Path(__file__).resolve().parents[1]/'plateau';sys.path.insert(0,str(p));sys.path.append(os.environ['AINCRAD_RECETTES'])
    import interieurs_001_batch_tronc_v2 as V
    from interieurs_001_blender import Interieur
    from ensembles_blender import preparer
    from tremies import verifier
    cases=[(10.8345,12.1291,4.2730,3.1517,2,'Cite2'),(10.69582,12.3321,4.54188,3.69578,2,'Rue2'),(10.68658,9.12772,4.0381,3.28,3,'Rue3')]
    for i,(w,dep,h,u,n,model) in enumerate(cases):
     s=V.MaisonSpec('SYNTHETIC',1099,model,w/16.64,h/(4.0 if model.startswith('Rue') else 4.031),dep/10.24,w,dep,h,u,n,1.4,2.4,0.,(0.,0.),(0.,1.));V.configurer_coque(s,304+i,('d7c6a9','e0d1b3'),'705040');d=Interieur(1099,'Fixture','Fixture',(0.,0.),(0.,1.));V.coque_batch(d,('d7c6a9','e0d1b3'),'705040',('bca58b','bba786'),('a68b71','ad9276'));entries=[]
     for lev,y in enumerate(V.LEVELS):
      pts=[(x,z) for z in (-1.71,-2.6,-3.6,-4.8,-5.7) for x in (0.,-2.,2.,-3.,3.) if V.libre_station(d,x,z,y)];assert pts;x,z=pts[0];entries.append((f'Fixture {lev}',f'fixture{lev}',x,z,y,(x,y+.8,z-1)))
     V.chemin(d,entries,V.VOLS);d.verifier();m=preparer();objs=[o.finir(m)for o in d.lots.values()];r=verifier(d.plan['volees']);angles=[math.degrees(math.atan2(qy-py,math.hypot(qx-px,qz-pz)))for px,py,pz,qx,qy,qz,w in d.plan['volees']];assert max(angles)<=32+1e-8;print(i,model,'route',len(d.plan['parcours']),'probes',r,'angles',angles)
    print('PASS 3 synthetic narrow shell witnesses')

if __name__ == '__main__':
    main()
