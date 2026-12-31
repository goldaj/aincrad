"""Original non-canonical reserved interior wave16; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_logette_batch_v10_1 import construire as build,lancer
CLE='l1270'
SCENE='L1270'
ROW={'origin': 'L1270', 'entrance_id': '301270', 'model': 'Logette1', 'sx': '1.568409324', 'sy': '1.032799959', 'sz': '1.484855294', 'shell_width': '14.630122171', 'shell_depth': '9.360527775', 'ground_storey_height': '4.181807035', 'upper_storey_height': '3.419600665', 'storeys': '2', 'door_width': '2.895283612', 'door_height': '2.971365483', 'door_local_x': '-4.716206836', 'threshold_x': '3038.660990429', 'threshold_z': '4036.840175997', 'outward_x': '-0.000000000', 'outward_z': '1.000000000'}
PROFILE=['Foyer de la collection de tresses', 'Foyer de la collection de tresses', 'famille conserve rubans et galons', 'braid_collection', 'textile', 'effets', 'cordes', '735741', 'b18b5f', '927b64', 'e5dcc9', '59422f', 'shelf:braidframe:shuttle']
INDEX=24
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
