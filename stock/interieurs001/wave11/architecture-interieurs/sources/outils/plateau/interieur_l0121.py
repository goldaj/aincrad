"""Original non-canonical reserved interior wave11; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_logette_batch_v5 import construire as build,lancer
CLE='l0121'
SCENE='L0121'
ROW={'origin': 'L0121', 'entrance_id': '300121', 'model': 'Logette5', 'sx': '1.311154762', 'sy': '0.986899972', 'sz': '1.315369454', 'shell_width': '12.230451621', 'shell_depth': '8.292089038', 'ground_storey_height': '3.995957986', 'upper_storey_height': '3.267625807', 'storeys': '2', 'door_width': '2.420391691', 'door_height': '2.839311219', 'door_local_x': '3.942642370', 'threshold_x': '2734.328858139', 'threshold_z': '4562.173220903', 'outward_x': '0.632705041', 'outward_z': '-0.774392879'}
PROFILE=['Foyer des pousses en pot', 'Foyer des pousses en pot', 'famille qui garde pousses et jardinières', 'seed_family', 'pots', 'réserve', 'herbier', '4d6641', '5da35b', '57486b', 'b1e3ac', '75545e', 'vie']
INDEX=5
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX)
