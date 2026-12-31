"""Original non-canonical interior, generated from exact reserved inventory row. QA native pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch import construire as build,lancer
CLE='e01534'
SCENE='E01534'
ROW={'origin': 'E01534', 'entrance_id': '101534', 'model': 'Cite4', 'sx': '1.214999967', 'sy': '0.989893615', 'sz': '1.105172391', 'shell_width': '20.217599453', 'shell_depth': '11.316965282', 'ground_storey_height': '3.790302653', 'upper_storey_height': '3.078569143', 'storeys': '2', 'door_width': '2.745899926', 'door_height': '2.714288293', 'door_local_x': '0.000000000', 'threshold_x': '2426.635095997', 'threshold_z': '1666.010241089', 'outward_x': '0.053904535', 'outward_z': '0.998546094'}
PROFILE=['Salle des cordées de voyage', 'Cordées', 'compagnons de randonnée et des sentiers', 'racks', 'cordes', 'coffres', 'rouleaux', '6b523d', 'ad8658', '3d6557', 'd1cbaa', '735448', 'galerie']
INDEX=6
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX)
