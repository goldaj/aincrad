"""Original non-canonical reserved interior wave17; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_logette_batch_v10_1 import construire as build,lancer
CLE='l1169'
SCENE='L1169'
ROW={'origin': 'L1169', 'entrance_id': '301169', 'model': 'Logette5', 'sx': '1.600535989', 'sy': '0.987399995', 'sz': '1.537746191', 'shell_width': '14.929799704', 'shell_depth': '9.693951988', 'ground_storey_height': '3.997982581', 'upper_storey_height': '3.269281385', 'storeys': '2', 'door_width': '2.954589435', 'door_height': '2.840749787', 'door_local_x': '4.812811718', 'threshold_x': '3106.916327343', 'threshold_z': '3869.586966228', 'outward_x': '-0.000000000', 'outward_z': '1.000000000'}
PROFILE=['Logette du récit dessiné', 'Logette du récit dessiné', 'jeune conteur illustre ses notes', 'drawing_story', 'graphique', 'effets', 'manuscrit', '574b41', '988776', '65766c', 'e3dac6', '463b33', 'desk:slate:quillstand']
INDEX=21
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
