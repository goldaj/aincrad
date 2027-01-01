"""Original non-canonical reserved interior wave67; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e02220'
SCENE='E02220'
ROW={'origin': 'E02220', 'entrance_id': '102220', 'model': 'Cite4', 'sx': '1.003333341', 'sy': '1.081486821', 'sz': '1.087931042', 'shell_width': '16.695466796', 'shell_depth': '11.140413875', 'ground_storey_height': '4.141013038', 'upper_storey_height': '3.363424014', 'storeys': '2', 'door_width': '2.267533351', 'door_height': '2.965436864', 'door_local_x': '0.000000000', 'threshold_x': '2886.874631920', 'threshold_z': '1789.810974731', 'outward_x': '-0.087155745', 'outward_z': '-0.996194698'}
PROFILE=["Foyer des fabricants de supports d'herbier de cour", "Foyer des fabricants de supports d'herbier de cour", 'occupants partagent herbier et formes', "foyer_des_fabricants_de_supports_d'herbier_de_cour", 'herbier', 'effets', 'formes', '61594d', 'aba28a', '72869a', 'e7dec9', '4b453d', 'shelf:herbariumopen:bridge']
INDEX=12
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
