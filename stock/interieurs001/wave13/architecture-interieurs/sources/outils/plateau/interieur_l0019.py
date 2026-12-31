"""Original non-canonical reserved interior wave13; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_logette_batch_v7 import construire as build,lancer
CLE='l0019'
SCENE='L0019'
ROW={'origin': 'L0019', 'entrance_id': '300019', 'model': 'Logette0', 'sx': '1.372073373', 'sy': '1.100299954', 'sz': '1.329778426', 'shell_width': '12.798700423', 'shell_depth': '8.382923197', 'ground_storey_height': '4.455114515', 'upper_storey_height': '3.643093149', 'storeys': '3', 'door_width': '2.532847446', 'door_height': '3.165562969', 'door_local_x': '0.000000000', 'threshold_x': '2582.113666080', 'threshold_z': '2997.988817375', 'outward_x': '0.308685135', 'outward_z': '-0.951164280'}
PROFILE=['Logette de la couturière et du lecteur', 'Logette de la couturière et du lecteur', 'couple partageant poste couture et lecture', 'couple_sew_read', 'textile', 'effets', 'volumes', '584e37', 'aba163', '4f5b79', 'e7e8bc', '715675', 'vie']
INDEX=1
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX)
