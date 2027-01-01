"""Original non-canonical reserved interior wave47; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e02731'
SCENE='E02731'
ROW={'origin': 'E02731', 'entrance_id': '102731', 'model': 'Cite9', 'sx': '1.280555540', 'sy': '1.008650541', 'sz': '1.069827631', 'shell_width': '21.308444191', 'shell_depth': '10.955034937', 'ground_storey_height': '3.769327073', 'upper_storey_height': '3.136903183', 'storeys': '3', 'door_width': '2.894055521', 'door_height': '2.765719784', 'door_local_x': '0.000000000', 'threshold_x': '4204.686583862', 'threshold_z': '1894.465881958', 'outward_x': '-0.311008202', 'outward_z': '0.950407228'}
PROFILE=["Salle des maquettes d'arcades", "Salle des maquettes d'arcades", 'occupants partagent formes et carte', "salle_des_maquettes_d'arcades", 'formes', 'effets', 'carte', '60564a', 'a69c88', '7b8264', 'e7dfc9', '484238', 'framed:modelarch:bookrest']
INDEX=19
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
