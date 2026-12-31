"""Original non-canonical reserved interior wave12; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_logette_batch_v6 import construire as build,lancer
CLE='l0264'
SCENE='L0264'
ROW={'origin': 'L0264', 'entrance_id': '300264', 'model': 'Logette1', 'sx': '1.322549550', 'sy': '1.075500011', 'sz': '1.241244269', 'shell_width': '12.336742199', 'shell_depth': '7.824803872', 'ground_storey_height': '4.354699546', 'upper_storey_height': '3.560980538', 'storeys': '2', 'door_width': '2.441426469', 'door_height': '3.094213533', 'door_local_x': '-3.976906496', 'threshold_x': '3497.603572874', 'threshold_z': '3902.988373127', 'outward_x': '-0.978147639', 'outward_z': '0.207911510'}
PROFILE=['Foyer de la remise à linge', 'Foyer de la remise à linge', 'habitants qui rangent le linge familial', 'linen_care', 'textile', 'réserve', 'boites', '544136', 'ad9363', '53637e', 'e0cead', '5e5475', 'vie']
INDEX=21
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX)
