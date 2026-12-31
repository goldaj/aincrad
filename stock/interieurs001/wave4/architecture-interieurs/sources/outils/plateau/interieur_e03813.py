"""Original non-canonical interior, exact reserved inventory row wave4. QA native pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v4 import construire as build,lancer
CLE='e03813'
SCENE='E03813'
ROW={'origin': 'E03813', 'entrance_id': '103813', 'model': 'Rue3', 'sx': '0.888333302', 'sy': '0.982569575', 'sz': '1.075862113', 'shell_width': '14.781866142', 'shell_depth': '11.016828037', 'ground_storey_height': '3.787805713', 'upper_storey_height': '3.055791379', 'storeys': '3', 'door_width': '1.650523275', 'door_height': '2.622478197', 'door_local_x': '0.000000000', 'threshold_x': '4112.365933990', 'threshold_z': '2119.448287964', 'outward_x': '-0.314820864', 'outward_z': '0.949151107'}
PROFILE=['Poterie des vases à fleurs de table', 'Vases de table', 'potier de petits vases décoratifs', 'vases_ceinture', 'pots', 'réserve', 'herbier', '6e584b', 'c0a682', '708b78', 'e8d8c6', '8e6354', 'galerie']
INDEX=18
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,EXTENSION)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX)
