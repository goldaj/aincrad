"""Audit indépendant des propositions 2D et rejeu du lot, sans Godot/Blender."""
import argparse
from collections import Counter, deque
import copy
import csv
import json
import math
from pathlib import Path
import tempfile
import sys
import unittest

sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"plateau"))
import prototype_layout_residentiel_001 as q
FIX=Path(__file__).with_name("layout_residentiel_001")
SEM=None


def overlap(a,b,padding=0):
    return min(a[2],b[2]+padding)-max(a[0],b[0]-padding)>1e-8 and min(a[3],b[3]+padding)-max(a[1],b[1]-padding)>1e-8


def within(a,b,padding=0):
    return all((a[0]>=b[0]+padding-1e-8,a[1]>=b[1]+padding-1e-8,
                a[2]<=b[2]-padding+1e-8,a[3]<=b[3]-padding+1e-8))


def audit_maison(h,catalogue):
    c=h["coque"];w,d=c["w"],c["d"];hall=h["hall_half_width"]
    assert c["door_width"]>2*q.RADIUS+.2
    assert len(c["floors"])==len(h["levels"])
    assert len(h["stairs"]["flights"])==len(h["levels"])-1
    for s in h["stairs"]["flights"]:
        assert s["flight_width"]>=1.15 and s["riser"]<=.19 and s["tread"]>=.25 and s["landing"]>=1.25
    # Toutes baies front/arrière libres aux points d'arrivée des cloisons.
    for win in c["bays"]:
        if win["side"]%2==0:
            assert abs(abs(win["u"])-hall) > win["width"]/2+q.WALL/2+.12-1e-8
    graph={}
    for a,b in h["graph_edges"]:
        graph.setdefault(a,[]).append(b);graph.setdefault(b,[]).append(a)
    reached={"Hall0"};queue=deque(reached)
    while queue:
        for node in graph[queue.popleft()]:
            if node not in reached:reached.add(node);queue.append(node)
    assert reached==set(graph)=={f"Hall{i}" for i in range(len(h["levels"]))}|{p["id"] for l in h["levels"] for p in l["rooms"]}
    count=0
    for n,l in enumerate(h["levels"]):
        assert l["y"]==c["floors"][n]
        pids=set()
        for p in l["rooms"]:
            assert p["id"] not in pids;pids.add(p["id"])
            x0,z0,x1,z1=p["bounds"]
            assert within(p["bounds"],(-w/2,-d,w/2,0),.2)
            assert p["role"] in q.FAMILIES and len(p["placements"])==len(q.FAMILIES[p["role"]])
            # Refend contre le mur latéral, nominal et jeu réservé.
            cote=3 if p["id"].split("-")[1].startswith("G") else 1
            for z in (z0-.08,z1+.08):
                if z>-d+.50 and z<-.50:
                    for win in c["bays"]:
                        if win["side"]==cote and win["level"]==n:
                            assert abs(win["u"]-z)>win["width"]/2+.08+.12-1e-8
            px,pz=p["porte"]
            assert z0+q.DOOR/2+.13<=pz<=z1-q.DOOR/2-.13
            assert p["door_width"]>2*q.RADIUS+.2
            occ=[]
            for m in p["placements"]:
                verify_asset(m,catalogue)
                assert within(m["bounds"],p["bounds"],q.GAP)
                assert not any(overlap(m["bounds"],r,q.GAP) for r in p["reserved"])
                assert not any(overlap(m["bounds"],other,q.GAP) for other in occ)
                occ.append(m["bounds"]);count+=1
                pos=l["circulation"]["station_witnesses"][p["id"]+"/"+m["id"]]
                assert x0<=pos[0]<=x1 and z0<=pos[1]<=z1
                assert not overlap([pos[0]-q.RADIUS,pos[1]-q.RADIUS,pos[0]+q.RADIUS,pos[1]+q.RADIUS],m["bounds"])
        # Hall distinct du mobilier des chambres, embâcles et volumes de
        # cage interdits. Les témoins dans ce hall sont bien dans son aire.
        hallbox=(-hall+q.WALL/2,-d+.30,hall-q.WALL/2,-.30)
        occ=[]
        for m in l["hall_mobilier"]:
            verify_asset(m,catalogue)
            assert within(m["bounds"],hallbox,q.GAP)
            assert not any(overlap(m["bounds"],r,q.GAP) for r in l["hall_reserved"])
            assert not any(overlap(m["bounds"],other,q.GAP) for other in occ)
            occ.append(m["bounds"]);count+=1
            pos=l["circulation"]["station_witnesses"]["hall/"+m["id"]]
            assert -hall<=pos[0]<=hall
        assert l["circulation"]["doors"]==len(l["rooms"])
        assert l["circulation"]["furniture_reachable"]==sum(len(p["placements"]) for p in l["rooms"])+len(l["hall_mobilier"])
        assert l["circulation"]["stairs_landing_reachable"]
        # Contrôle négatif ci-dessous relance le parcours réel du prototype.
    assert count==h["furniture_count"]


