"""Original non-canonical interior, exact reserved inventory row wave3. QA native pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v3 import construire as build,lancer
CLE='e00276'
SCENE='E00276'
ROW={'origin': 'E00276', 'entrance_id': '100276', 'model': 'Cite1', 'sx': '0.911111102', 'sy': '1.016731143', 'sz': '0.906034483', 'shell_width': '15.160888737', 'shell_depth': '9.277793104', 'ground_storey_height': '3.799524281', 'upper_storey_height': '3.162033855', 'storeys': '3', 'door_width': '2.059111091', 'door_height': '2.787876794', 'door_local_x': '0.000000000', 'threshold_x': '2110.551692810', 'threshold_z': '1324.016345520', 'outward_x': '-0.525620142', 'outward_z': '0.850719382'}
PROFILE=['Maison des jeux de labyrinthes en relief', 'Labyrinthes en relief', 'amis qui composent des puzzles topographiques', 'labyrinthe_relief', 'formes', 'bancs', 'pions', '5a493a', 'bc9867', '576b5c', 'e6d3b6', '806858', 'salon']
INDEX=0
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,EXTENSION)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX)
