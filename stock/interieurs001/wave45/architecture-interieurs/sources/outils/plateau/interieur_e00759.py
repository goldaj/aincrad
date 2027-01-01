"""Original non-canonical reserved interior wave45; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e00759'
SCENE='E00759'
ROW={'origin': 'E00759', 'entrance_id': '100759', 'model': 'Cite8', 'sx': '0.786111086', 'sy': '1.035246849', 'sz': '0.831034493', 'shell_width': '13.080888470', 'shell_depth': '8.509793211', 'ground_storey_height': '3.963960185', 'upper_storey_height': '3.219617701', 'storeys': '2', 'door_width': '1.776611054', 'door_height': '2.838646860', 'door_local_x': '0.000000000', 'threshold_x': '2628.884556274', 'threshold_z': '1473.664761658', 'outward_x': '0.442914724', 'outward_z': '0.896563744'}
PROFILE=['Cercle des botanistes dessinateurs', 'Cercle des botanistes dessinateurs', 'occupants partagent herbier et graphique', 'cercle_des_botanistes_dessinateurs', 'herbier', 'effets', 'graphique', '69584d', 'ac9a84', 'a17155', 'ddd2bf', '4c403b', 'framed:slate:herbariumopen']
INDEX=1
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
