"""Original non-canonical reserved interior wave11; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_logette_batch_v5 import construire as build,lancer
CLE='l0350'
SCENE='L0350'
ROW={'origin': 'L0350', 'entrance_id': '300350', 'model': 'Logette2', 'sx': '1.284866150', 'sy': '1.077499986', 'sz': '1.240080837', 'shell_width': '11.985231448', 'shell_depth': '7.817469595', 'ground_storey_height': '4.362797442', 'upper_storey_height': '3.567602453', 'storeys': '3', 'door_width': '2.371862913', 'door_height': '3.099967459', 'door_local_x': '3.863592513', 'threshold_x': '2246.558954930', 'threshold_z': '3330.138769617', 'outward_x': '0.382683637', 'outward_z': '0.923879448'}
PROFILE=['Logette des outils d’entretien fin', 'Logette des outils d’entretien fin', 'artisan des petits plumeaux et peignes', 'fine_cleaning', 'cordes', 'réserve', 'textile', '665141', 'b29d64', '5f858e', 'e3d1ac', '635475', 'vie']
INDEX=23
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX)
