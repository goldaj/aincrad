"""Original non-canonical reserved interior wave73; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e04834'
SCENE='E04834'
ROW={'origin': 'E04834', 'entrance_id': '104834', 'model': 'Cite3', 'sx': '0.790555542', 'sy': '1.140643477', 'sz': '1.168965531', 'shell_width': '13.154844212', 'shell_depth': '11.970207042', 'ground_storey_height': '4.096050727', 'upper_storey_height': '3.547401215', 'storeys': '3', 'door_width': '1.786655524', 'door_height': '3.127644415', 'door_local_x': '0.000000000', 'threshold_x': '2187.973591309', 'threshold_z': '2294.295549316', 'outward_x': '-0.550772122', 'outward_z': '0.834655659'}
PROFILE=['Salle des passerelles et des maquettes de toits', 'Salle des passerelles et des maquettes de toits', 'occupants partagent carte et formes', 'salle_des_passerelles_et_des_maquettes_de_toits', 'carte', 'effets', 'formes', '60564a', 'a69c88', '7b8264', 'e7dfc9', '484238', 'shelf:bridge:tilemodel']
INDEX=29
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
