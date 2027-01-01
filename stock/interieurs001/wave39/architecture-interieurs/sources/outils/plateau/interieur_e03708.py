"""Original non-canonical reserved interior wave39; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e03708'
SCENE='E03708'
ROW={'origin': 'E03708', 'entrance_id': '103708', 'model': 'Cite4', 'sx': '1.221111126', 'sy': '1.081124187', 'sz': '0.860344853', 'shell_width': '20.319289137', 'shell_depth': '8.809931293', 'ground_storey_height': '4.139624510', 'upper_storey_height': '3.362296220', 'storeys': '2', 'door_width': '2.759711145', 'door_height': '2.964442519', 'door_local_x': '0.000000000', 'threshold_x': '1517.956331329', 'threshold_z': '2097.488630676', 'outward_x': '-0.377679187', 'outward_z': '0.925936516'}
PROFILE=['Salon des amateurs de thé', 'Salon des amateurs de thé', 'occupants partagent effets et lettres', 'salon_des_amateurs_de_thé', 'effets', 'effets', 'lettres', '69584d', 'ac9a84', 'a17155', 'ddd2bf', '4c403b', 'lowcase:bottle:breadboard']
INDEX=21
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
