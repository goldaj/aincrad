"""Original non-canonical interior, exact reserved inventory row wave5. QA native pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v5 import construire as build,lancer
CLE='e01881'
SCENE='E01881'
ROW={'origin': 'E01881', 'entrance_id': '101881', 'model': 'Cite3', 'sx': '1.336666630', 'sy': '0.989354789', 'sz': '0.870689657', 'shell_width': '22.242132719', 'shell_depth': '8.915862084', 'ground_storey_height': '3.552773048', 'upper_storey_height': '3.076893395', 'storeys': '3', 'door_width': '3.020866583', 'door_height': '2.712810832', 'door_local_x': '0.000000000', 'threshold_x': '2227.154051971', 'threshold_z': '1730.926399536', 'outward_x': '-0.568848968', 'outward_z': '0.822442005'}
PROFILE=['Maison des galets décorés', 'Galets décorés', 'amateurs de petits galets peints', 'galets_plateaux', 'pierres', 'étagères', 'formes', '5b594b', 'bdab87', '68878a', 'e7dece', '9c7160', 'galerie']
INDEX=8
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,EXTENSION)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX)
