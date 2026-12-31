"""Original non-canonical reserved interior wave10; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_logette_batch_v4 import construire as build,lancer
CLE='l0349'
SCENE='L0349'
ROW={'origin': 'L0349', 'entrance_id': '300349', 'model': 'Logette1', 'sx': '1.261882041', 'sy': '1.006000042', 'sz': '1.263356689', 'shell_width': '11.770835678', 'shell_depth': '7.964200570', 'ground_storey_height': '4.073294170', 'upper_storey_height': '3.330866139', 'storeys': '2', 'door_width': '2.329434248', 'door_height': '2.894262121', 'door_local_x': '-3.794479297', 'threshold_x': '2260.255488697', 'threshold_z': '3615.983780767', 'outward_x': '-0.586089208', 'outward_z': '0.810246531'}
PROFILE=['Logette de l’atelier des fêtes', 'Atelier des fêtes', 'artisans qui préparent les fanions des fêtes locales', 'festival', 'textile', 'fanions', 'cordes', '694b49', 'b57e70', '6c9d9b', 'e3c1b6', '585475', 'vie']
INDEX=23
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX)
