"""Original non-canonical reserved interior wave34; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e03513'
SCENE='E03513'
ROW={'origin': 'E03513', 'entrance_id': '103513', 'model': 'Cite0', 'sx': '0.868333311', 'sy': '0.978605509', 'sz': '1.221551757', 'shell_width': '14.449066298', 'shell_depth': '12.508689991', 'ground_storey_height': '3.747080493', 'upper_storey_height': '3.043463132', 'storeys': '2', 'door_width': '1.962433283', 'door_height': '2.683336305', 'door_local_x': '0.000000000', 'threshold_x': '1209.350581875', 'threshold_z': '2051.980477295', 'outward_x': '-0.035073923', 'outward_z': '0.999384721'}
PROFILE=['Maison des lettres et herbiers', 'Maison des lettres et herbiers', 'occupants partagent lettres et herbier', 'maison_des_lettres_et_herbiers', 'lettres', 'effets', 'herbier', '69584d', 'ac9a84', 'a17155', 'ddd2bf', '4c403b', 'shelf:writingcase:herbariumopen']
INDEX=21
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
