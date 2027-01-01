"""Original non-canonical reserved interior wave17; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_logette_batch_v10_1 import construire as build,lancer
CLE='l0298'
SCENE='L0298'
ROW={'origin': 'L0298', 'entrance_id': '300298', 'model': 'Logette3', 'sx': '1.297003062', 'sy': '1.014799953', 'sz': '1.251707235', 'shell_width': '12.098444565', 'shell_depth': '7.890762410', 'ground_storey_height': '4.108925008', 'upper_storey_height': '3.360002643', 'storeys': '3', 'door_width': '2.394267653', 'door_height': '2.919579463', 'door_local_x': '0.000000000', 'threshold_x': '2245.248357031', 'threshold_z': '3083.898068081', 'outward_x': '-0.362600715', 'outward_z': '0.931944592'}
PROFILE=['Logette du rituel de collation', 'Logette du rituel de collation', 'amis partagent repas à leur retour', 'friends_meal', 'pain', 'effets', 'tasses', '6a5546', 'ac9674', '6f728a', 'ded9ca', '554437', 'chestdesk:breadboard:bottle']
INDEX=5
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
