"""Original non-canonical reserved interior wave54; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e03499'
SCENE='E03499'
ROW={'origin': 'E03499', 'entrance_id': '103499', 'model': 'Cite7', 'sx': '1.246666638', 'sy': '1.042834044', 'sz': '1.096551740', 'shell_width': '20.744532848', 'shell_depth': '11.228689816', 'ground_storey_height': '3.744817050', 'upper_storey_height': '3.243213875', 'storeys': '3', 'door_width': '2.817466601', 'door_height': '2.859450947', 'door_local_x': '0.000000000', 'threshold_x': '4545.116966858', 'threshold_z': '2047.511110840', 'outward_x': '-0.358530887', 'outward_z': '0.933517864'}
PROFILE=['Atelier des supports de notices de marché', 'Atelier des supports de notices de marché', 'occupants partagent lettres et graphique', 'atelier_des_supports_de_notices_de_marché', 'lettres', 'effets', 'graphique', '61594d', 'aba28a', '72869a', 'e7dec9', '4b453d', 'chestdesk:rack:quillstand']
INDEX=22
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
