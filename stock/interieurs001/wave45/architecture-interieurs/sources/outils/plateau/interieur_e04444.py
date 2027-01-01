"""Original non-canonical reserved interior wave45; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e04444'
SCENE='E04444'
ROW={'origin': 'E04444', 'entrance_id': '104444', 'model': 'Cite11', 'sx': '1.328888876', 'sy': '1.093106747', 'sz': '1.035344825', 'shell_width': '22.112710902', 'shell_depth': '10.601931005', 'ground_storey_height': '3.925346327', 'upper_storey_height': '3.399561982', 'storeys': '3', 'door_width': '3.003288861', 'door_height': '2.997298699', 'door_local_x': '0.000000000', 'threshold_x': '4763.632427826', 'threshold_z': '2230.007906494', 'outward_x': '0.473934541', 'outward_z': '0.880560078'}
PROFILE=['Atelier des petites tresses décoratives', 'Atelier des petites tresses décoratives', 'occupants partagent formes et graphique', 'atelier_des_petites_tresses_décoratives', 'formes', 'effets', 'graphique', '60564a', 'a69c88', '7b8264', 'e7dfc9', '484238', 'desk:braidframe:tilemodel']
INDEX=29
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
