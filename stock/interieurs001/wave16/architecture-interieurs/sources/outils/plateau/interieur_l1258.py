"""Original non-canonical reserved interior wave16; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_logette_batch_v10_1 import construire as build,lancer
CLE='l1258'
SCENE='L1258'
ROW={'origin': 'L1258', 'entrance_id': '301258', 'model': 'Logette5', 'sx': '1.548890352', 'sy': '1.026100039', 'sz': '1.516698241', 'shell_width': '14.448049206', 'shell_depth': '9.561265713', 'ground_storey_height': '4.154679060', 'upper_storey_height': '3.397417231', 'storeys': '2', 'door_width': '2.859251590', 'door_height': '2.952089814', 'door_local_x': '4.657513289', 'threshold_x': '2762.483040541', 'threshold_z': '4006.377485555', 'outward_x': '-1.000000000', 'outward_z': '0.000000327'}
PROFILE=['Logette des semences rangées', 'Logette des semences rangées', 'habitant prépare semences de balcon', 'balcony_seeds2', 'herbier', 'effets', 'pots', '6a5546', 'ac9674', '6d795e', 'ded9ca', '554437', 'chestdesk:seedbox:gardenlabel']
INDEX=21
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
