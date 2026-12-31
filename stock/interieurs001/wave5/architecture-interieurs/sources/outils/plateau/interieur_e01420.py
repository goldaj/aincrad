"""Original non-canonical interior, exact reserved inventory row wave5. QA native pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v5 import construire as build,lancer
CLE='e01420'
SCENE='E01420'
ROW={'origin': 'E01420', 'entrance_id': '101420', 'model': 'Cite9', 'sx': '0.746111093', 'sy': '0.927121103', 'sz': '1.059482764', 'shell_width': '12.415288592', 'shell_depth': '10.849103502', 'ground_storey_height': '3.464651561', 'upper_storey_height': '2.883346630', 'storeys': '3', 'door_width': '1.686211071', 'door_height': '2.542166064', 'door_local_x': '0.000000000', 'threshold_x': '4275.967241516', 'threshold_z': '1642.173640137', 'outward_x': '-0.348899201', 'outward_z': '0.937160257'}
PROFILE=["Maison des amis des histoires d'animaux", 'Histoires d’animaux', 'conteurs amateurs de récits inventés', 'contes_podium', 'masques', 'banquettes', 'volumes', '644142', 'b78f70', '825b7d', 'e7d4be', '67795c', 'theatre']
INDEX=4
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,EXTENSION)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX)
