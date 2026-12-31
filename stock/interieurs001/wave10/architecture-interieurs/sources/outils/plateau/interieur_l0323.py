"""Original non-canonical reserved interior wave10; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_logette_batch_v4 import construire as build,lancer
CLE='l0323'
SCENE='L0323'
ROW={'origin': 'L0323', 'entrance_id': '300323', 'model': 'Logette0', 'sx': '1.312125325', 'sy': '1.028900027', 'sz': '1.224833131', 'shell_width': '12.239505033', 'shell_depth': '7.721348057', 'ground_storey_height': '4.166016210', 'upper_storey_height': '3.406687990', 'storeys': '3', 'door_width': '2.422183350', 'door_height': '2.960145378', 'door_local_x': '0.000000000', 'threshold_x': '2619.549482222', 'threshold_z': '3369.180177043', 'outward_x': '-1.000000000', 'outward_z': '0.000000327'}
PROFILE=['Logette des échanges de livres', 'Échanges de livres', 'lieu associatif pour prêter des cahiers', 'bookexchange', 'volumes', 'livres', 'lettres', '573d48', 'a66779', '5c8670', 'e3b6c0', '546175', 'vie']
INDEX=21
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX)
