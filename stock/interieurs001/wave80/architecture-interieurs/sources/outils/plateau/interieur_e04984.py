"""Original non-canonical reserved interior wave80; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e04984'
SCENE='E04984'
ROW={'origin': 'E04984', 'entrance_id': '104984', 'model': 'Cite1', 'sx': '1.263888894', 'sy': '1.020379663', 'sz': '1.177586208', 'shell_width': '21.031111195', 'shell_depth': '12.058482767', 'ground_storey_height': '3.813158799', 'upper_storey_height': '3.173380750', 'storeys': '3', 'door_width': '2.856388900', 'door_height': '2.797881035', 'door_local_x': '0.000000000', 'threshold_x': '2310.763714600', 'threshold_z': '2308.596159058', 'outward_x': '0.604321048', 'outward_z': '-0.796740906'}
PROFILE=['Maison des cartographes de petits ponts de table', 'Maison des cartographes de petits ponts de table', 'occupants partagent carte et lettres', 'maison_des_cartographes_de_petits_ponts_de_table', 'carte', 'effets', 'lettres', '60564a', 'a69c88', '7b8264', 'e7dfc9', '484238', 'chestdesk:bridge:ledgeropen']
INDEX=29
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
