"""Original non-canonical reserved interior wave74; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e00385'
SCENE='E00385'
ROW={'origin': 'E00385', 'entrance_id': '100385', 'model': 'Cite9', 'sx': '0.939999995', 'sy': '1.089226365', 'sz': '0.892241372', 'shell_width': '15.641599913', 'shell_depth': '9.136551647', 'ground_storey_height': '4.070438926', 'upper_storey_height': '3.387493995', 'storeys': '3', 'door_width': '2.124399988', 'door_height': '2.986658693', 'door_local_x': '0.000000000', 'threshold_x': '2211.279429169', 'threshold_z': '1353.118716736', 'outward_x': '0.527400732', 'outward_z': '-0.849616659'}
PROFILE=['Atelier de flacons pour bains de teinture', 'Atelier de flacons pour bains de teinture', 'occupants partagent formes et effets', 'atelier_de_flacons_pour_bains_de_teinture', 'formes', 'effets', 'effets', '61594d', 'aba28a', '72869a', 'e7dec9', '4b453d', 'lowcase:bottle:weavepanel']
INDEX=2
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
