"""Original non-canonical interior, exact reserved inventory row wave3. QA native pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v3 import construire as build,lancer
CLE='e04226'
SCENE='E04226'
ROW={'origin': 'E04226', 'entrance_id': '104226', 'model': 'Cite11', 'sx': '0.852222211', 'sy': '1.021856785', 'sz': '1.060344796', 'shell_width': '14.180977587', 'shell_depth': '10.857930714', 'ground_storey_height': '3.669487714', 'upper_storey_height': '3.177974601', 'storeys': '3', 'door_width': '1.926022196', 'door_height': '2.801931304', 'door_local_x': '0.000000000', 'threshold_x': '791.677565308', 'threshold_z': '2192.104854431', 'outward_x': '-0.641449630', 'outward_z': '0.767165153'}
PROFILE=['Maison des panneaux de couleurs', 'Panneaux de couleurs', 'amateurs de palettes et motifs décoratifs', 'nuancier_arche', 'graphique', 'étagères', 'textile', '63534b', 'bca787', '8a6463', 'e3ddb9', '527680', 'galerie']
INDEX=23
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,EXTENSION)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX)
