"""Original non-canonical reserved interior wave14; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_logette_batch_v8 import construire as build,lancer
CLE='l0139'
SCENE='L0139'
ROW={'origin': 'L0139', 'entrance_id': '300139', 'model': 'Logette3', 'sx': '1.373987445', 'sy': '0.977100015', 'sz': '1.248045112', 'shell_width': '12.816554885', 'shell_depth': '7.867676387', 'ground_storey_height': '3.956277959', 'upper_storey_height': '3.235178149', 'storeys': '3', 'door_width': '2.536380823', 'door_height': '2.811116742', 'door_local_x': '0.000000000', 'threshold_x': '2458.480207336', 'threshold_z': '4453.230061960', 'outward_x': '0.513990471', 'outward_z': '-0.857795894'}
PROFILE=['Foyer du dessinateur de façade', 'Foyer du dessinateur de façade', 'apprenti compare décors de menuiserie', 'facade_study', 'plans', 'effets', 'formes', '374d52', '568199', '8a6d5e', 'b6d5e3', '6c7351', 'vie']
INDEX=12
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX)
