"""Original non-canonical reserved interior wave26; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e03048'
SCENE='E03048'
ROW={'origin': 'E03048', 'entrance_id': '103048', 'model': 'Cite11', 'sx': '0.940555533', 'sy': '1.038307667', 'sz': '1.090517232', 'shell_width': '15.650844076', 'shell_depth': '11.166896456', 'ground_storey_height': '3.728562831', 'upper_storey_height': '3.229136844', 'storeys': '3', 'door_width': '2.125655505', 'door_height': '2.847039622', 'door_local_x': '0.000000000', 'threshold_x': '1132.354505501', 'threshold_z': '1944.811923218', 'outward_x': '0.043793753', 'outward_z': '-0.999040593'}
PROFILE=['Cercle des plans de passages couverts', 'Cercle des plans de passages couverts', 'occupants partagent maquette et carte', 'plans_de_passages_couverts', 'maquette', 'effets', 'carte', '64513f', 'a58c73', '6d8d85', 'e2d5be', '524537', 'framed:bridge:routeboard']
INDEX=20
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
