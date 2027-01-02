"""Original non-canonical reserved interior wave76; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e02034'
SCENE='E02034'
ROW={'origin': 'E02034', 'entrance_id': '102034', 'model': 'Cite1', 'sx': '0.820000015', 'sy': '1.040434837', 'sz': '0.926724127', 'shell_width': '13.644800248', 'shell_depth': '9.489655061', 'ground_storey_height': '3.888104987', 'upper_storey_height': '3.235752344', 'storeys': '3', 'door_width': '1.853200034', 'door_height': '2.852872324', 'door_local_x': '0.000000000', 'threshold_x': '1689.862848816', 'threshold_z': '1757.993681030', 'outward_x': '-0.446197819', 'outward_z': '-0.894934359'}
PROFILE=['Salle des maquettes de ponts en pigments', 'Salle des maquettes de ponts en pigments', 'occupants partagent carte et graphique', 'salle_des_maquettes_de_ponts_en_pigments', 'carte', 'effets', 'graphique', '60564a', 'a69c88', '7b8264', 'e7dfc9', '484238', 'desk:bridge:pigmenttray']
INDEX=9
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
