"""Original non-canonical reserved interior wave35; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e03058'
SCENE='E03058'
ROW={'origin': 'E03058', 'entrance_id': '103058', 'model': 'Cite2', 'sx': '1.401666716', 'sy': '0.982176304', 'sz': '1.040517198', 'shell_width': '23.323734155', 'shell_depth': '10.654896104', 'ground_storey_height': '3.959152681', 'upper_storey_height': '3.054568305', 'storeys': '2', 'door_width': '3.167766778', 'door_height': '2.693127425', 'door_local_x': '0.000000000', 'threshold_x': '3520.852965012', 'threshold_z': '1957.696700439', 'outward_x': '0.220186708', 'outward_z': '0.975457746'}
PROFILE=['Salle des notes d entretien', 'Salle des notes d entretien', 'occupants partagent volumes et formes', 'salle_des_notes_d_entretien', 'volumes', 'effets', 'formes', '69584d', 'ac9a84', 'a17155', 'ddd2bf', '4c403b', 'steppedbench:duster:ledgeropen']
INDEX=16
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
