"""Original non-canonical reserved interior wave59; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e04689'
SCENE='E04689'
ROW={'origin': 'E04689', 'entrance_id': '104689', 'model': 'Cite4', 'sx': '1.316111145', 'sy': '1.020876169', 'sz': '1.153448255', 'shell_width': '21.900089459', 'shell_depth': '11.811310129', 'ground_storey_height': '3.908934852', 'upper_storey_height': '3.174924886', 'storeys': '2', 'door_width': '2.974411189', 'door_height': '2.799242456', 'door_local_x': '0.000000000', 'threshold_x': '3052.079677124', 'threshold_z': '2270.411171875', 'outward_x': '-0.260841503', 'outward_z': '0.965381640'}
PROFILE=['Maison des nettoyeurs de coffres de cuisine', 'Maison des nettoyeurs de coffres de cuisine', 'occupants partagent formes et lettres', 'maison_des_nettoyeurs_de_coffres_de_cuisine', 'formes', 'effets', 'lettres', '6a5546', 'b29a7d', '8b705c', 'e4d7bf', '503c34', 'framed:duster:breadboard']
INDEX=28
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
