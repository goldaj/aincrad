"""Original non-canonical reserved interior wave42; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e00479'
SCENE='E00479'
ROW={'origin': 'E00479', 'entrance_id': '100479', 'model': 'Cite9', 'sx': '0.909444446', 'sy': '1.058589339', 'sz': '1.253448217', 'shell_width': '15.133155575', 'shell_depth': '12.835309744', 'ground_storey_height': '3.955948361', 'upper_storey_height': '3.292212845', 'storeys': '3', 'door_width': '2.055344447', 'door_height': '2.902651968', 'door_local_x': '0.000000000', 'threshold_x': '2008.298001175', 'threshold_z': '1379.829722290', 'outward_x': '-0.107825843', 'outward_z': '-0.994169798'}
PROFILE=['Maison des peseurs de provisions', 'Maison des peseurs de provisions', 'occupants partagent formes et lettres', 'maison_des_peseurs_de_provisions', 'formes', 'effets', 'lettres', '69584d', 'ac9a84', 'a17155', 'ddd2bf', '4c403b', 'steppedbench:scale:ledgeropen']
INDEX=1
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
