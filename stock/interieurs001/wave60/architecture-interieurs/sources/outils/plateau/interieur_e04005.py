"""Original non-canonical reserved interior wave60; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e04005'
SCENE='E04005'
ROW={'origin': 'E04005', 'entrance_id': '104005', 'model': 'Cite7', 'sx': '0.744444425', 'sy': '0.966888011', 'sz': '0.954310345', 'shell_width': '12.387555236', 'shell_depth': '9.772137933', 'ground_storey_height': '3.472094846', 'upper_storey_height': '3.007021713', 'storeys': '3', 'door_width': '1.682444401', 'door_height': '2.651206925', 'door_local_x': '0.000000000', 'threshold_x': '1536.812431793', 'threshold_z': '2146.238724365', 'outward_x': '0.379133176', 'outward_z': '-0.925342118'}
PROFILE=['Atelier des supports de notices de halte', 'Atelier des supports de notices de halte', 'occupants partagent lettres et formes', 'atelier_des_supports_de_notices_de_halte', 'lettres', 'effets', 'formes', '61594d', 'aba28a', '72869a', 'e7dec9', '4b453d', 'chestdesk:rack:breadboard']
INDEX=22
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
