"""Original non-canonical reserved interior wave26; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e01721'
SCENE='E01721'
ROW={'origin': 'E01721', 'entrance_id': '101721', 'model': 'Cite2', 'sx': '0.739444465', 'sy': '1.018778682', 'sz': '1.095689674', 'shell_width': '12.304355896', 'shell_depth': '11.219862265', 'ground_storey_height': '4.106696866', 'upper_storey_height': '3.168401700', 'storeys': '2', 'door_width': '1.671144491', 'door_height': '2.793491145', 'door_local_x': '0.000000000', 'threshold_x': '3577.159805298', 'threshold_z': '1690.608996582', 'outward_x': '-0.196117294', 'outward_z': '-0.980580444'}
PROFILE=['Cercle des peintres de panneaux de jardin', 'Cercle des peintres de panneaux de jardin', 'occupants partagent graphique et herbier', 'peintres_de_panneaux_de_jardin', 'graphique', 'effets', 'herbier', '61594d', 'aba28a', '72869a', 'e7dec9', '4b453d', 'lowcase:pigmenttray:herbariumopen']
INDEX=12
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
