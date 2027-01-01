"""Original non-canonical reserved interior wave27; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e00674'
SCENE='E00674'
ROW={'origin': 'E00674', 'entrance_id': '100674', 'model': 'Cite3', 'sx': '0.706666637', 'sy': '1.150223017', 'sz': '1.121551774', 'shell_width': '11.758932848', 'shell_depth': '11.484690165', 'ground_storey_height': '4.130450853', 'upper_storey_height': '3.577193582', 'storeys': '3', 'door_width': '1.597066601', 'door_height': '3.153911512', 'door_local_x': '0.000000000', 'threshold_x': '3239.143460007', 'threshold_z': '1440.364336548', 'outward_x': '0.096366935', 'outward_z': '-0.995345877'}
PROFILE=['Atelier des petits jardiniers méticuleux', 'Atelier des petits jardiniers méticuleux', 'occupants partagent herbier et formes', 'petits_jardiniers_méticuleux', 'herbier', 'effets', 'formes', '61594d', 'aba28a', '72869a', 'e7dec9', '4b453d', 'framed:rake:seedbox']
INDEX=2
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
