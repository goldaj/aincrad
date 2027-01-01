"""Original non-canonical reserved interior wave42; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e04563'
SCENE='E04563'
ROW={'origin': 'E04563', 'entrance_id': '104563', 'model': 'Cite3', 'sx': '1.298888887', 'sy': '0.967670381', 'sz': '0.903448267', 'shell_width': '21.613511076', 'shell_depth': '9.251310256', 'ground_storey_height': '3.474904338', 'upper_storey_height': '3.009454885', 'storeys': '3', 'door_width': '2.935488884', 'door_height': '2.653352185', 'door_local_x': '0.000000000', 'threshold_x': '917.596696548', 'threshold_z': '2249.342656250', 'outward_x': '0.263031206', 'outward_z': '0.964787326'}
PROFILE=['Cercle des jardiniers dessinateurs', 'Cercle des jardiniers dessinateurs', 'occupants partagent herbier et graphique', 'cercle_des_jardiniers_dessinateurs', 'herbier', 'effets', 'graphique', '64513f', 'a58c73', '6d8d85', 'e2d5be', '524537', 'steppedbench:planter:tilemodel']
INDEX=25
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
