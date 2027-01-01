"""Original non-canonical reserved interior wave29; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e04875'
SCENE='E04875'
ROW={'origin': 'E04875', 'entrance_id': '104875', 'model': 'Cite10', 'sx': '0.850000022', 'sy': '1.024578333', 'sz': '1.160344796', 'shell_width': '14.144000358', 'shell_depth': '11.881930708', 'ground_storey_height': '4.130075260', 'upper_storey_height': '3.186438615', 'storeys': '2', 'door_width': '1.921000049', 'door_height': '2.809393789', 'door_local_x': '0.000000000', 'threshold_x': '4413.930395355', 'threshold_z': '2289.150244751', 'outward_x': '0.356901034', 'outward_z': '-0.934142201'}
PROFILE=['Maison des jeux de mesures', 'Maison des jeux de mesures', 'occupants partagent jetons et plans', 'maison_des_jeux_de_mesures', 'jetons', 'effets', 'plans', '60564a', 'a69c88', '7b8264', 'e7dfc9', '484238', 'lowcase:gameboard:measure']
INDEX=29
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
