"""Original non-canonical reserved interior wave56; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e02810'
SCENE='E02810'
ROW={'origin': 'E02810', 'entrance_id': '102810', 'model': 'Cite5', 'sx': '1.144999971', 'sy': '1.059641004', 'sz': '0.886206909', 'shell_width': '19.052799517', 'shell_depth': '9.074758749', 'ground_storey_height': '3.959878430', 'upper_storey_height': '3.295483521', 'storeys': '3', 'door_width': '2.587699934', 'door_height': '2.905535632', 'door_local_x': '0.000000000', 'threshold_x': '4011.651196442', 'threshold_z': '1908.122661133', 'outward_x': '-0.213541948', 'outward_z': '0.976933896'}
PROFILE=['Foyer des préparateurs de pains de partage', 'Foyer des préparateurs de pains de partage', 'occupants partagent formes et lettres', 'foyer_des_préparateurs_de_pains_de_partage', 'formes', 'effets', 'lettres', '61594d', 'aba28a', '72869a', 'e7dec9', '4b453d', 'lowcase:breadboard:bell']
INDEX=12
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
