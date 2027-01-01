"""Original non-canonical reserved interior wave41; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e01067'
SCENE='E01067'
ROW={'origin': 'E01067', 'entrance_id': '101067', 'model': 'Cite6', 'sx': '0.888333317', 'sy': '1.006393433', 'sz': '0.827586231', 'shell_width': '14.781866394', 'shell_depth': '8.474483003', 'ground_storey_height': '4.056771927', 'upper_storey_height': '3.129883575', 'storeys': '2', 'door_width': '2.007633296', 'door_height': '2.759530792', 'door_local_x': '0.000000000', 'threshold_x': '2139.215064697', 'threshold_z': '1545.664084167', 'outward_x': '-0.024781140', 'outward_z': '-0.999692900'}
PROFILE=['Salon des joueurs de cheminement', 'Salon des joueurs de cheminement', 'occupants partagent jetons et carte', 'salon_des_joueurs_de_cheminement', 'jetons', 'effets', 'carte', '64513f', 'a58c73', '6d8d85', 'e2d5be', '524537', 'chestdesk:gameboard:routeboard']
INDEX=5
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
