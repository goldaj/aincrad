"""Original non-canonical reserved interior wave77; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e04389'
SCENE='E04389'
ROW={'origin': 'E04389', 'entrance_id': '104389', 'model': 'Cite3', 'sx': '1.092222240', 'sy': '1.097325683', 'sz': '1.217241376', 'shell_width': '18.174578082', 'shell_depth': '12.464551692', 'ground_storey_height': '3.940496526', 'upper_storey_height': '3.412682873', 'storeys': '3', 'door_width': '2.468422263', 'door_height': '3.008867022', 'door_local_x': '0.000000000', 'threshold_x': '685.288611145', 'threshold_z': '2211.793525696', 'outward_x': '0.571000160', 'outward_z': '-0.820949948'}
PROFILE=['Cabinet des pots à souvenirs du jardin', 'Cabinet des pots à souvenirs du jardin', 'occupants partagent herbier et effets', 'cabinet_des_pots_à_souvenirs_du_jardin', 'herbier', 'effets', 'effets', '64513f', 'a58c73', '6d8d85', 'e2d5be', '524537', 'steppedbench:planter:memorybox']
INDEX=25
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
