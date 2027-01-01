"""Original non-canonical reserved interior wave56; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e04791'
SCENE='E04791'
ROW={'origin': 'E04791', 'entrance_id': '104791', 'model': 'Cite7', 'sx': '1.312777771', 'sy': '1.100792408', 'sz': '1.226724156', 'shell_width': '21.844622108', 'shell_depth': '12.561655357', 'ground_storey_height': '3.952945537', 'upper_storey_height': '3.423464389', 'storeys': '3', 'door_width': '2.966877762', 'door_height': '3.018372783', 'door_local_x': '0.000000000', 'threshold_x': '2706.004276428', 'threshold_z': '2285.606748657', 'outward_x': '0.612079283', 'outward_z': '0.790796403'}
PROFILE=['Atelier des brosses de doreurs', 'Atelier des brosses de doreurs', 'occupants partagent formes et graphique', 'atelier_des_brosses_de_doreurs', 'formes', 'effets', 'graphique', '69584d', 'ac9a84', 'a17155', 'ddd2bf', '4c403b', 'lowcase:comb:tilemodel']
INDEX=26
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
