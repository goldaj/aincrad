"""Original non-canonical reserved interior wave10; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_logette_batch_v4 import construire as build,lancer
CLE='l1185'
SCENE='L1185'
ROW={'origin': 'L1185', 'entrance_id': '301185', 'model': 'Logette3', 'sx': '1.584623456', 'sy': '0.956900001', 'sz': '1.539246321', 'shell_width': '14.781367598', 'shell_depth': '9.703408806', 'ground_storey_height': '3.874488102', 'upper_storey_height': '3.168295902', 'storeys': '3', 'door_width': '2.925214900', 'door_height': '2.753001302', 'door_local_x': '0.000000000', 'threshold_x': '3066.207277071', 'threshold_z': '3639.198344425', 'outward_x': '0.000000346', 'outward_z': '-1.000000000'}
PROFILE=['Logette d’écriture des souvenirs', 'Écriture souvenirs', 'couple qui conserve lettres et récits personnels', 'memoir', 'lettres', 'recueils', 'souvenirs', '56573d', 'a9b570', '646791', 'd8e3b6', '755473', 'vie']
INDEX=27
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX)
