"""Original non-canonical reserved interior wave18; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v11 import construire as build,lancer
CLE='e00635'
SCENE='E00635'
ROW={'origin': 'E00635', 'entrance_id': '100635', 'model': 'Cite11', 'sx': '1.057777775', 'sy': '1.148366451', 'sz': '1.247413797', 'shell_width': '17.601422184', 'shell_depth': '12.773517286', 'ground_storey_height': '4.123783926', 'upper_storey_height': '3.571419663', 'storeys': '3', 'door_width': '2.390577773', 'door_height': '3.148820809', 'door_local_x': '0.000000000', 'threshold_x': '2253.711994934', 'threshold_z': '1439.074390869', 'outward_x': '-0.577430240', 'outward_z': '0.816440027'}
PROFILE=['Maison des récits de voyage', 'Maison des récits de voyage', 'amis recopient aventures personnelles', 'recits_voyage', 'carte', 'effets', 'lettres', '6a5546', 'ac9674', '6d795e', 'e5dcc9', '554437', 'framed:slate:bookrest']
INDEX=1
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
