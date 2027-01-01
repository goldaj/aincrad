"""Original non-canonical reserved interior wave70; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e02839'
SCENE='E02839'
ROW={'origin': 'E02839', 'entrance_id': '102839', 'model': 'Cite9', 'sx': '0.781666646', 'sy': '0.993757606', 'sz': '1.239655167', 'shell_width': '13.006932984', 'shell_depth': '12.694068912', 'ground_storey_height': '3.713672172', 'upper_storey_height': '3.090586153', 'storeys': '3', 'door_width': '1.766566619', 'door_height': '2.724883354', 'door_local_x': '0.000000000', 'threshold_x': '1915.367752686', 'threshold_z': '1914.821793823', 'outward_x': '-0.692017188', 'outward_z': '0.721881023'}
PROFILE=['Foyer des jeux de toupie après souper', 'Foyer des jeux de toupie après souper', 'occupants partagent jetons et effets', 'foyer_des_jeux_de_toupie_après_souper', 'jetons', 'effets', 'effets', '69584d', 'ac9a84', 'a17155', 'ddd2bf', '4c403b', 'desk:top:breadboard']
INDEX=11
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
