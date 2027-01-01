"""Original non-canonical reserved interior wave73; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e01156'
SCENE='E01156'
ROW={'origin': 'E01156', 'entrance_id': '101156', 'model': 'Cite11', 'sx': '1.092777742', 'sy': '1.120933294', 'sz': '0.992241364', 'shell_width': '18.183821634', 'shell_depth': '10.160551568', 'ground_storey_height': '4.025271460', 'upper_storey_height': '3.486102545', 'storeys': '3', 'door_width': '2.469677698', 'door_height': '3.073599093', 'door_local_x': '0.000000000', 'threshold_x': '2284.314018974', 'threshold_z': '1568.915157471', 'outward_x': '-0.077937101', 'outward_z': '-0.996958278'}
PROFILE=['Atelier des navettes à poids interchangeables', 'Atelier des navettes à poids interchangeables', 'occupants partagent formes et graphique', 'atelier_des_navettes_à_poids_interchangeables', 'formes', 'effets', 'graphique', '69584d', 'ac9a84', 'a17155', 'ddd2bf', '4c403b', 'pairedplinth:shuttle:scale']
INDEX=6
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
