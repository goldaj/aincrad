"""Original non-canonical interior, exact reserved inventory row wave4. QA native pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v4 import construire as build,lancer
CLE='e01085'
SCENE='E01085'
ROW={'origin': 'E01085', 'entrance_id': '101085', 'model': 'Cite0', 'sx': '0.844444415', 'sy': '1.094799161', 'sz': '0.851724108', 'shell_width': '14.051555071', 'shell_depth': '8.721654865', 'ground_storey_height': '4.191985987', 'upper_storey_height': '3.404825391', 'storeys': '2', 'door_width': '1.908444379', 'door_height': '3.001939299', 'door_local_x': '0.000000000', 'threshold_x': '4227.765428772', 'threshold_z': '1550.355701904', 'outward_x': '0.480529655', 'outward_z': '-0.876978478'}
PROFILE=['Foyer des lecteurs au matin', 'Lecture du matin', 'couple de lecteurs et amis proches', 'lecture_double', 'volumes', 'assises', 'tasses', '624c42', 'ad967b', '65798d', 'e7d8c0', '80644d', 'cabinet']
INDEX=4
EXTENSION=True
DIVIDERS=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,EXTENSION,DIVIDERS)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX)
