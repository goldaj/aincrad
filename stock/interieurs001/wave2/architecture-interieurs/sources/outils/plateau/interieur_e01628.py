"""Original non-canonical interior, exact reserved inventory row wave2. QA native pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v2 import construire as build,lancer
CLE='e01628'
SCENE='E01628'
ROW={'origin': 'E01628', 'entrance_id': '101628', 'model': 'Rue4', 'sx': '1.094999957', 'sy': '0.999804318', 'sz': '1.215517262', 'shell_width': '18.220799283', 'shell_depth': '12.446896758', 'ground_storey_height': '3.954226077', 'upper_storey_height': '3.109391429', 'storeys': '2', 'door_width': '2.034509920', 'door_height': '2.668477725', 'door_local_x': '0.000000000', 'threshold_x': '3549.403852081', 'threshold_z': '1673.576611328', 'outward_x': '-0.195432683', 'outward_z': '-0.980717118'}
PROFILE=['Librairie des albums de voyage', 'Albums de voyage', "libraire d'albums figuratifs", 'albums_bureau', 'volumes', 'bibliothèque', 'lettres', '544735', 'a88a65', '69567c', 'e1d3b3', '685049', 'galerie']
INDEX=4
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,EXTENSION)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX)
