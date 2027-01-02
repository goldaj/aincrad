"""Original non-canonical reserved interior wave75; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e00643'
SCENE='E00643'
ROW={'origin': 'E00643', 'entrance_id': '100643', 'model': 'Cite1', 'sx': '1.316111115', 'sy': '1.048804045', 'sz': '1.164655166', 'shell_width': '21.900088954', 'shell_depth': '11.926068900', 'ground_storey_height': '3.919380715', 'upper_storey_height': '3.261780579', 'storeys': '3', 'door_width': '2.974411120', 'door_height': '2.875820691', 'door_local_x': '0.000000000', 'threshold_x': '3750.768997879', 'threshold_z': '1441.811665649', 'outward_x': '-0.102445314', 'outward_z': '0.994738638'}
PROFILE=['Salle des flacons pour bains de fils', 'Salle des flacons pour bains de fils', 'occupants partagent formes et effets', 'salle_des_flacons_pour_bains_de_fils', 'formes', 'effets', 'effets', '61594d', 'aba28a', '72869a', 'e7dec9', '4b453d', 'chestdesk:bottle:shuttle']
INDEX=2
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
