"""Original non-canonical reserved interior wave17; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_logette_batch_v10_1 import construire as build,lancer
CLE='l1275'
SCENE='L1275'
ROW={'origin': 'L1275', 'entrance_id': '301275', 'model': 'Logette5', 'sx': '1.599040270', 'sy': '1.098099947', 'sz': '1.453525186', 'shell_width': '14.915847637', 'shell_depth': '9.163022770', 'ground_storey_height': '4.446206685', 'upper_storey_height': '3.635808924', 'storeys': '2', 'door_width': '2.951828338', 'door_height': '3.159233547', 'door_local_x': '4.808314091', 'threshold_x': '3029.032015577', 'threshold_z': '3641.248256995', 'outward_x': '-1.000000000', 'outward_z': '0.000000327'}
PROFILE=['Foyer du rangement de linge léger', 'Foyer du rangement de linge léger', 'famille entretient tissus de table', 'light_linen', 'textile', 'effets', 'boites', '735741', 'b18b5f', '9a7567', 'e5dcc9', '59422f', 'chestdesk:rack:sewingbox']
INDEX=28
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
