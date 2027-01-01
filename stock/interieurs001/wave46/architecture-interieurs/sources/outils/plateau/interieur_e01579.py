"""Original non-canonical reserved interior wave46; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e01579'
SCENE='E01579'
ROW={'origin': 'E01579', 'entrance_id': '101579', 'model': 'Cite3', 'sx': '1.259444448', 'sy': '1.035548449', 'sz': '1.227586256', 'shell_width': '20.957155606', 'shell_depth': '12.570483264', 'ground_storey_height': '3.718654479', 'upper_storey_height': '3.220555675', 'storeys': '3', 'door_width': '2.846344451', 'door_height': '2.839473846', 'door_local_x': '0.000000000', 'threshold_x': '4077.402476501', 'threshold_z': '1664.459904785', 'outward_x': '0.460199768', 'outward_z': '-0.887815394'}
PROFILE=['Atelier des toupies des enfants', 'Atelier des toupies des enfants', 'occupants partagent jetons et formes', 'atelier_des_toupies_des_enfants', 'jetons', 'effets', 'formes', '60564a', 'a69c88', '7b8264', 'e7dfc9', '484238', 'counter:top:memorybox']
INDEX=9
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
