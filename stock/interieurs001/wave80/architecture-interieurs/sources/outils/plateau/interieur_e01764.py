"""Original non-canonical reserved interior wave80; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e01764'
SCENE='E01764'
ROW={'origin': 'E01764', 'entrance_id': '101764', 'model': 'Cite7', 'sx': '1.173888925', 'sy': '0.993795633', 'sz': '0.894827594', 'shell_width': '19.533511715', 'shell_depth': '9.163034562', 'ground_storey_height': '3.568720119', 'upper_storey_height': '3.090704420', 'storeys': '3', 'door_width': '2.652988971', 'door_height': '2.724987627', 'door_local_x': '0.000000000', 'threshold_x': '1922.334339905', 'threshold_z': '1707.512845154', 'outward_x': '0.494245321', 'outward_z': '0.869322473'}
PROFILE=['École des croquis de botanique sur ardoises', 'École des croquis de botanique sur ardoises', 'occupants partagent graphique et herbier', 'école_des_croquis_de_botanique_sur_ardoises', 'graphique', 'effets', 'herbier', '69584d', 'ac9a84', 'a17155', 'ddd2bf', '4c403b', 'shelf:slate:rake']
INDEX=11
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
