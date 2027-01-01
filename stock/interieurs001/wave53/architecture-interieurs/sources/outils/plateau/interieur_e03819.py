"""Original non-canonical reserved interior wave53; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e03819'
SCENE='E03819'
ROW={'origin': 'E03819', 'entrance_id': '103819', 'model': 'Cite3', 'sx': '0.861666650', 'sy': '1.108348608', 'sz': '0.968965492', 'shell_width': '14.338133063', 'shell_depth': '9.922206643', 'ground_storey_height': '3.980079851', 'upper_storey_height': '3.446964171', 'storeys': '3', 'door_width': '1.947366630', 'door_height': '3.039091883', 'door_local_x': '0.000000000', 'threshold_x': '3101.283048248', 'threshold_z': '2111.436365051', 'outward_x': '0.292872397', 'outward_z': '-0.956151536'}
PROFILE=['Atelier des cadres de notices de quartier', 'Atelier des cadres de notices de quartier', 'occupants partagent lettres et graphique', 'atelier_des_cadres_de_notices_de_quartier', 'lettres', 'effets', 'graphique', '61594d', 'aba28a', '72869a', 'e7dec9', '4b453d', 'shelf:rack:quillstand']
INDEX=22
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
