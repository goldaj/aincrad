"""Original non-canonical reserved interior wave53; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e00702'
SCENE='E00702'
ROW={'origin': 'E00702', 'entrance_id': '100702', 'model': 'Cite11', 'sx': '1.245555556', 'sy': '1.047034264', 'sz': '0.825000013', 'shell_width': '20.726044452', 'shell_depth': '8.448000129', 'ground_storey_height': '3.759900041', 'upper_storey_height': '3.256276560', 'storeys': '3', 'door_width': '2.814955557', 'door_height': '2.870967951', 'door_local_x': '0.000000000', 'threshold_x': '2329.503719635', 'threshold_z': '1450.938894043', 'outward_x': '0.583257715', 'outward_z': '-0.812287164'}
PROFILE=['Atelier des volumes de maisons miniatures', 'Atelier des volumes de maisons miniatures', 'occupants partagent formes et graphique', 'atelier_des_volumes_de_maisons_miniatures', 'formes', 'effets', 'graphique', '69584d', 'ac9a84', 'a17155', 'ddd2bf', '4c403b', 'framed:modelarch:pigmenttray']
INDEX=1
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
