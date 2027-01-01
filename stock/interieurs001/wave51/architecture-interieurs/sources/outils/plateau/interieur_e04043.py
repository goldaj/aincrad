"""Original non-canonical reserved interior wave51; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e04043'
SCENE='E04043'
ROW={'origin': 'E04043', 'entrance_id': '104043', 'model': 'Cite10', 'sx': '1.101666685', 'sy': '1.037739158', 'sz': '0.850862090', 'shell_width': '18.331733645', 'shell_depth': '8.712827802', 'ground_storey_height': '4.183126545', 'upper_storey_height': '3.227368780', 'storeys': '2', 'door_width': '2.489766709', 'door_height': '2.845480770', 'door_local_x': '0.000000000', 'threshold_x': '2569.891750488', 'threshold_z': '2161.204019165', 'outward_x': '0.606404841', 'outward_z': '0.795156066'}
PROFILE=['Maison des semenciers de façade', 'Maison des semenciers de façade', 'occupants partagent herbier et formes', 'maison_des_semenciers_de_façade', 'herbier', 'effets', 'formes', '61594d', 'aba28a', '72869a', 'e7dec9', '4b453d', 'shelf:planter:modelarch']
INDEX=22
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
