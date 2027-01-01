"""Original non-canonical reserved interior wave50; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e01740'
SCENE='E01740'
ROW={'origin': 'E01740', 'entrance_id': '101740', 'model': 'Cite1', 'sx': '1.052777725', 'sy': '1.028486490', 'sz': '0.950862099', 'shell_width': '17.518221349', 'shell_depth': '9.736827889', 'ground_storey_height': '3.843454014', 'upper_storey_height': '3.198592985', 'storeys': '3', 'door_width': '2.379277659', 'door_height': '2.820109956', 'door_local_x': '0.000000000', 'threshold_x': '2381.307809353', 'threshold_z': '1694.840931702', 'outward_x': '-0.062093750', 'outward_z': '-0.998070321'}
PROFILE=['Foyer des jardiniers de rues', 'Foyer des jardiniers de rues', 'occupants partagent herbier et carte', 'foyer_des_jardiniers_de_rues', 'herbier', 'effets', 'carte', '6a5546', 'b29a7d', '8b705c', 'e4d7bf', '503c34', 'bench:planter:routeboard']
INDEX=8
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
