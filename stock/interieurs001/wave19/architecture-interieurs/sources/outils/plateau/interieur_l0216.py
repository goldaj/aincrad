"""Original non-canonical reserved interior wave19; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_logette_batch_v13 import construire as build,lancer
CLE='l0216'
SCENE='L0216'
ROW={'origin': 'L0216', 'entrance_id': '300216', 'model': 'Logette4', 'sx': '1.330999097', 'sy': '1.051200032', 'sz': '1.257490975', 'shell_width': '12.415559573', 'shell_depth': '7.927223107', 'ground_storey_height': '4.256308931', 'upper_storey_height': '3.480523307', 'storeys': '3', 'door_width': '2.457024332', 'door_height': '3.024302493', 'door_local_x': '0.000000000', 'threshold_x': '2464.970315123', 'threshold_z': '4640.055621418', 'outward_x': '-0.240566704', 'outward_z': '-0.970632609'}
PROFILE=['Logette des jeux des enfants', 'Logette des jeux des enfants', 'famille organise jouets de table', 'jeux_enfants', 'jetons', 'effets', 'pions', '574b41', '988776', '8b6656', 'e9dfcf', '463b33', 'pairedplinth:top:beadtray']
INDEX=5
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
