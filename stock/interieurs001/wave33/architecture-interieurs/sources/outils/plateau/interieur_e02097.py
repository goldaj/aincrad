"""Original non-canonical reserved interior wave33; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e02097'
SCENE='E02097'
ROW={'origin': 'E02097', 'entrance_id': '102097', 'model': 'Cite6', 'sx': '0.927222216', 'sy': '0.957025886', 'sz': '1.101724130', 'shell_width': '15.428977667', 'shell_depth': '11.281655093', 'ground_storey_height': '3.857771345', 'upper_storey_height': '2.976350504', 'storeys': '2', 'door_width': '2.095522207', 'door_height': '2.624164978', 'door_local_x': '0.000000000', 'threshold_x': '4446.879545441', 'threshold_z': '1767.878140869', 'outward_x': '0.411196209', 'outward_z': '-0.911546860'}
PROFILE=['Atelier des tissages et galons', 'Atelier des tissages et galons', 'occupants partagent textile et formes', 'atelier_des_tissages_et_galons', 'textile', 'effets', 'formes', '6a5546', 'b29a7d', '8b705c', 'e4d7bf', '503c34', 'chestdesk:braidframe:shuttle']
INDEX=13
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
