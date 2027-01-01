"""Original non-canonical reserved interior wave32; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e02269'
SCENE='E02269'
ROW={'origin': 'E02269', 'entrance_id': '102269', 'model': 'Cite2', 'sx': '0.825555537', 'sy': '0.986928105', 'sz': '0.990517256', 'shell_width': '13.737244132', 'shell_depth': '10.142896698', 'ground_storey_height': '3.978307193', 'upper_storey_height': '3.069346408', 'storeys': '2', 'door_width': '1.865755513', 'door_height': '2.706156865', 'door_local_x': '0.000000000', 'threshold_x': '3389.295338058', 'threshold_z': '1799.491688843', 'outward_x': '-0.180347479', 'outward_z': '-0.983602962'}
PROFILE=['Maison des lectures et boissons', 'Maison des lectures et boissons', 'occupants partagent tasses et volumes', 'maison_des_lectures_et_boissons', 'tasses', 'effets', 'volumes', '6a5546', 'b29a7d', '8b705c', 'e4d7bf', '503c34', 'shelf:bottle:bookrest']
INDEX=13
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
