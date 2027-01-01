"""Original non-canonical reserved interior wave59; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e02747'
SCENE='E02747'
ROW={'origin': 'E02747', 'entrance_id': '102747', 'model': 'Cite7', 'sx': '0.995555540', 'sy': '1.135790110', 'sz': '0.889655209', 'shell_width': '16.566044185', 'shell_depth': '9.110069338', 'ground_storey_height': '4.078622284', 'upper_storey_height': '3.532307241', 'storeys': '3', 'door_width': '2.249955520', 'door_height': '3.114336481', 'door_local_x': '0.000000000', 'threshold_x': '2505.333594666', 'threshold_z': '1890.084824829', 'outward_x': '-0.649049808', 'outward_z': '-0.760745914'}
PROFILE=['Maison des collecteurs de feuilles de bibliothèque', 'Maison des collecteurs de feuilles de bibliothèque', 'occupants partagent herbier et lettres', 'maison_des_collecteurs_de_feuilles_de_bibliothèque', 'herbier', 'effets', 'lettres', '69584d', 'ac9a84', 'a17155', 'ddd2bf', '4c403b', 'counter:herbariumopen:writingcase']
INDEX=16
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
