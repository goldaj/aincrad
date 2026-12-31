"""Original non-canonical reserved interior wave13; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_logette_batch_v7 import construire as build,lancer
CLE='l0364'
SCENE='L0364'
ROW={'origin': 'L0364', 'entrance_id': '300364', 'model': 'Logette2', 'sx': '1.274822723', 'sy': '1.093999982', 'sz': '1.235165995', 'shell_width': '11.891546363', 'shell_depth': '7.786486432', 'ground_storey_height': '4.429605927', 'upper_storey_height': '3.622233940', 'storeys': '3', 'door_width': '2.353322747', 'door_height': '3.147437948', 'door_local_x': '3.833391929', 'threshold_x': '2220.196222140', 'threshold_z': '3719.267662314', 'outward_x': '0.707106875', 'outward_z': '0.707106688'}
PROFILE=['Logette des enfants qui dessinent', 'Logette des enfants qui dessinent', 'petit espace familial de dessin', 'children_draw', 'graphique', 'effets', 'formes', '5b613d', 'a0ba6c', '675e90', 'd3e8bc', '75566b', 'vie']
INDEX=23
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX)
