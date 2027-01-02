"""Original non-canonical reserved interior wave79; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e01436'
SCENE='E01436'
ROW={'origin': 'E01436', 'entrance_id': '101436', 'model': 'Cite11', 'sx': '1.044444452', 'sy': '1.012093186', 'sz': '1.239655143', 'shell_width': '17.379555679', 'shell_depth': '12.694068665', 'ground_storey_height': '3.634426632', 'upper_storey_height': '3.147609810', 'storeys': '3', 'door_width': '2.360444461', 'door_height': '2.775159517', 'door_local_x': '0.000000000', 'threshold_x': '3316.775131226', 'threshold_z': '1634.670985718', 'outward_x': '0.575861711', 'outward_z': '-0.817547118'}
PROFILE=['Cabinet des peignes de voyageurs sur plan', 'Cabinet des peignes de voyageurs sur plan', 'occupants partagent formes et carte', 'cabinet_des_peignes_de_voyageurs_sur_plan', 'formes', 'effets', 'carte', '64513f', 'a58c73', '6d8d85', 'e2d5be', '524537', 'pairedplinth:comb:bridge']
INDEX=5
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
