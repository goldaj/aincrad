"""Original non-canonical reserved interior wave38; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e02669'
SCENE='E02669'
ROW={'origin': 'E02669', 'entrance_id': '102669', 'model': 'Cite3', 'sx': '1.096666663', 'sy': '1.160092235', 'sz': '0.866379316', 'shell_width': '18.248533276', 'shell_depth': '8.871724194', 'ground_storey_height': '4.165891214', 'upper_storey_height': '3.607886850', 'storeys': '3', 'door_width': '2.478466659', 'door_height': '3.180972907', 'door_local_x': '0.000000000', 'threshold_x': '3089.814540100', 'threshold_z': '1882.312164612', 'outward_x': '-0.627963070', 'outward_z': '0.778243138'}
PROFILE=['Maison des recettes de fête', 'Maison des recettes de fête', 'occupants partagent tasses et graphique', 'maison_des_recettes_de_fête', 'tasses', 'effets', 'graphique', '6a5546', 'b29a7d', '8b705c', 'e4d7bf', '503c34', 'shelf:breadboard:tilemodel']
INDEX=13
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
