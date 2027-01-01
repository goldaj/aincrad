"""Original non-canonical reserved interior wave68; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e03317'
SCENE='E03317'
ROW={'origin': 'E03317', 'entrance_id': '103317', 'model': 'Cite0', 'sx': '1.044999943', 'sy': '1.051220536', 'sz': '1.218965494', 'shell_width': '17.388799055', 'shell_depth': '12.482206660', 'ground_storey_height': '4.025123433', 'upper_storey_height': '3.269295868', 'storeys': '2', 'door_width': '2.361699872', 'door_height': '2.882446710', 'door_local_x': '0.000000000', 'threshold_x': '3483.678578033', 'threshold_z': '2009.218069458', 'outward_x': '0.212859862', 'outward_z': '0.977082739'}
PROFILE=['Maison des maquettes de ponts de charpentier', 'Maison des maquettes de ponts de charpentier', 'occupants partagent formes et carte', 'maison_des_maquettes_de_ponts_de_charpentier', 'formes', 'effets', 'carte', '60564a', 'a69c88', '7b8264', 'e7dfc9', '484238', 'desk:bridge:tilemodel']
INDEX=19
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
