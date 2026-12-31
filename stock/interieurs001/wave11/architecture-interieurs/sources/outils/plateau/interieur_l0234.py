"""Original non-canonical reserved interior wave11; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_logette_batch_v5 import construire as build,lancer
CLE='l0234'
SCENE='L0234'
ROW={'origin': 'L0234', 'entrance_id': '300234', 'model': 'Logette4', 'sx': '1.299516199', 'sy': '1.109099984', 'sz': '1.276113831', 'shell_width': '12.121887106', 'shell_depth': '8.044621591', 'ground_storey_height': '4.490745836', 'upper_storey_height': '3.672230048', 'storeys': '3', 'door_width': '2.398906904', 'door_height': '3.190880654', 'door_local_x': '0.000000000', 'threshold_x': '3507.520990630', 'threshold_z': '3207.511650726', 'outward_x': '-0.379294463', 'outward_z': '-0.925276019'}
PROFILE=['Foyer de la broderie du soir', 'Foyer de la broderie du soir', 'famille qui brode ensemble', 'evening_sew', 'textile', 'réserve', 'rouleaux', '543651', 'ab608c', '658e5f', 'e3acd0', '547175', 'vie']
INDEX=18
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX)
