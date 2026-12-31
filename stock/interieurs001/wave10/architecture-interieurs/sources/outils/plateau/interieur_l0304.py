"""Original non-canonical reserved interior wave10; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_logette_batch_v4 import construire as build,lancer
CLE='l0304'
SCENE='L0304'
ROW={'origin': 'L0304', 'entrance_id': '300304', 'model': 'Logette1', 'sx': '1.302537918', 'sy': '1.052899957', 'sz': '1.243569970', 'shell_width': '12.150073700', 'shell_depth': '7.839465092', 'ground_storey_height': '4.263191925', 'upper_storey_height': '3.486151757', 'storeys': '2', 'door_width': '2.404484997', 'door_height': '3.029193175', 'door_local_x': '-3.916731520', 'threshold_x': '3035.325871643', 'threshold_z': '4525.419695542', 'outward_x': '-1.000000000', 'outward_z': '0.000000327'}
PROFILE=['Foyer du locataire soucieux du rangement', 'Rangement', 'habitant qui prépare petites provisions de voyage', 'pantry', 'pots', 'provisions', 'sacs', '523d57', 'ab6cad', '799d6c', 'e3b6e2', '547571', 'vie']
INDEX=18
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX)
