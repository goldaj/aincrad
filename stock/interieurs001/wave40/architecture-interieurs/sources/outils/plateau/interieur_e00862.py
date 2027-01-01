"""Original non-canonical reserved interior wave40; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e00862'
SCENE='E00862'
ROW={'origin': 'E00862', 'entrance_id': '100862', 'model': 'Cite7', 'sx': '0.718888886', 'sy': '1.126798391', 'sz': '0.863793107', 'shell_width': '11.962311055', 'shell_depth': '8.845241420', 'ground_storey_height': '4.046333023', 'upper_storey_height': '3.504342997', 'storeys': '3', 'door_width': '1.624688881', 'door_height': '3.089681189', 'door_local_x': '0.000000000', 'threshold_x': '1600.058650208', 'threshold_z': '1502.042396545', 'outward_x': '0.510692972', 'outward_z': '0.859763158'}
PROFILE=['Cercle des botanistes de passage', 'Cercle des botanistes de passage', 'occupants partagent herbier et lettres', 'cercle_des_botanistes_de_passage', 'herbier', 'effets', 'lettres', '60564a', 'a69c88', '7b8264', 'e7dfc9', '484238', 'chestdesk:herbariumopen:writingcase']
INDEX=4
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
