"""Original non-canonical reserved interior wave63; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e03925'
SCENE='E03925'
ROW={'origin': 'E03925', 'entrance_id': '103925', 'model': 'Cite8', 'sx': '1.020555557', 'sy': '0.998386204', 'sz': '0.990517227', 'shell_width': '16.982044469', 'shell_depth': '10.142896406', 'ground_storey_height': '3.822820776', 'upper_storey_height': '3.104981095', 'storeys': '2', 'door_width': '2.306455559', 'door_height': '2.737574972', 'door_local_x': '0.000000000', 'threshold_x': '2803.409395447', 'threshold_z': '2140.412055359', 'outward_x': '0.593418872', 'outward_z': '0.804893808'}
PROFILE=["Salle des dessins de carreaux de jardin d'automne", "Salle des dessins de carreaux de jardin d'automne", 'occupants partagent graphique et herbier', "salle_des_dessins_de_carreaux_de_jardin_d'automne", 'graphique', 'effets', 'herbier', '69584d', 'ac9a84', 'a17155', 'ddd2bf', '4c403b', 'pairedplinth:slate:planter']
INDEX=21
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
