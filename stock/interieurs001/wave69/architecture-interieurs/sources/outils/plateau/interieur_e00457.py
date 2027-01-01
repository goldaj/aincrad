"""Original non-canonical reserved interior wave69; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e00457'
SCENE='E00457'
ROW={'origin': 'E00457', 'entrance_id': '100457', 'model': 'Cite8', 'sx': '0.861111087', 'sy': '1.035781741', 'sz': '1.260344851', 'shell_width': '14.328888481', 'shell_depth': '12.905931269', 'ground_storey_height': '3.966008287', 'upper_storey_height': '3.221281215', 'storeys': '2', 'door_width': '1.946111056', 'door_height': '2.840113534', 'door_local_x': '0.000000000', 'threshold_x': '2289.218520203', 'threshold_z': '1375.272161255', 'outward_x': '0.573147452', 'outward_z': '-0.819452255'}
PROFILE=['Atelier des navettes à portraits tissés', 'Atelier des navettes à portraits tissés', 'occupants partagent formes et graphique', 'atelier_des_navettes_à_portraits_tissés', 'formes', 'effets', 'graphique', '69584d', 'ac9a84', 'a17155', 'ddd2bf', '4c403b', 'framed:shuttle:slate']
INDEX=1
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
