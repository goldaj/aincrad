"""Original non-canonical reserved interior wave68; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e02391'
SCENE='E02391'
ROW={'origin': 'E02391', 'entrance_id': '102391', 'model': 'Cite4', 'sx': '1.218888896', 'sy': '1.057900667', 'sz': '1.138793107', 'shell_width': '20.282311237', 'shell_depth': '11.661241411', 'ground_storey_height': '4.050701655', 'upper_storey_height': '3.290071075', 'storeys': '2', 'door_width': '2.754688906', 'door_height': '2.900763629', 'door_local_x': '0.000000000', 'threshold_x': '1297.624283447', 'threshold_z': '1831.167669067', 'outward_x': '-0.614973554', 'outward_z': '0.788547734'}
PROFILE=["Bureau des collecteurs de sonnettes d'étage", "Bureau des collecteurs de sonnettes d'étage", 'occupants partagent lettres et carte', "bureau_des_collecteurs_de_sonnettes_d'étage", 'lettres', 'effets', 'carte', '6a5546', 'b29a7d', '8b705c', 'e4d7bf', '503c34', 'bench:bell:routeboard']
INDEX=13
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
