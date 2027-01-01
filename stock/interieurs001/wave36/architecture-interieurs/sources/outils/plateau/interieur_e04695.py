"""Original non-canonical reserved interior wave36; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e04695'
SCENE='E04695'
ROW={'origin': 'E04695', 'entrance_id': '104695', 'model': 'Cite1', 'sx': '0.746111129', 'sy': '0.997127712', 'sz': '0.922413782', 'shell_width': '12.415289182', 'shell_depth': '9.445517130', 'ground_storey_height': '3.726266259', 'upper_storey_height': '3.101067184', 'storeys': '3', 'door_width': '1.686211151', 'door_height': '2.734124186', 'door_local_x': '0.000000000', 'threshold_x': '3323.122421570', 'threshold_z': '2262.081968689', 'outward_x': '0.627283674', 'outward_z': '-0.778790853'}
PROFILE=['Atelier des cadres de rubans', 'Atelier des cadres de rubans', 'occupants partagent textile et formes', 'atelier_des_cadres_de_rubans', 'textile', 'effets', 'formes', '69584d', 'ac9a84', 'a17155', 'ddd2bf', '4c403b', 'bench:loom:duster']
INDEX=26
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
