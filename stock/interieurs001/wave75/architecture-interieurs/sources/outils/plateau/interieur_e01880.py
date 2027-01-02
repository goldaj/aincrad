"""Original non-canonical reserved interior wave75; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e01880'
SCENE='E01880'
ROW={'origin': 'E01880', 'entrance_id': '101880', 'model': 'Cite7', 'sx': '1.441666701', 'sy': '1.096690655', 'sz': '0.864655196', 'shell_width': '23.989333907', 'shell_depth': '8.854069208', 'ground_storey_height': '3.938216141', 'upper_storey_height': '3.410707936', 'storeys': '3', 'door_width': '3.258166745', 'door_height': '3.007125775', 'door_local_x': '0.000000000', 'threshold_x': '3900.979161072', 'threshold_z': '1730.888840027', 'outward_x': '-0.456476862', 'outward_z': '0.889735283'}
PROFILE=['Salle des maquettes de ponts pour coffrets', 'Salle des maquettes de ponts pour coffrets', 'occupants partagent carte et formes', 'salle_des_maquettes_de_ponts_pour_coffrets', 'carte', 'effets', 'formes', '60564a', 'a69c88', '7b8264', 'e7dfc9', '484238', 'framed:bridge:seedbox']
INDEX=9
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
