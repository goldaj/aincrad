"""Original non-canonical reserved interior wave62; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e02397'
SCENE='E02397'
ROW={'origin': 'E02397', 'entrance_id': '102397', 'model': 'Cite3', 'sx': '0.837777748', 'sy': '1.004802704', 'sz': '1.055172383', 'shell_width': '13.940621728', 'shell_depth': '10.804965205', 'ground_storey_height': '3.608246510', 'upper_storey_height': '3.124936409', 'storeys': '3', 'door_width': '1.893377711', 'door_height': '2.755169014', 'door_local_x': '0.000000000', 'threshold_x': '3019.378961067', 'threshold_z': '1833.437663574', 'outward_x': '0.042398789', 'outward_z': '0.999100767'}
PROFILE=['Salle des maquettes de ponts de jardin de fête', 'Salle des maquettes de ponts de jardin de fête', 'occupants partagent carte et herbier', 'salle_des_maquettes_de_ponts_de_jardin_de_fête', 'carte', 'effets', 'herbier', '60564a', 'a69c88', '7b8264', 'e7dfc9', '484238', 'counter:bridge:planter']
INDEX=14
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
