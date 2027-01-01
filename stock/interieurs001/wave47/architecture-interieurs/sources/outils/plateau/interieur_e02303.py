"""Original non-canonical reserved interior wave47; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e02303'
SCENE='E02303'
ROW={'origin': 'E02303', 'entrance_id': '102303', 'model': 'Cite11', 'sx': '1.320555564', 'sy': '1.048396826', 'sz': '1.223275895', 'shell_width': '21.974044593', 'shell_depth': '12.526345164', 'ground_storey_height': '3.764793001', 'upper_storey_height': '3.260514128', 'storeys': '3', 'door_width': '2.984455576', 'door_height': '2.874704096', 'door_local_x': '0.000000000', 'threshold_x': '1199.936024780', 'threshold_z': '1804.811222534', 'outward_x': '-0.466849749', 'outward_z': '-0.884336651'}
PROFILE=['Maison des scribes de récoltes', 'Maison des scribes de récoltes', 'occupants partagent lettres et herbier', 'maison_des_scribes_de_récoltes', 'lettres', 'effets', 'herbier', '61594d', 'aba28a', '72869a', 'e7dec9', '4b453d', 'bench:quillstand:scale']
INDEX=17
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
