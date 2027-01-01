"""Original non-canonical reserved interior wave69; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e04751'
SCENE='E04751'
ROW={'origin': 'E04751', 'entrance_id': '104751', 'model': 'Cite0', 'sx': '0.803888892', 'sy': '1.027589440', 'sz': '1.181034502', 'shell_width': '13.376711160', 'shell_depth': '12.093793296', 'ground_storey_height': '3.934639967', 'upper_storey_height': '3.195803159', 'storeys': '2', 'door_width': '1.816788896', 'door_height': '2.817650245', 'door_local_x': '0.000000000', 'threshold_x': '4079.913293762', 'threshold_z': '2269.421347046', 'outward_x': '0.260167471', 'outward_z': '-0.965563508'}
PROFILE=['Cabinet des poids de farine et portions', 'Cabinet des poids de farine et portions', 'occupants partagent formes et effets', 'cabinet_des_poids_de_farine_et_portions', 'formes', 'effets', 'effets', '60564a', 'a69c88', '7b8264', 'e7dfc9', '484238', 'chestdesk:scale:bottle']
INDEX=29
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
