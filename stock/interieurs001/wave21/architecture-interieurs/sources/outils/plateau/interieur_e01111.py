"""Original non-canonical reserved interior wave21; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e01111'
SCENE='E01111'
ROW={'origin': 'E01111', 'entrance_id': '101111', 'model': 'Cite1', 'sx': '0.965555581', 'sy': '1.071933389', 'sz': '1.172413788', 'shell_width': '16.066844869', 'shell_depth': '12.005517189', 'ground_storey_height': '4.005815074', 'upper_storey_height': '3.333712839', 'storeys': '3', 'door_width': '2.182155613', 'door_height': '2.939241352', 'door_local_x': '0.000000000', 'threshold_x': '3773.085336914', 'threshold_z': '1565.266876831', 'outward_x': '-0.568848984', 'outward_z': '0.822441994'}
PROFILE=['Maison des correspondances à l aube', 'Maison des correspondances à l aube', 'foyer tient lettres et petit bureau', 'correspondances_aube', 'lettres', 'effets', 'volumes', '6a5546', 'ac9674', '8b6656', 'e3dac6', '554437', 'steppedbench:writingcase:ledgeropen']
INDEX=7
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
