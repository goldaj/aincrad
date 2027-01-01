"""Original non-canonical reserved interior wave27; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e03643'
SCENE='E03643'
ROW={'origin': 'E03643', 'entrance_id': '103643', 'model': 'Cite1', 'sx': '1.026111125', 'sy': '1.017170072', 'sz': '1.147413802', 'shell_width': '17.074489113', 'shell_depth': '11.749517334', 'ground_storey_height': '3.801164558', 'upper_storey_height': '3.163398923', 'storeys': '3', 'door_width': '2.319011142', 'door_height': '2.789080336', 'door_local_x': '0.000000000', 'threshold_x': '4536.600571442', 'threshold_z': '2073.898029175', 'outward_x': '0.306526066', 'outward_z': '-0.951862265'}
PROFILE=['Maison des dessins de petites tonnelles', 'Maison des dessins de petites tonnelles', 'occupants partagent maquette et graphique', 'dessins_de_petites_tonnelles', 'maquette', 'effets', 'graphique', '69584d', 'ac9a84', 'a17155', 'ddd2bf', '4c403b', 'desk:bridge:slate']
INDEX=21
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
