"""Original non-canonical reserved interior wave13; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_logette_batch_v7 import construire as build,lancer
CLE='l0134'
SCENE='L0134'
ROW={'origin': 'L0134', 'entrance_id': '300134', 'model': 'Logette1', 'sx': '1.362018231', 'sy': '1.065999985', 'sz': '1.259629164', 'shell_width': '12.704906057', 'shell_depth': '7.940702248', 'ground_storey_height': '4.316233938', 'upper_storey_height': '3.529525949', 'storeys': '2', 'door_width': '2.514285654', 'door_height': '3.066881956', 'door_local_x': '-4.095588820', 'threshold_x': '2282.723744478', 'threshold_z': '2504.929867861', 'outward_x': '0.707107131', 'outward_z': '-0.707106431'}
PROFILE=['Logette des apprenties du tissage', 'Logette des apprenties du tissage', 'colocation de deux apprenties textiles', 'weave_duo', 'textile', 'effets', 'cordes', '3e3758', '7f63ab', '84905e', 'd4bce8', '567562', 'vie']
INDEX=13
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX)
