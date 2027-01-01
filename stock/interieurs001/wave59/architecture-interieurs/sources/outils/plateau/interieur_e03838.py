"""Original non-canonical reserved interior wave59; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e03838'
SCENE='E03838'
ROW={'origin': 'E03838', 'entrance_id': '103838', 'model': 'Cite3', 'sx': '1.054444457', 'sy': '1.126210690', 'sz': '1.113793084', 'shell_width': '17.545955766', 'shell_depth': '11.405241175', 'ground_storey_height': '4.044222586', 'upper_storey_height': '3.502515244', 'storeys': '3', 'door_width': '2.383044473', 'door_height': '3.088069711', 'door_local_x': '0.000000000', 'threshold_x': '2122.332779999', 'threshold_z': '2124.963651123', 'outward_x': '-0.248520822', 'outward_z': '0.968626554'}
PROFILE=['Atelier des supports de notices de repas', 'Atelier des supports de notices de repas', 'occupants partagent lettres et formes', 'atelier_des_supports_de_notices_de_repas', 'lettres', 'effets', 'formes', '61594d', 'aba28a', '72869a', 'e7dec9', '4b453d', 'shelf:rack:breadboard']
INDEX=22
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
