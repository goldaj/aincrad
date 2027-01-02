"""Original non-canonical reserved interior wave77; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e01499'
SCENE='E01499'
ROW={'origin': 'E01499', 'entrance_id': '101499', 'model': 'Cite11', 'sx': '1.209444454', 'sy': '1.128385305', 'sz': '1.069827593', 'shell_width': '20.125155707', 'shell_depth': '10.955034553', 'ground_storey_height': '4.052031632', 'upper_storey_height': '3.509278300', 'storeys': '3', 'door_width': '2.733344465', 'door_height': '3.094032507', 'door_local_x': '0.000000000', 'threshold_x': '1443.261320496', 'threshold_z': '1648.522255249', 'outward_x': '0.675718895', 'outward_z': '-0.737159396'}
PROFILE=["Atelier des navettes à cartes d'apprentissage", "Atelier des navettes à cartes d'apprentissage", 'occupants partagent formes et carte', "atelier_des_navettes_à_cartes_d'apprentissage", 'formes', 'effets', 'carte', '69584d', 'ac9a84', 'a17155', 'ddd2bf', '4c403b', 'counter:shuttle:routeboard']
INDEX=6
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
