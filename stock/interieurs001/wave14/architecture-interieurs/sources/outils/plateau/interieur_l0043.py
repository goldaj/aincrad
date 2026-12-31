"""Original non-canonical reserved interior wave14; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_logette_batch_v8 import construire as build,lancer
CLE='l0043'
SCENE='L0043'
ROW={'origin': 'L0043', 'entrance_id': '300043', 'model': 'Logette1', 'sx': '1.398597312', 'sy': '1.083199978', 'sz': '1.281953422', 'shell_width': '13.046115727', 'shell_depth': '8.081434373', 'ground_storey_height': '4.385876710', 'upper_storey_height': '3.586475127', 'storeys': '2', 'door_width': '2.581810638', 'door_height': '3.116366336', 'door_local_x': '-4.205582117', 'threshold_x': '3338.562459402', 'threshold_z': '3547.611451165', 'outward_x': '0.707106909', 'outward_z': '-0.707106653'}
PROFILE=['Foyer des repas de retour', 'Foyer des repas de retour', 'amis partagent collation de retour', 'return_meal', 'pain', 'effets', 'tasses', '505b3e', '739956', '8a6da1', 'cce3b6', '735165', 'vie']
INDEX=4
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX)
