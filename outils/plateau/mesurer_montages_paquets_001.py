"""Mesurer un panel de montages distincts dans un hôte léger, sans gameplay."""
from pathlib import Path
import argparse
import json
from mesurer_cycles_paquets_001 import executer


def aggreger_panel(rapport,cles):
    montes=[e["cle"] for e in rapport["evenements"] if e["etape"]=="montage"]
    liberes=[e["cle"] for e in rapport["evenements"] if e["etape"]=="libere"]
    rapport["montages_distincts"]=len(set(montes));rapport["instances_liberees"]=len(set(liberes));rapport["visites_jouables"]=0
    rapport["panel_complet"]=sorted(montes)==sorted(cles)==sorted(liberes)
    return rapport


def main():
    p=argparse.ArgumentParser(description=__doc__)
    for nom in ("projet","godot","manifeste","sortie","profil"):
        p.add_argument("--"+nom,type=Path,required=True)
    p.add_argument("--delai",type=int,default=600);a=p.parse_args()
    r=executer(a.projet,a.godot,Path(__file__).with_name("verifier_montages_paquets_001.gd"),a.manifeste,a.sortie,a.profil,[],a.delai)
    rapport=json.loads((a.sortie/"rapport.json").read_bytes());cles=json.loads(a.manifeste.read_bytes())["lieux"]
    aggreger_panel(rapport,cles)
    (a.sortie/"rapport.json").write_text(json.dumps(rapport,ensure_ascii=False,indent=2)+"\n","utf-8")
    print("montages",rapport["montages_distincts"],"instances libérées",rapport["instances_liberees"],"visites 0")
    return r if r else (0 if rapport["panel_complet"] else 1)
if __name__=="__main__":raise SystemExit(main())
