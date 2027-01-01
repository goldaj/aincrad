"""Original non-canonical reserved interior wave74; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e04169'
SCENE='E04169'
ROW={'origin': 'E04169', 'entrance_id': '104169', 'model': 'Cite11', 'sx': '0.702222217', 'sy': '0.981073737', 'sz': '0.890517270', 'shell_width': '11.684977689', 'shell_depth': '9.118896841', 'ground_storey_height': '3.523035790', 'upper_storey_height': '3.051139323', 'storeys': '3', 'door_width': '1.587022210', 'door_height': '2.690104187', 'door_local_x': '0.000000000', 'threshold_x': '1632.842568054', 'threshold_z': '2183.361724548', 'outward_x': '0.366825995', 'outward_z': '0.930289573'}
PROFILE=['Bureau des pesées des peignes de bois', 'Bureau des pesées des peignes de bois', 'occupants partagent formes et graphique', 'bureau_des_pesées_des_peignes_de_bois', 'formes', 'effets', 'graphique', '60564a', 'a69c88', '7b8264', 'e7dfc9', '484238', 'pairedplinth:scale:comb']
INDEX=24
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
