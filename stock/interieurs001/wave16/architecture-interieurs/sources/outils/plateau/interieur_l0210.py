"""Original non-canonical reserved interior wave16; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_logette_batch_v10 import construire as build,lancer
CLE='l0210'
SCENE='L0210'
ROW={'origin': 'L0210', 'entrance_id': '300210', 'model': 'Logette3', 'sx': '1.319740443', 'sy': '1.100100040', 'sz': '1.271257320', 'shell_width': '12.310538849', 'shell_depth': '8.014006143', 'ground_storey_height': '4.454305064', 'upper_storey_height': '3.642431234', 'storeys': '3', 'door_width': '2.436240857', 'door_height': '3.164987816', 'door_local_x': '0.000000000', 'threshold_x': '3463.122564899', 'threshold_z': '2873.119476831', 'outward_x': '-0.199539211', 'outward_z': '-0.979889842'}
PROFILE=['Foyer des pièces d’ameublement', 'Foyer des pièces d’ameublement', 'habitant conserve maquettes de bois', 'wood_models', 'maquette', 'effets', 'plans', '594739', '9b826b', '8a815f', 'e9dfcf', '44372c', 'pairedplinth:bridge:moulding']
INDEX=10
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
