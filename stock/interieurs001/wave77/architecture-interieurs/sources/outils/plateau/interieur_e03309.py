"""Original non-canonical reserved interior wave77; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e03309'
SCENE='E03309'
ROW={'origin': 'E03309', 'entrance_id': '103309', 'model': 'Cite5', 'sx': '0.956666686', 'sy': '1.041582227', 'sz': '1.265517222', 'shell_width': '15.918933650', 'shell_depth': '12.958896353', 'ground_storey_height': '3.892392781', 'upper_storey_height': '3.239320725', 'storeys': '3', 'door_width': '2.162066710', 'door_height': '2.856018466', 'door_local_x': '0.000000000', 'threshold_x': '4200.342733917', 'threshold_z': '1994.946810913', 'outward_x': '0.380101969', 'outward_z': '-0.924944589'}
PROFILE=['Maison des cloches de plantes et fables', 'Maison des cloches de plantes et fables', 'occupants partagent formes et herbier', 'maison_des_cloches_de_plantes_et_fables', 'formes', 'effets', 'herbier', '61594d', 'aba28a', '72869a', 'e7dec9', '4b453d', 'lowcase:bell:herbariumopen']
INDEX=17
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
