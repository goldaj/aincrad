"""Original non-canonical reserved interior wave78; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e04653'
SCENE='E04653'
ROW={'origin': 'E04653', 'entrance_id': '104653', 'model': 'Cite3', 'sx': '0.958333327', 'sy': '1.028595924', 'sz': '1.174137931', 'shell_width': '15.946666557', 'shell_depth': '12.023172412', 'ground_storey_height': '3.693687964', 'upper_storey_height': '3.198933325', 'storeys': '3', 'door_width': '2.165833318', 'door_height': '2.820410025', 'door_local_x': '0.000000000', 'threshold_x': '4244.324545441', 'threshold_z': '2253.441361694', 'outward_x': '0.313495286', 'outward_z': '-0.949589757'}
PROFILE=['École des dessins de lumière pour reliefs', 'École des dessins de lumière pour reliefs', 'occupants partagent graphique et formes', 'école_des_dessins_de_lumière_pour_reliefs', 'graphique', 'effets', 'formes', '6a5546', 'b29a7d', '8b705c', 'e4d7bf', '503c34', 'steppedbench:slate:candlestand']
INDEX=28
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
