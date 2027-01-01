"""Original non-canonical reserved interior wave41; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e02764'
SCENE='E02764'
ROW={'origin': 'E02764', 'entrance_id': '102764', 'model': 'Cite11', 'sx': '1.193888921', 'sy': '1.148568273', 'sz': '1.203448240', 'shell_width': '19.866311648', 'shell_depth': '12.323309977', 'ground_storey_height': '4.124508667', 'upper_storey_height': '3.572047328', 'storeys': '3', 'door_width': '2.698188962', 'door_height': '3.149374203', 'door_local_x': '0.000000000', 'threshold_x': '3504.827256622', 'threshold_z': '1901.561605225', 'outward_x': '0.233275643', 'outward_z': '0.972410651'}
PROFILE=['Atelier des marques de mesure', 'Atelier des marques de mesure', 'occupants partagent graphique et formes', 'atelier_des_marques_de_mesure', 'graphique', 'effets', 'formes', '61594d', 'aba28a', '72869a', 'e7dec9', '4b453d', 'bench:measure:slate']
INDEX=17
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
