"""Original non-canonical reserved interior wave79; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e03145'
SCENE='E03145'
ROW={'origin': 'E03145', 'entrance_id': '103145', 'model': 'Cite3', 'sx': '1.435000046', 'sy': '1.035879970', 'sz': '0.829310359', 'shell_width': '23.878400758', 'shell_depth': '8.492138081', 'ground_storey_height': '3.719844971', 'upper_storey_height': '3.221586705', 'storeys': '3', 'door_width': '3.243100103', 'door_height': '2.840382877', 'door_local_x': '0.000000000', 'threshold_x': '4064.706081314', 'threshold_z': '1974.574578552', 'outward_x': '-0.264714686', 'outward_z': '0.964326778'}
PROFILE=['Atelier des chandeliers à mesures de hauteur', 'Atelier des chandeliers à mesures de hauteur', 'occupants partagent formes et graphique', 'atelier_des_chandeliers_à_mesures_de_hauteur', 'formes', 'effets', 'graphique', '69584d', 'ac9a84', 'a17155', 'ddd2bf', '4c403b', 'steppedbench:candlestand:measure']
INDEX=16
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
