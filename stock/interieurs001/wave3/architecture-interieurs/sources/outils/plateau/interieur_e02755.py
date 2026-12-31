"""Original non-canonical interior, exact reserved inventory row wave3. QA native pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v3 import construire as build,lancer
CLE='e02755'
SCENE='E02755'
ROW={'origin': 'E02755', 'entrance_id': '102755', 'model': 'Rue1', 'sx': '1.032222213', 'sy': '1.060251713', 'sz': '1.037930994', 'shell_width': '17.176177624', 'shell_depth': '10.628413379', 'ground_storey_height': '3.964281154', 'upper_storey_height': '3.297382827', 'storeys': '3', 'door_width': '1.917868872', 'door_height': '2.829811821', 'door_local_x': '0.000000000', 'threshold_x': '3381.857661743', 'threshold_z': '1899.671684570', 'outward_x': '0.204666899', 'outward_z': '0.978831681'}
PROFILE=['Boulangerie des miches croustillantes', 'Miches croustillantes', 'boulanger de miches rondes et paniers', 'pains_bancs', 'pain', 'rangement', 'tasses', '76543c', 'c29f6a', '967350', 'efdfbf', '655648', 'salon']
INDEX=12
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,EXTENSION)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX)
