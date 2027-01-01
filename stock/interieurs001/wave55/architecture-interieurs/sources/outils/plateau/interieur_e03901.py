"""Original non-canonical reserved interior wave55; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e03901'
SCENE='E03901'
ROW={'origin': 'E03901', 'entrance_id': '103901', 'model': 'Cite4', 'sx': '1.012222206', 'sy': '1.063044190', 'sz': '1.083620701', 'shell_width': '16.843377515', 'shell_depth': '11.096275976', 'ground_storey_height': '4.070396205', 'upper_storey_height': '3.306067432', 'storeys': '2', 'door_width': '2.287622186', 'door_height': '2.914867170', 'door_local_x': '0.000000000', 'threshold_x': '1483.953618011', 'threshold_z': '2135.952690430', 'outward_x': '-0.361624582', 'outward_z': '0.932323797'}
PROFILE=['Atelier des brosses de poseurs de mosaïques', 'Atelier des brosses de poseurs de mosaïques', 'occupants partagent formes et graphique', 'atelier_des_brosses_de_poseurs_de_mosaïques', 'formes', 'effets', 'graphique', '69584d', 'ac9a84', 'a17155', 'ddd2bf', '4c403b', 'framed:comb:tilemodel']
INDEX=26
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
