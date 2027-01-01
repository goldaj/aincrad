"""Original non-canonical reserved interior wave43; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e01179'
SCENE='E01179'
ROW={'origin': 'E01179', 'entrance_id': '101179', 'model': 'Cite11', 'sx': '1.288333300', 'sy': '1.026461840', 'sz': '1.090517237', 'shell_width': '21.437866106', 'shell_depth': '11.166896506', 'ground_storey_height': '3.686024466', 'upper_storey_height': '3.192296321', 'storeys': '3', 'door_width': '2.911633257', 'door_height': '2.814558364', 'door_local_x': '0.000000000', 'threshold_x': '3500.555666504', 'threshold_z': '1575.457603760', 'outward_x': '0.593840259', 'outward_z': '-0.804582965'}
PROFILE=['Atelier des plaquettes de fenêtres', 'Atelier des plaquettes de fenêtres', 'occupants partagent graphique et formes', 'atelier_des_plaquettes_de_fenêtres', 'graphique', 'effets', 'formes', '69584d', 'ac9a84', 'a17155', 'ddd2bf', '4c403b', 'steppedbench:tilemodel:moulding']
INDEX=6
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
