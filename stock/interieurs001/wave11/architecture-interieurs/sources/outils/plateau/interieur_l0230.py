"""Original non-canonical reserved interior wave11; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_logette_batch_v5 import construire as build,lancer
CLE='l0230'
SCENE='L0230'
ROW={'origin': 'L0230', 'entrance_id': '300230', 'model': 'Logette2', 'sx': '1.274058471', 'sy': '1.032400012', 'sz': '1.303231760', 'shell_width': '11.884417422', 'shell_depth': '8.215573017', 'ground_storey_height': '4.180187649', 'upper_storey_height': '3.418276440', 'storeys': '3', 'door_width': '2.351911938', 'door_height': '2.970214835', 'door_local_x': '3.831093824', 'threshold_x': '2156.092032869', 'threshold_z': '3032.669976766', 'outward_x': '-0.328866447', 'outward_z': '0.944376440'}
PROFILE=['Logette des avis du jardinier', 'Logette des avis du jardinier', 'gardien des plantes du voisinage', 'garden_notices', 'herbier', 'réserve', 'lettres', '403654', '9564b2', '686b48', 'cbace3', '547560', 'vie']
INDEX=15
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX)
