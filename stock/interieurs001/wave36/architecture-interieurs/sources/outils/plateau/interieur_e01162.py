"""Original non-canonical reserved interior wave36; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e01162'
SCENE='E01162'
ROW={'origin': 'E01162', 'entrance_id': '101162', 'model': 'Cite7', 'sx': '1.135555546', 'sy': '1.061580658', 'sz': '0.899137913', 'shell_width': '18.895644280', 'shell_depth': '9.207172230', 'ground_storey_height': '3.812136143', 'upper_storey_height': '3.301515846', 'storeys': '3', 'door_width': '2.566355533', 'door_height': '2.910854164', 'door_local_x': '0.000000000', 'threshold_x': '1530.972737732', 'threshold_z': '1579.111034851', 'outward_x': '0.513241697', 'outward_z': '0.858244115'}
PROFILE=['Maison des collections de copies', 'Maison des collections de copies', 'occupants partagent lettres et souvenirs', 'maison_des_collections_de_copies', 'lettres', 'effets', 'souvenirs', '60564a', 'a69c88', '7b8264', 'e7dfc9', '484238', 'counter:writingcase:quillstand']
INDEX=9
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
