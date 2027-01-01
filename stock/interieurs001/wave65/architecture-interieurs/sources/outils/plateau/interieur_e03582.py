"""Original non-canonical reserved interior wave65; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e03582'
SCENE='E03582'
ROW={'origin': 'E03582', 'entrance_id': '103582', 'model': 'Cite9', 'sx': '1.407777774', 'sy': '1.112973094', 'sz': '0.843965515', 'shell_width': '23.425422153', 'shell_depth': '8.642206875', 'ground_storey_height': '4.159180452', 'upper_storey_height': '3.461346322', 'storeys': '3', 'door_width': '3.181577768', 'door_height': '3.051772224', 'door_local_x': '0.000000000', 'threshold_x': '4349.545624237', 'threshold_z': '2066.129566345', 'outward_x': '-0.355106967', 'outward_z': '0.934825675'}
PROFILE=['Atelier des supports de notices de fête de jardin nocturne', 'Atelier des supports de notices de fête de jardin nocturne', 'occupants partagent lettres et herbier', 'atelier_des_supports_de_notices_de_fête_de_jardin_nocturne', 'lettres', 'effets', 'herbier', '61594d', 'aba28a', '72869a', 'e7dec9', '4b453d', 'chestdesk:rack:herbariumopen']
INDEX=22
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
