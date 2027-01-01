"""Original non-canonical reserved interior wave49; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e02849'
SCENE='E02849'
ROW={'origin': 'E02849', 'entrance_id': '102849', 'model': 'Cite8', 'sx': '0.749444441', 'sy': '1.006236076', 'sz': '1.059482735', 'shell_width': '12.470755491', 'shell_depth': '10.849103207', 'ground_storey_height': '3.852877936', 'upper_storey_height': '3.129394197', 'storeys': '2', 'door_width': '1.693744436', 'door_height': '2.759099321', 'door_local_x': '0.000000000', 'threshold_x': '4207.352038727', 'threshold_z': '1916.223099060', 'outward_x': '-0.377517561', 'outward_z': '0.926002425'}
PROFILE=['Atelier des peignes de broderie', 'Atelier des peignes de broderie', 'occupants partagent formes et graphique', 'atelier_des_peignes_de_broderie', 'formes', 'effets', 'graphique', '60564a', 'a69c88', '7b8264', 'e7dfc9', '484238', 'pairedplinth:comb:weavepanel']
INDEX=14
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
