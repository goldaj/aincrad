"""Original non-canonical reserved interior wave61; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e03197'
SCENE='E03197'
ROW={'origin': 'E03197', 'entrance_id': '103197', 'model': 'Cite11', 'sx': '1.292777820', 'sy': '1.079896450', 'sz': '1.057758607', 'shell_width': '21.511822919', 'shell_depth': '10.831448139', 'ground_storey_height': '3.877908152', 'upper_storey_height': '3.358477960', 'storeys': '3', 'door_width': '2.921677872', 'door_height': '2.961076066', 'door_local_x': '0.000000000', 'threshold_x': '2330.841883240', 'threshold_z': '1975.827910156', 'outward_x': '0.502567343', 'outward_z': '-0.864538065'}
PROFILE=['Salle des dessins de carreaux de jardin de lecture', 'Salle des dessins de carreaux de jardin de lecture', 'occupants partagent graphique et herbier', 'salle_des_dessins_de_carreaux_de_jardin_de_lecture', 'graphique', 'effets', 'herbier', '69584d', 'ac9a84', 'a17155', 'ddd2bf', '4c403b', 'shelf:slate:planter']
INDEX=21
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
