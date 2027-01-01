"""Original non-canonical reserved interior wave64; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e04275'
SCENE='E04275'
ROW={'origin': 'E04275', 'entrance_id': '104275', 'model': 'Cite11', 'sx': '1.096111100', 'sy': '1.109603405', 'sz': '0.931034483', 'shell_width': '18.239288701', 'shell_depth': '9.533793102', 'ground_storey_height': '3.984585827', 'upper_storey_height': '3.450866590', 'storeys': '3', 'door_width': '2.477211086', 'door_height': '3.042532537', 'door_local_x': '0.000000000', 'threshold_x': '3873.333079987', 'threshold_z': '2192.552434082', 'outward_x': '0.231408326', 'outward_z': '-0.972856714'}
PROFILE=['Salle des dessins de carreaux de jardin de printemps', 'Salle des dessins de carreaux de jardin de printemps', 'occupants partagent graphique et herbier', 'salle_des_dessins_de_carreaux_de_jardin_de_printemps', 'graphique', 'effets', 'herbier', '69584d', 'ac9a84', 'a17155', 'ddd2bf', '4c403b', 'steppedbench:slate:planter']
INDEX=21
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
