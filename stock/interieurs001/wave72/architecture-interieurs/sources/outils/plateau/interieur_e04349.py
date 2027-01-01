"""Original non-canonical reserved interior wave72; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e04349'
SCENE='E04349'
ROW={'origin': 'E04349', 'entrance_id': '104349', 'model': 'Cite0', 'sx': '1.061111102', 'sy': '1.069610476', 'sz': '0.886206872', 'shell_width': '17.656888741', 'shell_depth': '9.074758374', 'ground_storey_height': '4.095538514', 'upper_storey_height': '3.326488582', 'storeys': '2', 'door_width': '2.398111091', 'door_height': '2.932871927', 'door_local_x': '0.000000000', 'threshold_x': '1600.199534607', 'threshold_z': '2205.867781372', 'outward_x': '-0.330679104', 'outward_z': '-0.943743254'}
PROFILE=['Foyer des collations de copistes et jardiniers', 'Foyer des collations de copistes et jardiniers', 'occupants partagent lettres et herbier', 'foyer_des_collations_de_copistes_et_jardiniers', 'lettres', 'effets', 'herbier', '60564a', 'a69c88', '7b8264', 'e7dfc9', '484238', 'pairedplinth:breadboard:quillstand']
INDEX=24
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
