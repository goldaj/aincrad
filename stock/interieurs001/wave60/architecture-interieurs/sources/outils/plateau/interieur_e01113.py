"""Original non-canonical reserved interior wave60; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e01113'
SCENE='E01113'
ROW={'origin': 'E01113', 'entrance_id': '101113', 'model': 'Cite0', 'sx': '1.433888901', 'sy': '1.029442668', 'sz': '0.874137922', 'shell_width': '23.859911304', 'shell_depth': '8.951172324', 'ground_storey_height': '3.941735976', 'upper_storey_height': '3.201566697', 'storeys': '2', 'door_width': '3.240588915', 'door_height': '2.822731796', 'door_local_x': '0.000000000', 'threshold_x': '3251.714802094', 'threshold_z': '1565.419785156', 'outward_x': '-0.083851761', 'outward_z': '0.996478240'}
PROFILE=['Atelier des bandes de tissage de tentures de marché', 'Atelier des bandes de tissage de tentures de marché', 'occupants partagent formes et graphique', 'atelier_des_bandes_de_tissage_de_tentures_de_marché', 'formes', 'effets', 'graphique', '61594d', 'aba28a', '72869a', 'e7dec9', '4b453d', 'shelf:weavepanel:measure']
INDEX=7
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
