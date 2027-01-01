"""Original non-canonical reserved interior wave62; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e03926'
SCENE='E03926'
ROW={'origin': 'E03926', 'entrance_id': '103926', 'model': 'Cite4', 'sx': '1.417777744', 'sy': '1.028050542', 'sz': '0.857758598', 'shell_width': '23.591821668', 'shell_depth': '8.783448048', 'ground_storey_height': '3.936405525', 'upper_storey_height': '3.197237185', 'storeys': '2', 'door_width': '3.204177703', 'door_height': '2.818914586', 'door_local_x': '0.000000000', 'threshold_x': '3522.714584656', 'threshold_z': '2133.362213135', 'outward_x': '0.636347545', 'outward_z': '-0.771402490'}
PROFILE=['Foyer des herboristes des cours de fête', 'Foyer des herboristes des cours de fête', 'occupants partagent herbier et lettres', 'foyer_des_herboristes_des_cours_de_fête', 'herbier', 'effets', 'lettres', '60564a', 'a69c88', '7b8264', 'e7dfc9', '484238', 'bench:herbbox:bookrest']
INDEX=24
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
