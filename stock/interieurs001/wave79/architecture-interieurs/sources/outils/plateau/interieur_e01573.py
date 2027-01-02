"""Original non-canonical reserved interior wave79; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e01573'
SCENE='E01573'
ROW={'origin': 'E01573', 'entrance_id': '101573', 'model': 'Cite1', 'sx': '0.810555551', 'sy': '1.094453096', 'sz': '1.099999997', 'shell_width': '13.487644367', 'shell_depth': '11.263999969', 'ground_storey_height': '4.089971221', 'upper_storey_height': '3.403749130', 'storeys': '3', 'door_width': '1.831855545', 'door_height': '3.000990390', 'door_local_x': '0.000000000', 'threshold_x': '2974.617427521', 'threshold_z': '1673.550407410', 'outward_x': '-0.453212768', 'outward_z': '0.891402371'}
PROFILE=['Atelier des navettes à relevés de trame', 'Atelier des navettes à relevés de trame', 'occupants partagent formes et lettres', 'atelier_des_navettes_à_relevés_de_trame', 'formes', 'effets', 'lettres', '69584d', 'ac9a84', 'a17155', 'ddd2bf', '4c403b', 'pairedplinth:shuttle:bookrest']
INDEX=6
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
