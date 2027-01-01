"""Original non-canonical reserved interior wave32; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e01608'
SCENE='E01608'
ROW={'origin': 'E01608', 'entrance_id': '101608', 'model': 'Cite7', 'sx': '1.178333325', 'sy': '1.067813277', 'sz': '0.975862073', 'shell_width': '19.607466529', 'shell_depth': '9.992827623', 'ground_storey_height': '3.834517479', 'upper_storey_height': '3.320899292', 'storeys': '3', 'door_width': '2.663033315', 'door_height': '2.927944006', 'door_local_x': '0.000000000', 'threshold_x': '3869.149808960', 'threshold_z': '1672.022081909', 'outward_x': '0.594401802', 'outward_z': '-0.804168202'}
PROFILE=['Maison des bougeoirs et carnets', 'Maison des bougeoirs et carnets', 'occupants partagent lettres et volumes', 'maison_des_bougeoirs_et_carnets', 'lettres', 'effets', 'volumes', '60564a', 'a69c88', '7b8264', 'e7dfc9', '484238', 'counter:candlestand:ledgeropen']
INDEX=9
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
