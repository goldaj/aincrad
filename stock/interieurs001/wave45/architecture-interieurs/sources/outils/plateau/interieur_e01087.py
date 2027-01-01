"""Original non-canonical reserved interior wave45; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e01087'
SCENE='E01087'
ROW={'origin': 'E01087', 'entrance_id': '101087', 'model': 'Cite2', 'sx': '0.769999984', 'sy': '1.009405017', 'sz': '1.213793084', 'shell_width': '12.812799727', 'shell_depth': '12.429241179', 'ground_storey_height': '4.068911623', 'upper_storey_height': '3.139249603', 'storeys': '2', 'door_width': '1.740199963', 'door_height': '2.767788556', 'door_local_x': '0.000000000', 'threshold_x': '1947.194462280', 'threshold_z': '1549.801391602', 'outward_x': '0.509191654', 'outward_z': '-0.860653159'}
PROFILE=['Maison des instructeurs de voyage', 'Maison des instructeurs de voyage', 'occupants partagent carte et lettres', 'maison_des_instructeurs_de_voyage', 'carte', 'effets', 'lettres', '60564a', 'a69c88', '7b8264', 'e7dfc9', '484238', 'counter:bookrest:routeboard']
INDEX=4
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
