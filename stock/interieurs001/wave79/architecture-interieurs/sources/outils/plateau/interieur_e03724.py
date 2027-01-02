"""Original non-canonical reserved interior wave79; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e03724'
SCENE='E03724'
ROW={'origin': 'E03724', 'entrance_id': '103724', 'model': 'Cite9', 'sx': '1.382777820', 'sy': '1.072899580', 'sz': '1.263793063', 'shell_width': '23.009422924', 'shell_depth': '12.941240968', 'ground_storey_height': '4.009425730', 'upper_storey_height': '3.336717694', 'storeys': '3', 'door_width': '3.125077873', 'door_height': '2.941890648', 'door_local_x': '0.000000000', 'threshold_x': '3848.296461029', 'threshold_z': '2090.071955566', 'outward_x': '0.242091243', 'outward_z': '-0.970253488'}
PROFILE=['Atelier des boîtes de fragments de maquettes', 'Atelier des boîtes de fragments de maquettes', 'occupants partagent formes et effets', 'atelier_des_boîtes_de_fragments_de_maquettes', 'formes', 'effets', 'effets', '64513f', 'a58c73', '6d8d85', 'e2d5be', '524537', 'desk:memorybox:modelarch']
INDEX=20
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
