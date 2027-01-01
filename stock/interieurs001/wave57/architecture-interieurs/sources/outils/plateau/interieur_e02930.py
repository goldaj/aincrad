"""Original non-canonical reserved interior wave57; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e02930'
SCENE='E02930'
ROW={'origin': 'E02930', 'entrance_id': '102930', 'model': 'Cite11', 'sx': '0.829999981', 'sy': '1.007895708', 'sz': '1.104310322', 'shell_width': '13.811199683', 'shell_depth': '11.308137695', 'ground_storey_height': '3.619353488', 'upper_storey_height': '3.134555652', 'storeys': '3', 'door_width': '1.875799957', 'door_height': '2.763650032', 'door_local_x': '0.000000000', 'threshold_x': '2555.016416321', 'threshold_z': '1922.785546875', 'outward_x': '-0.609038335', 'outward_z': '-0.793140786'}
PROFILE=['Atelier des navettes à motif de rayures', 'Atelier des navettes à motif de rayures', 'occupants partagent formes et graphique', 'atelier_des_navettes_à_motif_de_rayures', 'formes', 'effets', 'graphique', '60564a', 'a69c88', '7b8264', 'e7dfc9', '484238', 'chestdesk:shuttle:tilemodel']
INDEX=19
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
