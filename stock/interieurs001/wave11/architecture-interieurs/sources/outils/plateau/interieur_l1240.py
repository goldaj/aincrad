"""Original non-canonical reserved interior wave11; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_logette_batch_v5 import construire as build,lancer
CLE='l1240'
SCENE='L1240'
ROW={'origin': 'L1240', 'entrance_id': '301240', 'model': 'Logette4', 'sx': '1.568003535', 'sy': '0.985899985', 'sz': '1.510750532', 'shell_width': '14.626336977', 'shell_depth': '9.523771355', 'ground_storey_height': '3.991909039', 'upper_storey_height': '3.264314850', 'storeys': '3', 'door_width': '2.894534526', 'door_height': '2.836434256', 'door_local_x': '0.000000000', 'threshold_x': '3023.155440365', 'threshold_z': '3636.439941500', 'outward_x': '1.000000000', 'outward_z': '0.000000020'}
PROFILE=['Foyer du rangement des bougies', 'Foyer du rangement des bougies', 'artisan des supports de table et rangement', 'candle_stock', 'bougies', 'réserve', 'formes', '445d3c', '579c5b', '775f8e', 'ade3ac', '75545c', 'vie']
INDEX=28
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX)
