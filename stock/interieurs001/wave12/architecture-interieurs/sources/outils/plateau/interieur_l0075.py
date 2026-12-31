"""Original non-canonical reserved interior wave12; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_logette_batch_v6 import construire as build,lancer
CLE='l0075'
SCENE='L0075'
ROW={'origin': 'L0075', 'entrance_id': '300075', 'model': 'Logette3', 'sx': '1.377180337', 'sy': '1.104500055', 'sz': '1.278650675', 'shell_width': '12.846338186', 'shell_depth': '8.060613858', 'ground_storey_height': '4.472120724', 'upper_storey_height': '3.656999683', 'storeys': '3', 'door_width': '2.542274903', 'door_height': '3.177646659', 'door_local_x': '0.000000000', 'threshold_x': '2648.849730901', 'threshold_z': '4210.163993151', 'outward_x': '0.535826487', 'outward_z': '-0.844328121'}
PROFILE=['Salon des enveloppes anciennes', 'Salon des enveloppes anciennes', 'collectionneur de correspondances', 'old_letters', 'lettres', 'réserve', 'volumes', '466641', '63ad6d', '734c6e', 'ade0b3', '75545b', 'vie']
INDEX=5
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX)
