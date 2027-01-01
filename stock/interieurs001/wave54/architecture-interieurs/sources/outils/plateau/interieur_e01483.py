"""Original non-canonical reserved interior wave54; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e01483'
SCENE='E01483'
ROW={'origin': 'E01483', 'entrance_id': '101483', 'model': 'Cite9', 'sx': '0.886666651', 'sy': '1.105397344', 'sz': '0.945689634', 'shell_width': '14.754133077', 'shell_depth': '9.683861854', 'ground_storey_height': '4.130869873', 'upper_storey_height': '3.437785739', 'storeys': '3', 'door_width': '2.003866632', 'door_height': '3.030999516', 'door_local_x': '0.000000000', 'threshold_x': '4261.092322998', 'threshold_z': '1645.033548889', 'outward_x': '0.405301150', 'outward_z': '-0.914183230'}
PROFILE=['Atelier des carreaux de cuisine', 'Atelier des carreaux de cuisine', 'occupants partagent graphique et formes', 'atelier_des_carreaux_de_cuisine', 'graphique', 'effets', 'formes', '69584d', 'ac9a84', 'a17155', 'ddd2bf', '4c403b', 'desk:tilemodel:breadboard']
INDEX=11
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
