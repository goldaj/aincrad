"""Original non-canonical reserved interior wave10; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_logette_batch_v4 import construire as build,lancer
CLE='l0385'
SCENE='L0385'
ROW={'origin': 'L0385', 'entrance_id': '300385', 'model': 'Logette0', 'sx': '1.247390872', 'sy': '1.047000051', 'sz': '1.230168466', 'shell_width': '11.635662051', 'shell_depth': '7.754982012', 'ground_storey_height': '4.239303205', 'upper_storey_height': '3.466617167', 'storeys': '3', 'door_width': '2.302683549', 'door_height': '3.012219145', 'door_local_x': '0.000000000', 'threshold_x': '2299.307043415', 'threshold_z': '3970.920428121', 'outward_x': '-0.819051986', 'outward_z': '-0.573719308'}
PROFILE=['Foyer de la maîtresse de maison', 'Maîtresse de maison', 'habitante qui organise effets personnels et linge', 'domestic', 'textile', 'linge', 'boites', '696249', 'ada96c', '5c6986', 'e3e3b6', '705475', 'vie']
INDEX=26
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX)
