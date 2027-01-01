"""Original non-canonical reserved interior wave61; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e02008'
SCENE='E02008'
ROW={'origin': 'E02008', 'entrance_id': '102008', 'model': 'Cite9', 'sx': '0.786666686', 'sy': '1.107662439', 'sz': '1.034482752', 'shell_width': '13.090133652', 'shell_depth': '10.593103379', 'ground_storey_height': '4.139334536', 'upper_storey_height': '3.444830186', 'storeys': '3', 'door_width': '1.777866710', 'door_height': '3.037210409', 'door_local_x': '0.000000000', 'threshold_x': '2794.682305603', 'threshold_z': '1761.100279236', 'outward_x': '0.262862823', 'outward_z': '0.964833217'}
PROFILE=['Foyer des préparateurs de pains aux fruits secs', 'Foyer des préparateurs de pains aux fruits secs', 'occupants partagent formes et herbier', 'foyer_des_préparateurs_de_pains_aux_fruits_secs', 'formes', 'effets', 'herbier', '61594d', 'aba28a', '72869a', 'e7dec9', '4b453d', 'steppedbench:breadboard:herbariumopen']
INDEX=12
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
