"""Original non-canonical reserved interior wave37; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e03001'
SCENE='E03001'
ROW={'origin': 'E03001', 'entrance_id': '103001', 'model': 'Cite0', 'sx': '0.764999976', 'sy': '1.055550098', 'sz': '1.194827632', 'shell_width': '12.729599593', 'shell_depth': '12.235034953', 'ground_storey_height': '4.041701327', 'upper_storey_height': '3.282760806', 'storeys': '2', 'door_width': '1.728899945', 'door_height': '2.894318370', 'door_local_x': '0.000000000', 'threshold_x': '3905.726857605', 'threshold_z': '1934.950543213', 'outward_x': '0.313329570', 'outward_z': '-0.949644449'}
PROFILE=['Salle des boîtes des couturières', 'Salle des boîtes des couturières', 'occupants partagent textile et souvenirs', 'salle_des_boîtes_des_couturières', 'textile', 'effets', 'souvenirs', '64513f', 'a58c73', '6d8d85', 'e2d5be', '524537', 'steppedbench:sewingbox:comb']
INDEX=15
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
