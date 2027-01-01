"""Original non-canonical reserved interior wave34; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e00949'
SCENE='E00949'
ROW={'origin': 'E00949', 'entrance_id': '100949', 'model': 'Cite3', 'sx': '1.082777746', 'sy': '0.922342479', 'sz': '0.843965516', 'shell_width': '18.017421692', 'shell_depth': '8.642206887', 'ground_storey_height': '3.312131843', 'upper_storey_height': '2.868485110', 'storeys': '3', 'door_width': '2.447077706', 'door_height': '2.529063078', 'door_local_x': '0.000000000', 'threshold_x': '3865.775644836', 'threshold_z': '1517.694515991', 'outward_x': '0.540534025', 'outward_z': '-0.841322155'}
PROFILE=['Atelier des outils de soin du bois', 'Atelier des outils de soin du bois', 'occupants partagent formes et plans', 'atelier_des_outils_de_soin_du_bois', 'formes', 'effets', 'plans', '60564a', 'a69c88', '7b8264', 'e7dfc9', '484238', 'shelf:duster:measure']
INDEX=4
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
