"""Original non-canonical reserved interior wave44; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e03139'
SCENE='E03139'
ROW={'origin': 'E03139', 'entrance_id': '103139', 'model': 'Cite0', 'sx': '1.288888853', 'sy': '1.083423615', 'sz': '1.241379302', 'shell_width': '21.447110519', 'shell_depth': '12.711724053', 'ground_storey_height': '4.148429020', 'upper_storey_height': '3.369447441', 'storeys': '2', 'door_width': '2.912888808', 'door_height': '2.970747551', 'door_local_x': '0.000000000', 'threshold_x': '2835.483858337', 'threshold_z': '1963.327440796', 'outward_x': '-0.594121059', 'outward_z': '-0.804375638'}
PROFILE=['Maison des tissages de cérémonies', 'Maison des tissages de cérémonies', 'occupants partagent formes et graphique', 'maison_des_tissages_de_cérémonies', 'formes', 'effets', 'graphique', '6a5546', 'b29a7d', '8b705c', 'e4d7bf', '503c34', 'chestdesk:loom:tilemodel']
INDEX=23
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
