"""Original non-canonical reserved interior wave14; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_logette_batch_v8 import construire as build,lancer
CLE='l0081'
SCENE='L0081'
ROW={'origin': 'L0081', 'entrance_id': '300081', 'model': 'Logette1', 'sx': '1.392064059', 'sy': '0.967599988', 'sz': '1.259676447', 'shell_width': '12.985173544', 'shell_depth': '7.941000320', 'ground_storey_height': '3.917812351', 'upper_storey_height': '3.203723560', 'storeys': '2', 'door_width': '2.569750253', 'door_height': '2.783785165', 'door_local_x': '-4.185936626', 'threshold_x': '2204.691985574', 'threshold_z': '3567.714511729', 'outward_x': '0.577714898', 'outward_z': '-0.816238627'}
PROFILE=['Logette des travaux d’aiguille', 'Logette des travaux d’aiguille', 'amie répare son sac et ses textiles', 'needle_repairs', 'textile', 'effets', 'cordes', '3e5b3f', '63b075', '8a5e7f', 'b6e3be', '735451', 'vie']
INDEX=7
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX)
