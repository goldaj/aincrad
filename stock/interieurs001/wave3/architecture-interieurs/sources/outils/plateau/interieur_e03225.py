"""Original non-canonical interior, exact reserved inventory row wave3. QA native pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v3 import construire as build,lancer
CLE='e03225'
SCENE='E03225'
ROW={'origin': 'E03225', 'entrance_id': '103225', 'model': 'Rue2', 'sx': '0.869444437', 'sy': '1.008057237', 'sz': '1.022413796', 'shell_width': '14.467555440', 'shell_depth': '10.469517272', 'ground_storey_height': '3.852794759', 'upper_storey_height': '3.135058006', 'storeys': '2', 'door_width': '1.615427765', 'door_height': '2.690504765', 'door_local_x': '0.000000000', 'threshold_x': '4293.204993744', 'threshold_z': '1990.470985107', 'outward_x': '-0.341035904', 'outward_z': '0.940050271'}
PROFILE=['Draperie des couvertures de lecture', 'Couvertures de lecture', 'drapier de couvertures et textiles de salon', 'textiles_boucles', 'textile', 'banquettes', 'rouleaux', '6b5046', 'ae936f', '795582', 'e4d7c3', '648286', 'galerie']
INDEX=15
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,EXTENSION)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX)
