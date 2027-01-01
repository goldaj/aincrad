"""Original non-canonical reserved interior wave19; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_logette_batch_v13 import construire as build,lancer
CLE='l1217'
SCENE='L1217'
ROW={'origin': 'L1217', 'entrance_id': '301217', 'model': 'Logette3', 'sx': '1.580855846', 'sy': '1.070000052', 'sz': '1.514984131', 'shell_width': '14.746223335', 'shell_depth': '9.550459961', 'ground_storey_height': '4.332430212', 'upper_storey_height': '3.542770174', 'storeys': '3', 'door_width': '2.918259892', 'door_height': '3.078390151', 'door_local_x': '0.000000000', 'threshold_x': '2975.568520020', 'threshold_z': '3682.100099217', 'outward_x': '-1.000000000', 'outward_z': '0.000000327'}
PROFILE=['Logette des rangements au réveil', 'Logette des rangements au réveil', 'famille prépare affaires de journée', 'rangements_reveil', 'souvenirs', 'effets', 'sacs', '574b41', '988776', '8b6656', 'e9dfcf', '463b33', 'shelf:memorybox:clasp']
INDEX=25
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
