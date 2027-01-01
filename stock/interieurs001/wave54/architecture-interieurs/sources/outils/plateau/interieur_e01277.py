"""Original non-canonical reserved interior wave54; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e01277'
SCENE='E01277'
ROW={'origin': 'E01277', 'entrance_id': '101277', 'model': 'Cite4', 'sx': '0.705000010', 'sy': '0.976143599', 'sz': '1.091379273', 'shell_width': '11.731200166', 'shell_depth': '11.175723758', 'ground_storey_height': '3.737653839', 'upper_storey_height': '3.035806592', 'storeys': '2', 'door_width': '1.593300022', 'door_height': '2.676585747', 'door_local_x': '0.000000000', 'threshold_x': '3205.200279140', 'threshold_z': '1609.643986816', 'outward_x': '-0.037515773', 'outward_z': '0.999296036'}
PROFILE=['Foyer des semis de plantes grimpantes', 'Foyer des semis de plantes grimpantes', 'occupants partagent herbier et formes', 'foyer_des_semis_de_plantes_grimpantes', 'herbier', 'effets', 'formes', '6a5546', 'b29a7d', '8b705c', 'e4d7bf', '503c34', 'counter:planter:measure']
INDEX=8
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
