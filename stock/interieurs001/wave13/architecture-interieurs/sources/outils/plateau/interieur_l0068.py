"""Original non-canonical reserved interior wave13; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_logette_batch_v7 import construire as build,lancer
CLE='l0068'
SCENE='L0068'
ROW={'origin': 'L0068', 'entrance_id': '300068', 'model': 'Logette5', 'sx': '1.382608416', 'sy': '0.948099971', 'sz': '1.280324339', 'shell_width': '12.896971300', 'shell_depth': '8.071164632', 'ground_storey_height': '3.838856782', 'upper_storey_height': '3.139159003', 'storeys': '2', 'door_width': '2.552295135', 'door_height': '2.727683616', 'door_local_x': '4.157503506', 'threshold_x': '2185.224240681', 'threshold_z': '4649.107423876', 'outward_x': '0.080894512', 'outward_z': '0.996722668'}
PROFILE=['Foyer de la répétition des histoires', 'Foyer de la répétition des histoires', 'famille s’entraîne à conter une histoire', 'family_stories', 'manuscrit', 'effets', 'graphique', '3d6158', '5fa39e', '905e69', 'bce5e8', '757356', 'vie']
INDEX=8
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX)
