"""Original non-canonical reserved interior wave53; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e03601'
SCENE='E03601'
ROW={'origin': 'E03601', 'entrance_id': '103601', 'model': 'Cite11', 'sx': '0.810000010', 'sy': '1.151052475', 'sz': '1.086206858', 'shell_width': '13.478400172', 'shell_depth': '11.122758225', 'ground_storey_height': '4.133429438', 'upper_storey_height': '3.579773197', 'storeys': '3', 'door_width': '1.830600023', 'door_height': '3.156185886', 'door_local_x': '0.000000000', 'threshold_x': '3886.758841705', 'threshold_z': '2061.492750244', 'outward_x': '0.255108263', 'outward_z': '-0.966912496'}
PROFILE=['Atelier des navettes à motif floral', 'Atelier des navettes à motif floral', 'occupants partagent formes et herbier', 'atelier_des_navettes_à_motif_floral', 'formes', 'effets', 'herbier', '60564a', 'a69c88', '7b8264', 'e7dfc9', '484238', 'framed:shuttle:herbariumopen']
INDEX=19
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
