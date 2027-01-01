"""Original non-canonical reserved interior wave28; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e00621'
SCENE='E00621'
ROW={'origin': 'E00621', 'entrance_id': '100621', 'model': 'Cite2', 'sx': '0.870000002', 'sy': '1.008135319', 'sz': '1.093965529', 'shell_width': '14.476800038', 'shell_depth': '11.202207020', 'ground_storey_height': '4.063793470', 'upper_storey_height': '3.135300841', 'storeys': '2', 'door_width': '1.966200005', 'door_height': '2.764307044', 'door_local_x': '0.000000000', 'threshold_x': '2513.327621460', 'threshold_z': '1435.060496826', 'outward_x': '-0.518176301', 'outward_z': '0.855273828'}
PROFILE=['Salle des listes et inventaires', 'Salle des listes et inventaires', 'occupants partagent volumes et formes', 'salle_des_listes_et_inventaires', 'volumes', 'effets', 'formes', '6a5546', 'b29a7d', '8b705c', 'e4d7bf', '503c34', 'chestdesk:ledgeropen:scale']
INDEX=3
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
