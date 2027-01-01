"""Original non-canonical reserved interior wave48; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e02864'
SCENE='E02864'
ROW={'origin': 'E02864', 'entrance_id': '102864', 'model': 'Cite2', 'sx': '0.858888897', 'sy': '0.989882529', 'sz': '0.976724162', 'shell_width': '14.291911238', 'shell_depth': '10.001655419', 'ground_storey_height': '3.990216474', 'upper_storey_height': '3.078534665', 'storeys': '2', 'door_width': '1.941088906', 'door_height': '2.714257894', 'door_local_x': '0.000000000', 'threshold_x': '3191.914600525', 'threshold_z': '1917.964432678', 'outward_x': '-0.688987317', 'outward_z': '0.724773397'}
PROFILE=['Maison des porteurs de cartes', 'Maison des porteurs de cartes', 'occupants partagent carte et lettres', 'maison_des_porteurs_de_cartes', 'carte', 'effets', 'lettres', '6a5546', 'b29a7d', '8b705c', 'e4d7bf', '503c34', 'counter:bridge:bookrest']
INDEX=18
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
