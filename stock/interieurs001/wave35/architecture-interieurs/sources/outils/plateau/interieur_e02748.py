"""Original non-canonical reserved interior wave35; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e02748'
SCENE='E02748'
ROW={'origin': 'E02748', 'entrance_id': '102748', 'model': 'Cite6', 'sx': '1.326111174', 'sy': '1.014122009', 'sz': '1.078448270', 'shell_width': '22.066489940', 'shell_depth': '11.043310285', 'ground_storey_height': '4.087925819', 'upper_storey_height': '3.153919449', 'storeys': '2', 'door_width': '2.997011254', 'door_height': '2.780722549', 'door_local_x': '0.000000000', 'threshold_x': '1822.812105408', 'threshold_z': '1898.390860901', 'outward_x': '0.487554919', 'outward_z': '0.873092321'}
PROFILE=['Atelier des maquettes de ponts', 'Atelier des maquettes de ponts', 'occupants partagent maquette et carte', 'atelier_des_maquettes_de_ponts', 'maquette', 'effets', 'carte', '60564a', 'a69c88', '7b8264', 'e7dfc9', '484238', 'chestdesk:bridge:routeboard']
INDEX=14
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
