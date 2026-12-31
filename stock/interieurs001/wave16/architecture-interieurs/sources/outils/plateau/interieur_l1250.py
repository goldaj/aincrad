"""Original non-canonical reserved interior wave16; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_logette_batch_v10_1 import construire as build,lancer
CLE='l1250'
SCENE='L1250'
ROW={'origin': 'L1250', 'entrance_id': '301250', 'model': 'Logette4', 'sx': '1.537837744', 'sy': '1.048499942', 'sz': '1.532616377', 'shell_width': '14.344950474', 'shell_depth': '9.661613640', 'ground_storey_height': '4.245376264', 'upper_storey_height': '3.471583307', 'storeys': '3', 'door_width': '2.838848475', 'door_height': '3.016534333', 'door_local_x': '0.000000000', 'threshold_x': '2539.589115055', 'threshold_z': '3811.469972282', 'outward_x': '-1.000000000', 'outward_z': '0.000000327'}
PROFILE=['Foyer des petits échanges de jetons', 'Foyer des petits échanges de jetons', 'amis organisent jeux sans pari', 'counter_games', 'jetons', 'effets', 'pions', '594739', '9b826b', '8a815f', 'e9dfcf', '44372c', 'desk:beadtray:top']
INDEX=20
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
