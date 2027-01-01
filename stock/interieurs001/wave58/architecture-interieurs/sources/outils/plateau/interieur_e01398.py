"""Original non-canonical reserved interior wave58; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e01398'
SCENE='E01398'
ROW={'origin': 'E01398', 'entrance_id': '101398', 'model': 'Cite1', 'sx': '0.793888907', 'sy': '1.067799568', 'sz': '1.139655150', 'shell_width': '13.210311420', 'shell_depth': '11.670068739', 'ground_storey_height': '3.990366986', 'upper_storey_height': '3.320856657', 'storeys': '3', 'door_width': '1.794188931', 'door_height': '2.927906416', 'door_local_x': '0.000000000', 'threshold_x': '2909.472300720', 'threshold_z': '1625.602537842', 'outward_x': '-0.330349639', 'outward_z': '-0.943858631'}
PROFILE=['Bureau des pesées des tesselles peintes', 'Bureau des pesées des tesselles peintes', 'occupants partagent formes et graphique', 'bureau_des_pesées_des_tesselles_peintes', 'formes', 'effets', 'graphique', '60564a', 'a69c88', '7b8264', 'e7dfc9', '484238', 'lowcase:scale:tilemodel']
INDEX=9
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
