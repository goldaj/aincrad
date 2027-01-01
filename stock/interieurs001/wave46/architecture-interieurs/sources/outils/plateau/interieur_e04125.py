"""Original non-canonical reserved interior wave46; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e04125'
SCENE='E04125'
ROW={'origin': 'E04125', 'entrance_id': '104125', 'model': 'Cite3', 'sx': '1.016111130', 'sy': '0.972145498', 'sz': '0.833620687', 'shell_width': '16.908089205', 'shell_depth': '8.536275833', 'ground_storey_height': '3.490974483', 'upper_storey_height': '3.023372498', 'storeys': '3', 'door_width': '2.296411154', 'door_height': '2.665622955', 'door_local_x': '0.000000000', 'threshold_x': '1323.180909882', 'threshold_z': '2175.388220215', 'outward_x': '-0.391052429', 'outward_z': '0.920368403'}
PROFILE=['Maison des veilleuses du jardin', 'Maison des veilleuses du jardin', 'occupants partagent herbier et formes', 'maison_des_veilleuses_du_jardin', 'herbier', 'effets', 'formes', '64513f', 'a58c73', '6d8d85', 'e2d5be', '524537', 'desk:planter:candlestand']
INDEX=20
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
