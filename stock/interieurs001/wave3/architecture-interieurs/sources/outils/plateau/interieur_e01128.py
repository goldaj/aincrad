"""Original non-canonical interior, exact reserved inventory row wave3. QA native pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v3 import construire as build,lancer
CLE='e01128'
SCENE='E01128'
ROW={'origin': 'E01128', 'entrance_id': '101128', 'model': 'Cite7', 'sx': '1.042777763', 'sy': '1.094473004', 'sz': '1.121551726', 'shell_width': '17.351821981', 'shell_depth': '11.484689670', 'ground_storey_height': '3.930252559', 'upper_storey_height': '3.403811044', 'storeys': '3', 'door_width': '2.356677745', 'door_height': '3.001044978', 'door_local_x': '0.000000000', 'threshold_x': '2674.818932495', 'threshold_z': '1560.546701355', 'outward_x': '-0.465151095', 'outward_z': '-0.885231303'}
PROFILE=['Cercle des dessins de lumière', 'Dessins de lumière', 'amateurs de formes lumineuses décoratives', 'lumiere_arche', 'lanternes', 'banquettes', 'graphique', '655049', 'bd9271', '796384', 'e5d4c3', '64818a', 'galerie']
INDEX=3
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,EXTENSION)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX)
