"""Original non-canonical reserved interior wave10; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_logette_batch_v4 import construire as build,lancer
CLE='l0202'
SCENE='L0202'
ROW={'origin': 'L0202', 'entrance_id': '300202', 'model': 'Logette1', 'sx': '1.262304114', 'sy': '0.943700016', 'sz': '1.330850698', 'shell_width': '11.774772776', 'shell_depth': '8.389682799', 'ground_storey_height': '3.821041363', 'upper_storey_height': '3.124590751', 'storeys': '2', 'door_width': '2.330213395', 'door_height': '2.715024945', 'door_local_x': '-3.795748471', 'threshold_x': '2739.161743068', 'threshold_z': '4433.490877783', 'outward_x': '-0.683018981', 'outward_z': '0.730400624'}
PROFILE=['Logette de la garde de linge', 'Garde de linge', 'voisine qui entretient textiles partagés', 'laundry', 'textile', 'linges', 'rouleaux', '496954', '629e81', '9d6c90', 'b6e3cf', '756254', 'vie']
INDEX=8
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX)
