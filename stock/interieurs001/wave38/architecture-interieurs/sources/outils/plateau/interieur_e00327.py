"""Original non-canonical reserved interior wave38; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e00327'
SCENE='E00327'
ROW={'origin': 'E00327', 'entrance_id': '100327', 'model': 'Cite2', 'sx': '1.155000005', 'sy': '0.979684174', 'sz': '1.174137910', 'shell_width': '19.219200084', 'shell_depth': '12.023172197', 'ground_storey_height': '3.949106906', 'upper_storey_height': '3.046817781', 'storeys': '2', 'door_width': '2.610300011', 'door_height': '2.686294005', 'door_local_x': '0.000000000', 'threshold_x': '2268.066242065', 'threshold_z': '1343.025879822', 'outward_x': '-0.551209045', 'outward_z': '0.834367179'}
PROFILE=['Salle des peignes de cérémonie', 'Salle des peignes de cérémonie', 'occupants partagent formes et graphique', 'salle_des_peignes_de_cérémonie', 'formes', 'effets', 'graphique', '61594d', 'aba28a', '72869a', 'e7dec9', '4b453d', 'desk:comb:tilemodel']
INDEX=2
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
