"""Original non-canonical interior, exact reserved inventory row wave3. QA native pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v3 import construire as build,lancer
CLE='e02094'
SCENE='E02094'
ROW={'origin': 'E02094', 'entrance_id': '102094', 'model': 'Cite8', 'sx': '0.727222218', 'sy': '1.032496095', 'sz': '0.938793132', 'shell_width': '12.100977707', 'shell_depth': '9.613241676', 'ground_storey_height': '3.953427547', 'upper_storey_height': '3.211062855', 'storeys': '2', 'door_width': '1.643522213', 'door_height': '2.831104292', 'door_local_x': '0.000000000', 'threshold_x': '2940.794831409', 'threshold_z': '1767.385511475', 'outward_x': '-0.030189607', 'outward_z': '-0.999544190'}
PROFILE=['Maison des jeux des enfants de quartier', 'Jeux de quartier', 'familles et enfants avec figurines et jetons', 'jeu_enfant', 'pions', 'assises', 'formes', '70513c', 'c7a676', '98616a', 'e9dcc2', '687e63', 'salon']
INDEX=8
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,EXTENSION)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX)
