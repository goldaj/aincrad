"""Original non-canonical reserved interior wave45; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e02836'
SCENE='E02836'
ROW={'origin': 'E02836', 'entrance_id': '102836', 'model': 'Cite11', 'sx': '0.833333317', 'sy': '1.094996095', 'sz': '0.919827589', 'shell_width': '13.866666402', 'shell_depth': '9.419034507', 'ground_storey_height': '3.932130976', 'upper_storey_height': '3.405437855', 'storeys': '3', 'door_width': '1.883333297', 'door_height': '3.002479292', 'door_local_x': '0.000000000', 'threshold_x': '2525.562218018', 'threshold_z': '1913.181869202', 'outward_x': '0.641717375', 'outward_z': '0.766941204'}
PROFILE=['Atelier des modèles de pergolas', 'Atelier des modèles de pergolas', 'occupants partagent formes et herbier', 'atelier_des_modèles_de_pergolas', 'formes', 'effets', 'herbier', '61594d', 'aba28a', '72869a', 'e7dec9', '4b453d', 'framed:modelarch:planter']
INDEX=17
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