def verify_asset(m,catalogue):
    shape=catalogue[m["geometry_sha256"]]
    fw,fd=shape["footprint"]
    if m["quarter_turn"]%2:fw,fd=fd,fw
    assert math.isclose(m["bounds"][2]-m["bounds"][0],fw,abs_tol=1e-7)
    assert math.isclose(m["bounds"][3]-m["bounds"][1],fd,abs_tol=1e-7)


class Lot(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.report=json.loads((FIX/"resultat.json").read_text("utf-8"))
        catalogue=q.mobilier(json.loads((FIX/"controle_mobilier.json").read_text("utf-8")))
        cls.catalogue={x["geometry_sha256"]:x for v in catalogue.values() for x in v}

    def test_exact_five_usages_and_diversity(self):
        r=self.report
        self.assertEqual(len(r["houses"]),10);self.assertEqual(r["failures"],[])
        self.assertEqual(r["categories"],{k:2 for k in q.REQUIRED})
        self.assertEqual(r["topologies_distinctes"],10)
        self.assertEqual(r["programmes_distincts"],10)
        self.assertEqual(r["sets_mobilier_distincts"],10)
        self.assertEqual(len(r["baseline"]),10);self.assertEqual(r["baseline_failures"],[])
        self.assertEqual(r["baseline_topologies_same_2rooms_per_floor"],2)
        self.assertEqual(r["baseline_furniture_sets_same_style"],1)
        for h in r["houses"]:
            self.assertTrue(q.REQUIRED[h["category"]]<={p["role"] for l in h["levels"] for p in l["rooms"]})
        self.assertEqual(r["maisons_livrees"],0);self.assertFalse(r["visuel_valide"])

    def test_all_placements_graph_windows_and_dimensions(self):
        for h in self.report["houses"]+self.report["baseline"]:
            audit_maison(h,self.catalogue)

    def test_negative_furniture_move(self):
        h=copy.deepcopy(self.report["houses"][0])
        h["levels"][0]["rooms"][0]["placements"][0]["bounds"]=[-100,-100,-99,-99]
        with self.assertRaises(AssertionError):audit_maison(h,self.catalogue)

    def test_block_door_detected(self):
        h=self.report["houses"][0]; l=copy.deepcopy(h["levels"][0]);p=l["rooms"][0]
        x,z=p["porte"]
        p["placements"].append({"id":"bloc","bounds":[x-1,z-1,x+1,z+1]})
        with self.assertRaisesRegex(ValueError,"inaccessible"):
            q.circulation(l["rooms"],h["coque"],h["hall_half_width"],h["stairs"],0,l["hall_mobilier"])

    def test_reject_incompatible_shell(self):
        with (FIX/"inventaire.csv").open(encoding="utf-8-sig",newline="") as f:
            r=next(csv.DictReader(f));r["door_local_x"]="4"
        with self.assertRaises(ValueError):q.coque(r)

    def test_replay_exact_except_elapsed(self):
        self.assertIsNotNone(SEM,"Fournir --semantic-layout du toolkit épinglé")
        self.assertEqual(q.filehash(SEM),self.report["inputs"]["semantic_layout.py"])
        with tempfile.TemporaryDirectory() as d:
            new=q.run(FIX/"inventaire.csv",FIX/"controle_mobilier.json",SEM,Path(d)/"result.json")
        a=copy.deepcopy(self.report);a.pop("seconds")
        new.pop("seconds")
        self.assertEqual(q.digest(a),q.digest(new))

if __name__=="__main__":
    p=argparse.ArgumentParser(add_help=False)
    p.add_argument("--semantic-layout",type=Path,required=True)
    arg,unknown=p.parse_known_args();SEM=arg.semantic_layout
    unittest.main(argv=[sys.argv[0],*unknown])
