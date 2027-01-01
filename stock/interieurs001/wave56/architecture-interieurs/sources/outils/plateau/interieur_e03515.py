"""Original non-canonical reserved interior wave56; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e03515'
SCENE='E03515'
ROW={'origin': 'E03515', 'entrance_id': '103515', 'model': 'Cite0', 'sx': '1.127777763', 'sy': '0.954757869', 'sz': '1.066379302', 'shell_width': '18.766221973', 'shell_depth': '10.919724052', 'ground_storey_height': '3.655767881', 'upper_storey_height': '2.969296973', 'storeys': '2', 'door_width': '2.548777744', 'door_height': '2.617946077', 'door_local_x': '0.000000000', 'threshold_x': '1515.815922241', 'threshold_z': '2051.067049255', 'outward_x': '-0.348735641', 'outward_z': '0.937221133'}
PROFILE=['Atelier des mesures de niches de rangement', 'Atelier des mesures de niches de rangement', 'occupants partagent formes et graphique', 'atelier_des_mesures_de_niches_de_rangement', 'formes', 'effets', 'graphique', '61594d', 'aba28a', '72869a', 'e7dec9', '4b453d', 'bench:measure:tilemodel']
INDEX=17
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
