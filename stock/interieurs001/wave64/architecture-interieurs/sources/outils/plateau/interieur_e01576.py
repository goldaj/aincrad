"""Original non-canonical reserved interior wave64; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e01576'
SCENE='E01576'
ROW={'origin': 'E01576', 'entrance_id': '101576', 'model': 'Cite0', 'sx': '1.168333376', 'sy': '0.997937679', 'sz': '0.868965526', 'shell_width': '19.441067380', 'shell_depth': '8.898206981', 'ground_storey_height': '3.821103374', 'upper_storey_height': '3.103586183', 'storeys': '2', 'door_width': '2.640433430', 'door_height': '2.736345117', 'door_local_x': '0.000000000', 'threshold_x': '3273.964999161', 'threshold_z': '1665.060255737', 'outward_x': '-0.239380832', 'outward_z': '-0.970925753'}
PROFILE=['Foyer des semis de plantes à fleurs orangées', 'Foyer des semis de plantes à fleurs orangées', 'occupants partagent herbier et formes', 'foyer_des_semis_de_plantes_à_fleurs_orangées', 'herbier', 'effets', 'formes', '6a5546', 'b29a7d', '8b705c', 'e4d7bf', '503c34', 'framed:planter:bottle']
INDEX=8
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
