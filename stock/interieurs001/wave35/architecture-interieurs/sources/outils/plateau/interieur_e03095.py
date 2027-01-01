"""Original non-canonical reserved interior wave35; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e03095'
SCENE='E03095'
ROW={'origin': 'E03095', 'entrance_id': '103095', 'model': 'Cite0', 'sx': '1.171111076', 'sy': '0.968730032', 'sz': '0.920689638', 'shell_width': '19.487288301', 'shell_depth': '9.427861894', 'ground_storey_height': '3.709267294', 'upper_storey_height': '3.012750401', 'storeys': '2', 'door_width': '2.646711031', 'door_height': '2.656257749', 'door_local_x': '0.000000000', 'threshold_x': '1563.822831726', 'threshold_z': '1955.083783875', 'outward_x': '-0.459734863', 'outward_z': '-0.888056223'}
PROFILE=['Maison des toupies de fête', 'Maison des toupies de fête', 'occupants partagent jetons et formes', 'maison_des_toupies_de_fête', 'jetons', 'effets', 'formes', '61594d', 'aba28a', '72869a', 'e7dec9', '4b453d', 'bench:top:bell']
INDEX=17
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
