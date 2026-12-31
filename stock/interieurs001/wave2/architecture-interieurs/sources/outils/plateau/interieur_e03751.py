"""Original non-canonical interior, exact reserved inventory row wave2. QA native pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v2 import construire as build,lancer
CLE='e03751'
SCENE='E03751'
ROW={'origin': 'E03751', 'entrance_id': '103751', 'model': 'Rue6', 'sx': '1.274444439', 'sy': '1.040759802', 'sz': '0.873275837', 'shell_width': '21.206755467', 'shell_depth': '8.942344573', 'ground_storey_height': '3.895563938', 'upper_storey_height': '3.236762984', 'storeys': '3', 'door_width': '2.748976655', 'door_height': '2.777787911', 'door_local_x': '0.000000000', 'threshold_x': '2281.014471893', 'threshold_z': '2106.309836121', 'outward_x': '-0.240566883', 'outward_z': '0.970632564'}
PROFILE=['Cabinet de ferrures patinées', 'Ferrures patinées', 'artisan de ferrures en cuivre décoratives', 'ferrures_panneau', 'cles', 'étagères', 'cachets', '504c43', 'ad966a', '597582', 'dddbbc', '756453', 'galerie']
INDEX=20
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,EXTENSION)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX)
