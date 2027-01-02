"""Original non-canonical reserved interior wave80; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e00895'
SCENE='E00895'
ROW={'origin': 'E00895', 'entrance_id': '100895', 'model': 'Cite9', 'sx': '0.951111117', 'sy': '1.008243322', 'sz': '1.131896566', 'shell_width': '15.826488987', 'shell_depth': '11.590620838', 'ground_storey_height': '3.767805296', 'upper_storey_height': '3.135636733', 'storeys': '3', 'door_width': '2.149511124', 'door_height': '2.764603190', 'door_local_x': '0.000000000', 'threshold_x': '2706.366106873', 'threshold_z': '1503.170014648', 'outward_x': '-0.511443079', 'outward_z': '-0.859317157'}
PROFILE=['Cabinet des peignes de voyageurs sur passerelle', 'Cabinet des peignes de voyageurs sur passerelle', 'occupants partagent formes et carte', 'cabinet_des_peignes_de_voyageurs_sur_passerelle', 'formes', 'effets', 'carte', '64513f', 'a58c73', '6d8d85', 'e2d5be', '524537', 'steppedbench:comb:bridge']
INDEX=5
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
