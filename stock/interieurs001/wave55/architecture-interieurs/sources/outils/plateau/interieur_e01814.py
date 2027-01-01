"""Original non-canonical reserved interior wave55; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e01814'
SCENE='E01814'
ROW={'origin': 'E01814', 'entrance_id': '101814', 'model': 'Cite6', 'sx': '0.894444458', 'sy': '0.978993714', 'sz': '1.242241354', 'shell_width': '14.883555786', 'shell_depth': '12.720551462', 'ground_storey_height': '3.946323661', 'upper_storey_height': '3.044670450', 'storeys': '2', 'door_width': '2.021444476', 'door_height': '2.684400763', 'door_local_x': '0.000000000', 'threshold_x': '4296.714888153', 'threshold_z': '1707.642366943', 'outward_x': '0.337259557', 'outward_z': '-0.941411701'}
PROFILE=['Maison des conservateurs de fioles décoratives', 'Maison des conservateurs de fioles décoratives', 'occupants partagent formes et graphique', 'maison_des_conservateurs_de_fioles_décoratives', 'formes', 'effets', 'graphique', '6a5546', 'b29a7d', '8b705c', 'e4d7bf', '503c34', 'pairedplinth:bottle:pigmenttray']
INDEX=13
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
