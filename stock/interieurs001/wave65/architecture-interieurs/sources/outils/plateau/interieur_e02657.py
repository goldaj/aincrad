"""Original non-canonical reserved interior wave65; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e02657'
SCENE='E02657'
ROW={'origin': 'E02657', 'entrance_id': '102657', 'model': 'Cite9', 'sx': '1.265000015', 'sy': '1.049311399', 'sz': '1.014655167', 'shell_width': '21.049600246', 'shell_depth': '10.390068908', 'ground_storey_height': '3.921276700', 'upper_storey_height': '3.263358452', 'storeys': '3', 'door_width': '2.858900033', 'door_height': '2.877211857', 'door_local_x': '0.000000000', 'threshold_x': '2565.590198669', 'threshold_z': '1881.392652588', 'outward_x': '0.662227809', 'outward_z': '0.749302561'}
PROFILE=['Maison des collecteurs de feuilles de jardin nocturne', 'Maison des collecteurs de feuilles de jardin nocturne', 'occupants partagent herbier et lettres', 'maison_des_collecteurs_de_feuilles_de_jardin_nocturne', 'herbier', 'effets', 'lettres', '69584d', 'ac9a84', 'a17155', 'ddd2bf', '4c403b', 'chestdesk:herbariumopen:quillstand']
INDEX=16
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
