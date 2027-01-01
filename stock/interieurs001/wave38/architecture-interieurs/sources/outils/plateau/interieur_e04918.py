"""Original non-canonical reserved interior wave38; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e04918'
SCENE='E04918'
ROW={'origin': 'E04918', 'entrance_id': '104918', 'model': 'Cite3', 'sx': '0.798888914', 'sy': '1.023917079', 'sz': '0.906896539', 'shell_width': '13.293511530', 'shell_depth': '9.286620559', 'ground_storey_height': '3.676886231', 'upper_storey_height': '3.184382116', 'storeys': '3', 'door_width': '1.805488946', 'door_height': '2.807580631', 'door_local_x': '0.000000000', 'threshold_x': '2991.801971436', 'threshold_z': '2306.863293762', 'outward_x': '-0.260167477', 'outward_z': '0.965563506'}
PROFILE=['Maison des herbiers de veillée', 'Maison des herbiers de veillée', 'occupants partagent herbier et volumes', 'maison_des_herbiers_de_veillée', 'herbier', 'effets', 'volumes', '60564a', 'a69c88', '7b8264', 'e7dfc9', '484238', 'desk:herbariumopen:bottle']
INDEX=29
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
