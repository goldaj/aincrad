"""Original non-canonical reserved interior wave80; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e03393'
SCENE='E03393'
ROW={'origin': 'E03393', 'entrance_id': '103393', 'model': 'Cite9', 'sx': '1.102777740', 'sy': '1.035048008', 'sz': '1.097413760', 'shell_width': '18.350221597', 'shell_depth': '11.237516899', 'ground_storey_height': '3.867974406', 'upper_storey_height': '3.218999305', 'storeys': '3', 'door_width': '2.492277693', 'door_height': '2.838101638', 'door_local_x': '0.000000000', 'threshold_x': '3855.509353790', 'threshold_z': '2014.540506592', 'outward_x': '0.311339942', 'outward_z': '-0.950298606'}
PROFILE=['Atelier des boîtes de fragments de boiserie', 'Atelier des boîtes de fragments de boiserie', 'occupants partagent formes et effets', 'atelier_des_boîtes_de_fragments_de_boiserie', 'formes', 'effets', 'effets', '64513f', 'a58c73', '6d8d85', 'e2d5be', '524537', 'pairedplinth:memorybox:modelarch']
INDEX=20
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
