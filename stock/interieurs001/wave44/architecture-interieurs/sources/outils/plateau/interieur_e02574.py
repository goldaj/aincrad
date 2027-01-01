"""Original non-canonical reserved interior wave44; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e02574'
SCENE='E02574'
ROW={'origin': 'E02574', 'entrance_id': '102574', 'model': 'Cite6', 'sx': '1.430555571', 'sy': '0.989775121', 'sz': '0.991379337', 'shell_width': '23.804444709', 'shell_depth': '10.151724412', 'ground_storey_height': '3.989783514', 'upper_storey_height': '3.078200627', 'storeys': '2', 'door_width': '3.233055591', 'door_height': '2.713963382', 'door_local_x': '0.000000000', 'threshold_x': '1836.608596802', 'threshold_z': '1865.957956543', 'outward_x': '0.506033776', 'outward_z': '0.862513662'}
PROFILE=['Atelier des peignes de rangement', 'Atelier des peignes de rangement', 'occupants partagent formes et lettres', 'atelier_des_peignes_de_rangement', 'formes', 'effets', 'lettres', '60564a', 'a69c88', '7b8264', 'e7dfc9', '484238', 'framed:comb:writingcase']
INDEX=19
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
