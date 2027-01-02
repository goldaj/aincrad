"""Original non-canonical reserved interior wave79; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e04718'
SCENE='E04718'
ROW={'origin': 'E04718', 'entrance_id': '104718', 'model': 'Cite7', 'sx': '1.289444457', 'sy': '1.071570396', 'sz': '1.240517241', 'shell_width': '21.456355765', 'shell_depth': '12.702896553', 'ground_storey_height': '3.848009294', 'upper_storey_height': '3.332583933', 'storeys': '3', 'door_width': '2.914144473', 'door_height': '2.938246027', 'door_local_x': '0.000000000', 'threshold_x': '1592.084199524', 'threshold_z': '2264.018705139', 'outward_x': '-0.641717380', 'outward_z': '-0.766941200'}
PROFILE=['Maison des cartographes de petits ponts', 'Maison des cartographes de petits ponts', 'occupants partagent carte et lettres', 'maison_des_cartographes_de_petits_ponts', 'carte', 'effets', 'lettres', '60564a', 'a69c88', '7b8264', 'e7dfc9', '484238', 'desk:bridge:ledgeropen']
INDEX=29
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
