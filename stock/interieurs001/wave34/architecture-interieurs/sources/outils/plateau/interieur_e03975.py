"""Original non-canonical reserved interior wave34; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e03975'
SCENE='E03975'
ROW={'origin': 'E03975', 'entrance_id': '103975', 'model': 'Cite0', 'sx': '0.881666656', 'sy': '1.087564230', 'sz': '1.143103462', 'shell_width': '14.670933161', 'shell_depth': '11.705379452', 'ground_storey_height': '4.164283437', 'upper_storey_height': '3.382324755', 'storeys': '2', 'door_width': '1.992566643', 'door_height': '2.982101119', 'door_local_x': '0.000000000', 'threshold_x': '774.563739319', 'threshold_z': '2140.301712952', 'outward_x': '0.552519008', 'outward_z': '-0.833500298'}
PROFILE=['Cercle des recettes du quartier', 'Cercle des recettes du quartier', 'occupants partagent tasses et volumes', 'cercle_des_recettes_du_quartier', 'tasses', 'effets', 'volumes', '61594d', 'aba28a', '72869a', 'e7dec9', '4b453d', 'desk:breadboard:ledgeropen']
INDEX=27
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
