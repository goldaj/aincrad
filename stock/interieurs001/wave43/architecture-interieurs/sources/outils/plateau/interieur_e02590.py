"""Original non-canonical reserved interior wave43; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e02590'
SCENE='E02590'
ROW={'origin': 'E02590', 'entrance_id': '102590', 'model': 'Cite9', 'sx': '0.836666666', 'sy': '1.060779691', 'sz': '1.123275831', 'shell_width': '13.922133321', 'shell_depth': '11.502344514', 'ground_storey_height': '3.964133704', 'upper_storey_height': '3.299024838', 'storeys': '3', 'door_width': '1.890866665', 'door_height': '2.908657912', 'door_local_x': '0.000000000', 'threshold_x': '2511.841706238', 'threshold_z': '1859.382322693', 'outward_x': '-0.603068802', 'outward_z': '-0.797689175'}
PROFILE=['Salle des essais de lampions', 'Salle des essais de lampions', 'occupants partagent formes et graphique', 'salle_des_essais_de_lampions', 'formes', 'effets', 'graphique', '64513f', 'a58c73', '6d8d85', 'e2d5be', '524537', 'bench:candlestand:tilemodel']
INDEX=15
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
