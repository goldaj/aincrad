"""Original non-canonical reserved interior wave51; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e03728'
SCENE='E03728'
ROW={'origin': 'E03728', 'entrance_id': '103728', 'model': 'Cite8', 'sx': '0.912777756', 'sy': '1.030809283', 'sz': '0.995689636', 'shell_width': '15.188621864', 'shell_depth': '10.195861868', 'ground_storey_height': '3.946968746', 'upper_storey_height': '3.205816871', 'storeys': '2', 'door_width': '2.062877729', 'door_height': '2.826479055', 'door_local_x': '0.000000000', 'threshold_x': '1875.410186615', 'threshold_z': '2092.540064392', 'outward_x': '-0.302037149', 'outward_z': '-0.953296156'}
PROFILE=['Maison des gardes de linge fin', 'Maison des gardes de linge fin', 'occupants partagent formes et lettres', 'maison_des_gardes_de_linge_fin', 'formes', 'effets', 'lettres', '60564a', 'a69c88', '7b8264', 'e7dfc9', '484238', 'lowcase:shuttle:ledgeropen']
INDEX=19
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
