"""Original non-canonical reserved interior wave49; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e00735'
SCENE='E00735'
ROW={'origin': 'E00735', 'entrance_id': '100735', 'model': 'Cite4', 'sx': '1.222222234', 'sy': '0.992586136', 'sz': '1.166379269', 'shell_width': '20.337777979', 'shell_depth': '11.943723713', 'ground_storey_height': '3.800612314', 'upper_storey_height': '3.086942883', 'storeys': '2', 'door_width': '2.762222250', 'door_height': '2.721671185', 'door_local_x': '0.000000000', 'threshold_x': '3970.832987671', 'threshold_z': '1468.892472534', 'outward_x': '-0.433187237', 'outward_z': '0.901303954'}
PROFILE=['Atelier des cadrans de seuil', 'Atelier des cadrans de seuil', 'occupants partagent graphique et formes', 'atelier_des_cadrans_de_seuil', 'graphique', 'effets', 'formes', '64513f', 'a58c73', '6d8d85', 'e2d5be', '524537', 'chestdesk:tilemodel:bell']
INDEX=5
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
