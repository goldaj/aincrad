"""Original non-canonical reserved interior wave56; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e03812'
SCENE='E03812'
ROW={'origin': 'E03812', 'entrance_id': '103812', 'model': 'Cite9', 'sx': '1.411666644', 'sy': '1.063046336', 'sz': '1.145689697', 'shell_width': '23.490132964', 'shell_depth': '11.731862493', 'ground_storey_height': '3.972604158', 'upper_storey_height': '3.306074106', 'storeys': '3', 'door_width': '3.190366617', 'door_height': '2.914873054', 'door_local_x': '0.000000000', 'threshold_x': '3797.870508881', 'threshold_z': '2108.503782349', 'outward_x': '0.310344614', 'outward_z': '-0.950624122'}
PROFILE=['Atelier des navettes à motif de losange', 'Atelier des navettes à motif de losange', 'occupants partagent formes et graphique', 'atelier_des_navettes_à_motif_de_losange', 'formes', 'effets', 'graphique', '60564a', 'a69c88', '7b8264', 'e7dfc9', '484238', 'shelf:shuttle:tilemodel']
INDEX=19
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
