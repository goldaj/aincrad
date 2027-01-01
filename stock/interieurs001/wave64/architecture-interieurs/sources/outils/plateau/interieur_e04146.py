"""Original non-canonical reserved interior wave64; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e04146'
SCENE='E04146'
ROW={'origin': 'E04146', 'entrance_id': '104146', 'model': 'Cite11', 'sx': '1.442222254', 'sy': '1.072773218', 'sz': '1.256896504', 'shell_width': '23.998578312', 'shell_depth': '12.870620202', 'ground_storey_height': '3.852328626', 'upper_storey_height': '3.336324708', 'storeys': '3', 'door_width': '3.259422295', 'door_height': '2.941544164', 'door_local_x': '0.000000000', 'threshold_x': '1591.186358185', 'threshold_z': '2168.437390137', 'outward_x': '-0.343987471', 'outward_z': '-0.938974238'}
PROFILE=['Atelier des navettes à motif de fleurs de printemps', 'Atelier des navettes à motif de fleurs de printemps', 'occupants partagent formes et herbier', 'atelier_des_navettes_à_motif_de_fleurs_de_printemps', 'formes', 'effets', 'herbier', '60564a', 'a69c88', '7b8264', 'e7dfc9', '484238', 'steppedbench:shuttle:herbariumopen']
INDEX=19
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
