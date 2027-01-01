"""Original non-canonical reserved interior wave25; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e00296'
SCENE='E00296'
ROW={'origin': 'E00296', 'entrance_id': '100296', 'model': 'Cite8', 'sx': '0.719444429', 'sy': '1.011661768', 'sz': '1.168103503', 'shell_width': '11.971555291', 'shell_depth': '11.961379875', 'ground_storey_height': '3.873652910', 'upper_storey_height': '3.146268098', 'storeys': '2', 'door_width': '1.625944409', 'door_height': '2.773976568', 'door_local_x': '0.000000000', 'threshold_x': '3281.370067596', 'threshold_z': '1321.569022217', 'outward_x': '0.346117064', 'outward_z': '-0.938191333'}
PROFILE=['Cercle des correspondants de voyage', 'Cercle des correspondants de voyage', 'occupants partagent lettres et carte', 'correspondants_de_voyage', 'lettres', 'effets', 'carte', '69584d', 'ac9a84', 'a17155', 'ddd2bf', '4c403b', 'lowcase:writingcase:routeboard']
INDEX=1
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
