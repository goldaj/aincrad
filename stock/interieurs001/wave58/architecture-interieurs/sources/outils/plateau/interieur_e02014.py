"""Original non-canonical reserved interior wave58; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e02014'
SCENE='E02014'
ROW={'origin': 'E02014', 'entrance_id': '102014', 'model': 'Cite3', 'sx': '0.902222227', 'sy': '1.083973050', 'sz': '1.214655170', 'shell_width': '15.012977850', 'shell_depth': '12.438068936', 'ground_storey_height': '3.892547223', 'upper_storey_height': '3.371156186', 'storeys': '3', 'door_width': '2.039022232', 'door_height': '2.972254103', 'door_local_x': '0.000000000', 'threshold_x': '2245.725532837', 'threshold_z': '1752.092684326', 'outward_x': '0.473627141', 'outward_z': '-0.880725457'}
PROFILE=['Foyer des préparateurs de pains aux graines', 'Foyer des préparateurs de pains aux graines', 'occupants partagent formes et herbier', 'foyer_des_préparateurs_de_pains_aux_graines', 'formes', 'effets', 'herbier', '61594d', 'aba28a', '72869a', 'e7dec9', '4b453d', 'shelf:breadboard:herbariumopen']
INDEX=12
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
