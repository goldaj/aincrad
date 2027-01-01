"""Original non-canonical reserved interior wave37; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e04352'
SCENE='E04352'
ROW={'origin': 'E04352', 'entrance_id': '104352', 'model': 'Cite5', 'sx': '1.233888899', 'sy': '1.040098906', 'sz': '1.200862079', 'shell_width': '20.531911273', 'shell_depth': '12.296827688', 'ground_storey_height': '3.886849610', 'upper_storey_height': '3.234707596', 'storeys': '3', 'door_width': '2.788588911', 'door_height': '2.851951199', 'door_local_x': '0.000000000', 'threshold_x': '2005.613131104', 'threshold_z': '2204.640103760', 'outward_x': '-0.341035905', 'outward_z': '-0.940050271'}
PROFILE=['Maison des études des arcs', 'Maison des études des arcs', 'occupants partagent maquette et plans', 'maison_des_études_des_arcs', 'maquette', 'effets', 'plans', '60564a', 'a69c88', '7b8264', 'e7dfc9', '484238', 'pairedplinth:modelarch:scale']
INDEX=24
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
