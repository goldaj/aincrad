"""Original non-canonical reserved interior wave60; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e02457'
SCENE='E02457'
ROW={'origin': 'E02457', 'entrance_id': '102457', 'model': 'Cite3', 'sx': '0.719444431', 'sy': '1.125029802', 'sz': '1.085344842', 'shell_width': '11.971555327', 'shell_depth': '11.113931185', 'ground_storey_height': '4.039982020', 'upper_storey_height': '3.498842685', 'storeys': '3', 'door_width': '1.625944413', 'door_height': '3.084831718', 'door_local_x': '0.000000000', 'threshold_x': '1880.204040222', 'threshold_z': '1842.326474915', 'outward_x': '0.495610265', 'outward_z': '0.868545028'}
PROFILE=['Atelier des carreaux de salles de halte', 'Atelier des carreaux de salles de halte', 'occupants partagent graphique et formes', 'atelier_des_carreaux_de_salles_de_halte', 'graphique', 'effets', 'formes', '69584d', 'ac9a84', 'a17155', 'ddd2bf', '4c403b', 'chestdesk:tilemodel:breadboard']
INDEX=11
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
