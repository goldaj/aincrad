"""Original non-canonical reserved interior wave66; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e02158'
SCENE='E02158'
ROW={'origin': 'E02158', 'entrance_id': '102158', 'model': 'Cite0', 'sx': '1.418333385', 'sy': '0.994772971', 'sz': '1.099137918', 'shell_width': '23.601067530', 'shell_depth': '11.255172279', 'ground_storey_height': '3.808985705', 'upper_storey_height': '3.093743939', 'storeys': '2', 'door_width': '3.205433451', 'door_height': '2.727667486', 'door_local_x': '0.000000000', 'threshold_x': '2449.723041763', 'threshold_z': '1778.373503418', 'outward_x': '-0.134505045', 'outward_z': '-0.990912909'}
PROFILE=['Bureau des pesées des olives', 'Bureau des pesées des olives', 'occupants partagent formes et herbier', 'bureau_des_pesées_des_olives', 'formes', 'effets', 'herbier', '60564a', 'a69c88', '7b8264', 'e7dfc9', '484238', 'counter:scale:herbbox']
INDEX=9
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
