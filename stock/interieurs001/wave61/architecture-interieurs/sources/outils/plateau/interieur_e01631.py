"""Original non-canonical reserved interior wave61; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e01631'
SCENE='E01631'
ROW={'origin': 'E01631', 'entrance_id': '101631', 'model': 'Cite4', 'sx': '0.791666661', 'sy': '1.022521019', 'sz': '1.160344831', 'shell_width': '13.173333246', 'shell_depth': '11.881931071', 'ground_storey_height': '3.915232982', 'upper_storey_height': '3.180040369', 'storeys': '2', 'door_width': '1.789166655', 'door_height': '2.803752634', 'door_local_x': '0.000000000', 'threshold_x': '3089.018519592', 'threshold_z': '1685.205187378', 'outward_x': '-0.508590651', 'outward_z': '0.861008449'}
PROFILE=['Bureau des pesées des filés de lin', 'Bureau des pesées des filés de lin', 'occupants partagent formes et graphique', 'bureau_des_pesées_des_filés_de_lin', 'formes', 'effets', 'graphique', '60564a', 'a69c88', '7b8264', 'e7dfc9', '484238', 'lowcase:scale:loom']
INDEX=9
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
