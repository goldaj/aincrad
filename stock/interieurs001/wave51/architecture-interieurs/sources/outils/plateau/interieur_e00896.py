"""Original non-canonical reserved interior wave51; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e00896'
SCENE='E00896'
ROW={'origin': 'E00896', 'entrance_id': '100896', 'model': 'Cite10', 'sx': '0.909444461', 'sy': '0.934825659', 'sz': '1.040517225', 'shell_width': '15.133155823', 'shell_depth': '10.654896381', 'ground_storey_height': '3.768282231', 'upper_storey_height': '2.907307799', 'storeys': '2', 'door_width': '2.055344481', 'door_height': '2.563291956', 'door_local_x': '0.000000000', 'threshold_x': '2876.648845825', 'threshold_z': '1513.426726074', 'outward_x': '0.243784285', 'outward_z': '0.969829481'}
PROFILE=['Atelier des coffrets pour fioles', 'Atelier des coffrets pour fioles', 'occupants partagent formes et graphique', 'atelier_des_coffrets_pour_fioles', 'formes', 'effets', 'graphique', '60564a', 'a69c88', '7b8264', 'e7dfc9', '484238', 'chestdesk:memorybox:bottle']
INDEX=4
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
