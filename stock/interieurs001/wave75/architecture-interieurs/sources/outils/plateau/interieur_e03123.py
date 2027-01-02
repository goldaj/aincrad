"""Original non-canonical reserved interior wave75; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e03123'
SCENE='E03123'
ROW={'origin': 'E03123', 'entrance_id': '103123', 'model': 'Cite1', 'sx': '0.958888892', 'sy': '1.113002777', 'sz': '1.136206911', 'shell_width': '15.955911161', 'shell_depth': '11.634758772', 'ground_storey_height': '4.159291378', 'upper_storey_height': '3.461438637', 'storeys': '3', 'door_width': '2.167088896', 'door_height': '3.051853615', 'door_local_x': '0.000000000', 'threshold_x': '3916.497849274', 'threshold_z': '1971.760390625', 'outward_x': '-0.230729089', 'outward_z': '0.973018030'}
PROFILE=['Remise des époussettes de bibliothèque privée', 'Remise des époussettes de bibliothèque privée', 'occupants partagent effets et lettres', 'remise_des_époussettes_de_bibliothèque_privée', 'effets', 'effets', 'lettres', '64513f', 'a58c73', '6d8d85', 'e2d5be', '524537', 'lowcase:duster:quillstand']
INDEX=20
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
