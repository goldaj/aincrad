"""Original non-canonical reserved interior wave69; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e01790'
SCENE='E01790'
ROW={'origin': 'E01790', 'entrance_id': '101790', 'model': 'Cite4', 'sx': '1.131111121', 'sy': '1.042372346', 'sz': '0.921551711', 'shell_width': '18.821689053', 'shell_depth': '9.436689523', 'ground_storey_height': '3.991243713', 'upper_storey_height': '3.241777996', 'storeys': '2', 'door_width': '2.556311133', 'door_height': '2.858184973', 'door_local_x': '0.000000000', 'threshold_x': '2094.873844910', 'threshold_z': '1705.121863098', 'outward_x': '0.553972906', 'outward_z': '-0.832534696'}
PROFILE=['Foyer des tournois de petites toupies peintes', 'Foyer des tournois de petites toupies peintes', 'occupants partagent jetons et formes', 'foyer_des_tournois_de_petites_toupies_peintes', 'jetons', 'effets', 'formes', '61594d', 'aba28a', '72869a', 'e7dec9', '4b453d', 'bench:top:pigmenttray']
INDEX=7
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
