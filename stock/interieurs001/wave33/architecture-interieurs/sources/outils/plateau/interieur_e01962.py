"""Original non-canonical reserved interior wave33; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e01962'
SCENE='E01962'
ROW={'origin': 'E01962', 'entrance_id': '101962', 'model': 'Cite8', 'sx': '1.110000048', 'sy': '1.003378153', 'sz': '0.907758615', 'shell_width': '18.470400791', 'shell_depth': '9.295448221', 'ground_storey_height': '3.841934947', 'upper_storey_height': '3.120506055', 'storeys': '2', 'door_width': '2.508600107', 'door_height': '2.751262895', 'door_local_x': '0.000000000', 'threshold_x': '2426.811857452', 'threshold_z': '1743.096075745', 'outward_x': '-0.040480573', 'outward_z': '-0.999180326'}
PROFILE=['Salle des dessins de carreaux', 'Salle des dessins de carreaux', 'occupants partagent graphique et formes', 'salle_des_dessins_de_carreaux', 'graphique', 'effets', 'formes', '64513f', 'a58c73', '6d8d85', 'e2d5be', '524537', 'lowcase:tilemodel:slate']
INDEX=10
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
