"""Original non-canonical interior, exact reserved inventory row wave5. QA native pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v5 import construire as build,lancer
CLE='e02751'
SCENE='E02751'
ROW={'origin': 'E02751', 'entrance_id': '102751', 'model': 'Cite7', 'sx': '1.042222225', 'sy': '1.010247231', 'sz': '0.841379340', 'shell_width': '17.342577818', 'shell_depth': '8.615724440', 'ground_storey_height': '3.627797805', 'upper_storey_height': '3.141868887', 'storeys': '3', 'door_width': '2.355422228', 'door_height': '2.770097906', 'door_local_x': '0.000000000', 'threshold_x': '2753.981919861', 'threshold_z': '1890.727793884', 'outward_x': '-0.630946662', 'outward_z': '-0.775826211'}
PROFILE=['Foyer de la collection des tasses', 'Collection de tasses', 'famille qui garde des tasses décorées', 'tasses_niches', 'tasses', 'rangement', 'pots', '735648', 'c1a581', '718787', 'e9dbc7', '956a5b', 'galerie']
INDEX=14
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,EXTENSION)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX)
