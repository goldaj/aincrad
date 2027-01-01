"""Original non-canonical reserved interior wave37; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e01853'
SCENE='E01853'
ROW={'origin': 'E01853', 'entrance_id': '101853', 'model': 'Cite11', 'sx': '1.441111104', 'sy': '1.108384371', 'sz': '1.243965523', 'shell_width': '23.980088773', 'shell_depth': '12.738206960', 'ground_storey_height': '3.980208276', 'upper_storey_height': '3.447075393', 'storeys': '3', 'door_width': '3.256911095', 'door_height': '3.039189945', 'door_local_x': '0.000000000', 'threshold_x': '1733.182340698', 'threshold_z': '1727.283077393', 'outward_x': '0.529475176', 'outward_z': '0.848325432'}
PROFILE=['Atelier des courriers de service', 'Atelier des courriers de service', 'occupants partagent lettres et volumes', 'atelier_des_courriers_de_service', 'lettres', 'effets', 'volumes', '60564a', 'a69c88', '7b8264', 'e7dfc9', '484238', 'framed:writingcase:quillstand']
INDEX=9
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
