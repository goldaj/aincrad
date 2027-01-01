"""Original non-canonical reserved interior wave28; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e03541'
SCENE='E03541'
ROW={'origin': 'E03541', 'entrance_id': '103541', 'model': 'Cite6', 'sx': '0.784444473', 'sy': '1.027411580', 'sz': '0.974137951', 'shell_width': '13.053156036', 'shell_depth': '9.975172616', 'ground_storey_height': '4.141496079', 'upper_storey_height': '3.195250014', 'storeys': '2', 'door_width': '1.772844510', 'door_height': '2.817162553', 'door_local_x': '0.000000000', 'threshold_x': '994.938583479', 'threshold_z': '2056.925227966', 'outward_x': '-0.030364060', 'outward_z': '0.999538906'}
PROFILE=['Maison des récits de voyage', 'Maison des récits de voyage', 'occupants partagent volumes et carte', 'maison_des_récits_de_voyage', 'volumes', 'effets', 'carte', '60564a', 'a69c88', '7b8264', 'e7dfc9', '484238', 'lowcase:bookrest:routeboard']
INDEX=19
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
