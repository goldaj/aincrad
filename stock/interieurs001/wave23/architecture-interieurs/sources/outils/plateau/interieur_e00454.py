"""Original non-canonical reserved interior wave23; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e00454'
SCENE='E00454'
ROW={'origin': 'E00454', 'entrance_id': '100454', 'model': 'Cite5', 'sx': '1.060555537', 'sy': '1.110673666', 'sz': '0.968103444', 'shell_width': '17.647644133', 'shell_depth': '9.913379266', 'ground_storey_height': '4.150587490', 'upper_storey_height': '3.454195101', 'storeys': '3', 'door_width': '2.396855513', 'door_height': '3.045467192', 'door_local_x': '0.000000000', 'threshold_x': '2657.063977051', 'threshold_z': '1383.739001465', 'outward_x': '0.432557902', 'outward_z': '0.901606156'}
PROFILE=['Cercle des jardiniers du matin', 'Cercle des jardiniers du matin', 'voisins classent feuilles et plans de petits jardins', 'jardiniers_matin', 'herbier', 'effets', 'pots', '63503c', 'a48764', '87697e', 'e5dcc9', '504033', 'framed:herbariumopen:routeboard']
INDEX=3
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
