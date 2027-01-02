"""Original non-canonical reserved interior wave77; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e02644'
SCENE='E02644'
ROW={'origin': 'E02644', 'entrance_id': '102644', 'model': 'Cite5', 'sx': '0.767777754', 'sy': '1.014041662', 'sz': '1.105172386', 'shell_width': '12.775821834', 'shell_depth': '11.316965233', 'ground_storey_height': '3.789473692', 'upper_storey_height': '3.153669569', 'storeys': '3', 'door_width': '1.735177725', 'door_height': '2.780502238', 'door_local_x': '0.000000000', 'threshold_x': '1013.019535217', 'threshold_z': '1879.603959961', 'outward_x': '0.563670240', 'outward_z': '0.825999916'}
PROFILE=['Maison des architectes de jardins en miniature', 'Maison des architectes de jardins en miniature', 'occupants partagent formes et herbier', 'maison_des_architectes_de_jardins_en_miniature', 'formes', 'effets', 'herbier', '61594d', 'aba28a', '72869a', 'e7dec9', '4b453d', 'pairedplinth:modelarch:herbariumopen']
INDEX=12
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
