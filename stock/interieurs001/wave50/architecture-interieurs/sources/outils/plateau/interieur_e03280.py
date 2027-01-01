"""Original non-canonical reserved interior wave50; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e03280'
SCENE='E03280'
ROW={'origin': 'E03280', 'entrance_id': '103280', 'model': 'Cite5', 'sx': '0.877777808', 'sy': '1.000111341', 'sz': '0.856034488', 'shell_width': '14.606222729', 'shell_depth': '8.765793161', 'ground_storey_height': '3.737416083', 'upper_storey_height': '3.110346272', 'storeys': '3', 'door_width': '1.983777847', 'door_height': '2.742305298', 'door_local_x': '0.000000000', 'threshold_x': '1857.444820251', 'threshold_z': '1993.038624268', 'outward_x': '0.687847996', 'outward_z': '-0.725854761'}
PROFILE=['Atelier des jouets de cartes', 'Atelier des jouets de cartes', 'occupants partagent jetons et carte', 'atelier_des_jouets_de_cartes', 'jetons', 'effets', 'carte', '64513f', 'a58c73', '6d8d85', 'e2d5be', '524537', 'desk:top:routeboard']
INDEX=20
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
