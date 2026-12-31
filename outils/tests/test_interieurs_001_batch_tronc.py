def main():
    import sys,os,importlib.util
    from pathlib import Path
    p=Path(__file__).resolve().parents[1]/'plateau'
    sys.path.insert(0,os.environ.get('AINCRAD_RECETTES',str(p)))
    spec=importlib.util.spec_from_file_location('tronc_batch',p/'interieurs_001_batch_tronc.py');m=importlib.util.module_from_spec(spec);sys.modules[spec.name]=m;spec.loader.exec_module(m)
    for i,(w,dep,h,u,n,model) in enumerate([(10.83,8.03,4.0,3.2,2,'Cite0'),(15,9.0,4.14,3.28,3,'Cite5'),(23.28,12.46,4.0,3.4,3,'Rue3'),(13.4,8.4,3.85,3.05,2,'Rue4')]):
        s=m.MaisonSpec('SYNTHETIC',1099,model,w/16.64,h/3.829,dep/10.24,w,dep,h,u,n,1.4,2.4,0.,(0.,0.),(0.,1.)); m.configurer_coque(s,i,('d7c6a9','e0d1b3'),'705040')
        d=m.Interieur(1099,'Fixture','Fixture',(0.,0.),(0.,1.));m.coque_batch(d,('d7c6a9','e0d1b3'),'705040',('bca58b','bba786'),('a68b71','ad9276'))
        entries=[]
        for lev,y in enumerate(m.LEVELS):
            pts=[(x,z) for z in (-1.71,-2.6,-3.6,-4.8,-5.7) for x in (0.,-2.,2.,-3.,3.) if m.libre_station(d,x,z,y)]
            assert pts; (x,z)=pts[0];entries.append((f'Fixture {lev}',f'fixture{lev}',x,z,y,(x,y+.8,z-1)))
        m.chemin(d,entries,m.VOLS);d.verifier();from ensembles_blender import preparer;mats=preparer();objs=[o.finir(mats) for o in d.lots.values()];from tremies import verifier;print('stair rays',verifier(d.plan['volees']));print('FIXTURE',i,model,len(d.plan['parcours']),len(d.lots),[list(v) for v in m.VOLS])

if __name__ == '__main__':
    main()
