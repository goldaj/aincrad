"""Original non-canonical reserved interior wave26; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e04350'
SCENE='E04350'
ROW={'origin': 'E04350', 'entrance_id': '104350', 'model': 'Cite9', 'sx': '1.221666655', 'sy': '1.079829454', 'sz': '1.110344813', 'shell_width': '20.328533132', 'shell_depth': '11.369930882', 'ground_storey_height': '4.035322671', 'upper_storey_height': '3.358269603', 'storeys': '3', 'door_width': '2.760966639', 'door_height': '2.960892364', 'door_local_x': '0.000000000', 'threshold_x': '711.824079590', 'threshold_z': '2205.613701782', 'outward_x': '0.558324438', 'outward_z': '-0.829622698'}
PROFILE=['Atelier des croquis de bordures sculptées', 'Atelier des croquis de bordures sculptées', 'occupants partagent formes et graphique', 'croquis_de_bordures_sculptées', 'formes', 'effets', 'graphique', '69584d', 'ac9a84', 'a17155', 'ddd2bf', '4c403b', 'bench:moulding:slate']
INDEX=26
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
