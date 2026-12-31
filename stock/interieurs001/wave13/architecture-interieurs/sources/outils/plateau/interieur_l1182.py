"""Original non-canonical reserved interior wave13; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_logette_batch_v7 import construire as build,lancer
CLE='l1182'
SCENE='L1182'
ROW={'origin': 'L1182', 'entrance_id': '301182', 'model': 'Logette3', 'sx': '1.601520181', 'sy': '1.008399963', 'sz': '1.525191426', 'shell_width': '14.938980246', 'shell_depth': '9.614806751', 'ground_storey_height': '4.083011452', 'upper_storey_height': '3.338812279', 'storeys': '3', 'door_width': '2.956406254', 'door_height': '2.901166695', 'door_local_x': '0.000000000', 'threshold_x': '3117.323730469', 'threshold_z': '3938.037383844', 'outward_x': '-0.000000000', 'outward_z': '1.000000000'}
PROFILE=['Logette aux rubans de fête familiaux', 'Logette aux rubans de fête familiaux', 'famille prépare des ornements textiles', 'family_ribbons', 'textile', 'effets', 'cordes', '405837', '69ab63', '65476e', 'bce8bf', '755658', 'vie']
INDEX=25
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX)
