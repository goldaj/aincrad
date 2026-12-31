"""Original non-canonical reserved interior wave14; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_logette_batch_v8 import construire as build,lancer
CLE='l1307'
SCENE='L1307'
ROW={'origin': 'L1307', 'entrance_id': '301307', 'model': 'Logette1', 'sx': '1.529594541', 'sy': '1.069499969', 'sz': '1.474858046', 'shell_width': '14.268057875', 'shell_depth': '9.297505119', 'ground_storey_height': '4.330405376', 'upper_storey_height': '3.541114399', 'storeys': '2', 'door_width': '2.823631522', 'door_height': '3.076951412', 'door_local_x': '-4.599490784', 'threshold_x': '3125.790401795', 'threshold_z': '3656.308664669', 'outward_x': '-0.000000000', 'outward_z': '1.000000000'}
PROFILE=['Logette du garçon de jardinage', 'Logette du garçon de jardinage', 'apprenti entretient pots et bacs', 'garden_apprentice', 'pots', 'effets', 'formes', '5b403e', 'a16e5a', '4e6873', 'e3c0b6', '565173', 'vie']
INDEX=25
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX)
