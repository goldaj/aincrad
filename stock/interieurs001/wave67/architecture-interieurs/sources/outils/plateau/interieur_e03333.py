"""Original non-canonical reserved interior wave67; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e03333'
SCENE='E03333'
ROW={'origin': 'E03333', 'entrance_id': '103333', 'model': 'Cite11', 'sx': '0.804444457', 'sy': '1.071076989', 'sz': '1.004310369', 'shell_width': '13.385955760', 'shell_depth': '10.284138183', 'ground_storey_height': '3.846237468', 'upper_storey_height': '3.331049436', 'storeys': '3', 'door_width': '1.818044472', 'door_height': '2.936893104', 'door_local_x': '0.000000000', 'threshold_x': '4049.986354828', 'threshold_z': '2011.706822510', 'outward_x': '-0.272951940', 'outward_z': '0.962027670'}
PROFILE=['Atelier des navettes à motif de tiges de blé', 'Atelier des navettes à motif de tiges de blé', 'occupants partagent formes et herbier', 'atelier_des_navettes_à_motif_de_tiges_de_blé', 'formes', 'effets', 'herbier', '60564a', 'a69c88', '7b8264', 'e7dfc9', '484238', 'desk:shuttle:planter']
INDEX=19
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
