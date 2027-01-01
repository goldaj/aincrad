"""Original non-canonical reserved interior wave38; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e00284'
SCENE='E00284'
ROW={'origin': 'E00284', 'entrance_id': '100284', 'model': 'Cite10', 'sx': '1.309444440', 'sy': '1.012472987', 'sz': '1.072413783', 'shell_width': '21.789155486', 'shell_depth': '10.981517142', 'ground_storey_height': '4.081278611', 'upper_storey_height': '3.148790990', 'storeys': '2', 'door_width': '2.959344435', 'door_height': '2.776200931', 'door_local_x': '0.000000000', 'threshold_x': '2359.446137695', 'threshold_z': '1317.962200012', 'outward_x': '0.565686828', 'outward_z': '-0.824620163'}
PROFILE=['Maison des peseurs des récoltes', 'Maison des peseurs des récoltes', 'occupants partagent herbier et formes', 'maison_des_peseurs_des_récoltes', 'herbier', 'effets', 'formes', '69584d', 'ac9a84', 'a17155', 'ddd2bf', '4c403b', 'framed:scale:rake']
INDEX=1
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
