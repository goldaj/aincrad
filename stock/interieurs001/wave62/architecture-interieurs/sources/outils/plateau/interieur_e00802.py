"""Original non-canonical reserved interior wave62; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e00802'
SCENE='E00802'
ROW={'origin': 'E00802', 'entrance_id': '100802', 'model': 'Cite1', 'sx': '0.929999991', 'sy': '0.963550746', 'sz': '0.968103451', 'shell_width': '15.475199843', 'shell_depth': '9.913379336', 'ground_storey_height': '3.600789139', 'upper_storey_height': '2.996642821', 'storeys': '3', 'door_width': '2.101799979', 'door_height': '2.642056147', 'door_local_x': '0.000000000', 'threshold_x': '3776.961776733', 'threshold_z': '1486.308610840', 'outward_x': '-0.614973556', 'outward_z': '0.788547732'}
PROFILE=['Bureau des parcours des cours de halte', 'Bureau des parcours des cours de halte', 'occupants partagent carte et lettres', 'bureau_des_parcours_des_cours_de_halte', 'carte', 'effets', 'lettres', '64513f', 'a58c73', '6d8d85', 'e2d5be', '524537', 'pairedplinth:routeboard:breadboard']
INDEX=5
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
