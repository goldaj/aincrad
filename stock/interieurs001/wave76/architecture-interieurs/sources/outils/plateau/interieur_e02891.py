"""Original non-canonical reserved interior wave76; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e02891'
SCENE='E02891'
ROW={'origin': 'E02891', 'entrance_id': '102891', 'model': 'Cite3', 'sx': '1.290555589', 'sy': '1.102971077', 'sz': '0.962931060', 'shell_width': '21.474844997', 'shell_depth': '9.860414053', 'ground_storey_height': '3.960769137', 'upper_storey_height': '3.430240049', 'storeys': '3', 'door_width': '2.916655631', 'door_height': '3.024346693', 'door_local_x': '0.000000000', 'threshold_x': '3827.197462997', 'threshold_z': '1923.721212158', 'outward_x': '-0.235820596', 'outward_z': '0.971796608'}
PROFILE=['Cabinet des flacons pour boiseries de relief', 'Cabinet des flacons pour boiseries de relief', 'occupants partagent formes et graphique', 'cabinet_des_flacons_pour_boiseries_de_relief', 'formes', 'effets', 'graphique', '60564a', 'a69c88', '7b8264', 'e7dfc9', '484238', 'desk:bottle:moulding']
INDEX=19
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
