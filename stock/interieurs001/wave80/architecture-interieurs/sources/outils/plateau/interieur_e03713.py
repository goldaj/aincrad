"""Original non-canonical reserved interior wave80; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e03713'
SCENE='E03713'
ROW={'origin': 'E03713', 'entrance_id': '103713', 'model': 'Cite5', 'sx': '1.423333363', 'sy': '1.034614205', 'sz': '1.265517290', 'shell_width': '23.684267162', 'shell_depth': '12.958897048', 'ground_storey_height': '3.866353285', 'upper_storey_height': '3.217650179', 'storeys': '3', 'door_width': '3.216733401', 'door_height': '2.836912151', 'door_local_x': '0.000000000', 'threshold_x': '3215.206559753', 'threshold_z': '2088.596740112', 'outward_x': '0.298874231', 'outward_z': '-0.954292510'}
PROFILE=['Cabinet des mesures des compartiments de coffrets', 'Cabinet des mesures des compartiments de coffrets', 'occupants partagent formes et graphique', 'cabinet_des_mesures_des_compartiments_de_coffrets', 'formes', 'effets', 'graphique', '61594d', 'aba28a', '72869a', 'e7dec9', '4b453d', 'chestdesk:measure:memorybox']
INDEX=22
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
