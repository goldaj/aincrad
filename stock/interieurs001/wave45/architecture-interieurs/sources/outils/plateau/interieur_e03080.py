"""Original non-canonical reserved interior wave45; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e03080'
SCENE='E03080'
ROW={'origin': 'E03080', 'entrance_id': '103080', 'model': 'Cite0', 'sx': '1.291111126', 'sy': '1.031155586', 'sz': '1.035344818', 'shell_width': '21.484089134', 'shell_depth': '10.601930941', 'ground_storey_height': '3.948294740', 'upper_storey_height': '3.206893873', 'storeys': '2', 'door_width': '2.917911144', 'door_height': '2.827428617', 'door_local_x': '0.000000000', 'threshold_x': '3114.602024841', 'threshold_z': '1960.902245483', 'outward_x': '-0.624015966', 'outward_z': '0.781411590'}
PROFILE=['Maison des classeurs de lettres', 'Maison des classeurs de lettres', 'occupants partagent lettres et formes', 'maison_des_classeurs_de_lettres', 'lettres', 'effets', 'formes', '60564a', 'a69c88', '7b8264', 'e7dfc9', '484238', 'lowcase:quillstand:memorybox']
INDEX=19
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
