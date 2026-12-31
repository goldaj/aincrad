"""Original non-canonical interior, exact reserved inventory row wave5. QA native pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v5 import construire as build,lancer
CLE='e02496'
SCENE='E02496'
ROW={'origin': 'E02496', 'entrance_id': '102496', 'model': 'Cite2', 'sx': '1.350000034', 'sy': '1.036815763', 'sz': '1.213793139', 'shell_width': '22.464000574', 'shell_depth': '12.429241746', 'ground_storey_height': '4.179404339', 'upper_storey_height': '3.224497021', 'storeys': '2', 'door_width': '3.051000078', 'door_height': '2.842948821', 'door_local_x': '0.000000000', 'threshold_x': '2276.304717407', 'threshold_z': '1841.110750122', 'outward_x': '0.552664451', 'outward_z': '-0.833403866'}
PROFILE=['Atelier des panneaux de textile', 'Panneaux en textile', 'groupe de voisins exposant des motifs', 'textile_triptyque', 'textile', 'réserve', 'rouleaux', '6a4b4c', 'b38f78', '765782', 'ead9c5', '64817d', 'galerie']
INDEX=11
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,EXTENSION)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX)
