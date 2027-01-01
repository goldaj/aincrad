"""Original non-canonical reserved interior wave59; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e02309'
SCENE='E02309'
ROW={'origin': 'E02309', 'entrance_id': '102309', 'model': 'Cite4', 'sx': '1.187777788', 'sy': '0.992305815', 'sz': '1.030172400', 'shell_width': '19.764622389', 'shell_depth': '10.548965376', 'ground_storey_height': '3.799538966', 'upper_storey_height': '3.086071085', 'storeys': '2', 'door_width': '2.684377800', 'door_height': '2.720902545', 'door_local_x': '0.000000000', 'threshold_x': '2579.005765076', 'threshold_z': '1807.258813782', 'outward_x': '-0.626467772', 'outward_z': '-0.779447324'}
PROFILE=['Salle des maquettes de ponts de lecture', 'Salle des maquettes de ponts de lecture', 'occupants partagent carte et lettres', 'salle_des_maquettes_de_ponts_de_lecture', 'carte', 'effets', 'lettres', '60564a', 'a69c88', '7b8264', 'e7dfc9', '484238', 'chestdesk:bridge:bookrest']
INDEX=14
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
