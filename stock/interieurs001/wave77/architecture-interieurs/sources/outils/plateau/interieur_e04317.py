"""Original non-canonical reserved interior wave77; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e04317'
SCENE='E04317'
ROW={'origin': 'E04317', 'entrance_id': '104317', 'model': 'Cite7', 'sx': '1.135555550', 'sy': '1.033291340', 'sz': '1.113793089', 'shell_width': '18.895644351', 'shell_depth': '11.405241230', 'ground_storey_height': '3.710549201', 'upper_storey_height': '3.213536067', 'storeys': '3', 'door_width': '2.566355543', 'door_height': '2.833284854', 'door_local_x': '0.000000000', 'threshold_x': '2051.868038330', 'threshold_z': '2209.344706421', 'outward_x': '0.469625669', 'outward_z': '0.882865636'}
PROFILE=['Bureau des pesées des cadres sculptés', 'Bureau des pesées des cadres sculptés', 'occupants partagent formes et graphique', 'bureau_des_pesées_des_cadres_sculptés', 'formes', 'effets', 'graphique', '60564a', 'a69c88', '7b8264', 'e7dfc9', '484238', 'steppedbench:scale:moulding']
INDEX=24
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
