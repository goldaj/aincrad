"""Original non-canonical reserved interior wave76; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e02510'
SCENE='E02510'
ROW={'origin': 'E02510', 'entrance_id': '102510', 'model': 'Cite5', 'sx': '0.787222216', 'sy': '0.951272726', 'sz': '1.231034441', 'shell_width': '13.099377677', 'shell_depth': '12.605792671', 'ground_storey_height': '3.554906177', 'upper_storey_height': '2.958458178', 'storeys': '3', 'door_width': '1.779122209', 'door_height': '2.608389815', 'door_local_x': '0.000000000', 'threshold_x': '2215.736218262', 'threshold_z': '1854.898098755', 'outward_x': '-0.516234419', 'outward_z': '0.856447327'}
PROFILE=['Maison des architectes de jardins à herbier', 'Maison des architectes de jardins à herbier', 'occupants partagent formes et herbier', 'maison_des_architectes_de_jardins_à_herbier', 'formes', 'effets', 'herbier', '61594d', 'aba28a', '72869a', 'e7dec9', '4b453d', 'chestdesk:modelarch:herbariumopen']
INDEX=12
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
