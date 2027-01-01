"""Original non-canonical reserved interior wave32; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e03710'
SCENE='E03710'
ROW={'origin': 'E03710', 'entrance_id': '103710', 'model': 'Cite10', 'sx': '0.762777781', 'sy': '1.037181854', 'sz': '1.137068968', 'shell_width': '12.692622272', 'shell_depth': '11.643586228', 'ground_storey_height': '4.180880054', 'upper_storey_height': '3.225635567', 'storeys': '2', 'door_width': '1.723877784', 'door_height': '2.843952644', 'door_local_x': '0.000000000', 'threshold_x': '3396.032849426', 'threshold_z': '2088.219207153', 'outward_x': '0.266733788', 'outward_z': '-0.963770245'}
PROFILE=['Maison des récits de cuisine', 'Maison des récits de cuisine', 'occupants partagent tasses et volumes', 'maison_des_récits_de_cuisine', 'tasses', 'effets', 'volumes', '69584d', 'ac9a84', 'a17155', 'ddd2bf', '4c403b', 'lowcase:breadboard:bookrest']
INDEX=21
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
