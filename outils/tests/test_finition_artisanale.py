import hashlib,json,math,sys,unittest,time
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'plateau'))
import finition_artisanale as f

class Lot:
    def __init__(self):self.faces=[];self.curves=[];self.dowels=[];self.kw=[]
    def face(self,points,c,m,**kw):self.faces.append((points,c,m));self.kw.append(kw)
    def courbe(self,*args):self.curves.append(args)
    def fut(self,*args):self.dowels.append(args)

def sha(x):return hashlib.sha256(json.dumps(x,sort_keys=True).encode()).hexdigest()
def cross(a,b):return (a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0])
def norm(p):return cross([x-y for x,y in zip(p[1],p[0])],[x-y for x,y in zip(p[2],p[0])])

class Finition(unittest.TestCase):
    def test_silhouettes(self):
        rows=[f.contour_galbe(.41,.59,poire=p,taille=t) for p,t in [(0,0),(.25,.1),(-.15,.22),(.32,.33)]]
        self.assertEqual(len(set(map(sha,rows))),4)
        for r in rows:
            self.assertAlmostEqual(max(abs(x) for x,z in r)*2,.41);self.assertAlmostEqual(max(abs(z) for x,z in r)*2,.59)
        self.assertEqual(rows[1],f.contour_galbe(.41,.59,poire=.25,taille=.1))
        with self.assertRaises(ValueError):f.contour_galbe(.41,.59,n=7)

    def test_shell_top_hole(self):
        l=Lot();r=f.contour_galbe(.41,.59,poire=.25,taille=.12);rings=f.coquille_galbee(l,r,[(0,.55,.55),(.08,1,1),(.12,.98,.98)],'a',0)
        self.assertEqual(len(l.faces),128)
        self.assertGreater(norm(l.faces[0][0])[0],0)
        inner=f.table_ajouree(l,rings[-1],(0,.01),.047,'b',0,segments_intermediaires=3)
        self.assertEqual(len(l.faces),320)
        for x,y,z in inner:self.assertAlmostEqual(math.hypot(x,z-.01),.047)
        for p,c,m in l.faces[128:]:
            self.assertGreater(norm(p)[1],0)
            self.assertTrue(all(math.hypot(x,z-.01)>=.047-1e-8 for x,y,z in p))
        f.fermer_dos(l,rings[0],'a',0)
        self.assertEqual(len(l.faces),384)
        self.assertLess(norm(l.faces[-1][0])[1],0)
        self.assertTrue(all(math.hypot(*norm(p))>0 for p,c,m in l.faces))
        with self.assertRaises(ValueError):f.table_ajouree(l,rings[-1],(0,0),.30,'a',0)

    def test_filets_chevilles(self):
        l=Lot();r=[(x,.1,z) for x,z in f.contour_galbe(.5,.8)]
        f.filet_surface(l,r,.002,'a',0);self.assertEqual(l.curves[0][0][0],l.curves[0][0][-1])
        f.chevilles_joint(l,[(0,.1,0),(.2,.2,.3)],.007,.01,'b',0)
        self.assertEqual(len(l.dowels),2);self.assertAlmostEqual(l.dowels[0][1][1],.101)

    def test_patina_deterministe(self):
        a,b,c=Lot(),Lot(),Lot()
        for lot,seed in [(a,17),(b,17),(c,18)]:f.patine_zone(lot,(0,1.05,0),.7,.45,'a',0,graine=seed,n=18)
        self.assertEqual(sha(a.faces),sha(b.faces));self.assertNotEqual(sha(a.faces),sha(c.faces));self.assertEqual(len(a.faces),18)
        self.assertTrue(all(norm(p)[1]>0 and all(abs(x)<=.35 and abs(z)<=.225 and abs(y-1.0515)<1e-8 for x,y,z in p) for p,c,m in a.faces))

    def test_couture(self):
        l=Lot();f.couture(l,(0,0,0),(1,0,0),'a',0);self.assertEqual(len(l.curves),28)
        self.assertTrue(all(math.dist(*v[0])<.019 for v in l.curves))
        with self.assertRaises(ValueError):f.couture(l,(0,0,0),(1,0,0),'a',0,longueur=.04)

    def test_smooth_and_uv(self):
        l=Lot();r=f.contour_galbe(.41,.59,poire=.25,taille=.12);rings=f.coquille_galbee(l,r,[(0,.55,.55),(.08,1,1),(.12,.98,.98)],'a',0,lisser=True,uv_scale=(2.8,1.35))
        for k in l.kw:
            self.assertTrue(all(abs(math.hypot(*n)-1)<1e-8 for n in k['normales']))
        self.assertEqual(l.kw[0]['normales'][2],l.kw[1]['normales'][1]);self.assertEqual(l.kw[0]['uv'][2],l.kw[1]['uv'][1])
        self.assertEqual(l.kw[0]['normales'][1],l.kw[64]['normales'][0]);self.assertEqual(l.kw[0]['uv'][1],l.kw[64]['uv'][0])
        f.table_ajouree(l,rings[-1],(0,.01),.047,'b',0,uv_scale=(2.8,1.35))
        for (points,c,m),kw in zip(l.faces[128:],l.kw[128:]):self.assertEqual(kw['uv'],[(x/2.8,z/1.35) for x,y,z in points])

    def test_textile_drape_and_shape(self):
        a,b,c=Lot(),Lot(),Lot()
        for lot,seed in [(a,651),(b,651),(c,652)]:
            bords=f.textile_drape(lot,(0,1.05,0),1.33,1.44,'x',21,largeur_support=1.15,longueur_support=1.31,graine=seed,nx=24,nz=24)
            self.assertEqual(len(bords),4);self.assertEqual(len(lot.faces),1248)
        self.assertEqual(sha(a.faces),sha(b.faces));self.assertNotEqual(sha(a.faces),sha(c.faces))
        self.assertGreater(norm(a.faces[0][0])[1],0);self.assertLess(norm(a.faces[1][0])[1],0)
        self.assertTrue(all(math.hypot(*norm(p))>0 for p,col,m in a.faces))
        self.assertTrue(all(abs(p[0])<=.665+1e-8 and abs(p[2])<=.72+1e-8 for pts,col,m in a.faces for p in pts))
        self.assertNotEqual(sha(f.contour_galbe(.78,.38,exposant=3.8,n=48)),sha(f.contour_galbe(.78,.38,n=48)))
        with self.assertRaises(ValueError):f.textile_drape(a,(0,1,0),1.0,1.0,'x',21,largeur_support=1.2,longueur_support=.9)

    def test_weld_topology(self):
        from collections import Counter
        def edges(lot):
            c=Counter();key=lambda p:tuple(round(x,8) for x in p)
            for pts,_,_ in lot.faces:
                for a,b in zip(pts,pts[1:]+pts[:1]):c[tuple(sorted((key(a),key(b))))]+=1
            return c
        l=Lot();r=f.contour_galbe(.41,.59,poire=.25,taille=.12);rings=f.coquille_galbee(l,r,[(0,.55,.55),(.08,1,1),(.12,.98,.98)],'a',0)
        inner=f.table_ajouree(l,rings[-1],(0,.01),.047,'b',0,segments_intermediaires=3);f.fermer_dos(l,rings[0],'a',0)
        e=edges(l);self.assertEqual(sum(v==1 for v in e.values()),64);self.assertTrue(all(v in (1,2) for v in e.values()))
        self.assertEqual(sum(v==1 for (a,b),v in e.items() if abs(math.hypot(a[0],a[2]-.01)-.047)<1e-7 and abs(math.hypot(b[0],b[2]-.01)-.047)<1e-7),64)
        l=Lot();f.textile_drape(l,(0,1.05,0),1.33,1.44,'x',21,largeur_support=1.15,longueur_support=1.31,graine=651,nx=24,nz=24)
        self.assertTrue(all(v==2 for v in edges(l).values()))

    def test_revolution_ouverte(self):
        from collections import Counter
        l=Lot();pr=[(0,0),(0,.12),(.01,.14),(.05,.22),(.07,.22),(.07,.20),(.025,.12),(.02,0)]
        f.revolution_ouverte(l,pr,(0,0,0),'iv',25,n=48)
        self.assertEqual(len(l.faces),336)
        self.assertTrue(all(math.hypot(*norm(p))>0 for p,c,m in l.faces))
        self.assertTrue(all(abs(math.hypot(*n)-1)<1e-8 for k in l.kw for n in k['normales']))
        edges=Counter();key=lambda p:tuple(round(x,8) for x in p)
        for pts,_,_ in l.faces:
            for a,b in zip(pts,pts[1:]+pts[:1]):edges[tuple(sorted((key(a),key(b))))]+=1
        self.assertTrue(all(v==2 for v in edges.values()))
        self.assertFalse(any(all(abs(v[1]-.07)<1e-8 for v in p) and any(math.hypot(v[0],v[2])<.19 for v in p) for p,c,m in l.faces))
        with self.assertRaises(ValueError):f.revolution_ouverte(l,[(0,.2),(1,0)],(0,0,0),'iv',25)

if __name__=='__main__':unittest.main()
