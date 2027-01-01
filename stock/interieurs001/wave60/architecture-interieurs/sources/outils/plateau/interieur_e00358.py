"""Original non-canonical reserved interior wave60; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e00358'
SCENE='E00358'
ROW={'origin': 'E00358', 'entrance_id': '100358', 'model': 'Cite1', 'sx': '1.062222230', 'sy': '0.933119655', 'sz': '0.885344831', 'shell_width': '17.675377903', 'shell_depth': '9.065931071', 'ground_storey_height': '3.487068149', 'upper_storey_height': '2.902002126', 'storeys': '3', 'door_width': '2.400622239', 'door_height': '2.558614093', 'door_local_x': '0.000000000', 'threshold_x': '3576.925778275', 'threshold_z': '1345.143270569', 'outward_x': '0.142456188', 'outward_z': '-0.989801109'}
PROFILE=["Atelier des modèles de porches de jardin d'hiver", "Atelier des modèles de porches de jardin d'hiver", 'occupants partagent formes et herbier', "atelier_des_modèles_de_porches_de_jardin_d'hiver", 'formes', 'effets', 'herbier', '69584d', 'ac9a84', 'a17155', 'ddd2bf', '4c403b', 'chestdesk:modelarch:planter']
INDEX=1
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
