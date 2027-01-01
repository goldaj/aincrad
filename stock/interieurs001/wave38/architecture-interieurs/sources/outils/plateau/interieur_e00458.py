"""Original non-canonical reserved interior wave38; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e00458'
SCENE='E00458'
ROW={'origin': 'E00458', 'entrance_id': '100458', 'model': 'Cite0', 'sx': '1.288888891', 'sy': '1.046380520', 'sz': '0.934482775', 'shell_width': '21.447111141', 'shell_depth': '9.569103615', 'ground_storey_height': '4.006591011', 'upper_storey_height': '3.254243417', 'storeys': '2', 'door_width': '2.912888893', 'door_height': '2.869175385', 'door_local_x': '0.000000000', 'threshold_x': '2755.275233307', 'threshold_z': '1376.298735657', 'outward_x': '-0.433659090', 'outward_z': '-0.901077018'}
PROFILE=['Cercle des sonneurs de quartier', 'Cercle des sonneurs de quartier', 'occupants partagent formes et carte', 'cercle_des_sonneurs_de_quartier', 'formes', 'effets', 'carte', '6a5546', 'b29a7d', '8b705c', 'e4d7bf', '503c34', 'lowcase:bell:routeboard']
INDEX=3
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
