"""Original non-canonical reserved interior wave78; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e02298'
SCENE='E02298'
ROW={'origin': 'E02298', 'entrance_id': '102298', 'model': 'Cite3', 'sx': '0.787222210', 'sy': '1.051271915', 'sz': '0.932758627', 'shell_width': '13.099377581', 'shell_depth': '9.551448338', 'ground_storey_height': '3.775117448', 'upper_storey_height': '3.269455657', 'storeys': '3', 'door_width': '1.779122195', 'door_height': '2.882587592', 'door_local_x': '0.000000000', 'threshold_x': '4097.183558197', 'threshold_z': '1804.607499084', 'outward_x': '0.216439620', 'outward_z': '-0.976296006'}
PROFILE=['Maison des architectes des jardins à maquettes', 'Maison des architectes des jardins à maquettes', 'occupants partagent formes et herbier', 'maison_des_architectes_des_jardins_à_maquettes', 'formes', 'effets', 'herbier', '61594d', 'aba28a', '72869a', 'e7dec9', '4b453d', 'steppedbench:modelarch:herbariumopen']
INDEX=12
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
