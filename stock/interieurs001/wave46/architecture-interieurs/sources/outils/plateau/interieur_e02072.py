"""Original non-canonical reserved interior wave46; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e02072'
SCENE='E02072'
ROW={'origin': 'E02072', 'entrance_id': '102072', 'model': 'Cite7', 'sx': '1.282777753', 'sy': '0.922397137', 'sz': '0.885344820', 'shell_width': '21.345421817', 'shell_depth': '9.065930957', 'ground_storey_height': '3.312328118', 'upper_storey_height': '2.868655095', 'storeys': '3', 'door_width': '2.899077723', 'door_height': '2.529212949', 'door_local_x': '0.000000000', 'threshold_x': '3355.178237000', 'threshold_z': '1773.177963257', 'outward_x': '0.242260584', 'outward_z': '0.970211219'}
PROFILE=['Maison des apothicaires de passage', 'Maison des apothicaires de passage', 'occupants partagent herbier et lettres', 'maison_des_apothicaires_de_passage', 'herbier', 'effets', 'lettres', '69584d', 'ac9a84', 'a17155', 'ddd2bf', '4c403b', 'desk:herbariumopen:scale']
INDEX=11
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
