"""Original non-canonical reserved interior wave11; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_logette_batch_v5 import construire as build,lancer
CLE='l0052'
SCENE='L0052'
ROW={'origin': 'L0052', 'entrance_id': '300052', 'model': 'Logette5', 'sx': '1.345817447', 'sy': '0.945100009', 'sz': '1.326460958', 'shell_width': '12.553785143', 'shell_depth': '8.362009876', 'ground_storey_height': '3.826709938', 'upper_storey_height': '3.129226131', 'storeys': '2', 'door_width': '2.484379007', 'door_height': '2.719052727', 'door_local_x': '4.046873062', 'threshold_x': '2514.449466277', 'threshold_z': '3853.227929207', 'outward_x': '0.000000346', 'outward_z': '-1.000000000'}
PROFILE=['Petit cabinet des patrons textiles', 'Petit cabinet des patrons textiles', 'apprentis du dessin de patrons', 'patterns', 'graphique', 'réserve', 'textile', '666241', '9dab60', '576682', 'dce3ac', '725475', 'vie']
INDEX=2
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX)
