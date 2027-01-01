"""Original non-canonical reserved interior wave25; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e02632'
SCENE='E02632'
ROW={'origin': 'E02632', 'entrance_id': '102632', 'model': 'Cite3', 'sx': '0.698888886', 'sy': '1.034914494', 'sz': '1.212931040', 'shell_width': '11.629511067', 'shell_depth': '12.420413847', 'ground_storey_height': '3.716377946', 'upper_storey_height': '3.218584075', 'storeys': '3', 'door_width': '1.579488883', 'door_height': '2.837735541', 'door_local_x': '0.000000000', 'threshold_x': '1349.158335876', 'threshold_z': '1877.395924988', 'outward_x': '-0.683018857', 'outward_z': '0.730400740'}
PROFILE=['Cercle des mémoires de promenade', 'Cercle des mémoires de promenade', 'occupants partagent carte et souvenirs', 'mémoires_de_promenade', 'carte', 'effets', 'souvenirs', '6a5546', 'b29a7d', '8b705c', 'e4d7bf', '503c34', 'shelf:routeboard:memorybox']
INDEX=13
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
