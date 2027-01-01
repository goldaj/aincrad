"""Original non-canonical reserved interior wave57; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e01058'
SCENE='E01058'
ROW={'origin': 'E01058', 'entrance_id': '101058', 'model': 'Cite0', 'sx': '0.952222205', 'sy': '1.020019889', 'sz': '0.897413797', 'shell_width': '15.844977495', 'shell_depth': '9.189517279', 'ground_storey_height': '3.905656155', 'upper_storey_height': '3.172261854', 'storeys': '2', 'door_width': '2.152022184', 'door_height': '2.796894535', 'door_local_x': '0.000000000', 'threshold_x': '2882.728076553', 'threshold_z': '1551.878279114', 'outward_x': '0.223760474', 'outward_z': '0.974644166'}
PROFILE=['Foyer des semis de plantes à baies', 'Foyer des semis de plantes à baies', 'occupants partagent herbier et formes', 'foyer_des_semis_de_plantes_à_baies', 'herbier', 'effets', 'formes', '6a5546', 'b29a7d', '8b705c', 'e4d7bf', '503c34', 'lowcase:planter:measure']
INDEX=8
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
