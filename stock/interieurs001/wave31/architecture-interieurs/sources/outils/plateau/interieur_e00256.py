"""Original non-canonical reserved interior wave31; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e00256'
SCENE='E00256'
ROW={'origin': 'E00256', 'entrance_id': '100256', 'model': 'Cite6', 'sx': '1.042777802', 'sy': '0.962418199', 'sz': '1.017241381', 'shell_width': '17.351822617', 'shell_depth': '10.416551744', 'ground_storey_height': '3.879507758', 'upper_storey_height': '2.993120598', 'storeys': '2', 'door_width': '2.356677831', 'door_height': '2.638950701', 'door_local_x': '0.000000000', 'threshold_x': '3347.775052643', 'threshold_z': '1318.179480591', 'outward_x': '-0.369584587', 'outward_z': '0.929197091'}
PROFILE=['Salle des récits partagés en soirée', 'Salle des récits partagés en soirée', 'occupants partagent volumes et tasses', 'salle_des_récits_partagés_en_soirée', 'volumes', 'effets', 'tasses', '61594d', 'aba28a', '72869a', 'e7dec9', '4b453d', 'counter:bookrest:bottle']
INDEX=2
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
