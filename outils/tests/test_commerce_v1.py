def main():
    """CPU-only synthetic tests for the pinned commerce authoring module; no export or real candidate."""
    import os,sys,hashlib,json
    from pathlib import Path
    for n in ('AINCRAD_RECETTES','AINCRAD_BATCH_TOOLS','AINCRAD_COMMERCE_MODULE'):
        if os.getenv(n):sys.path.insert(0,os.environ[n])
    import commerce_v1 as C
    from interieurs_001_blender import Interieur
    from tremies import verifier

    def row(n=3,w=14.,d=10.):
        return dict(origin='SYNTHETIC_FIXTURE',entrance_id='300001',model='Cite5',sx='1',sy='1',sz='1',shell_width=str(w),shell_depth=str(d),ground_storey_height='4',upper_storey_height='3.3',storeys=str(n),door_width='1.8',door_height='2.8',door_local_x='0',threshold_x='0',threshold_z='0',outward_x='0',outward_z='1')
    stock=['fioles','herbes','the','miel','jarres','epices','sel','grains','pains','gateaux','fromages','fumaisons','fruits','champignons','plats','soupes','tasses','jus','repas','linge','courrier','sacs','bougies','paniers','vaisselle','savons','rubans','papier','tissus','cadrans']
    displays=['cabinet','tiroirs','bar','etal','cabinet','tiroirs','casiers','bacs','rayonnage','vitrine','casiers','rayonnage','bacs','etal','bar','bar','cabinet','etal','bar','cabinet','tiroirs','casiers','vitrine','etal','cabinet','tiroirs','rayonnage','tiroirs','etal','vitrine']
    apps=['mortier','sechoir','bouilloire','presse','moulage','balance','mesure','mesure','four','moulage','presse','fumoir','balance','sechoir','foyer','cuivre','bouilloire','pressoir','foyer','casier','balance','casier','moulage','casier','balance','moulage','casier','presse','mesure','mesure']
    def profile(i):return dict(titre='Synthetic commerce fixture',role='fixture',stock=stock[i],display=displays[i],apparatus=apps[i],wood='574a39',warm='9c744b',accent='416b62',secondary='d2b37a',wall='e9ddbd',dark='6e4937',variant=i)
    def geometry_signature(m):
        return hashlib.sha256(json.dumps([sorted(tuple(round(x,6)for x in q)for q in m.sommets),len(m.faces)],separators=(',',':')).encode()).hexdigest()
    shapes=set()
    for i in range(len(stock)):
        p=profile(i);C.configurer(row(),p);d=Interieur(300001,'Fixture','Fixture',(0.,0.),(0.,1.));m=d.lot('HeroFixture','Ornements');h=1.82+.08*(i%4) if p['display']in ('cabinet','rayonnage','tiroirs','casiers')else .91+.04*(i%3);C.display(m,2.1,.85,h,p['display']);assert m.sommets and m.faces and len(m.uv2)==len(m.sommets);shapes.add(geometry_signature(m));a=d.lot('ApparatusFixture','Ornements');C.apparatus(a,1.8,.84,1.6,p['apparatus']);assert a.sommets and a.faces
    assert len(shapes)==30,(len(shapes),'distinct geometry signatures')
    print('30 hero structural signatures, 30 apparatus nonempty meshes, same palette; no art verdict')
    for i,n,w,d in ((0,2,13.,8.5),(8,3,14.,10.),(29,2,18.3,11.1)):
        x=C.construire(row(n,w,d),profile(i));x.verifier();plan=x.plan;assert len(plan['volees'])==n-1 and len(plan['stations'])==len(plan['vues'])>=7 and len(plan['parcours'])>8 and all(v[-1]==0 for v in plan['vues'].values());print('fixture',i,n,'stations',len(plan['stations']),'route',len(plan['parcours']),'tremies',verifier(plan['volees']))
    try:
        C.construire(row(3,12.4,9.7),profile(22))
    except ValueError as exc:
        assert 'Pas de trajet' in str(exc),exc;print('negative fixture correctly refused inaccessible route')
    else:
        raise AssertionError('Expected inaccessible layout fixture to be rejected')
    print('PASS synthetic geometry and route fixtures; no Godot, output, or visual certification')

if __name__ == '__main__':
    main()
