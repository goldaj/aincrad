"""Original non-canonical reserved interior wave75; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e01684'
SCENE='E01684'
ROW={'origin': 'E01684', 'entrance_id': '101684', 'model': 'Cite7', 'sx': '0.752777795', 'sy': '1.169069409', 'sz': '0.978448295', 'shell_width': '12.526222510', 'shell_depth': '10.019310542', 'ground_storey_height': '4.198128249', 'upper_storey_height': '3.635805863', 'storeys': '3', 'door_width': '1.701277817', 'door_height': '3.205588320', 'door_local_x': '0.000000000', 'threshold_x': '3140.574982758', 'threshold_z': '1694.333233643', 'outward_x': '-0.454145998', 'outward_z': '0.890927277'}
PROFILE=['Atelier des navettes à cartes et croquis', 'Atelier des navettes à cartes et croquis', 'occupants partagent formes et carte', 'atelier_des_navettes_à_cartes_et_croquis', 'formes', 'effets', 'carte', '69584d', 'ac9a84', 'a17155', 'ddd2bf', '4c403b', 'pairedplinth:shuttle:routeboard']
INDEX=6
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
