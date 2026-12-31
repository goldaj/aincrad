"""Original non-canonical reserved interior wave9; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_logette_batch_v3 import construire as build,lancer
CLE='l1166'
SCENE='L1166'
ROW={'origin': 'L1166', 'entrance_id': '301166', 'model': 'Logette4', 'sx': '1.597077847', 'sy': '0.940100014', 'sz': '1.544270039', 'shell_width': '14.897542152', 'shell_depth': '9.735078323', 'ground_storey_height': '3.806464958', 'upper_storey_height': '3.112671147', 'storeys': '3', 'door_width': '2.948205705', 'door_height': '2.704667741', 'door_local_x': '0.000000000', 'threshold_x': '2567.250000000', 'threshold_z': '3861.997421974', 'outward_x': '-0.000000000', 'outward_z': '1.000000000'}
PROFILE=['Logette : Cadres à tresses', 'Cadres à tresses', 'artisan voisin spécialisé en cadres à tresses', 'braidframe', 'cordes', 'réserve', 'textile', '664449', 'a6676f', '6aa17f', 'e3b6b9', '545c75', 'atelier']
INDEX=24
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX)
