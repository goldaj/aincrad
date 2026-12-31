"""Original non-canonical interior, exact reserved inventory row wave5. QA native pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v5 import construire as build,lancer
CLE='e01619'
SCENE='E01619'
ROW={'origin': 'E01619', 'entrance_id': '101619', 'model': 'Cite1', 'sx': '1.089444460', 'sy': '1.036785126', 'sz': '1.068103425', 'shell_width': '18.128355818', 'shell_depth': '10.937379069', 'ground_storey_height': '3.874466015', 'upper_storey_height': '3.224401741', 'storeys': '3', 'door_width': '2.462144480', 'door_height': '2.842864815', 'door_local_x': '0.000000000', 'threshold_x': '2672.187515259', 'threshold_z': '1683.096319580', 'outward_x': '0.262862826', 'outward_z': '0.964833216'}
PROFILE=["La maison des pommes d'ornement", 'Pommes d’ornement', 'voisins qui composent décors de fruits', 'fruits_spirale', 'fruits', 'desserte', 'pots', '755238', 'c5a36d', '8b9660', 'efdfbf', '9c6552', 'galerie']
INDEX=5
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,EXTENSION)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX)
