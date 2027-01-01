"""Original non-canonical reserved interior wave68; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e04495'
SCENE='E04495'
ROW={'origin': 'E04495', 'entrance_id': '104495', 'model': 'Cite1', 'sx': '1.377222239', 'sy': '1.003336787', 'sz': '1.080172436', 'shell_width': '22.916978051', 'shell_depth': '11.060965746', 'ground_storey_height': '3.749469574', 'upper_storey_height': '3.120377408', 'storeys': '3', 'door_width': '3.112522259', 'door_height': '2.751149471', 'door_local_x': '0.000000000', 'threshold_x': '3427.755737915', 'threshold_z': '2238.192269287', 'outward_x': '-0.595664235', 'outward_z': '0.803233539'}
PROFILE=['Foyer des repas comptés pour ouvriers', 'Foyer des repas comptés pour ouvriers', 'occupants partagent effets et lettres', 'foyer_des_repas_comptés_pour_ouvriers', 'effets', 'effets', 'lettres', '60564a', 'a69c88', '7b8264', 'e7dfc9', '484238', 'pairedplinth:breadboard:measure']
INDEX=24
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
