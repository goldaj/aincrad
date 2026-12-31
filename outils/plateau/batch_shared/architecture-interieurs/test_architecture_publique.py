def main():
    """Synthetic geometry witnesses, never produce real addresses or GLB files."""
    import os,sys,json,math,hashlib
    from pathlib import Path
    p=Path(__file__).parent
    sys.path.insert(0,str(p));sys.path.append(os.environ['AINCRAD_RECETTES'])
    import architecture_publique_batch as B
    from ensembles_blender import preparer
    from tremies import verifier
    roles=json.loads((p/'roles.json').read_text(encoding='utf-8'))
    seen=set()
    for i,j in enumerate((0,3,7,18)):
        w=15+i*.9;depth=9.4+i*.55;ground=3.80+i*.04;upper=3.20;n=2+i%2
        row={'origin':'SYNTHETIC','entrance_id':'1099','model':'Cite'+str(i),'sx':str(w/16.64),'sy':str(ground/3.829),'sz':str(depth/10.24),'shell_width':str(w),'shell_depth':str(depth),'ground_storey_height':str(ground),'upper_storey_height':str(upper),'storeys':str(n),'door_width':'1.80','door_height':'2.65','door_local_x':'0','threshold_x':'0','threshold_z':'0','outward_x':'0','outward_z':'1'}
        d=B.construire(row,roles[j],j);d.verifier();m=preparer();objs=[o.finir(m) for o in d.lots.values()];r=verifier(d.plan['volees']);hero=next(v for k,v in d.lots.items() if k.startswith('SerieHero'));h=hashlib.sha256(repr(hero.sommets).encode()).hexdigest();assert h not in seen;seen.add(h);assert len(d.plan['volees'])==n-1 and d.plan['parcours'][0]==d.plan['parcours'][-1];print('Fixture',i,roles[j][3],len(d.lots),len(d.plan['stations']),len(d.plan['parcours']),r,h)
    print('PASS',len(seen),'synthetic role geometries; not native QA')

if __name__ == '__main__':
    main()
