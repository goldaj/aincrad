"""Original non-canonical reserved interior wave11; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_logette_batch_v5 import construire as build,lancer
CLE='l0089'
SCENE='L0089'
ROW={'origin': 'L0089', 'entrance_id': '300089', 'model': 'Logette5', 'sx': '1.330830195', 'sy': '0.960799992', 'sz': '1.312335737', 'shell_width': '12.413984060', 'shell_depth': '8.272964483', 'ground_storey_height': '3.890279168', 'upper_storey_height': '3.181208774', 'storeys': '2', 'door_width': '2.456712540', 'door_height': '2.764221577', 'door_local_x': '4.001806397', 'threshold_x': '2431.269028527', 'threshold_z': '2645.084961371', 'outward_x': '-0.707106669', 'outward_z': '0.707106893'}
PROFILE=['Logette du fabricant de manchettes', 'Logette du fabricant de manchettes', 'artisan des attaches textiles ornementales', 'cuff_maker', 'textile', 'réserve', 'cordes', '4f5d3c', '6b9c57', '6f6799', 'bfe3ac', '755467', 'vie']
INDEX=4
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX)
