"""Original non-canonical interior, exact reserved inventory row wave4. QA native pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v4 import construire as build,lancer
CLE='e03931'
SCENE='E03931'
ROW={'origin': 'E03931', 'entrance_id': '103931', 'model': 'Cite11', 'sx': '1.408333379', 'sy': '1.082682252', 'sz': '0.841379310', 'shell_width': '23.434667428', 'shell_depth': '8.615724134', 'ground_storey_height': '3.887911967', 'upper_storey_height': '3.367141804', 'storeys': '3', 'door_width': '3.182833437', 'door_height': '2.968714735', 'door_local_x': '0.000000000', 'threshold_x': '3439.761327286', 'threshold_z': '2142.266445618', 'outward_x': '-0.271272453', 'outward_z': '0.962502601'}
PROFILE=['Foyer des amateurs de miniature végétale', 'Miniatures végétales', 'voisins qui imaginent maquettes de jardins', 'jardin_niveaux', 'maquette', 'étagères', 'herbier', '675943', 'b9a176', '778957', 'e8dcc0', '8d665a', 'galerie']
INDEX=21
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,EXTENSION)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX)
