"""Original non-canonical interior, exact reserved inventory row wave8. QA native pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_logette_batch_v2 import construire as build,lancer
CLE='l0375'
SCENE='L0375'
ROW={'origin': 'L0375', 'entrance_id': '300375', 'model': 'Logette5', 'sx': '1.248657042', 'sy': '1.040500045', 'sz': '1.246049588', 'shell_width': '11.647472890', 'shell_depth': '7.855096602', 'ground_storey_height': '4.212984681', 'upper_storey_height': '3.445095648', 'storeys': '2', 'door_width': '2.305020900', 'door_height': '2.993518629', 'door_local_x': '3.754711726', 'threshold_x': '2386.893536431', 'threshold_z': '4215.237376652', 'outward_x': '-0.923879433', 'outward_z': '-0.382683672'}
PROFILE=['Logette des petite lanternes en bois', 'Lanternes en bois', 'artisan de lanternes décoratives', 'lanternes_bois', 'lanternes', 'réserve', 'boites', '613c51', 'b86c91', '667952', 'e3b6c6', '576375', 'atelier']
INDEX=21
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX)
