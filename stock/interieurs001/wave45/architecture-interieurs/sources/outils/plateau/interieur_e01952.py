"""Original non-canonical reserved interior wave45; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e01952'
SCENE='E01952'
ROW={'origin': 'E01952', 'entrance_id': '101952', 'model': 'Cite1', 'sx': '0.962777776', 'sy': '0.953525841', 'sz': '1.185344871', 'shell_width': '16.020622197', 'shell_depth': '12.137931477', 'ground_storey_height': '3.563326069', 'upper_storey_height': '2.965465366', 'storeys': '3', 'door_width': '2.175877774', 'door_height': '2.614567857', 'door_local_x': '0.000000000', 'threshold_x': '2226.833583984', 'threshold_z': '1740.128430786', 'outward_x': '0.468546689', 'outward_z': '-0.883438736'}
PROFILE=['Maison des jardiniers de fenêtres', 'Maison des jardiniers de fenêtres', 'occupants partagent herbier et formes', 'maison_des_jardiniers_de_fenêtres', 'herbier', 'effets', 'formes', '60564a', 'a69c88', '7b8264', 'e7dfc9', '484238', 'counter:planter:modelarch']
INDEX=9
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
