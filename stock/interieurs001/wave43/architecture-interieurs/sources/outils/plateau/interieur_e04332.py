"""Original non-canonical reserved interior wave43; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e04332'
SCENE='E04332'
ROW={'origin': 'E04332', 'entrance_id': '104332', 'model': 'Cite5', 'sx': '0.797222214', 'sy': '0.974061131', 'sz': '1.204310388', 'shell_width': '13.265777646', 'shell_depth': '12.332138368', 'ground_storey_height': '3.640066448', 'upper_storey_height': '3.029330119', 'storeys': '3', 'door_width': '1.801722204', 'door_height': '2.670875623', 'door_local_x': '0.000000000', 'threshold_x': '3839.252028503', 'threshold_z': '2213.291403809', 'outward_x': '-0.242937860', 'outward_z': '0.970041853'}
PROFILE=['Maison des soigneurs de mobilier', 'Maison des soigneurs de mobilier', 'occupants partagent formes et lettres', 'maison_des_soigneurs_de_mobilier', 'formes', 'effets', 'lettres', '69584d', 'ac9a84', 'a17155', 'ddd2bf', '4c403b', 'framed:duster:candlestand']
INDEX=26
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
