"""Original non-canonical reserved interior wave41; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e03113'
SCENE='E03113'
ROW={'origin': 'E03113', 'entrance_id': '103113', 'model': 'Cite8', 'sx': '0.904444419', 'sy': '1.066553712', 'sz': '0.860344834', 'shell_width': '15.049955130', 'shell_depth': '8.809931104', 'ground_storey_height': '4.083834163', 'upper_storey_height': '3.316982044', 'storeys': '2', 'door_width': '2.044044387', 'door_height': '2.924490278', 'door_local_x': '0.000000000', 'threshold_x': '3755.955214691', 'threshold_z': '1959.409126282', 'outward_x': '0.300872258', 'outward_z': '-0.953664451'}
PROFILE=['Atelier des peignes de voyage', 'Atelier des peignes de voyage', 'occupants partagent formes et graphique', 'atelier_des_peignes_de_voyage', 'formes', 'effets', 'graphique', '60564a', 'a69c88', '7b8264', 'e7dfc9', '484238', 'lowcase:comb:beadtray']
INDEX=19
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
