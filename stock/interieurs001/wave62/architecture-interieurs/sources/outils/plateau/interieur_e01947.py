"""Original non-canonical reserved interior wave62; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e01947'
SCENE='E01947'
ROW={'origin': 'E01947', 'entrance_id': '101947', 'model': 'Cite11', 'sx': '0.789444453', 'sy': '1.119328141', 'sz': '0.831034476', 'shell_width': '13.136355697', 'shell_depth': '8.509793035', 'ground_storey_height': '4.019507355', 'upper_storey_height': '3.481110519', 'storeys': '3', 'door_width': '1.784144464', 'door_height': '3.069197763', 'door_local_x': '0.000000000', 'threshold_x': '4087.050598907', 'threshold_z': '1740.538475647', 'outward_x': '0.319786281', 'outward_z': '-0.947489701'}
PROFILE=['Foyer des préparateurs de pains aux fruits confits', 'Foyer des préparateurs de pains aux fruits confits', 'occupants partagent formes et herbier', 'foyer_des_préparateurs_de_pains_aux_fruits_confits', 'formes', 'effets', 'herbier', '61594d', 'aba28a', '72869a', 'e7dec9', '4b453d', 'bench:breadboard:herbariumopen']
INDEX=12
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
