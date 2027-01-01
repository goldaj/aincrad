"""Original non-canonical reserved interior wave17; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_logette_batch_v10_1 import construire as build,lancer
CLE='l0449'
SCENE='L0449'
ROW={'origin': 'L0449', 'entrance_id': '300449', 'model': 'Logette1', 'sx': '1.096515059', 'sy': '0.977800012', 'sz': '1.188576341', 'shell_width': '10.228292475', 'shell_depth': '7.492785252', 'ground_storey_height': '3.959112247', 'upper_storey_height': '3.237495839', 'storeys': '2', 'door_width': '2.024166800', 'door_height': '2.813130633', 'door_local_x': '-3.297220784', 'threshold_x': '3493.908061925', 'threshold_z': '2990.460639766', 'outward_x': '0.000000346', 'outward_z': '-1.000000000'}
PROFILE=['Foyer de l’apprenti aux balances', 'Foyer de l’apprenti aux balances', 'jeune artisan mesure objets de comptoir', 'balance_learning', 'jetons', 'effets', 'formes', '6a5546', 'ac9674', '927b64', 'ded9ca', '554437', 'counter:scale:measure']
INDEX=10
NARROW=True
EXTENSION=True
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
